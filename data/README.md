<p align="center"><a href="@@SITE@@"><img src="og.png" alt="Telegram Premium Emoji IDs" width="720"></a></p>

# Telegram Premium Emoji IDs

[العربية](README.ar.md)

Find a Telegram premium (custom) emoji by what it looks like, and copy its ID into your bot. @@TOTAL@@ emoji from @@PACKS@@ packs. Every one has a picture, a description and Arabic search words. Free, with no bot token.

**[Open the gallery](@@SITE@@)** · [Ready IDs for bot buttons](@@SITE@@roles.html) · [Search API](#search-api) · [MCP server](#use-it-with-an-ai-assistant) · [npm](https://www.npmjs.com/package/telegram-premium-emoji) · [PyPI](https://pypi.org/project/telegram-premium-emoji/)

![Numbered gift emoji](@@PICS@@sheet/gifts_emoji_by_stickerparsebot/6.jpg)

## Use an ID

In a message, with HTML parse mode:

```html
<tg-emoji emoji-id="@@ID@@">@@EMOJI@@</tg-emoji>
```

On a button:

```json
{"text": "Open", "callback_data": "open", "icon_custom_emoji_id": "@@ID@@"}
```

The gallery writes this code for you: tap Select, mark the emoji you want, then open [My buttons](@@SITE@@#my). You name each button, choose its color, see how it looks in Telegram and copy the code for aiogram, python-telegram-bot, pyTelegramBotAPI, grammY, Telegraf or plain JSON.

Complete bots to copy: [aiogram](examples/aiogram_bot.py), [python-telegram-bot](examples/ptb_bot.py), [pyTelegramBotAPI](examples/telebot_bot.py), [grammY](examples/grammy_bot.mjs), [Telegraf](examples/telegraf_bot.mjs).

### Where Telegram allows it

| Where the bot sends | What it needs |
|--|--|
| Private chats, groups and supergroups | The bot's owner has Telegram Premium |
| Channels and other places | The bot has an extra username bought on [Fragment](https://fragment.com) |

Without this, Telegram shows the fallback emoji instead. This is Telegram's rule, from the [Bot API](https://core.telegram.org/bots/api#inlinekeyboardbutton).

## Use it with an AI assistant

**Any assistant that can open links.** Send this line with your request:

```
Read @@SITE@@llms.txt and choose Telegram premium emoji from it for my bot. Use only the IDs listed there.
```

**MCP**, so the assistant can search by itself. No sign-up:

```
claude mcp add --transport http telegram-emoji @@API@@mcp
```

```toml
# Codex: ~/.codex/config.toml
[mcp_servers.telegram-emoji]
url = "@@API@@mcp"
```

In other apps, add a remote (HTTP) MCP server with the address `@@API@@mcp`.

**Agent skill.** Copy [skills/telegram-premium-emoji](skills/telegram-premium-emoji/SKILL.md) into your agent's skills folder.

## Search API

```
@@API@@search?q=gold+crown&color=yellow&animated=true&limit=5
@@API@@search?q=تاج
@@API@@emoji/@@ID@@
@@API@@set?roles=back,home,pay,settings
@@API@@packs
```

Answers are JSON. The full description is in [openapi.json](@@API@@openapi.json) and the code is in [worker/](worker). The service is free and has a daily limit, so save the IDs in your bot and do not call it for every message. [Usage counts](@@API@@stats) are public: they hold the number of requests for each day and nothing about who sent them.

## Use it in code

```
pip install telegram-premium-emoji
npm install telegram-premium-emoji
```

```python
from telegram_premium_emoji import search, tag

crown = search("gold crown", animated=True)[0]
print(crown.id, crown.look)
print(tag(crown))  # <tg-emoji ...>
```

```js
import { search, tag } from "telegram-premium-emoji";

const [crown] = search("تاج ذهبي");
console.log(crown.id, tag(crown));
```

Both work without internet. From a terminal: `telegram-premium-emoji search crown --json`

## Categories

| Category | القسم | Emoji | Style |
|--|--|--|--|
@@CATTABLE@@

## Files

| File | What it is |
|--|--|
| [emojis.json](emojis.json) | All packs and emoji. The main file, all others are built from it |
| [emojis.jsonl](emojis.jsonl), [emojis.csv](emojis.csv) | The same list, one emoji per line |
| [roles.md](roles.md), [roles.json](roles.json) | IDs for @@ROLES@@ common bot buttons |
| [keywords.md](keywords.md) | @@WORDS@@ words with their IDs |
| [packs/](packs), [categories/](categories) | Pages with numbered pictures |
| [llms.txt](llms.txt) | Guide for AI assistants |
| [data/schema.json](data/schema.json) | The fields of each emoji |

Fields: `look` describes the picture, `ar` has Arabic words, `tags` has other words for search, `colors` are measured from the picture, `emoji` is the fallback, and `same_as` points to the same picture under another ID. `safe: false` marks emoji that assistants should not pick, such as adult words or photos of children.

## Questions

**The emoji shows as a normal one.** The bot's owner has no Telegram Premium, or the message went to a channel. See the table above.

**My library does not know `icon_custom_emoji_id`.** The field came with Bot API 9.4 in February 2026. Update the library.

**The ID changes in JavaScript.** Keep it as a string. As a number it loses its last digits.

**Are the descriptions exact?** They were written by an AI from small pictures and not checked one by one. If one is wrong, [tell us](https://github.com/@@REPO@@/issues/new/choose).

**How new is the data?** The pictures were last read from Telegram on @@CHECKED@@. A weekly check looks for emoji that Telegram no longer returns.

## Add your pack or fix a description

See [CONTRIBUTING.md](CONTRIBUTING.md). Pack owners can also ask to have a pack removed.

## Packs

| # | Pack | Category | Style | Emoji | Telegram |
|--|--|--|--|--|--|
@@PACKTABLE@@

## Credits

The artwork belongs to the creators of each pack. This repository stores IDs, descriptions and links, and the pictures are loaded from Telegram. Brand names and logos belong to their owners. This project is not connected to Telegram.

The list, text and code are under the [MIT License](LICENSE).
