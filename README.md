<p align="center"><a href="https://omarjihad.github.io/telegram-premium-emoji/"><img src="og.png" alt="Telegram Premium Emoji IDs" width="720"></a></p>

# Telegram Premium Emoji IDs

[العربية](README.ar.md)

Find a Telegram premium (custom) emoji by what it looks like, and copy its ID into your bot. 4,199 emoji from 37 packs. Every one has a picture, a description and Arabic search words. Free, with no bot token.

**[Open the gallery](https://omarjihad.github.io/telegram-premium-emoji/)** · [Ready IDs for bot buttons](https://omarjihad.github.io/telegram-premium-emoji/roles.html) · [Search API](#search-api) · [MCP server](#use-it-with-an-ai-assistant) · [npm](https://www.npmjs.com/package/telegram-premium-emoji) · [PyPI](https://pypi.org/project/telegram-premium-emoji/)

![Numbered gift emoji](https://emojis-bot.omerjihad230.workers.dev/sheet/gifts_emoji_by_stickerparsebot/6.jpg)

## Use an ID

In a message, with HTML parse mode:

```html
<tg-emoji emoji-id="5456140674028019486">⚡️</tg-emoji>
```

On a button:

```json
{"text": "Open", "callback_data": "open", "icon_custom_emoji_id": "5456140674028019486"}
```

The gallery writes this code for you: tap Select, mark the emoji you want, then open [My buttons](https://omarjihad.github.io/telegram-premium-emoji/#my). You name each button, choose its color, see how it looks in Telegram and copy the code for aiogram, python-telegram-bot, pyTelegramBotAPI, grammY, Telegraf or plain JSON.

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
Read https://omarjihad.github.io/telegram-premium-emoji/llms.txt and choose Telegram premium emoji from it for my bot. Use only the IDs listed there.
```

**MCP**, so the assistant can search by itself. No sign-up:

```
claude mcp add --transport http telegram-emoji https://telegram-emoji.omerjihad230.workers.dev/mcp
```

```toml
# Codex: ~/.codex/config.toml
[mcp_servers.telegram-emoji]
url = "https://telegram-emoji.omerjihad230.workers.dev/mcp"
```

In other apps, add a remote (HTTP) MCP server with the address `https://telegram-emoji.omerjihad230.workers.dev/mcp`.

**Agent skill.** Copy [skills/telegram-premium-emoji](skills/telegram-premium-emoji/SKILL.md) into your agent's skills folder.

## Search API

```
https://telegram-emoji.omerjihad230.workers.dev/search?q=gold+crown&color=yellow&animated=true&limit=5
https://telegram-emoji.omerjihad230.workers.dev/search?q=تاج
https://telegram-emoji.omerjihad230.workers.dev/emoji/5456140674028019486
https://telegram-emoji.omerjihad230.workers.dev/set?roles=back,home,pay,settings
https://telegram-emoji.omerjihad230.workers.dev/packs
```

Answers are JSON. The full description is in [openapi.json](https://telegram-emoji.omerjihad230.workers.dev/openapi.json) and the code is in [worker/](worker). The service is free and has a daily limit, so save the IDs in your bot and do not call it for every message. [Usage counts](https://telegram-emoji.omerjihad230.workers.dev/stats) are public: they hold the number of requests for each day and nothing about who sent them.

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
| [Gifts](https://omarjihad.github.io/telegram-premium-emoji/categories/gifts.html) | هدايا | 162 | shiny 3D gift objects: teddy bears, helmets, rings |
| [Business](https://omarjihad.github.io/telegram-premium-emoji/categories/business.html) | أعمال | 150 | flat business and shop illustrations |
| [Games](https://omarjihad.github.io/telegram-premium-emoji/categories/games.html) | ألعاب | 326 | mixed set: coins, app icons, fruits, fire letters; Arabic labels in gold and neon, game items |
| [Payment](https://omarjihad.github.io/telegram-premium-emoji/categories/payment.html) | دفع وبطاقات | 16 | payment method logos on tiles |
| [Crypto](https://omarjihad.github.io/telegram-premium-emoji/categories/crypto.html) | عملات رقمية | 190 | flat round crypto and app logos; crypto and service logos, badges, orange digits |
| [Stars](https://omarjihad.github.io/telegram-premium-emoji/categories/stars.html) | نجوم | 36 | golden stars, coins and star rewards |
| [Verified badges](https://omarjihad.github.io/telegram-premium-emoji/categories/verified.html) | توثيق | 197 | verified badges and stars in many colors |
| [Birthday](https://omarjihad.github.io/telegram-premium-emoji/categories/birthday.html) | عيد ميلاد | 60 | birthday candles, cakes, balloons and gifts |
| [Faces](https://omarjihad.github.io/telegram-premium-emoji/categories/faces.html) | وجوه | 67 | edited classic yellow smileys and planets |
| [Frogs](https://omarjihad.github.io/telegram-premium-emoji/categories/frogs.html) | ضفادع | 533 | cartoon plush frogs in many colors; cartoon frogs and characters in small scenes |
| [Dark characters](https://omarjihad.github.io/telegram-premium-emoji/categories/dark.html) | شخصيات سودة | 31 | black horned cat in different glow colors; black shadow character with green eyes |
| [News and alerts](https://omarjihad.github.io/telegram-premium-emoji/categories/news.html) | أخبار وتنبيهات | 191 | glossy colorful news icons, thick outlines |
| [Letters and numbers](https://omarjihad.github.io/telegram-premium-emoji/categories/letters.html) | حروف وأرقام | 140 | gold balloon letters, digits and signs; cut-out paper letters, digits and signs |
| [Decorated names](https://omarjihad.github.io/telegram-premium-emoji/categories/names.html) | أسماء مزخرفة | 200 | Arabic and English names in decorated lettering |
| [Icons](https://omarjihad.github.io/telegram-premium-emoji/categories/icons.html) | أيقونات | 384 | white symbols on rounded colored app tiles; light blue icons, digits and smileys |
| [Decorations](https://omarjihad.github.io/telegram-premium-emoji/categories/decor.html) | زينة وديكور | 400 | soft pink and gothic decorations, angels, photos; decorations: arrows, neon signs, social icons |
| [Black and white](https://omarjihad.github.io/telegram-premium-emoji/categories/mono.html) | أبيض وأسود | 47 | black and white glossy objects and icons |
| [Logos](https://omarjihad.github.io/telegram-premium-emoji/categories/logos.html) | شعارات | 86 | mixed logos: clubs, brands, cartoons; marketplace logos as icons, ribbons and shields |
| [Loading](https://omarjihad.github.io/telegram-premium-emoji/categories/loading.html) | تحميل وانتظار | 108 | loading spinners, dots and progress rings |
| [Mixed](https://omarjihad.github.io/telegram-premium-emoji/categories/mix.html) | منوعات | 875 | mixed set: hearts, animals, faces, memes, brands; mixed set: arrows, crowns, payment logos, photos |

## Files

| File | What it is |
|--|--|
| [emojis.json](emojis.json) | All packs and emoji. The main file, all others are built from it |
| [emojis.jsonl](emojis.jsonl), [emojis.csv](emojis.csv) | The same list, one emoji per line |
| [roles.md](roles.md), [roles.json](roles.json) | IDs for 76 common bot buttons |
| [keywords.md](keywords.md) | 1790 words with their IDs |
| [packs/](packs), [categories/](categories) | Pages with numbered pictures |
| [llms.txt](llms.txt) | Guide for AI assistants |
| [data/schema.json](data/schema.json) | The fields of each emoji |

Fields: `look` describes the picture, `ar` has Arabic words, `tags` has other words for search, `colors` are measured from the picture, `emoji` is the fallback, and `same_as` points to the same picture under another ID. `safe: false` marks emoji that assistants should not pick, such as adult words or photos of children.

## Questions

**The emoji shows as a normal one.** The bot's owner has no Telegram Premium, or the message went to a channel. See the table above.

**My library does not know `icon_custom_emoji_id`.** The field came with Bot API 9.4 in February 2026. Update the library.

**The ID changes in JavaScript.** Keep it as a string. As a number it loses its last digits.

**Are the descriptions exact?** They were written by an AI from small pictures and not checked one by one. If one is wrong, [tell us](https://github.com/omarjihad/telegram-premium-emoji/issues/new/choose).

**How new is the data?** The pictures were last read from Telegram on 2026-12-25. A weekly check looks for emoji that Telegram no longer returns.

## Add your pack or fix a description

See [CONTRIBUTING.md](CONTRIBUTING.md). Pack owners can also ask to have a pack removed.

## Packs

| # | Pack | Category | Style | Emoji | Telegram |
|--|--|--|--|--|--|
| 1 | [NewsEmoji](packs/NewsEmoji.md) | News and alerts | glossy colorful news icons, thick outlines | 100 | [open](https://t.me/addemoji/NewsEmoji) |
| 2 | [PlushPepes](packs/PlushPepes.md) | Frogs | cartoon plush frogs in many colors | 85 | [open](https://t.me/addemoji/PlushPepes) |
| 3 | [Tag_store_top_1_by_fStikBot](packs/Tag_store_top_1_by_fStikBot.md) | Black and white | black and white glossy objects and icons | 47 | [open](https://t.me/addemoji/Tag_store_top_1_by_fStikBot) |
| 4 | [GiftNews_icons](packs/GiftNews_icons.md) | Icons | white symbols on rounded colored app tiles | 139 | [open](https://t.me/addemoji/GiftNews_icons) |
| 5 | [bfla9pWACCDBDCBCACG_by_e4zybot](packs/bfla9pWACCDBDCBCACG_by_e4zybot.md) | News and alerts | glossy colorful news icons, thick outlines | 91 | [open](https://t.me/addemoji/bfla9pWACCDBDCBCACG_by_e4zybot) |
| 6 | [ucuccVip](packs/ucuccVip.md) | Mixed | mixed set: badges, letters, flags, status dots | 130 | [open](https://t.me/addemoji/ucuccVip) |
| 7 | [PortalsPepesGold](packs/PortalsPepesGold.md) | Frogs | cartoon frogs and characters in small scenes | 60 | [open](https://t.me/addemoji/PortalsPepesGold) |
| 8 | [Emoji_iRaQsTore_by_fStikBot](packs/Emoji_iRaQsTore_by_fStikBot.md) | Mixed | mixed set: arrows, crowns, payment logos, photos | 198 | [open](https://t.me/addemoji/Emoji_iRaQsTore_by_fStikBot) |
| 9 | [aMkmACAJAHCBFFCACG_by_e4zybot](packs/aMkmACAJAHCBFFCACG_by_e4zybot.md) | Logos | marketplace logos as icons, ribbons and shields | 18 | [open](https://t.me/addemoji/aMkmACAJAHCBFFCACG_by_e4zybot) |
| 10 | [cwdinfo_aemoji](packs/cwdinfo_aemoji.md) | Crypto | crypto and service logos, badges, orange digits | 118 | [open](https://t.me/addemoji/cwdinfo_aemoji) |
| 11 | [ComEmoji](packs/ComEmoji.md) | Crypto | flat round crypto and app logos | 72 | [open](https://t.me/addemoji/ComEmoji) |
| 12 | [Ahmedabd23](packs/Ahmedabd23.md) | Logos | mixed logos: clubs, brands, cartoons | 68 | [open](https://t.me/addemoji/Ahmedabd23) |
| 13 | [TonZnatokEmoji2](packs/TonZnatokEmoji2.md) | Frogs | blue cartoon frogs, stars and channel icons | 189 | [open](https://t.me/addemoji/TonZnatokEmoji2) |
| 14 | [kockrlandemojipack](packs/kockrlandemojipack.md) | Frogs | green meme frogs, hand drawn | 199 | [open](https://t.me/addemoji/kockrlandemojipack) |
| 15 | [iqthon](packs/iqthon.md) | Decorated names | Arabic and English names in decorated lettering | 200 | [open](https://t.me/addemoji/iqthon) |
| 16 | [DMJTGStarsEmoji](packs/DMJTGStarsEmoji.md) | Stars | golden stars, coins and star rewards | 36 | [open](https://t.me/addemoji/DMJTGStarsEmoji) |
| 17 | [Patriot_Pack](packs/Patriot_Pack.md) | Mixed | mixed set: hearts, animals, faces, memes, brands | 199 | [open](https://t.me/addemoji/Patriot_Pack) |
| 18 | [LoadingEmoji](packs/LoadingEmoji.md) | Loading | loading spinners, dots and progress rings | 108 | [open](https://t.me/addemoji/LoadingEmoji) |
| 19 | [DecorationEmojiPack](packs/DecorationEmojiPack.md) | Decorations | decorations: arrows, neon signs, social icons | 200 | [open](https://t.me/addemoji/DecorationEmojiPack) |
| 20 | [Dollar_by_mf3bot](packs/Dollar_by_mf3bot.md) | Dark characters | black shadow character with green eyes | 15 | [open](https://t.me/addemoji/Dollar_by_mf3bot) |
| 21 | [business_emojis](packs/business_emojis.md) | Business | flat business and shop illustrations | 150 | [open](https://t.me/addemoji/business_emojis) |
| 22 | [BirthdayCollection](packs/BirthdayCollection.md) | Birthday | birthday candles, cakes, balloons and gifts | 60 | [open](https://t.me/addemoji/BirthdayCollection) |
| 23 | [opbrww](packs/opbrww.md) | Games | Arabic labels in gold and neon, game items | 130 | [open](https://t.me/addemoji/opbrww) |
| 24 | [Ora_store](packs/Ora_store.md) | Payment | payment method logos on tiles | 16 | [open](https://t.me/addemoji/Ora_store) |
| 25 | [AlaaFadel](packs/AlaaFadel.md) | Games | mixed set: coins, app icons, fruits, fire letters | 196 | [open](https://t.me/addemoji/AlaaFadel) |
| 26 | [ajdjaiuxsux_by_fStikBot](packs/ajdjaiuxsux_by_fStikBot.md) | Dark characters | black horned cat in different glow colors | 16 | [open](https://t.me/addemoji/ajdjaiuxsux_by_fStikBot) |
| 27 | [zeno78679977_by_fStikBot](packs/zeno78679977_by_fStikBot.md) | Decorations | soft pink and gothic decorations, angels, photos | 200 | [open](https://t.me/addemoji/zeno78679977_by_fStikBot) |
| 28 | [SPermStatus](packs/SPermStatus.md) | Verified badges | verified badges and stars in many colors | 197 | [open](https://t.me/addemoji/SPermStatus) |
| 29 | [gifts_emoji_by_stickerparsebot](packs/gifts_emoji_by_stickerparsebot.md) | Gifts | shiny 3D gift objects: teddy bears, helmets, rings | 162 | [open](https://t.me/addemoji/gifts_emoji_by_stickerparsebot) |
| 30 | [iartash](packs/iartash.md) | Mixed | dark objects, bears, memes and photos | 125 | [open](https://t.me/addemoji/iartash) |
| 31 | [Edited_Emojis](packs/Edited_Emojis.md) | Faces | edited classic yellow smileys and planets | 67 | [open](https://t.me/addemoji/Edited_Emojis) |
| 32 | [zakarowich](packs/zakarowich.md) | Icons | light blue icons, digits and smileys | 44 | [open](https://t.me/addemoji/zakarowich) |
| 33 | [Tyler_Emojis](packs/Tyler_Emojis.md) | Mixed | black and yellow marketplace items and characters | 74 | [open](https://t.me/addemoji/Tyler_Emojis) |
| 34 | [RansomNote](packs/RansomNote.md) | Letters and numbers | cut-out paper letters, digits and signs | 80 | [open](https://t.me/addemoji/RansomNote) |
| 35 | [CenterOfEmoji22890889](packs/CenterOfEmoji22890889.md) | Mixed | mixed set: stars, badges, status icons | 149 | [open](https://t.me/addemoji/CenterOfEmoji22890889) |
| 36 | [FestiveFontEmoji](packs/FestiveFontEmoji.md) | Letters and numbers | gold balloon letters, digits and signs | 60 | [open](https://t.me/addemoji/FestiveFontEmoji) |
| 37 | [IconsInTg](packs/IconsInTg.md) | Icons | thin light blue outline interface icons | 201 | [open](https://t.me/addemoji/IconsInTg) |

## Credits

The artwork belongs to the creators of each pack. This repository stores IDs, descriptions and links, and the pictures are loaded from Telegram. Brand names and logos belong to their owners. This project is not connected to Telegram.

The list, text and code are under the [MIT License](LICENSE).
