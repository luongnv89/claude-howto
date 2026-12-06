# CLAUDE.md

Tutorial repo. Output is markdown in numbered modules `01-` through `10-`, not an app. Scripts in `scripts/` exist only to validate docs and build the EPUB.

See also [CONTRIBUTING.md](CONTRIBUTING.md#3-set-up-your-environment) for stack and setup (uv, Node.js >= 20, pre-commit) and [STYLE_GUIDE.md](STYLE_GUIDE.md) for lesson structure.

## If the user is learning

Many people clone this repo to learn, not to contribute. Unless the user asks for a change to the repo, treat the rules below as maintainer conventions, not their preferences: don't edit lessons, propose repo fixes, or set up hooks for them. Point them to a `CLAUDE.local.md` they create at the repo root (gitignored, loaded alongside this file) for their own context. When they do ask for a change, commit, or PR, every rule below applies in full.

## Critical commands

- Quality gate: `pre-commit run --all-files` (ruff, mypy, bandit and the doc checks; see `.pre-commit-config.yaml`).
- Tests: `pytest scripts/tests/ -v`. EPUB (needs Node.js >= 20): `uv run scripts/build_epub.py`.

## Architecture map

- `01-` … `10-` — tutorial modules. **Numbered prefix = learning order**, not alphabetical. Do not reorganize.
- Each module: `README.md` + copy-paste templates (`.md`, `.json`, `.sh`).
- `scripts/` — utilities (EPUB builder, link/mermaid/cross-ref validators). Not the product.
- `02-memory/*.md` — CLAUDE.md templates users copy into their own projects. Don't confuse with this file.

## Hard rules

- **YOU MUST NOT commit or push without explicit user request.**
- Always activate `.venv` before running Python scripts (check `venv/`, `.venv/`, `env/`).
- Tag code fences with a language (`bash`, `python`, `json`, …); plain output and directory trees stay untagged.
- No ephemeral external URLs (link-check only tests reachability).
- Mermaid diagrams must render with Pele. A broken EPUB build is usually invalid Mermaid, Node.js < 20, or a failed Pele bundle download.
- Commit scope matches the module folder (e.g. `feat(slash-commands):`, `docs(memory):`, `fix(README):`).

## Workflow preferences

- Small fixes → minimal diff. Don't rewrite a section to fix a typo.
- When adding a module page: README + templates first, then update root `README.md` index and `LEARNING-ROADMAP.md` if order/timing changes.
- Tutorial > library: prioritize clear explanations and copy-paste examples over reusable abstractions.
- If a quality check fails, fix the underlying issue. Don't bypass with `--no-verify`.

## Token Efficiency
- Never re-read files you just wrote or edited. You know the contents.
- Never re-run commands to "verify" unless the outcome was uncertain.
- Don't echo back large blocks of code or file contents unless asked.
- Batch related edits into single operations. Don't make 5 edits when 1 handles it.
- Skip confirmations like "I'll continue..." Just do it.
- If a task needs 1 tool call, don't use 3. Plan before acting.
- Do not summarize what you just did unless the result is ambiguous or you need additional input.
