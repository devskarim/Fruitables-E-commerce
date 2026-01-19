import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

import django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

import asyncio
import random
import logging

from aiogram import Bot, Dispatcher, Router, types
from aiogram.filters import CommandStart
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from asgiref.sync import sync_to_async

from main.models import TelegramLoginCode

BOT_TOKEN = "8505399463:AAFV3ZEOtsBAgUm4S_eypc2xj1XOyTrI_go"

router = Router()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

@router.message(CommandStart())
async def start_handler(message: types.Message):
    user = message.from_user
    
    kb = types.ReplyKeyboardMarkup(
        resize_keyboard=True,
        one_time_keyboard=True,
        keyboard=[
            [
                types.KeyboardButton(
                    text="📱 Telefon raqamni ulashish",
                    request_contact=True
                )
            ]
        ]
    )

    await message.answer(
        f"👋 Salom <b>{user.first_name}</b>!\n\n"
        f"Davom etish uchun telefon raqamingizni ulashing 👇",
        reply_markup=kb,
        parse_mode="HTML"
    )


@router.message(lambda m: m.contact is not None)
async def contact_handler(message: types.Message):
    contact = message.contact
    user = message.from_user

    if contact.user_id != user.id:
        await message.answer("❌ Faqat o'zingizning raqamingizni yuboring!")
        return

    telegram_id = str(user.id)
    phone = contact.phone_number
    first_name = user.first_name or ""
    last_name = user.last_name or ""

    code = str(random.randint(100000, 999999))

    await sync_to_async(
        lambda: TelegramLoginCode.objects.filter(
            telegram_id=telegram_id
        ).delete()
    )()

    await sync_to_async(TelegramLoginCode.objects.create)(
        telegram_id=telegram_id,
        phone=phone,
        code=code,
        first_name=first_name,
        last_name=last_name
    )

    await message.answer(
        f"✅ <b>Telefon qabul qilindi!</b>\n\n"
        f"🔐 <b>Kirish kodi:</b>\n"
        f"<code>{code}</code>\n\n"
        f"⏳ Kod 1 daqiqa amal qiladi\n\n"
        f"👉 Saytga kirib kodni kiriting",
        parse_mode="HTML",
        reply_markup=types.ReplyKeyboardRemove()  
    )



async def main():
    bot = Bot(
        token=BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )

    dp = Dispatcher()
    dp.include_router(router)

    logging.info("🤖 Bot running...")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())