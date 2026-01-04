import time
import re
from aiogram.dispatcher.middlewares.base import BaseMiddleware
from typing import Callable, Dict, Any
from aiogram.types import Message
from services.db_service import store
from config.env_config import Env
from services.translation_service import t
from config.constants import USERS_NAMESPACE, KEYWORD_RESPONSES


class ModerationMiddleware(BaseMiddleware):
    def __init__(self, env: Env):
        super().__init__()
        self.env = env
        self.last: Dict[int, float] = {}

    async def __call__(
        self,
        handler: Callable[[Message, Dict[str, Any]], Any],
        event: Message,
        data: Dict[str, Any],
    ) -> Any:
        now = time.time()
        uid = event.from_user.id
        last = self.last.get(uid, 0.0)
        if now - last < 2.0:
            user = await store.get(USERS_NAMESPACE, str(uid), {})
            lang = user.get("lang", "en")
            await event.answer(t("rate_limited", lang))
            return
        self.last[uid] = now
        if self.env.LINK_FILTER_ENABLED and event.text:
            if re.search(r"https?://", event.text):
                user = await store.get(USERS_NAMESPACE, str(uid), {})
                lang = user.get("lang", "en")
                await event.answer(t("link_blocked", lang))
                return
        if event.text:
            low = event.text.lower()
            for k, v in KEYWORD_RESPONSES.items():
                if k in low:
                    await event.answer(v)
                    return
        return await handler(event, data)


def middleware(env: Env):
    return ModerationMiddleware(env)
