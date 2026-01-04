from aiogram import Router, types, F
from aiogram.filters import Command
from aiogram.utils.keyboard import InlineKeyboardBuilder
from services.translation_service import t
from services.db_service import store
from services.timer_service import CancellableTimer
from config.constants import PLANS, PAYMENTS_NAMESPACE, USERS_NAMESPACE, SUBS_NAMESPACE
from config.env_config import Env
from modules.qr.qr_module import generate_qr
from datetime import datetime, timedelta


router = Router()
env = Env()


@router.message(Command("buy"))
async def cmd_buy(message: types.Message):
    user = await store.get(USERS_NAMESPACE, str(message.from_user.id), {})
    lang = user.get("lang", "en")
    kb = InlineKeyboardBuilder()
    for code, days in PLANS.items():
        kb.button(text=f"{code}", callback_data=f"plan:{code}")
    kb.adjust(3)
    await message.answer(t("plans_prompt", lang), reply_markup=kb.as_markup())


@router.callback_query(F.data.startswith("plan:"))
async def on_plan(c: types.CallbackQuery):
    code = c.data.split(":", 1)[1]
    await store.set(PAYMENTS_NAMESPACE, str(c.from_user.id), {"plan": code, "expires": datetime.utcnow().isoformat()})
    img = generate_qr(env.PAYMENT_QR_VALUE)
    await c.message.answer_photo(types.BufferedInputFile(img, filename="qr.png"))
    await c.message.answer(t("upload_screenshot", "en"))
    timer = CancellableTimer(300, payment_timeout, c.from_user.id, c.message.chat.id)
    await store.set(PAYMENTS_NAMESPACE, f"timer:{c.from_user.id}", {"active": True})
    await c.answer()


async def payment_timeout(user_id: int, chat_id: int):
    await store.set(PAYMENTS_NAMESPACE, f"timer:{user_id}", {"active": False})


@router.message(F.photo)
async def on_payment_screenshot(message: types.Message):
    pending = await store.get(PAYMENTS_NAMESPACE, f"timer:{message.from_user.id}", {})
    if not pending.get("active"):
        await message.answer(t("payment_expired", "en"))
        return
    data = await store.get(PAYMENTS_NAMESPACE, str(message.from_user.id), {})
    code = data.get("plan", "1M")
    admins = Env().ADMIN_IDS
    kb = InlineKeyboardBuilder()
    kb.button(text="Approve", callback_data=f"approve:{message.from_user.id}:{code}")
    kb.button(text="Reject", callback_data=f"reject:{message.from_user.id}")
    kb.adjust(2)
    for admin_id in admins:
        await message.bot.send_photo(
            admin_id,
            message.photo[-1].file_id,
            caption=f"User {message.from_user.id} requested {code}",
            reply_markup=kb.as_markup(),
        )
    await message.answer("Submitted for approval")


@router.callback_query(F.data.startswith("approve:"))
async def on_approve(c: types.CallbackQuery):
    parts = c.data.split(":")
    uid = int(parts[1])
    code = parts[2]
    days = PLANS.get(code, 30)
    exp = (datetime.utcnow() + timedelta(days=days)).date().isoformat()
    await store.set(SUBS_NAMESPACE, str(uid), {"expires_at": exp})
    await c.bot.send_message(uid, f"Approved. Active until {exp}")
    await c.answer("Approved")


@router.callback_query(F.data.startswith("reject:"))
async def on_reject(c: types.CallbackQuery):
    parts = c.data.split(":")
    uid = int(parts[1])
    await c.bot.send_message(uid, "Rejected. Contact support.")
    await c.answer("Rejected")
