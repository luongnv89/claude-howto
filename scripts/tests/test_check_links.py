"""Tests for check_links.py CLI behaviour (all offline)."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent))

import check_links


@pytest.fixture
def repo(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("LINK_CHECK_STRICT", raising=False)
    return tmp_path


def test_help_does_not_make_network_requests(
    repo: Path,
    capsys: pytest.CaptureFixture[str],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def fail_if_called(url: str) -> tuple[str, bool, str]:
        raise AssertionError("network check must not run for --help")

    monkeypatch.setattr(check_links, "check_url", fail_if_called)
    with pytest.raises(SystemExit) as exc:
        check_links.cli(["--help"])

    assert exc.value.code == 0
    out = capsys.readouterr().out
    assert "--strict" in out
    assert "--list" in out


def test_list_prints_urls_without_network_requests(
    repo: Path,
    capsys: pytest.CaptureFixture[str],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    (repo / "README.md").write_text(
        "[a](https://example.org/docs#intro) and [b](https://example.org/docs)\n"
    )

    def fail_if_called(url: str) -> tuple[str, bool, str]:
        raise AssertionError("network check must not run for --list")

    monkeypatch.setattr(check_links, "check_url", fail_if_called)
    assert check_links.cli(["--list"]) == 0
    out = capsys.readouterr().out
    assert "https://example.org/docs  (2 reference(s))" in out
    assert "Found 1 unique external URL(s)" in out


def test_collect_urls_skips_dotless_host_and_trims_anchors(repo: Path) -> None:
    (repo / "README.md").write_text(
        "[ok](https://example.org/guide#section) "
        "[duplicate](https://example.org/guide) "
        "[partial](https://jira\\.example\\.com/.*)"
    )
    urls = check_links.collect_urls()
    assert list(urls) == ["https://example.org/guide"]
    assert len(urls["https://example.org/guide"]) == 2


@pytest.mark.parametrize(
    ("argv", "env_strict", "expected"),
    [
        ([], None, 0),
        ([], "1", 1),
        (["--strict"], None, 1),
        (["--strict"], "0", 1),
    ],
)
def test_strict_controls_exit_code_on_dead_link(
    repo: Path,
    monkeypatch: pytest.MonkeyPatch,
    argv: list[str],
    env_strict: str | None,
    expected: int,
) -> None:
    (repo / "README.md").write_text("[dead](https://invalid.example.org/missing)\n")
    if env_strict is not None:
        monkeypatch.setenv("LINK_CHECK_STRICT", env_strict)
    monkeypatch.setattr(
        check_links,
        "check_url",
        lambda url: (url, False, "HTTP 404"),
    )
    assert check_links.cli(argv) == expected


def test_is_skipped_rules() -> None:
    assert check_links.is_skipped("https://img.shields.io/badge/v-1")
    assert check_links.is_skipped("https://docs.example.com/guide")
    assert check_links.is_skipped("https://github.com/org/repo")
    assert check_links.is_skipped("not-a-url")
    assert not check_links.is_skipped("https://code.claude.com/docs/en/hooks")
