"""Tests for translation failure handling (garten/translate.py)."""

from __future__ import annotations

from garten.translate import report_translation_failures, translate_content


def test_report_failures_warns_in_github_actions(monkeypatch, capsys):
    monkeypatch.setenv("GITHUB_ACTIONS", "true")
    report_translation_failures({"translated": 0, "skipped": 1, "failed": 3})
    assert "::warning::" in capsys.readouterr().out


def test_report_failures_silent_when_nothing_failed(capsys):
    report_translation_failures({"translated": 2, "skipped": 1, "failed": 0})
    assert "failed" not in capsys.readouterr().out.lower()


def test_failed_detection_writes_no_translation_file(tmp_path, monkeypatch):
    """With an unusable API key detection fails: skip, count failed, write nothing."""
    monkeypatch.setenv("OPENAI_API_KEY", "sk-bogus")
    monkeypatch.setenv("TRANSLATION_MAX_RETRIES", "1")
    monkeypatch.setenv("TRANSLATION_TIMEOUT", "5")
    art = tmp_path / "content" / "articles" / "2025-01-01-hallo"
    art.mkdir(parents=True)
    (art / "2025-01-01-hallo.md").write_text(
        "---\ndate: 2025-01-01\n---\n\nHallo Welt, das ist ein deutscher Text.\n"
    )
    cfg = {
        "content_path": tmp_path / "content",
        "article_paths": ["articles"],
        "page_paths": ["pages"],
        "default_lang": "en",
        "translation": {"target_languages": ["en", "de", "fr"]},
    }
    stats = translate_content(cfg)
    assert stats["failed"] >= 1
    assert stats["translated"] == 0
    assert not list(tmp_path.rglob("extensions"))
