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

`emoji` and `keyword` come from the standard emoji linked to each sticker, so the picture itself can look different. Open the pack link to see it.

## Use it with an AI assistant

Send your assistant this line with your request:

```
Read https://raw.githubusercontent.com/omarjihad/telegram-premium-emoji/main/llms.txt and use its emoji IDs in my Telegram bot.
```

## بالعربي

- إذا تستخدم AI، دزله السطر الي فوق ويا طلبك وهو يختار الآيديات.
- كل ملصق وياه الآيدي، والإيموجي المرتبط بيه، واسم حزمته ورابطها.
- حتى تشوف شكل الملصقات، افتح رابط الحزمة بتليجرام من الجدول الي جوه.
- للمبرمجين: استخدموا `emojis.json`. وللي يريد جدول: `emojis.csv`.
- البوت يكدر يدز الملصقات المميزة إذا صاحبه عنده تليجرام بريميوم.

## Packs

| # | Pack | Emoji | Telegram |
|--|--|--|--|
| 1 | [News Emoji](packs/NewsEmoji.md) | 100 | [open](https://t.me/addemoji/NewsEmoji) |
| 2 | [@PlushPepe](packs/PlushPepes.md) | 85 | [open](https://t.me/addemoji/PlushPepes) |
| 3 | [@z_a_z - @Trust_elTurki](packs/Tag_store_top_1_by_fStikBot.md) | 47 | [open](https://t.me/addemoji/Tag_store_top_1_by_fStikBot) |
| 4 | [@Gift_News Emoji](packs/GiftNews_icons.md) | 139 | [open](https://t.me/addemoji/GiftNews_icons) |
| 5 | [حبيبي والله](packs/bfla9pWACCDBDCBCACG_by_e4zybot.md) | 91 | [open](https://t.me/addemoji/bfla9pWACCDBDCBCACG_by_e4zybot) |
| 6 | [🥤: @ouoou % @ucucc .](packs/ucuccVip.md) | 130 | [open](https://t.me/addemoji/ucuccVip) |
| 7 | [@Pepes_Gold - подпишись и узнай всё о подарках!](packs/PortalsPepesGold.md) | 60 | [open](https://t.me/addemoji/PortalsPepesGold) |
| 8 | [@z_a_z - @Trust_elTurki](packs/Emoji_iRaQsTore_by_fStikBot.md) | 198 | [open](https://t.me/addemoji/Emoji_iRaQsTore_by_fStikBot) |
| 9 | [حبيبي والله](packs/aMkmACAJAHCBFFCACG_by_e4zybot.md) | 18 | [open](https://t.me/addemoji/aMkmACAJAHCBFFCACG_by_e4zybot) |
| 10 | [@cwdinfo by @CraftyTG](packs/cwdinfo_aemoji.md) | 118 | [open](https://t.me/addemoji/cwdinfo_aemoji) |
| 11 | [Com Emoji — @SemiOG](packs/ComEmoji.md) | 72 | [open](https://t.me/addemoji/ComEmoji) |
| 12 | [By: Ahmed Abd - @SRK_96](packs/Ahmedabd23.md) | 69 | [open](https://t.me/addemoji/Ahmedabd23) |
| 13 | [TON Знаток (@TonZnatok) — Анимированные эмодзи](packs/TonZnatokEmoji2.md) | 189 | [open](https://t.me/addemoji/TonZnatokEmoji2) |
| 14 | [@kockrland pepe emojipack](packs/kockrlandemojipack.md) | 200 | [open](https://t.me/addemoji/kockrlandemojipack) |
| 15 | [@LLL5L](packs/iqthon.md) | 200 | [open](https://t.me/addemoji/iqthon) |
| 16 | [TG Stars](packs/DMJTGStarsEmoji.md) | 36 | [open](https://t.me/addemoji/DMJTGStarsEmoji) |
| 17 | [@Patriot_ORG 𓀛 / @IRANshhr](packs/Patriot_Pack.md) | 199 | [open](https://t.me/addemoji/Patriot_Pack) |
| 18 | [Loading... @TgEmojis](packs/LoadingEmoji.md) | 108 | [open](https://t.me/addemoji/LoadingEmoji) |
| 19 | [☆ @emoji1 ★](packs/DecorationEmojiPack.md) | 200 | [open](https://t.me/addemoji/DecorationEmojiPack) |
| 20 | [@uuennn](packs/Dollar_by_mf3bot.md) | 15 | [open](https://t.me/addemoji/Dollar_by_mf3bot) |
| 21 | [Бизнес @MERCHSTORE_Official](packs/business_emojis.md) | 150 | [open](https://t.me/addemoji/business_emojis) |
| 22 | [Birthday Collection](packs/BirthdayCollection.md) | 60 | [open](https://t.me/addemoji/BirthdayCollection) |
| 23 | [@OPBRWW - @BBBRB ✨](packs/opbrww.md) | 130 | [open](https://t.me/addemoji/opbrww) |
| 24 | [طرق دفع](packs/Ora_store.md) | 16 | [open](https://t.me/addemoji/Ora_store) |
| 25 | [@AlaaAFS / AF Store](packs/AlaaFadel.md) | 196 | [open](https://t.me/addemoji/AlaaFadel) |
| 26 | [һᥱ • @ooc7z • @ooc7J 🥷🏿](packs/ajdjaiuxsux_by_fStikBot.md) | 16 | [open](https://t.me/addemoji/ajdjaiuxsux_by_fStikBot) |
| 27 | [@caszen this for wings girl :: @fStikBot](packs/zeno78679977_by_fStikBot.md) | 200 | [open](https://t.me/addemoji/zeno78679977_by_fStikBot) |
| 28 | [Status](packs/SPermStatus.md) | 197 | [open](https://t.me/addemoji/SPermStatus) |
| 29 | [Gifts / @Gift_Alerts](packs/gifts_emoji_by_stickerparsebot.md) | 162 | [open](https://t.me/addemoji/gifts_emoji_by_stickerparsebot) |
| 30 | [@arxxxr](packs/iartash.md) | 126 | [open](https://t.me/addemoji/iartash) |
| 31 | [Edited Emojis / @ArtNima](packs/Edited_Emojis.md) | 68 | [open](https://t.me/addemoji/Edited_Emojis) |
| 32 | [P2Private @p2prvt](packs/zakarowich.md) | 44 | [open](https://t.me/addemoji/zakarowich) |
| 33 | [Tyler emojis @Badbin](packs/Tyler_Emojis.md) | 74 | [open](https://t.me/addemoji/Tyler_Emojis) |
| 34 | [Ransom Note](packs/RansomNote.md) | 80 | [open](https://t.me/addemoji/RansomNote) |
| 35 | [@CenterOfPacks - @UserTagger2Bot](packs/CenterOfEmoji22890889.md) | 149 | [open](https://t.me/addemoji/CenterOfEmoji22890889) |
| 36 | [Festive Font Emoji](packs/FestiveFontEmoji.md) | 60 | [open](https://t.me/addemoji/FestiveFontEmoji) |
| 37 | [Old Icons - @SOUICdsgn](packs/IconsInTg.md) | 201 | [open](https://t.me/addemoji/IconsInTg) |

## Credits

The emoji artwork belongs to the creators of each pack and is not included here. This project only lists IDs and links. If you made one of these packs and want it removed, open an issue.

The list and text in this repository are under the [MIT License](LICENSE).
