"""Command line: python -m telegram_premium_emoji search crown --color gold --json"""
import argparse
import json
import sys
from dataclasses import asdict

from . import get, pick_set, search, tag


def show(rows, as_json):
    if as_json:
        print(json.dumps([{**asdict(e), "sheet": e.sheet, "number": e.number} for e in rows], ensure_ascii=False, indent=1))
    else:
        for e in rows:
            print(e.id, e.emoji, e.look, "animated" if e.animated else "still", e.pack, sep="\t")


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    a = argparse.ArgumentParser(prog="telegram-premium-emoji", description="Find Telegram premium emoji IDs.")
    s = a.add_subparsers(dest="cmd", required=True)
    p = s.add_parser("search", help="find emoji by meaning, in English or Arabic")
    p.add_argument("words", nargs="+")
    p.add_argument("--color")
    p.add_argument("--pack")
    p.add_argument("--category")
    p.add_argument("--animated", action="store_true", default=None)
    p.add_argument("--still", dest="animated", action="store_false")
    p.add_argument("--limit", type=int, default=10)
    p.add_argument("--json", action="store_true")
    p = s.add_parser("set", help="one emoji for each button, in one style")
    p.add_argument("buttons", nargs="+")
    p.add_argument("--pack")
    p = s.add_parser("get", help="show one ID")
    p.add_argument("id")
    p.add_argument("--json", action="store_true")
    o = a.parse_args(argv)
    if o.cmd == "set":
        for name, e in pick_set(o.buttons, o.pack).items():
            print(name, e.id if e else "-", e.look if e else "nothing fits", e.pack if e else "", sep="\t")
        return 0
    if o.cmd == "get":
        e = get(o.id)
        if not e:
            print("This ID is not in the list.", file=sys.stderr)
            return 1
        show([e], o.json)
        if not o.json:
            print(tag(e))
        return 0
    rows = search(" ".join(o.words), color=o.color, animated=o.animated, category=o.category, pack=o.pack, limit=o.limit)
    show(rows, o.json)
    if not rows:
        print("Nothing fits. Try another word.", file=sys.stderr)
    return 0 if rows else 1


if __name__ == "__main__":
    sys.exit(main())
