"""Regression tests: playlist downloads must not die at the job timeout.

A playlist is a single handler call that downloads/sends tracks sequentially.
When MediaAdmission capped the whole handler at ``job_timeout`` (120s), a
30-video YouTube playlist was cancelled after roughly 7 tracks. Playlist
callbacks now get a scaled whole-handler budget; single-media events keep the
plain cap.
"""

from __future__ import annotations

import asyncio
import datetime

import pytest
from aiogram.types import CallbackQuery, Chat, Message
from aiogram.types import User as TgUser
from app.config import Settings
from app.middlewares.admission import MediaAdmission, handler_timeout


def _settings(tmp_path) -> Settings:
    return Settings(bot_token="123:test", job_timeout=120, tmp_dir=tmp_path)


def _callback(data: str) -> CallbackQuery:
    user = TgUser(id=42, is_bot=False, first_name="Test")
    message = Message(
        message_id=1,
        date=datetime.datetime.now(datetime.UTC),
        chat=Chat(id=42, type="private"),
        from_user=user,
        text="x",
    )
    return CallbackQuery(
        id="1", from_user=user, chat_instance="ci", message=message, data=data
    )


@pytest.mark.parametrize(
    "action", ["pl_zip", "pl_audio_all", "pl_video_all"]
)
def test_full_playlist_gets_scaled_timeout(tmp_path, action: str) -> None:
    event = _callback(f"dl:{action}:abcd1234")
    assert handler_timeout(event, _settings(tmp_path)) == 120 * 15


def test_first5_playlist_gets_smaller_scaled_timeout(tmp_path) -> None:
    event = _callback("dl:pl_audio_first5:abcd1234")
    assert handler_timeout(event, _settings(tmp_path)) == 120 * 5


@pytest.mark.parametrize("data", ["dl:video:abcd1234", "dl:audio:abcd1234", "other:pl_x:1"])
def test_single_media_keeps_job_timeout(tmp_path, data: str) -> None:
    assert handler_timeout(_callback(data), _settings(tmp_path)) == 120


async def test_playlist_handler_survives_past_job_timeout(tmp_path) -> None:
    """End to end through the middleware with a tiny base timeout."""
    settings = Settings(bot_token="123:test", job_timeout=1, tmp_dir=tmp_path)
    admission = MediaAdmission(settings)
    finished = False

    async def slow_playlist(event, data):
        nonlocal finished
        await asyncio.sleep(2.5)  # > job_timeout, well under the scaled budget
        finished = True
        return "done"

    result = await admission(slow_playlist, _callback("dl:pl_audio_all:abcd1234"), {})
    assert result == "done"
    assert finished


async def test_single_media_handler_still_times_out(tmp_path) -> None:
    settings = Settings(bot_token="123:test", job_timeout=1, tmp_dir=tmp_path)
    admission = MediaAdmission(settings)

    async def slow_single(event, data):
        await asyncio.sleep(2.5)
        return "done"

    with pytest.raises(TimeoutError):
        await admission(slow_single, _callback("dl:video:abcd1234"), {})
