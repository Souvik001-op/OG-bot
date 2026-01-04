from aiogram import Router, types
from aiogram.filters import Command
from config.env_config import Env
import qrcode
from io import BytesIO


router = Router()
env = Env()


def generate_qr(value: str) -> bytes:
    img = qrcode.make(value)
    buf = BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()


@router.message(Command("qr"))
async def cmd_qr(message: types.Message):
    data = generate_qr(env.PAYMENT_QR_VALUE)
    await message.answer_photo(types.BufferedInputFile(data, filename="qr.png"))
