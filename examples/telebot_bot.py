"""Premium emoji with pyTelegramBotAPI.   pip install -U pyTelegramBotAPI

Set BOT_TOKEN to the token from @BotFather. The bot's owner needs Telegram Premium.
"""
import os

import telebot
from telebot.types import InlineKeyboardButton, InlineKeyboardMarkup

TEXT = '<tg-emoji emoji-id="5206607081334906820">✔️</tg-emoji> Your bot can use premium emoji'
KEYBOARD = InlineKeyboardMarkup([[
    InlineKeyboardButton("Settings", callback_data="settings", icon_custom_emoji_id="5341715473882955310"),
    InlineKeyboardButton("Help", callback_data="help", icon_custom_emoji_id="5314504236132747481"),
]])


def main():
    bot = telebot.TeleBot(os.environ["BOT_TOKEN"])

    @bot.message_handler(commands=["start"])
    def start(message):
        bot.send_message(message.chat.id, TEXT, parse_mode="HTML", reply_markup=KEYBOARD)

    bot.infinity_polling()


if __name__ == "__main__":
    main()
