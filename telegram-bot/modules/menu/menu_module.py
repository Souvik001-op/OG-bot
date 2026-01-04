from aiogram import Router, types, F
from aiogram.filters import Command
from aiogram.utils.keyboard import InlineKeyboardBuilder
from services.db_service import store
from services.translation_service import t
from config.constants import USERS_NAMESPACE
from config.env_config import Env
from .menu_store import list_menu, add_menu, remove_menu
from modules.payment.payment_module import cmd_buy
from modules.language.language_module import cmd_language
from modules.user.user_module import cmd_status
from modules.support.support_module import cmd_support


router = Router()
env = Env()


@router.message(Command("menu"))
async def cmd_menu(message: types.Message):
    user = await store.get(USERS_NAMESPACE, str(message.from_user.id), {})
    lang = user.get("lang", "en")
    items = await list_menu()
    kb = InlineKeyboardBuilder()
    for item in items:
        kb.button(text=item["text"], callback_data=f"menu:{item['action_key']}")
    kb.button(text=t("back", lang), callback_data="menu:back")
    kb.adjust(1)
    await message.answer(t("menu_title", lang), reply_markup=kb.as_markup())


@router.callback_query(F.data.startswith("menu:"))
async def on_menu_click(c: types.CallbackQuery):
    action = c.data.split(":", 1)[1]
    if action == "back":
        await c.message.delete()
        return
    if action.upper() in ("BUY", "PLANS"):
        await cmd_buy(c.message)
    elif action.upper() in ("LANG", "LANGUAGE"):
        await cmd_language(c.message)
    elif action.upper() in ("STATUS",):
        await cmd_status(c.message)
    elif action.upper() in ("SUPPORT",):
        await cmd_support(c.message)
    else:
        await c.message.answer(f"Action: {action}")
    await c.answer()


@router.message(Command("addmenu"))
async def cmd_addmenu(message: types.Message):
    if message.from_user.id not in env.ADMIN_IDS:
        return
    text = message.text.replace("/addmenu", "").strip()
    if "|" not in text:
        await message.answer("Usage: /addmenu Button Text | ACTION_KEY")
        return
    btn, key = [x.strip() for x in text.split("|", 1)]
    await add_menu(btn, key)
    await message.answer("Added")


@router.message(Command("removemenu"))
async def cmd_removemenu(message: types.Message):
    if message.from_user.id not in env.ADMIN_IDS:
        return
    key = message.text.replace("/removemenu", "").strip()
    await remove_menu(key)
    await message.answer("Removed")


@router.message(Command("listmenu"))
async def cmd_listmenu(message: types.Message):
    if message.from_user.id not in env.ADMIN_IDS:
        return
    items = await list_menu()
    if not items:
        await message.answer("No menu items")
        return
    lines = [f"{i['text']} | {i['action_key']}" for i in items]
    await message.answer("\n".join(lines))
