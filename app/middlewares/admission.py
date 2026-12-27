"""Bound media handlers before fetching their Telegram input or allocating scratch space."""

from __future__ import annotations

import asyncio
import shutil
from collections.abc import Awaitable, Callable
from typing import Any

from aiogram import BaseMiddleware
from aiogram.types import CallbackQuery, Message, TelegramObject

from app.config import Settings

# A playlist download is one handler call that downloads and sends tracks
# sequentially (up to 100 items, each individually time-bounded in the
# downloader router). Capping the whole handler at ``job_timeout`` (120s by
# default) cancels it mid-playlist after only a handful of tracks, so
# playlist callbacks get a scaled budget instead. Single-media handlers keep
# the plain ``job_timeout`` cap.
_PLAYLIST_TIMEOUT_FACTOR = 15
_PLAYLIST_FIRST5_TIMEOUT_FACTOR = 5


def handler_timeout(event: TelegramObject, settings: Settings) -> int:
    """Whole-handler time budget for one admitted media event."""
    base = max(1, settings.job_timeout)
    if isinstance(event, CallbackQuery) and event.data:
        # DownloaderCB packs as "dl:<action>:<token>"; playlist actions are
        # the "pl_*" ones (pl_zip, pl_audio_all, pl_audio_first5, pl_video_all).
        parts = event.data.split(":")
        if len(parts) >= 2 and parts[0] == "dl" and parts[1].startswith("pl_"):
            factor = (
                _PLAYLIST_FIRST5_TIMEOUT_FACTOR
                if parts[1] == "pl_audio_first5"
                else _PLAYLIST_TIMEOUT_FACTOR
            )
            return base * factor
    return base


class MediaAdmission(BaseMiddleware):
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.slots = asyncio.Semaphore(max(1, settings.max_concurrent_jobs))
        self.users: set[int] = set()

    async def __call__(
        self, handler: Callable[..., Awaitable[Any]], event: TelegramObject, data: dict[str, Any]
    ) -> Any:
        if not isinstance(event, (Message, CallbackQuery)) or event.from_user is None:
            return await handler(event, data)
        uid = event.from_user.id
        if uid in self.users or len(self.users) >= max(1, self.settings.max_concurrent_jobs) * 2:
            await event.answer("صف پردازش پر است؛ کمی بعد دوباره تلاش کنید.")
            return None
        self.users.add(uid)
        try:
            async with asyncio.timeout(handler_timeout(event, self.settings)), self.slots:
                self.settings.tmp_dir.mkdir(parents=True, exist_ok=True)
                space = await asyncio.to_thread(shutil.disk_usage, self.settings.tmp_dir)
                if space.free < self.settings.media_max_bytes:
                    await event.answer("فضای کافی برای پردازش وجود ندارد.")
                    return None
                session = data.get("session")
                if session is not None and session.in_transaction():
                    await session.commit()
                return await handler(event, data)
        finally:
            self.users.discard(uid)
