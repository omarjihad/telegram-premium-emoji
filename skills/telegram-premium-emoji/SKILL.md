---
name: telegram-premium-emoji
description: Find Telegram premium (custom) emoji IDs by meaning, color or brand, in English or Arabic, and put them in bot messages and buttons. Use when writing or restyling a Telegram bot, a keyboard, icon_custom_emoji_id or a tg-emoji tag, or when the user asks for premium emoji. Never invent emoji IDs.
license: MIT
---

# Telegram premium emoji

4,199 real emoji IDs with descriptions and pictures. No token is needed to search.

## Steps

1. List the buttons and messages that need an icon.
2. For common buttons (back, home, pay, cart, settings, support and 76 in all), open https://omarjihad.github.io/telegram-premium-emoji/roles.md and take every ID from one style.
3. For anything else, search: `curl "https://telegram-emoji.omerjihad230.workers.dev/search?q=gold+crown&color=yellow&animated=true&limit=5"`. The query can be Arabic. If the MCP server https://telegram-emoji.omerjihad230.workers.dev/mcp is connected, use its tools instead.
4. Compare the `look` text with what the user wants. If you can view images, open the `sheet` picture and find the `number`.
5. Put the ID in the code as a string, with its `emoji` value as the fallback.

No access to the search link? `pip install telegram-premium-emoji`, then `telegram-premium-emoji search crown --color yellow`. It works offline.

## Code

HTML message: `<tg-emoji emoji-id="5456140674028019486">⚡️</tg-emoji>`

Button: `{"text": "Open", "callback_data": "open", "icon_custom_emoji_id": "5456140674028019486"}`

- python-telegram-bot, pyTelegramBotAPI and aiogram 3: `InlineKeyboardButton(text="Open", callback_data="open", icon_custom_emoji_id="...")`. Older versions do not have this field, so update the library first.
- grammY and Telegraf: pass the button as a plain object with the same field names.

## Rules

- Never make up or change an ID. If nothing fits, say so and use a standard emoji.
- Keep IDs as strings. JavaScript numbers lose the last digits.
- Do not repeat an icon as text in the button label.
- Do not use results marked `"safe": false`.
- The bot can send custom emoji in private chats, groups and supergroups if its owner has Telegram Premium. In channels it needs an extra username bought on Fragment. Tell the user this once.
