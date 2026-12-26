# Changelog

## 1.1.0 (2026-12-26)

- My buttons, a new page in the gallery: mark several emoji, name and color the buttons, see how they look in Telegram and copy the code for six libraries
- Search forgives small spelling mistakes in English and Arabic, and the gallery now uses the same search as the API and the packages
- A search for a whole word no longer mixes in words that only begin the same way
- Every emoji has Arabic words, and there are six new button names: subscribe, withdraw, deposit, rules, daily and contest
- `pick_set` with a named pack never takes an emoji from another pack
- MCP tools describe exactly which values they accept
- The packages are on npm and PyPI: `npm install telegram-premium-emoji` and `pip install telegram-premium-emoji`
- Public usage counts at `/stats`, by day and kind of request, with nothing about visitors
- The website loads much faster: it asks only for the small pictures it shows, and loads the animation when an emoji is opened.

## 1.0.0 (2026-12-25)

- 4,199 emoji from 37 packs, each with a description of its picture, Arabic words and extra search words
- Gallery with sharp previews, animation, filters by color and movement, and a link to each emoji
- Ready IDs for common bot buttons
- Numbered pictures and a plain HTML page for each pack and category
- Search API and MCP server, with their code
- Python and JavaScript packages, a command line tool and an agent skill
- One build script, tests on every change and a weekly check of the IDs
