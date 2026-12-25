# Telegram Premium Emoji IDs

> 4203 Telegram custom emoji IDs from 37 packs. Use them to pick a real emoji ID for a Telegram bot message or button.

## Files

- [keywords.md](https://raw.githubusercontent.com/omarjihad/telegram-premium-emoji/main/keywords.md): start here. 692 keywords, each with up to 3 IDs and their colors
- [emojis.jsonl](https://raw.githubusercontent.com/omarjihad/telegram-premium-emoji/main/emojis.jsonl): every emoji, one per line. Best for text search
- [emojis.json](https://raw.githubusercontent.com/omarjihad/telegram-premium-emoji/main/emojis.json): the same data grouped by pack
- [emojis.csv](https://raw.githubusercontent.com/omarjihad/telegram-premium-emoji/main/emojis.csv): the same data as a table
- [packs/](https://raw.githubusercontent.com/omarjihad/telegram-premium-emoji/main/packs/NewsEmoji.md): one page for each pack, named packs/PACK_NAME.md

One line of emojis.jsonl:

{"id": "5456140674028019486", "emoji": "⚡️", "keyword": "high voltage sign", "colors": ["yellow", "orange"], "animated": true, "pack": "NewsEmoji"}

- id: the custom emoji ID, always a string
- emoji: the standard emoji linked to it, used as the fallback
- keyword: the Unicode name of that standard emoji, in English
- colors: the main colors of the artwork, measured from its picture. Empty if the first frame is blank
- animated: true or false
- pack: the pack name. Its Telegram link is https://t.me/addemoji/PACK_NAME

## How to find an emoji

1. Turn the request into a simple English word, such as fire, crown, heart or money.
2. Look for that word in keywords.md and take an ID from its row.
3. For a color, search emojis.jsonl for the word and the color together, such as a crown with "blue". Gold artwork is often listed as orange or yellow.
4. For icons that match each other, choose one pack by its style below and take every ID from it.

## See the artwork

You can look at the real pictures before you choose. No token or key is needed. Run:

    python tools/preview.py crown --color gold

It downloads the matching pictures and saves them in previews/ with a numbered sheet.png. Open sheet.png to compare them. Do not commit previews/.

Without a shell, open https://emojis-bot.omerjihad230.workers.dev/pv/PACK_NAME/N. It returns JSON with up to 20 pictures as data URLs, keyed by ID. N is the position in the pack, counted from 0, divided by 20 and rounded down.

For the user, share this page: https://omarjihad.github.io/telegram-premium-emoji/

## Pack styles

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
- Ahmedabd23 (69, logos): mixed logos: clubs, brands, cartoons
- TonZnatokEmoji2 (189, frogs): blue cartoon frogs, stars and channel icons
- kockrlandemojipack (200, frogs): green meme frogs, hand drawn
- iqthon (200, names): Arabic and English names in decorated lettering
- DMJTGStarsEmoji (36, stars): golden stars, coins and star rewards
- Patriot_Pack (199, mix): mixed set: hearts, animals, faces, memes, brands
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
- iartash (126, mix): dark objects, bears, memes and photos
- Edited_Emojis (68, faces): edited classic yellow smileys and planets
- zakarowich (44, icons): light blue icons, digits and smileys
- Tyler_Emojis (74, mix): black and yellow marketplace items and characters
- RansomNote (80, letters): cut-out paper letters, digits and signs
- CenterOfEmoji22890889 (149, mix): mixed set: stars, badges, status icons
- FestiveFontEmoji (60, letters): gold balloon letters, digits and signs
- IconsInTg (201, icons): thin light blue outline interface icons

## How to use an ID

Message with HTML parse mode, where the text inside the tag is the "emoji" value:

<tg-emoji emoji-id="5456140674028019486">⚡️</tg-emoji>

Button:

{"text": "Open", "callback_data": "open", "icon_custom_emoji_id": "5456140674028019486"}

## Rules

- Use only IDs found in these files. Never make up or change an ID.
- Keep IDs as strings. They are larger than JavaScript's safe integers.
- The keyword describes the linked standard emoji. The artwork can look different, so check it with tools/preview.py or tell the user to check it at the pack link.
- The bot can send custom emoji if its owner has Telegram Premium.
