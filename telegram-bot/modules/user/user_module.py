from aiogram import Router, F, types
from aiogram.filters import Command
from services.db_service import store
from services.translation_service import t
from config.constants import USERS_NAMESPACE
from modules.language.language_module import language_keyboard


router = Router()


@router.message(Command("start"))
async def cmd_start(message: types.Message):
    user = await store.get(USERS_NAMESPACE, str(message.from_user.id), {})
    lang = user.get("lang", "en")
    await message.answer(t("welcome", lang))
    if not user.get("lang"):
        await message.answer(t("choose_language", lang), reply_markup=language_keyboard())


@router.message(Command("help"))
async def cmd_help(message: types.Message):
    user = await store.get(USERS_NAMESPACE, str(message.from_user.id), {})
    lang = user.get("lang", "en")
    await message.answer(t("help", lang))


@router.message(Command("status"))
async def cmd_status(message: types.Message):
    user = await store.get(USERS_NAMESPACE, str(message.from_user.id), {})
    lang = user.get("lang", "en")
    subs = await store.get("subscriptions", str(message.from_user.id), {})
    exp = subs.get("expires_at")
    if exp:
        await message.answer(t("status_active", lang, date=exp))
    else:
        await message.answer(t("status_inactive", lang))


@router.message(Command("cancel"))
async def cmd_cancel(message: types.Message):
    await message.answer("OK")
