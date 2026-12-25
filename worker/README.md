# Search API and MCP server

A Cloudflare Worker with no token, no database and no user data. It reads `telegram_premium_emoji/emoji.tsv` from this repository, so a new commit reaches it within about an hour.

| Path | What it does |
|--|--|
| `/search?q=` | Search. Filters: `color`, `animated`, `category`, `pack`, `limit` (up to 20) |
| `/set?roles=` | One matching emoji for each button name |
| `/emoji/ID` | One emoji |
| `/packs` | All packs |
| `/openapi.json` | API description |
| `/mcp` | MCP server over HTTP. Tools: `search_emoji`, `pick_set`, `get_emoji`, `preview` |

Errors are JSON with an `error` text: 400 for a missing word, 404 for an unknown ID, 503 if the list cannot be loaded. Answers can be cached for an hour.

## Run your own

    npx wrangler deploy

The `PICS` service in `wrangler.jsonc` is only used by the `preview` tool. Remove it in your own copy: `preview` then returns a link instead of the picture.

## Pictures

The gallery and the numbered pictures come from a second service, which asks Telegram with its own bot token. The token stays on that server.

| Path | What it returns |
|--|--|
| `/sheet/PACK/N.jpg` | Picture N of a pack, with 20 emoji numbered 1 to 20 |
| `/pv/PACK/N` | JSON of ID to small picture for 20 emoji. N starts at 0 |
| `/pv/PACK/N/f` | The same with the original animation files |
| `/live/N` | The IDs of part N (200 emoji) that Telegram no longer returns |

It answers only for packs in `tools/ids.json`. If it is down, every ID and description still works.
