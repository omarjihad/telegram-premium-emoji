# Telegram Premium Emoji IDs

> 4186 Telegram custom emoji IDs from 37 packs, in 20 categories. Every emoji has a written description and a picture. Use them to pick real emoji IDs for a Telegram bot message or button.

You do not need a token, a key or any code. Open the links below as normal pages.

## Choose an emoji in 3 steps

1. Open the category page that fits the request. If none fits, open keywords.md and find an English word, such as crown or fire.
2. Read the "What it looks like" column and choose the row you want. If you can see images, open the numbered picture above the table and compare.
3. Copy the ID from that row exactly.

## Category pages

- [Gifts / هدايا](https://omarjihad.github.io/telegram-premium-emoji/categories/gifts.md): 162 emoji. shiny 3D gift objects: teddy bears, helmets, rings
- [Business / أعمال](https://omarjihad.github.io/telegram-premium-emoji/categories/business.md): 150 emoji. flat business and shop illustrations
- [Games / ألعاب](https://omarjihad.github.io/telegram-premium-emoji/categories/games.md): 326 emoji. mixed set: coins, app icons, fruits, fire letters; Arabic labels in gold and neon, game items
- [Payment / دفع وبطاقات](https://omarjihad.github.io/telegram-premium-emoji/categories/payment.md): 16 emoji. payment method logos on tiles
- [Crypto / عملات رقمية](https://omarjihad.github.io/telegram-premium-emoji/categories/crypto.md): 190 emoji. flat round crypto and app logos; crypto and service logos, badges, orange digits
- [Stars / نجوم](https://omarjihad.github.io/telegram-premium-emoji/categories/stars.md): 36 emoji. golden stars, coins and star rewards
- [Verified badges / توثيق](https://omarjihad.github.io/telegram-premium-emoji/categories/verified.md): 197 emoji. verified badges and stars in many colors
- [Birthday / عيد ميلاد](https://omarjihad.github.io/telegram-premium-emoji/categories/birthday.md): 60 emoji. birthday candles, cakes, balloons and gifts
- [Faces / وجوه](https://omarjihad.github.io/telegram-premium-emoji/categories/faces.md): 65 emoji. edited classic yellow smileys and planets
- [Frogs / ضفادع](https://omarjihad.github.io/telegram-premium-emoji/categories/frogs.md): 533 emoji. cartoon plush frogs in many colors; cartoon frogs and characters in small scenes; green meme frogs, hand drawn
- [Dark characters / شخصيات سودة](https://omarjihad.github.io/telegram-premium-emoji/categories/dark.md): 31 emoji. black horned cat in different glow colors; black shadow character with green eyes
- [News and alerts / أخبار وتنبيهات](https://omarjihad.github.io/telegram-premium-emoji/categories/news.md): 191 emoji. glossy colorful news icons, thick outlines; glossy colorful news icons, thick outlines
- [Letters and numbers / حروف وأرقام](https://omarjihad.github.io/telegram-premium-emoji/categories/letters.md): 140 emoji. gold balloon letters, digits and signs; cut-out paper letters, digits and signs
- [Decorated names / أسماء مزخرفة](https://omarjihad.github.io/telegram-premium-emoji/categories/names.md): 199 emoji. Arabic and English names in decorated lettering
- [Icons / أيقونات](https://omarjihad.github.io/telegram-premium-emoji/categories/icons.md): 384 emoji. white symbols on rounded colored app tiles; light blue icons, digits and smileys; thin light blue outline interface icons
- [Decorations / زينة وديكور](https://omarjihad.github.io/telegram-premium-emoji/categories/decor.md): 400 emoji. soft pink and gothic decorations, angels, photos; decorations: arrows, neon signs, social icons
- [Black and white / أبيض وأسود](https://omarjihad.github.io/telegram-premium-emoji/categories/mono.md): 47 emoji. black and white glossy objects and icons
- [Logos / شعارات](https://omarjihad.github.io/telegram-premium-emoji/categories/logos.md): 86 emoji. mixed logos: clubs, brands, cartoons; marketplace logos as icons, ribbons and shields
- [Loading / تحميل وانتظار](https://omarjihad.github.io/telegram-premium-emoji/categories/loading.md): 108 emoji. loading spinners, dots and progress rings
- [Mixed / منوعات](https://omarjihad.github.io/telegram-premium-emoji/categories/mix.md): 865 emoji. mixed set: hearts, animals, faces, memes, brands; mixed set: arrows, crowns, payment logos, photos; mixed set: badges, letters, flags, status dots

## Use the ID

Message with HTML parse mode. The text inside the tag is the fallback emoji from the same row:

<tg-emoji emoji-id="5456140674028019486">⚡️</tg-emoji>

Button:

{"text": "Open", "callback_data": "open", "icon_custom_emoji_id": "5456140674028019486"}

## Rules

- Use only IDs found in these files. Never make up or change an ID.
- Keep IDs as strings. They are larger than JavaScript's safe integers.
- Do not choose by the fallback emoji. It often does not match the picture. Choose by the description.
- For a set that matches, take every emoji from one pack.
- Emoji described as "part 1", "part 2" and so on form one picture. Send them in order with nothing between them.
- The bot can send custom emoji if its owner has Telegram Premium.

## All files

- [keywords.md](https://raw.githubusercontent.com/omarjihad/telegram-premium-emoji/main/keywords.md): 1962 words, each with up to 4 IDs and their descriptions
- [emojis.jsonl](https://raw.githubusercontent.com/omarjihad/telegram-premium-emoji/main/emojis.jsonl): every emoji, one per line. Best for text search
- [emojis.json](https://raw.githubusercontent.com/omarjihad/telegram-premium-emoji/main/emojis.json): the same data grouped by pack
- [emojis.csv](https://raw.githubusercontent.com/omarjihad/telegram-premium-emoji/main/emojis.csv): the same data as a table
- packs/PACK_NAME.md: one page for each pack

One line of emojis.jsonl:

{"id": "5456140674028019486", "look": "yellow lightning bolt", "emoji": "⚡️", "colors": ["yellow", "orange"], "animated": true, "category": "news", "pack": "NewsEmoji", "sheet": "https://emojis-bot.omerjihad230.workers.dev/sheet/NewsEmoji/1.jpg", "number": 3}

- id: the custom emoji ID, always a string
- look: what the picture shows, in English. Names and Arabic words are written as they appear
- emoji: the standard emoji linked to it, used as the fallback
- colors: the main colors measured from the picture. Gold is often listed as orange or yellow
- animated: true if it moves
- sheet and number: a picture with 20 numbered emoji, and the number of this one on it

## Pictures

Every sheet link is a normal JPG with emoji numbered 1 to 20, for example:

https://emojis-bot.omerjihad230.workers.dev/sheet/NewsEmoji/1.jpg

With a shell you can also collect your own matches on one picture: python tools/preview.py crown --color orange

For the user, share this page: https://omarjihad.github.io/telegram-premium-emoji/

## Packs

- NewsEmoji (100, news): glossy colorful news icons, thick outlines
- PlushPepes (85, frogs): cartoon plush frogs in many colors
- Tag_store_top_1_by_fStikBot (47, mono): black and white glossy objects and icons
- GiftNews_icons (139, icons): white symbols on rounded colored app tiles
- bfla9pWACCDBDCBCACG_by_e4zybot (91, news): glossy colorful news icons, thick outlines
- ucuccVip (130, mix): mixed set: badges, letters, flags, status dots
- PortalsPepesGold (60, frogs): cartoon frogs and characters in small scenes
- Emoji_iRaQsTore_by_fStikBot (198, mix): mixed set: arrows, crowns, payment logos, photos
- aMkmACAJAHCBFFCACG_by_e4zybot (18, logos): marketplace logos as icons, ribbons and shields
- cwdinfo_aemoji (118, crypto): crypto and service logos, badges, orange digits
- ComEmoji (72, crypto): flat round crypto and app logos
- Ahmedabd23 (68, logos): mixed logos: clubs, brands, cartoons
- TonZnatokEmoji2 (189, frogs): blue cartoon frogs, stars and channel icons
- kockrlandemojipack (199, frogs): green meme frogs, hand drawn
- iqthon (199, names): Arabic and English names in decorated lettering
- DMJTGStarsEmoji (36, stars): golden stars, coins and star rewards
- Patriot_Pack (194, mix): mixed set: hearts, animals, faces, memes, brands
- LoadingEmoji (108, loading): loading spinners, dots and progress rings
- DecorationEmojiPack (200, decor): decorations: arrows, neon signs, social icons
- Dollar_by_mf3bot (15, dark): black shadow character with green eyes
- business_emojis (150, business): flat business and shop illustrations
- BirthdayCollection (60, birthday): birthday candles, cakes, balloons and gifts
- opbrww (130, games): Arabic labels in gold and neon, game items
- Ora_store (16, payment): payment method logos on tiles
- AlaaFadel (196, games): mixed set: coins, app icons, fruits, fire letters
- ajdjaiuxsux_by_fStikBot (16, dark): black horned cat in different glow colors
- zeno78679977_by_fStikBot (200, decor): soft pink and gothic decorations, angels, photos
- SPermStatus (197, verified): verified badges and stars in many colors
- gifts_emoji_by_stickerparsebot (162, gifts): shiny 3D gift objects: teddy bears, helmets, rings
- iartash (120, mix): dark objects, bears, memes and photos
- Edited_Emojis (65, faces): edited classic yellow smileys and planets
- zakarowich (44, icons): light blue icons, digits and smileys
- Tyler_Emojis (74, mix): black and yellow marketplace items and characters
- RansomNote (80, letters): cut-out paper letters, digits and signs
- CenterOfEmoji22890889 (149, mix): mixed set: stars, badges, status icons
- FestiveFontEmoji (60, letters): gold balloon letters, digits and signs
- IconsInTg (201, icons): thin light blue outline interface icons
