"""Premium emoji with aiogram 3.   pip install -U aiogram

Set BOT_TOKEN to the token from @BotFather. The bot's owner needs Telegram Premium.
"""
import asyncio
import os

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, Message

dp = Dispatcher()
TEXT = '<tg-emoji emoji-id="5206607081334906820">✔️</tg-emoji> Your bot can use premium emoji'
KEYBOARD = InlineKeyboardMarkup(inline_keyboard=[[
    InlineKeyboardButton(text="Settings", callback_data="settings", icon_custom_emoji_id="5341715473882955310"),
    InlineKeyboardButton(text="Help", callback_data="help", icon_custom_emoji_id="5314504236132747481"),
]])


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(TEXT, parse_mode="HTML", reply_markup=KEYBOARD)


if __name__ == "__main__":
    asyncio.run(dp.start_polling(Bot(os.environ["BOT_TOKEN"])))
