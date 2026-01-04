from aiogram import Router, types, F
from aiogram.filters import Command
from config.env_config import Env
from services.db_service import store
from config.constants import SUBS_NAMESPACE


router = Router()
env = Env()


@router.message(Command("admin"))
async def cmd_admin(message: types.Message):
    if message.from_user.id not in env.ADMIN_IDS:
        return
    await message.answer("Admin dashboard")


@router.message(Command("reply"))
async def cmd_reply(message: types.Message):
    if message.from_user.id not in env.ADMIN_IDS:
        return
    rest = message.text.replace("/reply", "").strip()
    parts = rest.split(maxsplit=1)
    if len(parts) < 2 or not parts[0].isdigit():
        await message.answer("Usage: /reply <user_id> <message>")
        return
    uid = int(parts[0])
    txt = parts[1]
    await message.bot.send_message(uid, txt)
    await message.answer("Sent")


@router.message(Command("usersub"))
async def cmd_usersub(message: types.Message):
    if message.from_user.id not in env.ADMIN_IDS:
        return
    rest = message.text.replace("/usersub", "").strip()
    if not rest.isdigit():
        await message.answer("Usage: /usersub <user_id>")
        return
    uid = rest
    sub = await store.get(SUBS_NAMESPACE, uid, {})
    exp = sub.get("expires_at", "none")
    await message.answer(f"user {uid} expires_at {exp}")
