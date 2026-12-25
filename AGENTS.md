# Working in this repository

This file is for agents that change this repository. To use the emoji IDs in another project, read [llms.txt](llms.txt) or [the skill](skills/telegram-premium-emoji/SKILL.md) instead.

## Commands

    python tools/build.py            # write every generated file
    python -m unittest discover tests
    node --test

No packages are needed for the build or the Python tests. Run all three before a commit. CI fails if a generated file is out of date.

## What to edit

- `emojis.json`: packs and emoji. Edit `look`, `colors`, `safe`, `same_as`, or add a pack. The build fills `ar`, `tags` and the counts.
- `data/arabic.json`, `data/synonyms.json`: search words.
- `data/roles.json`: button names and the descriptions that match them, best match first.
- `data/categories.json`: categories and their packs.
- `data/site.html`, `data/README.md`, `data/README.ar.md`, `data/llms.txt`, `data/SKILL.md`: templates. `@@NAME@@` values come from `tools/build.py`.
- `worker/index.js`: search API and MCP server.
- `tools/stills.py`: draws the small pictures the website shows and stores them with the bot. It runs on GitHub after `tools/ids.json` changes. Raise `STYLE` to draw all of them again.

Do not edit generated files: `index.html`, `README.md`, `README.ar.md`, `llms.txt`, `skills/`, `packs/`, `categories/`, `keywords/`, `keywords.md`, `roles.*`, `packs.json`, `emojis.csv`, `emojis.jsonl`, `sitemap.xml`, `tools/ids.json`, `telegram_premium_emoji/emoji.tsv`.

## Rules

- Never invent an ID. Every ID must come from a real pack.
- IDs are strings everywhere.
- `n` is the position in the Telegram pack. The numbered pictures depend on it, so never renumber.
- Write `look` from the picture, in plain English, 2 to 8 words, with the main object before the word "with". Do not name real people from their faces.
- Do not add picture files of the emoji. The artwork belongs to the pack owners.
- Never commit a bot token.
