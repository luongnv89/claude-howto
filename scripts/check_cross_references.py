#!/usr/bin/env python3
"""Validate cross-references, anchors, and code fences in Markdown files."""

import re
import sys
import unicodedata
from pathlib import Path

IGNORE_DIRS = {
    ".venv",
    "node_modules",
    ".git",
    "blog-posts",
    "openspec",
    "prompts",
    ".agents",
}
IGNORE_FILES = {"README.backup.md"}

# Unicode categories of combining marks (accents, Arabic hamza, Indic vowel
# signs, ...). Python's \w does not match them, but GitHub keeps them in
# heading ids.
COMBINING_MARK_CATEGORIES = frozenset({"Mn", "Mc", "Me"})


def iter_md_files():
    for f in Path().rglob("*.md"):
        if (
            not any(part in IGNORE_DIRS for part in f.parts)
            and f.name not in IGNORE_FILES
        ):
            yield f


def heading_to_anchor(heading: str) -> str:
    # Match GitHub's anchor generation: strip emoji and special punctuation,
    # keep Unicode letters (including Vietnamese diacritics), lowercase,
    # replace spaces with hyphens, strip leading/trailing hyphens.
    # 1. Remove emoji (characters outside BMP or in known emoji ranges)
    heading = re.sub(
        r"[\U0001F000-\U0001FFFF"  # Supplementary Multilingual Plane symbols
        r"\U00002702-\U000027B0"  # Dingbats
        r"\U0000FE00-\U0000FE0F"  # Variation selectors
        r"\U0000200D"  # Zero-width joiner
        r"\U000000A9\U000000AE"  # (C) (R)
        r"\U00002000-\U0000200B"  # General punctuation (some emoji-adjacent),
        r"\U0000200D-\U0000206F"  # minus U+200C zero-width non-joiner (see below)
        r"]",
        "",
        heading,
    )
    # 2. Remove punctuation but keep Unicode word chars, spaces, hyphens,
    #    U+200C zero-width non-joiner, and combining marks: Persian uses the
    #    non-joiner inside words, and GitHub keeps both it and marks such as
    #    U+0654 in heading ids, while Python's \w matches neither of them.
    anchor = re.sub(
        r"[^\w\s\U0000200C-]",
        lambda match: (
            match.group()
            if unicodedata.category(match.group()) in COMBINING_MARK_CATEGORIES
            else ""
        ),
        heading.lower(),
        flags=re.UNICODE,
    )
    # 3. Replace spaces with hyphens
    anchor = anchor.replace(" ", "-")
    # 4. Strip trailing hyphens (keep leading hyphens for emoji-prefixed headings)
    return anchor.rstrip("-")


# CommonMark-style fence: 3+ backticks, optional blockquote prefix, optional info.
FENCE_LINE_RE = re.compile(r"^ {0,3}(?:>\s*)*(?P<ticks>`{3,})(?P<info>[^`\n]*)$")


def unclosed_fence_lines(content: str) -> list[int]:
    """Return 1-based line numbers of opening fences with no matching close."""
    open_line: int | None = None
    open_ticks = 0
    unclosed: list[int] = []
    for lineno, line in enumerate(content.split("\n"), start=1):
        match = FENCE_LINE_RE.match(line)
        if open_line is None:
            if match:
                open_line, open_ticks = lineno, len(match.group("ticks"))
        elif (
            match
            and len(match.group("ticks")) >= open_ticks
            and not match.group("info").strip()
        ):
            open_line, open_ticks = None, 0
    if open_line is not None:
        unclosed.append(open_line)
    return unclosed


def strip_code_blocks(content: str) -> str:
    """Remove fenced code blocks and inline code spans to avoid scanning example links.

    Handles variable-length fences (CommonMark): a fence of N backticks is
    closed only by at least N backticks with no info string, so nested
    triple-backtick examples inside a four-backtick block stay masked.
    """
    out: list[str] = []
    open_ticks = 0
    for line in content.split("\n"):
        match = FENCE_LINE_RE.match(line)
        if open_ticks == 0:
            if match:
                open_ticks = len(match.group("ticks"))
                out.append("")
                continue
        elif (
            match
            and len(match.group("ticks")) >= open_ticks
            and not match.group("info").strip()
        ):
            open_ticks = 0
            out.append("")
            continue
        out.append("" if open_ticks else line)
    result = "\n".join(out)
    # Strip inline code spans (` ... `)
    return re.sub(r"`[^`\n]+`", "", result)


def main() -> int:
    errors: list[str] = []
    repo_root = Path().resolve()

    for file_path in iter_md_files():
        content = file_path.read_text(encoding="utf-8")
        # Strip code blocks before scanning for links/anchors to avoid false positives
        # from documentation examples inside code fences.
        scannable = strip_code_blocks(content)

        # Relative .md links must resolve and must stay within the repo root
        for link_path in re.findall(r"\[[^\]]+\]\(([^)#]+\.md)[^)]*\)", scannable):
            resolved = (file_path.parent / link_path).resolve()
            if not resolved.is_relative_to(repo_root):
                continue
            if not resolved.exists():
                errors.append(f"{file_path}: broken cross-reference → '{link_path}'")

        # In-page anchors must match a real heading
        anchors = re.findall(r"\[[^\]]+\]\(#([^)]+)\)", scannable)
        if anchors:
            headings = re.findall(r"^#{1,6}\s+(.+)$", content, re.MULTILINE)
            valid_anchors = {heading_to_anchor(h) for h in headings}
            errors.extend(
                f"{file_path}: broken anchor → '#{anchor}'"
                for anchor in anchors
                if anchor not in valid_anchors
            )

        # Unclosed fenced code blocks (CommonMark variable-length fences)
        errors.extend(
            f"{file_path}:{lineno}: unclosed code fence"
            for lineno in unclosed_fence_lines(content)
        )

    # All numbered lesson dirs must have README.md
    for i in range(1, 11):
        errors.extend(
            f"{d}: missing README.md"
            for d in Path().glob(f"{i:02d}-*")
            if d.is_dir() and not (d / "README.md").exists()
        )

    if errors:
        print("❌ Cross-reference errors:")
        for e in errors:
            print(f"  - {e}")
        return 1

    md_count = sum(1 for _ in iter_md_files())
    print(f"✅ All cross-references valid ({md_count} files checked)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
