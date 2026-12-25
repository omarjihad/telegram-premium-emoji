"""Find Telegram premium (custom) emoji IDs by meaning, in English or Arabic. Works offline."""
import json
import re
from dataclasses import dataclass
from functools import lru_cache
from html import escape
from pathlib import Path

__all__ = ["Emoji", "search", "get", "pick_set", "tag"]
_DIR = Path(__file__).parent
_PICS = "https://emojis-bot.omerjihad230.workers.dev/"
_NEAR = {"gold": ("gold", "yellow", "orange"), "golden": ("gold", "yellow", "orange"), "grey": ("gray",), "silver": ("gray", "white"), "violet": ("purple",), "teal": ("cyan", "green")}
_FEM = dict(zip("زرقاء زرقه حمراء حمره خضراء خضره صفراء صفره سوداء سوده بيضاء بيضه ذهبيه ورديه بنفسجيه برتقاليه متحركه".split(),
                "ازرق ازرق احمر احمر اخضر اخضر اصفر اصفر اسود اسود ابيض ابيض ذهبي وردي بنفسجي برتقالي متحرك".split()))
_STOP = set("a an the of for with and in on icon emoji sticker premium telegram-emoji ملصق ايموجي ايقونه اريد".split())


@dataclass(frozen=True)
class Emoji:
    id: str
    look: str
    ar: str
    tags: str
    emoji: str
    colors: tuple
    animated: bool
    category: str
    pack: str
    n: int
    safe: bool
    same_as: str

    @property
    def sheet(self):
        """Link to a picture with 20 numbered emoji."""
        return f"{_PICS}sheet/{self.pack}/{(self.n - 1) // 20 + 1}.jpg"

    @property
    def number(self):
        """Number of this emoji on that picture."""
        return (self.n - 1) % 20 + 1


def _norm(s):
    s = re.sub("[\u064b-\u0652\u0640]", "", str(s).lower())
    return re.sub("[أإآ]", "ا", s).replace("ى", "ي").replace("ة", "ه")


def _pad(s):
    return " " + re.sub(r"(?:[^\w+-]|_)+", " ", _norm(s)).strip() + " "


@lru_cache(None)
def _rows():
    out = []
    for line in (_DIR / "emoji.tsv").read_text(encoding="utf-8").splitlines():
        i, look, ar, tags, emoji, colors, anim, cat, pack, n, safe, same = line.split("\t")
        e = Emoji(i, look, ar, tags, emoji, tuple(colors.split()), anim == "1", cat, pack, int(n), safe != "0", same)
        out.append((e, _pad(look.split(" with ")[0]), _pad(look), _pad(ar), _pad(tags), _pad(" ".join((*e.colors, "animated moving متحرك" if e.animated else "still static ثابت", cat, pack.replace("_", " "))))))
    return out


@lru_cache(None)
def _roles():
    return json.loads((_DIR / "roles.json").read_text(encoding="utf-8"))


def _grade(row, forms):
    _, head, look, ar, tags, rest = row
    best = 0
    for f in forms:
        w, s = f" {f} ", f" {f}s "
        if w in head or s in head:
            return 5
        if w in look or s in look:
            best = max(best, 3)
        elif w in ar:
            best = max(best, 4)
        elif w in tags:
            best = max(best, 2)
        elif w in rest:
            best = max(best, 1)
        elif len(f) > 2 and (" " + f in look or " " + f in ar):
            best = max(best, 0.8)
    return best


def _forms(w):
    o, x = [w], re.sub("^(ال|لل|بال)(?=.{2})", "", w)
    if x != w:
        o.append(x)
    if x in _FEM:
        o.append(_FEM[x])
    if re.search("^.{3,}ات$", x):
        o += [x[:-2], x[:-2] + "ه"]
    if re.fullmatch("[a-z]{4,}s", w):
        o.append(w[:-1])
    return o + {"gold": ["golden"], "grey": ["gray"], "gray": ["grey"]}.get(w, [])


def search(query="", *, color=None, animated=None, category=None, pack=None, limit=10, unsafe=False):
    """Return the emoji that fit best. The query can be English or Arabic."""
    colors = _NEAR.get(_norm(color), (_norm(color),)) if color else None
    words = _pad(query).split()
    words = [_forms(w) for w in ([w for w in words if w not in _STOP or (w == "a" and {"letter", "حرف"} & set(words))] or words)]
    hits = []
    for row in _rows():
        e = row[0]
        if (not unsafe and not e.safe) or (colors and not set(colors) & set(e.colors)) or (animated is not None and e.animated != animated) or (category and e.category != category) or (pack and e.pack != pack):
            continue
        g = [x for x in (_grade(row, w) for w in words) if x]
        if g or not words:
            hits.append((len(g), sum(g) - len(e.look) / 100, e))
    most = max((h[0] for h in hits), default=0)
    seen, out = set(), []
    for _, _, e in sorted((h for h in hits if h[0] == most), key=lambda h: -h[1]):
        same = e.same_as or e.id
        if same in seen or e.look in seen:
            continue
        seen |= {same, e.look}
        out.append(e)
        if len(out) >= limit:
            break
    return out


def get(emoji_id):
    """Return the emoji with this ID, or None."""
    return next((r[0] for r in _rows() if r[0].id == str(emoji_id)), None)


def pick_set(buttons, pack=None):
    """Return {button: Emoji or None}, taking every emoji from one pack where possible."""
    roles = _roles()

    def key(n):
        k = re.sub(r"\s+", "-", _norm(n).strip())
        return k if k in roles else next((r for r, v in roles.items() if _norm(v["ar"]) == _norm(n).strip()), None)

    def find(n, p):
        k = key(n)
        x = next((q for q in roles[k]["picks"] if q["pack"] == p), None) if k else None
        return get(x["id"]) if x else next(iter(search(k.replace("-", " ") if k else n, pack=p, limit=1)), None)

    packs = [pack] if pack else ["GiftNews_icons", "NewsEmoji", "IconsInTg", "business_emojis"]
    best = max(packs, key=lambda p: sum(find(n, p) is not None for n in buttons))
    return {n: find(n, best) or (get(roles[key(n)]["picks"][0]["id"]) if key(n) else next(iter(search(n, limit=1)), None)) for n in buttons}


def tag(e):
    """HTML for a message with parse_mode="HTML"."""
    return f'<tg-emoji emoji-id="{e.id}">{escape(e.emoji)}</tg-emoji>'
