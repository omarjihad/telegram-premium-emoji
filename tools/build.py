#!/usr/bin/env python3
"""Build every generated file from the sources. Needs only Python 3.9+.

    python tools/build.py          write the files
    python tools/build.py --check  fail if a generated file is out of date

Sources, edit these by hand:
    emojis.json            packs and emoji (id, n, emoji, look, colors, animated, safe, same_as)
    data/categories.json   categories and the packs in them
    data/roles.json        bot button roles and the words that find them
    data/arabic.json       English word -> Arabic words
    data/synonyms.json     English word -> other English words people search for
    data/site.html         template of index.html

The fields "ar" and "tags" in emojis.json are filled by this script.
"""
import csv, hashlib, html, io, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "omarjihad/telegram-premium-emoji"
SITE = "https://omarjihad.github.io/telegram-premium-emoji/"
RAW = f"https://raw.githubusercontent.com/{REPO}/main/"
PICS = "https://emojis-bot.omerjihad230.workers.dev/"
API = "https://telegram-emoji.omerjihad230.workers.dev/"
OUT = {}
load = lambda p: json.loads((ROOT / p).read_text(encoding="utf-8"))
dump = lambda o, **k: json.dumps(o, ensure_ascii=False, **k)
words = lambda t: re.findall(r"[^\W_]+(?:-[^\W_]+)*", t.lower())
cell = lambda t: t.replace("|", "\\|")
E = html.escape


def rel(p):
    return SITE + p


# ---------- load and fill ----------
DATA, CATS, ROLES, AR, SYN = (load(p) for p in ("emojis.json", "data/categories.json", "data/roles.json", "data/arabic.json", "data/synonyms.json"))
PACKS = DATA["packs"]
CAT = {c["key"]: c for c in CATS}
BY = {p["name"]: p for p in PACKS}


def collect(look, table):
    out = []
    for w in words(look):
        for x in table.get(w, "").split():
            for y in (x, x[2:]) if x.startswith("ال") and len(x) > 5 else (x,):  # with and without "the"
                if y not in out:
                    out.append(y)
    return out


flat = []
for p in PACKS:
    p["count"] = len(p["emojis"])
    new = []
    for e in p["emojis"]:
        have = set(words(e["look"]))
        r = {k: e[k] for k in ("id", "n", "emoji", "look")}
        r["ar"] = " ".join(collect(e["look"], AR))
        r["tags"] = " ".join(t for t in collect(e["look"], SYN) if t not in have)
        r["colors"], r["animated"] = e["colors"], e["animated"]
        for k in ("safe", "same_as"):
            if k in e:
                r[k] = e[k]
        new.append(r)
        flat.append({**r, "pack": p["name"], "category": p["category"], "sheet": f"{PICS}sheet/{p['name']}/{(r['n'] - 1) // 20 + 1}.jpg", "number": (r["n"] - 1) % 20 + 1})
    p["emojis"] = new
DATA["total"] = len(flat)
total, npacks = len(flat), len(PACKS)
good = [x for x in flat if x.get("safe", True)]

# ---------- roles ----------
STYLES = [("IconsInTg", "blue outline"), ("GiftNews_icons", "white on colored tile"), ("NewsEmoji", "glossy colorful"), ("business_emojis", "flat illustration"),
          ("zakarowich", "light blue"), ("Edited_Emojis", ""), ("Tag_store_top_1_by_fStikBot", "black glossy"), ("AlaaFadel", ""), ("DecorationEmojiPack", "")]
FLAT = {x["id"]: x for x in flat}
INNER = {e["id"]: e for p in PACKS for e in p["emojis"]}
roles = {}
for k, r in ROLES.items():
    picks = []
    for pack, style in STYLES:
        hit = next((x for f in r["find"] for x in good if x["pack"] == pack and re.search(r"\b" + re.escape(f) + r"\b", x["look"], re.I)), None)
        if hit:
            picks.append({"id": hit["id"], "emoji": hit["emoji"], "look": hit["look"], "style": style or BY[pack]["style"], "pack": pack, "animated": hit["animated"]})
        if len(picks) == 4:
            break
    if len(picks) < 2:
        for x in good:
            if len(picks) < 3 and x["pack"] not in {q["pack"] for q in picks} and any(re.search(r"\b" + re.escape(f) + r"\b", x["look"], re.I) for f in r["find"]):
                picks.append({"id": x["id"], "emoji": x["emoji"], "look": x["look"], "style": BY[x["pack"]]["style"], "pack": x["pack"], "animated": x["animated"]})
    assert picks, k
    roles[k] = {"ar": r["ar"], "picks": picks}
    for q in picks:  # so that a search for the button name finds them
        for x in (FLAT[q["id"]], INNER[q["id"]]):
            x["ar"] = " ".join(dict.fromkeys(x["ar"].split() + [y for y in r["ar"].split() if len(y) > 2]))
            x["tags"] = " ".join(dict.fromkeys(x["tags"].split() + [y for y in k.split("-") if y not in words(x["look"])]))
OUT["emojis.json"] = dump(DATA, indent=1) + "\n"
OUT["roles.json"] = dump(roles, indent=1) + "\n"
OUT["roles.md"] = ("# Emoji for bot buttons\n\nThe fastest page to start from: one row for each common button, with up to 4 emoji in different styles. "
                   "For buttons that match each other, take every ID from the same column style.\n\n| Button | الزر | Emoji IDs |\n|--|--|--|\n"
                   + "".join(f"| {k} | {r['ar']} | " + "<br>".join(f"`{p['id']}` {cell(p['look'])} ({p['style']})" for p in r["picks"]) + " |\n" for k, r in roles.items()))

# ---------- data files ----------
OUT["emojis.jsonl"] = "".join(dump(x) + "\n" for x in flat)
buf = io.StringIO()
w = csv.writer(buf, lineterminator="\n")
w.writerow("id look ar tags emoji colors animated category pack sheet number safe same_as".split())
w.writerows([x["id"], x["look"], x["ar"], x["tags"], x["emoji"], " ".join(x["colors"]), int(x["animated"]), x["category"], x["pack"], x["sheet"], x["number"], int(x.get("safe", True)), x.get("same_as", "")] for x in flat)
OUT["emojis.csv"] = buf.getvalue()
OUT["packs.json"] = dump([{k: p[k] for k in ("name", "title", "category", "style", "link", "count")} for p in PACKS], indent=1) + "\n"
# small table read by the Python package, the JavaScript package and the API
OUT["telegram_premium_emoji/emoji.tsv"] = "".join("\t".join([x["id"], x["look"], x["ar"], x["tags"], x["emoji"], " ".join(x["colors"]), "1" if x["animated"] else "", x["category"], x["pack"], str((x["n"])), "" if x.get("safe", True) else "0", x.get("same_as", "")]) + "\n" for x in flat)


def clean(s):
    """The same cleaning as pad() in js/core.mjs, done here so that the API starts faster."""
    s = re.sub("[\u064b-\u0652\u0640]", "", s.lower())
    return " " + re.sub(r"(?:[^\w+-]|_)+", " ", re.sub("[أإآ]", "ا", s).replace("ى", "ي").replace("ة", "ه")).strip() + " "


OUT["telegram_premium_emoji/search.tsv"] = "".join(x["id"] + "\t" + "\t".join(clean(t) for t in (x["look"].split(" with ")[0], x["look"], x["ar"], x["tags"], " ".join((*x["colors"], "animated moving متحرك" if x["animated"] else "still static ثابت", x["category"], x["pack"])))) + "\n" for x in flat)
OUT["telegram_premium_emoji/roles.json"] = dump(roles, separators=(",", ":")) + "\n"
ids = {}
for p in PACKS:
    row = [None] * max(e["n"] for e in p["emojis"])
    for e in p["emojis"]:
        row[e["n"] - 1] = e["id"]
    ids[p["name"]] = row
COVER = next(p["id"] for p in roles["settings"]["picks"] if p["pack"] == "NewsEmoji")
ids["c"] = [c["cover"] for c in CATS] + [COVER]
VER = hashlib.sha256(dump(ids).encode()).hexdigest()[:8]
OUT["tools/ids.json"] = dump({"v": VER, "packs": ids}, separators=(",", ":")) + "\n"

# ---------- readable pages ----------
USE = ('Match the number in the table with the number printed on the picture. Copy the ID exactly.\n\nMessage (HTML): `<tg-emoji emoji-id="ID">FALLBACK</tg-emoji>`\n\n'
       'Button: `"icon_custom_emoji_id": "ID"`\n')


def groups(p):
    last = max(e["n"] for e in p["emojis"])
    for c in range(-(-last // 20)):
        g = [e for e in p["emojis"] if (e["n"] - 1) // 20 == c]
        if g:
            yield c + 1, f"{PICS}sheet/{p['name']}/{c + 1}.jpg", g


def md(p):
    o = ""
    for c, pic, g in groups(p):
        o += f"\n## {p['name']}, picture {c}\n\n![Numbered picture of these emoji]({pic})\n\n| Number | ID | What it looks like | Arabic words | Fallback | Moves |\n|--|--|--|--|--|--|\n"
        o += "".join(f"| {(e['n'] - 1) % 20 + 1} | `{e['id']}` | {cell(e['look'])}{'' if e.get('safe', True) else ' (not for general use)'} | {e['ar']} | {e['emoji']} | {'yes' if e['animated'] else 'no'} |\n" for e in g)
    return o


CSS = ("body{margin:0;background:#0e1820;color:#f1f6f9;font:16px/1.6 system-ui,'Segoe UI',Tahoma,sans-serif}main{max-width:820px;margin:auto;padding:20px 16px 60px}a{color:#58bdf7}"
       "h1{font-size:1.6rem;line-height:1.3;margin:12px 0}h2{font-size:1.15rem;margin:36px 0 10px}img{width:100%;height:auto;border-radius:12px;display:block}p{max-width:65ch}"
       "table{border-collapse:collapse;width:100%;margin-top:12px;font-size:.92rem}td,th{padding:8px;text-align:start;border-bottom:1px solid #294050;vertical-align:top}"
       "td:first-child{width:2.2em;color:#a3b8c5}code{font-size:.9em;overflow-wrap:anywhere}td:last-child:not(:nth-child(2)) code{white-space:nowrap;font-size:.8rem}nav a{display:inline-block;padding:6px 14px 6px 0}")


def page(path, title, desc, h1, body, depth):
    up = "../" * depth
    return (f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n<title>{E(title)}</title>\n'
            f'<meta name="description" content="{E(desc)}">\n<link rel="canonical" href="{rel(path)}">\n<link rel="icon" href="{up}icon.svg" type="image/svg+xml">\n'
            f'<meta property="og:title" content="{E(title)}">\n<meta property="og:description" content="{E(desc)}">\n<meta property="og:image" content="{SITE}og.png">\n<meta property="og:url" content="{rel(path)}">\n<meta name="twitter:card" content="summary_large_image">\n'
            f"<style>{CSS}</style>\n</head>\n<body>\n<main>\n<nav><a href=\"{up}\">All categories</a><a href=\"{up}roles.html\">Emoji for bot buttons</a><a href=\"https://github.com/{REPO}\">GitHub</a></nav>\n<h1>{E(h1)}</h1>\n{body}</main>\n</body>\n</html>\n")


def table(p):
    o = ""
    for c, pic, g in groups(p):
        alt = ", ".join(e["look"] for e in g if e.get("safe", True))
        o += (f'<h2>{E(p["name"])}, picture {c}</h2>\n<img src="{pic}" width="764" height="676" loading="lazy" alt="{E(alt)}">\n<table><tr><th>No.</th><th>What it looks like</th><th>ID</th></tr>\n'
              + "".join(f'<tr><td>{(e["n"] - 1) % 20 + 1}</td><td>{E(e["look"])}' + (f'<br><span lang="ar" dir="rtl">{E(e["ar"])}</span>' if e["ar"] else "") + f'</td><td><code>{e["id"]}</code></td></tr>\n' for e in g) + "</table>\n")
    return o


HOW = '<p>Copy an ID into <code>icon_custom_emoji_id</code> for a button, or into <code>&lt;tg-emoji emoji-id="ID"&gt;</code> for a message. The number in each table is the number on the picture above it.</p>\n'
urls = [""]
count = lambda c: sum(BY[x]["count"] for x in c["packs"])
for p in PACKS:
    c = CAT[p["category"]]
    OUT[f"packs/{p['name']}.md"] = f"# `{p['title']}`\n\n{p['count']} emoji. Style: {p['style']}. Category: {c['en']} ({c['ar']}).\n\nPack in Telegram: {p['link']}\n\n{USE}" + md(p)
    path = f"packs/{p['name']}.html"
    OUT[path] = page(path, f"{p['name']}: {p['count']} Telegram emoji IDs with pictures", f"IDs and pictures of {p['count']} Telegram premium emoji from the pack {p['name']}. Style: {p['style']}.", f"Telegram emoji pack {p['name']}",
                     f'<p>{p["count"]} emoji. Style: {E(p["style"])}. <a href="{p["link"]}">Open the pack in Telegram</a>.</p>\n{HOW}' + table(p), 1)
    urls.append(path)
for c in CATS:
    OUT[f"categories/{c['key']}.md"] = f"# {c['en']} ({c['ar']})\n\n{count(c)} Telegram premium emoji. {USE}" + "".join(md(BY[x]) for x in c["packs"])
    path = f"categories/{c['key']}.html"
    OUT[path] = page(path, f"{c['en']}: Telegram premium emoji IDs with pictures", f"{count(c)} Telegram premium emoji IDs for {c['en'].lower()} ({c['ar']}), with pictures and descriptions, for bot messages and buttons.",
                     f"{c['en']}: Telegram premium emoji IDs", f'<p>{count(c)} emoji with pictures and descriptions. <a href="../#{c["key"]}">Open this category in the gallery</a> to copy with one tap.</p>\n{HOW}' + "".join(table(BY[x]) for x in c["packs"]), 1)
    urls.append(path)
OUT["roles.html"] = page("roles.html", "Telegram emoji IDs for bot buttons: back, home, pay, settings", f"Ready Telegram premium emoji IDs for {len(roles)} common bot buttons such as back, home, settings, pay, cart and support.", "Telegram emoji IDs for bot buttons",
                         f"<p>One row for each common button, with up to 4 emoji in different styles. For a matching set, use one style for every button.</p>\n{HOW}<table><tr><th>Button</th><th>Emoji</th></tr>\n"
                         + "".join(f'<tr><td style="width:9em">{E(k)}<br><span lang="ar" dir="rtl">{r["ar"]}</span></td><td>' + "<br>".join(f'<code>{x["id"]}</code> {E(x["look"])}' for x in r["picks"]) + "</td></tr>\n" for k, r in roles.items()) + "</table>\n", 0)
urls.append("roles.html")
OUT["sitemap.xml"] = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{rel(u)}</loc></url>\n" for u in urls) + "</urlset>\n"

# ---------- keyword lists, one small file for each letter ----------
STOP = set("a an and the of on in with to for from at by is small large part style second it no my not me up".split())
kw = {}
for x in good:
    if "same_as" in x:
        continue
    for t in dict.fromkeys(words(x["look"])):
        if t not in STOP and len(t) > 1 and re.match(r"[a-z0-9]", t):
            kw.setdefault(t, []).append(x)


def pick(rows):
    o, packs, looks = [], set(), set()
    for once in (True, False):
        for x in rows:
            if x["look"] not in looks and (not once or x["pack"] not in packs):
                o.append(x), packs.add(x["pack"]), looks.add(x["look"])
    return o[:4]


letters = {}
for k in sorted(kw):
    letters.setdefault(k[0] if k[0].isalpha() else "0", []).append(k)
for l, ks in letters.items():
    OUT[f"keywords/{l}.md"] = f"# Words: {l if l != '0' else 'numbers'}\n\nUp to 4 emoji for each word. The number in brackets is how many emoji have the word.\n\n" + "".join(f"- **{k}** ({len(kw[k])}): " + "; ".join(f"`{x['id']}` {x['look']}" for x in pick(kw[k])) + "\n" for k in ks)
OUT["keywords.md"] = (f"# Words\n\n{len(kw)} English words from the emoji descriptions. Open the file of the first letter, find the word and copy an ID. For common bot buttons, [roles.md]({SITE}roles.md) is faster.\n\n"
                      + "".join(f"## [{l if l != '0' else '0-9'}]({SITE}keywords/{l}.md)\n\n{', '.join(ks)}\n\n" for l, ks in letters.items()))

# ---------- guide for AI and the marked parts of other files ----------
x0 = next(x for x in flat if x["look"] == "yellow lightning bolt")
catlines = "\n".join(f"- [{c['en']} / {c['ar']}]({SITE}categories/{c['key']}.md): {count(c)} emoji. {'; '.join(dict.fromkeys(BY[x]['style'] for x in c['packs'][:3]))}" for c in CATS)
VARS = {
    "TOTAL": f"{total:,}", "PACKS": npacks, "CATS": len(CATS), "ROLES": len(roles), "WORDS": len(kw), "SITE": SITE, "RAW": RAW, "API": API, "PICS": PICS, "REPO": REPO, "VER": VER, "DVER": hashlib.sha256(OUT["telegram_premium_emoji/emoji.tsv"].encode()).hexdigest()[:8], "CORE": re.sub(r"(?m)^export ", "", re.sub(r"(?m)^(//|/\*\*).*\n", "", (ROOT / "js/core.mjs").read_text(encoding="utf-8"))).strip(), "STYLE": re.search(r'^STYLE = "(\w+)"', (ROOT / "tools/stills.py").read_text(), re.M)[1], "CHECKED": DATA["checked"],
    "ID": x0["id"], "EMOJI": x0["emoji"], "LINE": dump(x0), "CATLINES": catlines,
    "PACKLINES": "\n".join(f"- [{p['name']}]({SITE}packs/{p['name']}.md) ({p['count']}, {p['category']}): {p['style']}" for p in PACKS),
    "CATTABLE": "".join(f"| [{c['en']}]({SITE}categories/{c['key']}.html) | {c['ar']} | {count(c)} | {'; '.join(dict.fromkeys(BY[x]['style'] for x in c['packs'][:2]))} |\n" for c in CATS).rstrip(),
    "PACKTABLE": "".join(f"| {i} | [{p['name']}](packs/{p['name']}.md) | {CAT[p['category']]['en']} | {p['style']} | {p['count']} | [open]({p['link']}) |\n" for i, p in enumerate(PACKS, 1)).rstrip(),
    "CATJSON": dump([["buttons", "أزرار البوت", "Bot buttons", [], COVER, len({p["id"] for r in roles.values() for p in r["picks"]})]] + [[c["key"], c["ar"], c["en"], c["packs"], c["cover"]] for c in CATS], separators=(",", ":")),
    "CATNAV": "".join(f'<a href="categories/{c["key"]}.html"><span class="ar">{c["ar"]}</span><span class="en">{c["en"]}</span></a>' for c in CATS),
    "LD": dump({"@context": "https://schema.org", "@type": "Dataset", "name": "Telegram Premium Emoji IDs", "description": f"{total} Telegram custom emoji IDs from {npacks} packs, each with an English description, Arabic search words, colors and a picture.",
                "url": SITE, "license": "https://opensource.org/license/mit", "isAccessibleForFree": True, "inLanguage": ["en", "ar"], "dateModified": DATA["checked"], "creator": {"@type": "Person", "name": "omarjihad", "url": "https://github.com/omarjihad"},
                "keywords": ["Telegram", "custom emoji", "premium emoji", "emoji ID", "Telegram bot", "icon_custom_emoji_id"],
                "distribution": [{"@type": "DataDownload", "encodingFormat": t, "contentUrl": RAW + f} for f, t in (("emojis.json", "application/json"), ("emojis.csv", "text/csv"), ("emojis.jsonl", "application/jsonl"))]}).replace("</", "<\\/"),
}
fill = lambda t: re.sub(r"@@([A-Z]+)@@", lambda m: str(VARS[m[1]]), t)
for src, dst in (("data/site.html", "index.html"), ("data/llms.txt", "llms.txt"), ("data/README.md", "README.md"), ("data/README.ar.md", "README.ar.md"), ("data/SKILL.md", "skills/telegram-premium-emoji/SKILL.md")):
    OUT[dst] = fill((ROOT / src).read_text(encoding="utf-8"))

# ---------- write or check ----------
known = {str(f.relative_to(ROOT)) for d in ("packs", "categories", "keywords") for f in (ROOT / d).glob("*") if f.is_file()}
extra = sorted(known - set(OUT))
stale = [f for f, t in OUT.items() if not (ROOT / f).exists() or (ROOT / f).read_text(encoding="utf-8") != t]
if "--check" in sys.argv:
    for f in stale + extra:
        print("out of date:", f)
    sys.exit(1 if stale or extra else 0)
for f in stale:
    (ROOT / f).parent.mkdir(parents=True, exist_ok=True)
    (ROOT / f).write_text(OUT[f], encoding="utf-8", newline="\n")
for f in extra:
    print("not built any more, delete it:", f)
print(f"{total} emoji, {npacks} packs, {len(roles)} roles, {len(kw)} words, {len(stale)} files written")
