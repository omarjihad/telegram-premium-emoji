# Telegram Premium Emoji IDs

4186 custom emoji IDs from 37 Telegram packs, ready to use in bots.

4186 آيدي ملصق مميز من 37 حزمة تليجرام، جاهزات للاستخدام بالبوتات.

## Categories

Every page shows numbered pictures, and under each picture the ID and a description of every emoji.

كل صفحة بيها صور مرقمة، وجوه كل صورة آيدي كل ملصق ووصفه.

| Category | القسم | Emoji |
|--|--|--|
| [Gifts](categories/gifts.md) | [هدايا](categories/gifts.md) | 162 |
| [Business](categories/business.md) | [أعمال](categories/business.md) | 150 |
| [Games](categories/games.md) | [ألعاب](categories/games.md) | 326 |
| [Payment](categories/payment.md) | [دفع وبطاقات](categories/payment.md) | 16 |
| [Crypto](categories/crypto.md) | [عملات رقمية](categories/crypto.md) | 190 |
| [Stars](categories/stars.md) | [نجوم](categories/stars.md) | 36 |
| [Verified badges](categories/verified.md) | [توثيق](categories/verified.md) | 197 |
| [Birthday](categories/birthday.md) | [عيد ميلاد](categories/birthday.md) | 60 |
| [Faces](categories/faces.md) | [وجوه](categories/faces.md) | 65 |
| [Frogs](categories/frogs.md) | [ضفادع](categories/frogs.md) | 533 |
| [Dark characters](categories/dark.md) | [شخصيات سودة](categories/dark.md) | 31 |
| [News and alerts](categories/news.md) | [أخبار وتنبيهات](categories/news.md) | 191 |
| [Letters and numbers](categories/letters.md) | [حروف وأرقام](categories/letters.md) | 140 |
| [Decorated names](categories/names.md) | [أسماء مزخرفة](categories/names.md) | 199 |
| [Icons](categories/icons.md) | [أيقونات](categories/icons.md) | 384 |
| [Decorations](categories/decor.md) | [زينة وديكور](categories/decor.md) | 400 |
| [Black and white](categories/mono.md) | [أبيض وأسود](categories/mono.md) | 47 |
| [Logos](categories/logos.md) | [شعارات](categories/logos.md) | 86 |
| [Loading](categories/loading.md) | [تحميل وانتظار](categories/loading.md) | 108 |
| [Mixed](categories/mix.md) | [منوعات](categories/mix.md) | 865 |

Here is one of the numbered pictures:

![Numbered gift emoji](https://emojis-bot.omerjihad230.workers.dev/sheet/gifts_emoji_by_stickerparsebot/6.jpg)

## Files

| File | What it is |
|--|--|
| [`categories/`](categories) | One page for each category, with pictures |
| [`emojis.json`](emojis.json) | All packs and IDs, for code |
| [`emojis.csv`](emojis.csv) | The same list as a table |
| [`packs/`](packs) | One readable page for each pack |
| [`keywords.md`](keywords.md) | Every word with a few IDs, the fastest way to find one |
| [`emojis.jsonl`](emojis.jsonl) | One emoji per line, for text search |
| [`llms.txt`](llms.txt) | Guide for AI assistants |

## See the pictures

**[Open the picture page](https://omarjihad.github.io/telegram-premium-emoji/)**. Pick a category such as Gifts, Business or Games, or search by word and color. Every emoji shows its real picture: tap one to copy its ID. No login or token needed.

**[افتح صفحة الصور](https://omarjihad.github.io/telegram-premium-emoji/)**: اختار قسم مثل هدايا أو أعمال أو ألعاب، أو ابحث بالعربي مثل «تاج أزرق»، واضغط على الملصق حتى تنسخ الآيدي. ما تحتاج توكن.

An AI assistant that can look at images, or anyone with a terminal, can run:

```
python tools/preview.py crown --color gold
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
print([(e["id"], p["name"]) for p in packs for e in p["emojis"] if "fire" in e["look"]])
```

A bot can send custom emoji in private chats and groups if its owner has Telegram Premium. See the [Bot API docs](https://core.telegram.org/bots/api#html-style).

`look` describes the picture itself. `emoji` is the standard emoji linked to it, used as the fallback. `colors` are measured from the picture.

## Use it with an AI assistant

Send your assistant this line with your request:

```
Read https://raw.githubusercontent.com/omarjihad/telegram-premium-emoji/main/llms.txt and use its emoji IDs in my Telegram bot.
```

## بالعربي

- إذا تستخدم AI، دزله السطر الي فوق ويا طلبك وهو يختار الآيديات.
- كل ملصق وياه الآيدي، ووصف شكله، وصورة مرقمة، واسم حزمته ورابطها.
- للمبرمجين: استخدموا `emojis.json`. وللي يريد جدول: `emojis.csv`.
- البوت يكدر يدز الملصقات المميزة إذا صاحبه عنده تليجرام بريميوم.

## Packs

| # | Category | Pack | Style | Emoji | Telegram |
|--|--|--|--|--|--|
| 1 | News and alerts · أخبار وتنبيهات | [News Emoji](packs/NewsEmoji.md) | glossy colorful news icons, thick outlines | 100 | [open](https://t.me/addemoji/NewsEmoji) |
| 2 | Frogs · ضفادع | [@PlushPepe](packs/PlushPepes.md) | cartoon plush frogs in many colors | 85 | [open](https://t.me/addemoji/PlushPepes) |
| 3 | Black and white · أبيض وأسود | [@z_a_z - @Trust_elTurki](packs/Tag_store_top_1_by_fStikBot.md) | black and white glossy objects and icons | 47 | [open](https://t.me/addemoji/Tag_store_top_1_by_fStikBot) |
| 4 | Icons · أيقونات | [@Gift_News Emoji](packs/GiftNews_icons.md) | white symbols on rounded colored app tiles | 139 | [open](https://t.me/addemoji/GiftNews_icons) |
| 5 | News and alerts · أخبار وتنبيهات | [حبيبي والله](packs/bfla9pWACCDBDCBCACG_by_e4zybot.md) | glossy colorful news icons, thick outlines | 91 | [open](https://t.me/addemoji/bfla9pWACCDBDCBCACG_by_e4zybot) |
| 6 | Mixed · منوعات | [🥤: @ouoou % @ucucc .](packs/ucuccVip.md) | mixed set: badges, letters, flags, status dots | 130 | [open](https://t.me/addemoji/ucuccVip) |
| 7 | Frogs · ضفادع | [@Pepes_Gold - подпишись и узнай всё о подарках!](packs/PortalsPepesGold.md) | cartoon frogs and characters in small scenes | 60 | [open](https://t.me/addemoji/PortalsPepesGold) |
| 8 | Mixed · منوعات | [@z_a_z - @Trust_elTurki](packs/Emoji_iRaQsTore_by_fStikBot.md) | mixed set: arrows, crowns, payment logos, photos | 198 | [open](https://t.me/addemoji/Emoji_iRaQsTore_by_fStikBot) |
| 9 | Logos · شعارات | [حبيبي والله](packs/aMkmACAJAHCBFFCACG_by_e4zybot.md) | marketplace logos as icons, ribbons and shields | 18 | [open](https://t.me/addemoji/aMkmACAJAHCBFFCACG_by_e4zybot) |
| 10 | Crypto · عملات رقمية | [@cwdinfo by @CraftyTG](packs/cwdinfo_aemoji.md) | crypto and service logos, badges, orange digits | 118 | [open](https://t.me/addemoji/cwdinfo_aemoji) |
| 11 | Crypto · عملات رقمية | [Com Emoji — @SemiOG](packs/ComEmoji.md) | flat round crypto and app logos | 72 | [open](https://t.me/addemoji/ComEmoji) |
| 12 | Logos · شعارات | [By: Ahmed Abd - @SRK_96](packs/Ahmedabd23.md) | mixed logos: clubs, brands, cartoons | 68 | [open](https://t.me/addemoji/Ahmedabd23) |
| 13 | Frogs · ضفادع | [TON Знаток (@TonZnatok) — Анимированные эмодзи](packs/TonZnatokEmoji2.md) | blue cartoon frogs, stars and channel icons | 189 | [open](https://t.me/addemoji/TonZnatokEmoji2) |
| 14 | Frogs · ضفادع | [@kockrland pepe emojipack](packs/kockrlandemojipack.md) | green meme frogs, hand drawn | 199 | [open](https://t.me/addemoji/kockrlandemojipack) |
| 15 | Decorated names · أسماء مزخرفة | [@LLL5L](packs/iqthon.md) | Arabic and English names in decorated lettering | 199 | [open](https://t.me/addemoji/iqthon) |
| 16 | Stars · نجوم | [TG Stars](packs/DMJTGStarsEmoji.md) | golden stars, coins and star rewards | 36 | [open](https://t.me/addemoji/DMJTGStarsEmoji) |
| 17 | Mixed · منوعات | [@Patriot_ORG 𓀛 / @IRANshhr](packs/Patriot_Pack.md) | mixed set: hearts, animals, faces, memes, brands | 194 | [open](https://t.me/addemoji/Patriot_Pack) |
| 18 | Loading · تحميل وانتظار | [Loading... @TgEmojis](packs/LoadingEmoji.md) | loading spinners, dots and progress rings | 108 | [open](https://t.me/addemoji/LoadingEmoji) |
| 19 | Decorations · زينة وديكور | [☆ @emoji1 ★](packs/DecorationEmojiPack.md) | decorations: arrows, neon signs, social icons | 200 | [open](https://t.me/addemoji/DecorationEmojiPack) |
| 20 | Dark characters · شخصيات سودة | [@uuennn](packs/Dollar_by_mf3bot.md) | black shadow character with green eyes | 15 | [open](https://t.me/addemoji/Dollar_by_mf3bot) |
| 21 | Business · أعمال | [Бизнес @MERCHSTORE_Official](packs/business_emojis.md) | flat business and shop illustrations | 150 | [open](https://t.me/addemoji/business_emojis) |
| 22 | Birthday · عيد ميلاد | [Birthday Collection](packs/BirthdayCollection.md) | birthday candles, cakes, balloons and gifts | 60 | [open](https://t.me/addemoji/BirthdayCollection) |
| 23 | Games · ألعاب | [@OPBRWW - @BBBRB ✨](packs/opbrww.md) | Arabic labels in gold and neon, game items | 130 | [open](https://t.me/addemoji/opbrww) |
| 24 | Payment · دفع وبطاقات | [طرق دفع](packs/Ora_store.md) | payment method logos on tiles | 16 | [open](https://t.me/addemoji/Ora_store) |
| 25 | Games · ألعاب | [@AlaaAFS / AF Store](packs/AlaaFadel.md) | mixed set: coins, app icons, fruits, fire letters | 196 | [open](https://t.me/addemoji/AlaaFadel) |
| 26 | Dark characters · شخصيات سودة | [һᥱ • @ooc7z • @ooc7J 🥷🏿](packs/ajdjaiuxsux_by_fStikBot.md) | black horned cat in different glow colors | 16 | [open](https://t.me/addemoji/ajdjaiuxsux_by_fStikBot) |
| 27 | Decorations · زينة وديكور | [@caszen this for wings girl :: @fStikBot](packs/zeno78679977_by_fStikBot.md) | soft pink and gothic decorations, angels, photos | 200 | [open](https://t.me/addemoji/zeno78679977_by_fStikBot) |
| 28 | Verified badges · توثيق | [Status](packs/SPermStatus.md) | verified badges and stars in many colors | 197 | [open](https://t.me/addemoji/SPermStatus) |
| 29 | Gifts · هدايا | [Gifts / @Gift_Alerts](packs/gifts_emoji_by_stickerparsebot.md) | shiny 3D gift objects: teddy bears, helmets, rings | 162 | [open](https://t.me/addemoji/gifts_emoji_by_stickerparsebot) |
| 30 | Mixed · منوعات | [@arxxxr](packs/iartash.md) | dark objects, bears, memes and photos | 120 | [open](https://t.me/addemoji/iartash) |
| 31 | Faces · وجوه | [Edited Emojis / @ArtNima](packs/Edited_Emojis.md) | edited classic yellow smileys and planets | 65 | [open](https://t.me/addemoji/Edited_Emojis) |
| 32 | Icons · أيقونات | [P2Private @p2prvt](packs/zakarowich.md) | light blue icons, digits and smileys | 44 | [open](https://t.me/addemoji/zakarowich) |
| 33 | Mixed · منوعات | [Tyler emojis @Badbin](packs/Tyler_Emojis.md) | black and yellow marketplace items and characters | 74 | [open](https://t.me/addemoji/Tyler_Emojis) |
| 34 | Letters and numbers · حروف وأرقام | [Ransom Note](packs/RansomNote.md) | cut-out paper letters, digits and signs | 80 | [open](https://t.me/addemoji/RansomNote) |
| 35 | Mixed · منوعات | [@CenterOfPacks - @UserTagger2Bot](packs/CenterOfEmoji22890889.md) | mixed set: stars, badges, status icons | 149 | [open](https://t.me/addemoji/CenterOfEmoji22890889) |
| 36 | Letters and numbers · حروف وأرقام | [Festive Font Emoji](packs/FestiveFontEmoji.md) | gold balloon letters, digits and signs | 60 | [open](https://t.me/addemoji/FestiveFontEmoji) |
| 37 | Icons · أيقونات | [Old Icons - @SOUICdsgn](packs/IconsInTg.md) | thin light blue outline interface icons | 201 | [open](https://t.me/addemoji/IconsInTg) |

## Credits

The emoji artwork belongs to the creators of each pack. No artwork is stored in this repository: it lists IDs and links, and the picture page loads previews from Telegram. If you made one of these packs and want it removed, open an issue.

The list and text in this repository are under the [MIT License](LICENSE).
