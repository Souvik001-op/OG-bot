from aiogram import Router
from aiogram.types import Message
from aiogram.dispatcher.middlewares.base import BaseMiddleware
from typing import Callable, Dict, Any
from services.db_service import store
from config.constants import SUBS_NAMESPACE
from datetime import date


router = Router()


class SubscriptionMiddleware(BaseMiddleware):
    async def __call__(
        self,
        handler: Callable[[Message, Dict[str, Any]], Any],
        event: Message,
        data: Dict[str, Any],
    ) -> Any:
        sub = await store.get(SUBS_NAMESPACE, str(event.from_user.id), {})
        exp = sub.get("expires_at")
        is_active = False
        if exp:
            try:
                is_active = date.today() <= date.fromisoformat(exp)
            except Exception:
                is_active = False
        data["is_premium"] = is_active
        return await handler(event, data)


def subscription_middleware():
    return SubscriptionMiddleware()
