from aiogram import Router, types
from aiogram.filters import Command
from config.env_config import Env
from services.db_service import store
from config.constants import USERS_NAMESPACE
from services.translation_service import t


router = Router()
env = Env()


@router.message(Command("support"))
async def cmd_support(message: types.Message):
    user = await store.get(USERS_NAMESPACE, str(message.from_user.id), {})
    lang = user.get("lang", "en")
    if env.SUPPORT_BOT_USERNAME:
        url = f"https://t.me/{env.SUPPORT_BOT_USERNAME}?start={message.from_user.id}"
        await message.answer(f"{t('support', lang)}: {url}")
    else:
        await message.answer(t("support", lang))
