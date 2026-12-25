# Telegram Premium Emoji IDs

> 4203 Telegram custom emoji IDs from 37 packs. Use them to pick a real emoji ID for a Telegram bot message or button.

## Files

- [keywords.md](https://raw.githubusercontent.com/omarjihad/telegram-premium-emoji/main/keywords.md): start here. 692 keywords, each with up to 3 IDs
- [emojis.jsonl](https://raw.githubusercontent.com/omarjihad/telegram-premium-emoji/main/emojis.jsonl): every emoji, one per line. Best for text search
- [emojis.json](https://raw.githubusercontent.com/omarjihad/telegram-premium-emoji/main/emojis.json): the same data grouped by pack
- [emojis.csv](https://raw.githubusercontent.com/omarjihad/telegram-premium-emoji/main/emojis.csv): the same data as a table
- [packs/](https://raw.githubusercontent.com/omarjihad/telegram-premium-emoji/main/packs/NewsEmoji.md): one page for each pack, named packs/PACK_NAME.md

One line of emojis.jsonl:

{"id": "5456140674028019486", "emoji": "⚡️", "keyword": "high voltage sign", "animated": true, "pack": "NewsEmoji"}

- id: the custom emoji ID, always a string
- emoji: the standard emoji linked to it, used as the fallback
- keyword: the Unicode name of that standard emoji, in English
- animated: true or false
- pack: the pack name. Its Telegram link is https://t.me/addemoji/PACK_NAME

## How to find an emoji

1. Turn the request into a simple English word, such as fire, crown, heart or money.
2. Look for that word in keywords.md and take an ID from its row.
3. For more choices, or for a matching look, search emojis.jsonl and take IDs from the same pack.

## How to use an ID

Message with HTML parse mode, where the text inside the tag is the "emoji" value:

<tg-emoji emoji-id="5456140674028019486">⚡️</tg-emoji>

Button:

{"text": "Open", "callback_data": "open", "icon_custom_emoji_id": "5456140674028019486"}

## Rules

- Use only IDs found in these files. Never make up or change an ID.
- Keep IDs as strings. They are larger than JavaScript's safe integers.
- The keyword describes the linked standard emoji. The artwork can look different, so tell the user to check it at the pack link.
- The bot can send custom emoji if its owner has Telegram Premium.
