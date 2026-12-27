"""Regression tests for YouTube bot-verification handling.

Some videos answered with "Sign in to confirm you're not a bot" and the bot
gave up immediately. The downloader now retries once with the android_vr
player client and the cookie state flipped, and the download paths pass the
platform through so an on-disk youtube.txt cookie is actually used.
"""

from __future__ import annotations

from pathlib import Path
from unittest.mock import patch

import pytest
from app.core.errors import ConversionError
from app.media import downloader
from app.media.downloader import (
    _download_audio_sync,
    _download_video_sync,
    _is_youtube_bot_verification,
    _probe_info_sync,
    _clear_partial_downloads,
    _youtube_bot_retry_opts,
)

BOT_ERROR = "ERROR: [youtube] abc123: Sign in to confirm you're not a bot. Use --cookies"
YT_URL = "https://www.youtube.com/watch?v=abc123"


def test_bot_verification_detection() -> None:
    assert _is_youtube_bot_verification(BOT_ERROR)
    assert not _is_youtube_bot_verification("Sign in to confirm your age")
    assert not _is_youtube_bot_verification("Video unavailable")


def test_retry_opts_switch_client_and_drop_cookie() -> None:
    opts = {
        "cookiefile": "/data/cookies/youtube.txt",
        "extractor_args": {"youtubepot-bgutilhttp": {"base_url": ["http://warp:4416"]}},
    }
    retry = _youtube_bot_retry_opts(opts)
    assert retry["extractor_args"]["youtube"]["player_client"][0] == "android_vr"
    # The PO-token provider config survives for the web_safari fallback.
    assert "youtubepot-bgutilhttp" in retry["extractor_args"]
    assert "cookiefile" not in retry
    assert opts["cookiefile"] == "/data/cookies/youtube.txt"  # original untouched


def test_retry_opts_add_disk_cookie_when_none_sent(tmp_path: Path) -> None:
    cookie = tmp_path / "youtube.txt"
    cookie.write_text("# Netscape HTTP Cookie File\n")
    with patch.object(downloader, "find_cookie_file", return_value=cookie):
        retry = _youtube_bot_retry_opts({})
    assert retry["cookiefile"] == str(cookie)


class _FakeYDL:
    """Minimal yt-dlp stand-in driven by a script of outcomes."""

    def __init__(self, outcomes: list, calls: list) -> None:
        self._outcomes = outcomes
        self._calls = calls

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False

    def extract_info(self, url, download=False):
        self._calls.append(("extract", url))
        outcome = self._outcomes.pop(0)
        if isinstance(outcome, Exception):
            raise outcome
        return outcome

    def download(self, urls):
        self._calls.append(("download", urls[0]))
        outcome = self._outcomes.pop(0)
        if isinstance(outcome, Exception):
            raise outcome
        if callable(outcome):
            outcome()


def _patch_ydl(outcomes: list, calls: list, seen_opts: list):
    def factory(opts):
        seen_opts.append(opts)
        return _FakeYDL(outcomes, calls)

    return patch.object(downloader, "_make_ydl", side_effect=factory)


def test_probe_retries_after_bot_verification() -> None:
    calls: list = []
    seen_opts: list = []
    info = {
        "id": "abc123",
        "title": "Some video",
        "duration": 60,
        "uploader": "chan",
        "formats": [{"format_id": "18", "ext": "mp4"}],
    }
    outcomes = [Exception(BOT_ERROR), info]
    with _patch_ydl(outcomes, calls, seen_opts):
        result = _probe_info_sync(YT_URL)
    assert result.title == "Some video"
    assert len(calls) == 2
    retry_opts = seen_opts[1]
    assert retry_opts["extractor_args"]["youtube"]["player_client"][0] == "android_vr"


def test_probe_still_reports_bot_verification_after_retry() -> None:
    calls: list = []
    seen_opts: list = []
    outcomes = [Exception(BOT_ERROR), Exception(BOT_ERROR)]
    with _patch_ydl(outcomes, calls, seen_opts), pytest.raises(ConversionError) as excinfo:
        _probe_info_sync(YT_URL)
    assert "Bot Verification" in str(excinfo.value)
    assert len(calls) == 2


def test_video_download_retries_after_bot_verification(tmp_path: Path) -> None:
    calls: list = []
    seen_opts: list = []

    def write_file() -> None:
        (tmp_path / "media.mp4").write_bytes(b"\x00" * 16)

    outcomes = [Exception(BOT_ERROR), write_file]
    with (
        _patch_ydl(outcomes, calls, seen_opts),
        patch.object(
            downloader, "_ensure_ios_compatibility_sync", side_effect=lambda p, d: p
        ),
    ):
        result = _download_video_sync(YT_URL, tmp_path)
    assert result == tmp_path / "media.mp4"
    assert len(calls) == 2


def test_audio_download_retries_after_bot_verification(tmp_path: Path) -> None:
    calls: list = []
    seen_opts: list = []

    def write_file() -> None:
        (tmp_path / "audio.mp3").write_bytes(b"\x00" * 16)

    outcomes = [Exception(BOT_ERROR), write_file]
    with _patch_ydl(outcomes, calls, seen_opts):
        result = _download_audio_sync(YT_URL, tmp_path)
    assert result == tmp_path / "audio.mp3"
    assert len(calls) == 2


def test_clear_partial_downloads_removes_first_attempt_files(tmp_path: Path) -> None:
    (tmp_path / "media.mp4.part").write_bytes(b"partial")
    (tmp_path / "media.mp4").write_bytes(b"truncated")
    _clear_partial_downloads(tmp_path)
    assert list(tmp_path.iterdir()) == []
