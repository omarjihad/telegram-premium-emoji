# Telegram Premium Emoji IDs

4203 custom emoji IDs from 37 Telegram packs, ready to use in bots.

4203 آيدي ملصق مميز من 37 حزمة تليجرام، جاهزات للاستخدام بالبوتات.

## Files

| File | What it is |
|--|--|
| [`emojis.json`](emojis.json) | All packs and IDs, for code |
| [`emojis.csv`](emojis.csv) | The same list as a table |
| [`packs/`](packs) | One readable page for each pack |
| [`keywords.md`](keywords.md) | Every keyword with a few IDs, the fastest way to find one |
| [`emojis.jsonl`](emojis.jsonl) | One emoji per line, for text search |
| [`llms.txt`](llms.txt) | Guide for AI assistants |

## See the pictures

Open [`index.html`](index.html) in a browser, or the [online page](https://omarjihad.github.io/telegram-premium-emoji/). Add a bot token from [@BotFather](https://t.me/BotFather) and every emoji shows its real picture, loaded straight from Telegram. Search by word or color, then tap one to copy its ID. The token goes only to `api.telegram.org`.

From a terminal, or for an AI assistant that can look at images:

```
BOT_TOKEN=... python tools/preview.py crown --color gold
```

## Use an ID

In a message (HTML parse mode):

```html
<tg-emoji emoji-id="5456140674028019486">⚡️</tg-emoji>
```

On an inline button:

```json
{"text": "Open", "callback_data": "open", "icon_custom_emoji_id": "5456140674028019486"}
```

Find an emoji in Python:

```python
import json
packs = json.load(open("emojis.json", encoding="utf-8"))["packs"]
print([(e["id"], p["name"]) for p in packs for e in p["emojis"] if "fire" in e["keyword"]])
```

A bot can send custom emoji in private chats and groups if its owner has Telegram Premium. See the [Bot API docs](https://core.telegram.org/bots/api#html-style).

`emoji` and `keyword` come from the standard emoji linked to each sticker, so the picture itself can look different. `colors` are measured from the picture.

## Use it with an AI assistant

Send your assistant this line with your request:

```
Read https://raw.githubusercontent.com/omarjihad/telegram-premium-emoji/main/llms.txt and use its emoji IDs in my Telegram bot.
```

## بالعربي

- إذا تستخدم AI، دزله السطر الي فوق ويا طلبك وهو يختار الآيديات.
- **حتى تشوف الصور:** افتح [صفحة المعاينة](https://omarjihad.github.io/telegram-premium-emoji/)، وحط توكن أي بوت من @BotFather. تطلع الصور من تليجرام مباشرة، وتضغط على الملصق وينسخ الآيدي. التوكن ما يروح لغير تليجرام.
- كل ملصق وياه الآيدي، والإيموجي المرتبط بيه، واسم حزمته ورابطها.
- للمبرمجين: استخدموا `emojis.json`. وللي يريد جدول: `emojis.csv`.
- البوت يكدر يدز الملصقات المميزة إذا صاحبه عنده تليجرام بريميوم.

## Packs

| # | Pack | Style | Emoji | Telegram |
|--|--|--|--|--|
| 1 | [News Emoji](packs/NewsEmoji.md) | glossy colorful news icons, thick outlines | 100 | [open](https://t.me/addemoji/NewsEmoji) |
| 2 | [@PlushPepe](packs/PlushPepes.md) | cartoon plush frogs in many colors | 85 | [open](https://t.me/addemoji/PlushPepes) |
| 3 | [@z_a_z - @Trust_elTurki](packs/Tag_store_top_1_by_fStikBot.md) | black and white glossy objects and icons | 47 | [open](https://t.me/addemoji/Tag_store_top_1_by_fStikBot) |
| 4 | [@Gift_News Emoji](packs/GiftNews_icons.md) | white symbols on rounded colored app tiles | 139 | [open](https://t.me/addemoji/GiftNews_icons) |
| 5 | [حبيبي والله](packs/bfla9pWACCDBDCBCACG_by_e4zybot.md) | glossy colorful news icons, thick outlines | 91 | [open](https://t.me/addemoji/bfla9pWACCDBDCBCACG_by_e4zybot) |
| 6 | [🥤: @ouoou % @ucucc .](packs/ucuccVip.md) | mixed set: badges, letters, flags, status dots | 130 | [open](https://t.me/addemoji/ucuccVip) |
| 7 | [@Pepes_Gold - подпишись и узнай всё о подарках!](packs/PortalsPepesGold.md) | cartoon frogs and characters in small scenes | 60 | [open](https://t.me/addemoji/PortalsPepesGold) |
| 8 | [@z_a_z - @Trust_elTurki](packs/Emoji_iRaQsTore_by_fStikBot.md) | mixed set: arrows, crowns, payment logos, photos | 198 | [open](https://t.me/addemoji/Emoji_iRaQsTore_by_fStikBot) |
| 9 | [حبيبي والله](packs/aMkmACAJAHCBFFCACG_by_e4zybot.md) | marketplace logos as icons, ribbons and shields | 18 | [open](https://t.me/addemoji/aMkmACAJAHCBFFCACG_by_e4zybot) |
| 10 | [@cwdinfo by @CraftyTG](packs/cwdinfo_aemoji.md) | crypto and service logos, badges, orange digits | 118 | [open](https://t.me/addemoji/cwdinfo_aemoji) |
| 11 | [Com Emoji — @SemiOG](packs/ComEmoji.md) | flat round crypto and app logos | 72 | [open](https://t.me/addemoji/ComEmoji) |
| 12 | [By: Ahmed Abd - @SRK_96](packs/Ahmedabd23.md) | mixed logos: clubs, brands, cartoons | 69 | [open](https://t.me/addemoji/Ahmedabd23) |
| 13 | [TON Знаток (@TonZnatok) — Анимированные эмодзи](packs/TonZnatokEmoji2.md) | blue cartoon frogs, stars and channel icons | 189 | [open](https://t.me/addemoji/TonZnatokEmoji2) |
| 14 | [@kockrland pepe emojipack](packs/kockrlandemojipack.md) | green meme frogs, hand drawn | 200 | [open](https://t.me/addemoji/kockrlandemojipack) |
| 15 | [@LLL5L](packs/iqthon.md) | Arabic and English names in decorated lettering | 200 | [open](https://t.me/addemoji/iqthon) |
| 16 | [TG Stars](packs/DMJTGStarsEmoji.md) | golden stars, coins and star rewards | 36 | [open](https://t.me/addemoji/DMJTGStarsEmoji) |
| 17 | [@Patriot_ORG 𓀛 / @IRANshhr](packs/Patriot_Pack.md) | mixed set: hearts, animals, faces, memes, brands | 199 | [open](https://t.me/addemoji/Patriot_Pack) |
| 18 | [Loading... @TgEmojis](packs/LoadingEmoji.md) | loading spinners, dots and progress rings | 108 | [open](https://t.me/addemoji/LoadingEmoji) |
| 19 | [☆ @emoji1 ★](packs/DecorationEmojiPack.md) | decorations: arrows, neon signs, social icons | 200 | [open](https://t.me/addemoji/DecorationEmojiPack) |
| 20 | [@uuennn](packs/Dollar_by_mf3bot.md) | black shadow character with green eyes | 15 | [open](https://t.me/addemoji/Dollar_by_mf3bot) |
| 21 | [Бизнес @MERCHSTORE_Official](packs/business_emojis.md) | flat business and shop illustrations | 150 | [open](https://t.me/addemoji/business_emojis) |
| 22 | [Birthday Collection](packs/BirthdayCollection.md) | birthday candles, cakes, balloons and gifts | 60 | [open](https://t.me/addemoji/BirthdayCollection) |
| 23 | [@OPBRWW - @BBBRB ✨](packs/opbrww.md) | Arabic labels in gold and neon, game items | 130 | [open](https://t.me/addemoji/opbrww) |
| 24 | [طرق دفع](packs/Ora_store.md) | payment method logos on tiles | 16 | [open](https://t.me/addemoji/Ora_store) |
| 25 | [@AlaaAFS / AF Store](packs/AlaaFadel.md) | mixed set: coins, app icons, fruits, fire letters | 196 | [open](https://t.me/addemoji/AlaaFadel) |
| 26 | [һᥱ • @ooc7z • @ooc7J 🥷🏿](packs/ajdjaiuxsux_by_fStikBot.md) | black horned cat in different glow colors | 16 | [open](https://t.me/addemoji/ajdjaiuxsux_by_fStikBot) |
| 27 | [@caszen this for wings girl :: @fStikBot](packs/zeno78679977_by_fStikBot.md) | soft pink and gothic decorations, angels, photos | 200 | [open](https://t.me/addemoji/zeno78679977_by_fStikBot) |
| 28 | [Status](packs/SPermStatus.md) | verified badges and stars in many colors | 197 | [open](https://t.me/addemoji/SPermStatus) |
| 29 | [Gifts / @Gift_Alerts](packs/gifts_emoji_by_stickerparsebot.md) | shiny 3D gift objects: teddy bears, helmets, rings | 162 | [open](https://t.me/addemoji/gifts_emoji_by_stickerparsebot) |
| 30 | [@arxxxr](packs/iartash.md) | dark objects, bears, memes and photos | 126 | [open](https://t.me/addemoji/iartash) |
| 31 | [Edited Emojis / @ArtNima](packs/Edited_Emojis.md) | edited classic yellow smileys and planets | 68 | [open](https://t.me/addemoji/Edited_Emojis) |
| 32 | [P2Private @p2prvt](packs/zakarowich.md) | light blue icons, digits and smileys | 44 | [open](https://t.me/addemoji/zakarowich) |
| 33 | [Tyler emojis @Badbin](packs/Tyler_Emojis.md) | black and yellow marketplace items and characters | 74 | [open](https://t.me/addemoji/Tyler_Emojis) |
| 34 | [Ransom Note](packs/RansomNote.md) | cut-out paper letters, digits and signs | 80 | [open](https://t.me/addemoji/RansomNote) |
| 35 | [@CenterOfPacks - @UserTagger2Bot](packs/CenterOfEmoji22890889.md) | mixed set: stars, badges, status icons | 149 | [open](https://t.me/addemoji/CenterOfEmoji22890889) |
| 36 | [Festive Font Emoji](packs/FestiveFontEmoji.md) | gold balloon letters, digits and signs | 60 | [open](https://t.me/addemoji/FestiveFontEmoji) |
| 37 | [Old Icons - @SOUICdsgn](packs/IconsInTg.md) | thin light blue outline interface icons | 201 | [open](https://t.me/addemoji/IconsInTg) |

## Credits

The emoji artwork belongs to the creators of each pack and is not included here. This project only lists IDs and links. If you made one of these packs and want it removed, open an issue.

The list and text in this repository are under the [MIT License](LICENSE).
