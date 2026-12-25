# Contributing

Thank you for helping. Three things are most useful:

1. **Fix a description.** Open an issue with the ID and what the picture shows, or edit `look` in `emojis.json`.
2. **Suggest a pack.** Open an issue with its link, such as `https://t.me/addemoji/NAME`.
3. **Improve the Arabic words** in `data/arabic.json`, or add words people search for.

## Send a change

1. Fork the repository and edit the source files. [AGENTS.md](AGENTS.md) lists them.
2. Run `python tools/build.py`, then `python -m unittest discover tests`.
3. Open a pull request.

The build needs only Python 3.9 or newer.

## Add a pack

Add an object to `packs` in `emojis.json`:

```json
{"name": "PACK_NAME", "title": "Pack title", "category": "gifts", "style": "short style", "link": "https://t.me/addemoji/PACK_NAME", "count": 0,
 "emojis": [{"id": "5456140674028019486", "n": 1, "emoji": "⚡️", "look": "yellow lightning bolt", "colors": ["yellow"], "animated": true}]}
```

`n` is the position in the pack, starting at 1. A bot can read a pack with `getStickerSet`. Add the pack name to a category in `data/categories.json` too.

## Packs we do not add

Packs with hate symbols, nudity or pictures of self-harm.

## Pack owners

If a pack is yours and you want it removed or credited in another way, open an issue. We will do it.
