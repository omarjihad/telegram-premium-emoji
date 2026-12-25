"""Premium emoji with python-telegram-bot.   pip install -U python-telegram-bot

Set BOT_TOKEN to the token from @BotFather. The bot's owner needs Telegram Premium.
"""
import os

from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler

TEXT = '<tg-emoji emoji-id="5206607081334906820">✔️</tg-emoji> Your bot can use premium emoji'
KEYBOARD = InlineKeyboardMarkup([[
    InlineKeyboardButton("Settings", callback_data="settings", icon_custom_emoji_id="5341715473882955310"),
    InlineKeyboardButton("Help", callback_data="help", icon_custom_emoji_id="5314504236132747481"),
]])


async def start(update, context):
    await update.message.reply_text(TEXT, parse_mode="HTML", reply_markup=KEYBOARD)


if __name__ == "__main__":
    app = Application.builder().token(os.environ["BOT_TOKEN"]).build()
    app.add_handler(CommandHandler("start", start))
    app.run_polling()
