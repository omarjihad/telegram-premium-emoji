#!/usr/bin/env python3
"""Download real emoji pictures and put them on one numbered sheet.

    python tools/preview.py crown
    python tools/preview.py heart --color red --limit 60
    python tools/preview.py --pack BirthdayCollection
    python tools/preview.py --ids 5217822164362739968,5357524282131916310

The pictures and sheet.png go to previews/. The sheet needs Pillow (pip install pillow).
"""
import argparse, base64, json, os, sys, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = os.environ.get("PREVIEW_API", "https://emojis-bot.omerjihad230.workers.dev/pv/")
NEAR = {"gold": {"gold", "yellow", "orange"}, "yellow": {"yellow", "gold"}}


def fetch(chunk):
    req = urllib.request.Request(API + chunk, headers={"User-Agent": "telegram-premium-emoji"})
    for wait in (2, 5, 0):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except (urllib.error.URLError, TimeoutError) as e:
            err = e
            time.sleep(wait)
    print(f"Could not load {chunk}: {err}", file=sys.stderr)
    return {}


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
    a.add_argument("words", nargs="*", help="words to find in the description, in English or Arabic")
    a.add_argument("--color")
    a.add_argument("--pack")
    a.add_argument("--ids", help="IDs separated by commas")
    a.add_argument("--limit", type=int, default=40)
    a.add_argument("--out", default="previews")
    o = a.parse_args()
    ids = set(o.ids.split(",")) if o.ids else None
    o.color = o.color and o.color.lower()
    colors = NEAR.get(o.color, {o.color})
    rows = [json.loads(x) for x in open(ROOT / "emojis.jsonl", encoding="utf-8")]
    for r in rows:  # the server sends 20 pictures at a time
        r["chunk"] = f"{r['pack']}/{int(r['sheet'].split('/')[-1][:-4]) - 1}"
    rows = [r for r in rows if (not ids or r["id"] in ids) and (not o.pack or r["pack"] == o.pack)
            and (not o.color or colors & set(r["colors"])) and all(w.lower() in f"{r['look']} {r['ar']} {r['tags']}".lower() for w in o.words)][: o.limit]
    if not rows:
        sys.exit("No emoji match. Try another word, or see keywords.md.")
    out = Path(o.out)
    out.mkdir(parents=True, exist_ok=True)
    pics = {}
    with ThreadPoolExecutor(4) as ex:
        for part in ex.map(fetch, dict.fromkeys(r["chunk"] for r in rows)):
            pics.update(part)
    files = []
    for r in rows:
        head, _, data = (pics.get(r["id"]) or "").partition(",")
        f = out / f"{r['id']}.{head[11:-7]}" if data else None
        if f:
            f.write_bytes(base64.b64decode(data))
        files.append(f)
    ok = [(r, f) for r, f in zip(rows, files) if f]
    for n, (r, f) in enumerate(ok, 1):
        print(n, r["id"], r["emoji"], r["look"], "/".join(r["colors"]), r["pack"], sep="\t")
    if len(ok) < len(rows):
        print(f"{len(rows) - len(ok)} have no picture right now.")
    if not ok:
        sys.exit("The pictures could not be loaded. The IDs above are still correct. Try again in a minute.")
    sheet([f for _, f in ok], out)


if __name__ == "__main__":
    main()
