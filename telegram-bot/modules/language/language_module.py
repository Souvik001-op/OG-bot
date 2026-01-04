from aiogram import Router, types
from aiogram.filters import Command
from aiogram.utils.keyboard import InlineKeyboardBuilder
from services.db_service import store
from services.translation_service import t, language_label
from config.constants import USERS_NAMESPACE, LANGUAGES


router = Router()


def language_keyboard():
    kb = InlineKeyboardBuilder()
    for code, name in LANGUAGES.items():
        kb.button(text=name, callback_data=f"lang:{code}")
    kb.adjust(1)
    return kb.as_markup()


@router.message(Command("language"))
async def cmd_language(message: types.Message):
    user = await store.get(USERS_NAMESPACE, str(message.from_user.id), {})
    lang = user.get("lang", "en")
    await message.answer(t("choose_language", lang), reply_markup=language_keyboard())


@router.callback_query(lambda c: c.data and c.data.startswith("lang:"))
async def on_language(c: types.CallbackQuery):
    code = c.data.split(":", 1)[1]
    await store.set(USERS_NAMESPACE, str(c.from_user.id), {"lang": code})
    await c.message.answer(t("language_set", code, lang=language_label(code)))
    await c.answer()
