#!/usr/bin/env python3
"""Download real emoji pictures from Telegram and put them on one numbered sheet.

    BOT_TOKEN=... python tools/preview.py crown
    BOT_TOKEN=... python tools/preview.py heart --color red --limit 60
    BOT_TOKEN=... python tools/preview.py --pack BirthdayCollection
    BOT_TOKEN=... python tools/preview.py --ids 5217822164362739968,5357524282131916310

The pictures and sheet.png go to previews/. The sheet needs Pillow (pip install pillow).
"""
import argparse, json, os, sys, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = os.environ.get("TELEGRAM_API", "https://api.telegram.org")
NEAR = {"gold": {"gold", "yellow", "orange"}, "yellow": {"yellow", "gold"}}


def call(token, method, **data):
    for _ in range(5):
        req = urllib.request.Request(f"{API}/bot{token}/{method}", json.dumps(data).encode(), {"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)["result"]
        except urllib.error.HTTPError as e:
            body = json.load(e)
            if e.code == 429:
                time.sleep(body.get("parameters", {}).get("retry_after", 1) + 0.2)
                continue
            sys.exit(f"Telegram refused {method}: {body.get('description')}")
    sys.exit(f"Telegram is still busy ({method}). Try again in a minute.")


def sheet(files, out):
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        print("Pillow is not installed, so there is no sheet.png. Run: pip install pillow")
        return
    cols, size = 10, 110
    rows = (len(files) + cols - 1) // cols
    im = Image.new("RGB", (cols * size, rows * (size + 14)), (125, 135, 145))
    draw = ImageDraw.Draw(im)
    for i, f in enumerate(files):
        x, y = i % cols * size, i // cols * (size + 14)
        pic = Image.open(f).convert("RGBA")
        pic.thumbnail((size - 10, size - 10))
        im.paste(pic, (x + (size - pic.width) // 2, y + 14 + (size - pic.height) // 2), pic)
        draw.text((x + 4, y + 2), str(i + 1), fill="white")
    im.save(out / "sheet.png")
    print(f"Sheet: {out / 'sheet.png'}")


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("words", nargs="*", help="words to find in the keyword")
    a.add_argument("--color")
    a.add_argument("--pack")
    a.add_argument("--ids", help="IDs separated by commas")
    a.add_argument("--limit", type=int, default=40)
    a.add_argument("--out", default="previews")
    o = a.parse_args()
    token = os.environ.get("BOT_TOKEN")
    if not token:
        sys.exit("Set BOT_TOKEN to the token of any bot from @BotFather.")
    ids = set(o.ids.split(",")) if o.ids else None
    colors = NEAR.get(o.color, {o.color})
    rows = [json.loads(x) for x in open(ROOT / "emojis.jsonl", encoding="utf-8")]
    rows = [r for r in rows if (not ids or r["id"] in ids) and (not o.pack or r["pack"] == o.pack)
            and (not o.color or colors & set(r["colors"])) and all(w.lower() in r["keyword"] for w in o.words)][: o.limit]
    if not rows:
        sys.exit("No emoji match. Try another word, or see keywords.md.")
    out = Path(o.out)
    out.mkdir(parents=True, exist_ok=True)
    found = {}
    for i in range(0, len(rows), 200):
        for s in call(token, "getCustomEmojiStickers", custom_emoji_ids=[r["id"] for r in rows[i:i + 200]]):
            pic = s.get("thumbnail") or (None if s["is_animated"] or s["is_video"] else s)
            if pic:
                found[s["custom_emoji_id"]] = pic["file_id"]

    def get(r):
        if r["id"] not in found:
            return None
        path = call(token, "getFile", file_id=found[r["id"]])["file_path"]
        f = out / (r["id"] + Path(path).suffix)
        with urllib.request.urlopen(f"{API}/file/bot{token}/{path}", timeout=30) as src:
            f.write_bytes(src.read())
        return f

    with ThreadPoolExecutor(6) as ex:
        files = list(ex.map(get, rows))
    ok = [(r, f) for r, f in zip(rows, files) if f]
    for n, (r, f) in enumerate(ok, 1):
        print(n, r["id"], r["emoji"], r["keyword"], "/".join(r["colors"]), r["pack"], sep="\t")
    if len(ok) < len(rows):
        print(f"{len(rows) - len(ok)} have no picture in Telegram any more.")
    if ok:
        sheet([f for _, f in ok], out)


if __name__ == "__main__":
    main()
