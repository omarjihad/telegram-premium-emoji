"""Checks of the data, the generated files and the search. Run: python -m unittest discover tests"""
import csv
import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import telegram_premium_emoji as tpe  # noqa: E402

DATA = json.loads((ROOT / "emojis.json").read_text(encoding="utf-8"))
SCHEMA = json.loads((ROOT / "data/schema.json").read_text(encoding="utf-8"))
ALL = [(p, e) for p in DATA["packs"] for e in p["emojis"]]
IDS = [e["id"] for _, e in ALL]


class Data(unittest.TestCase):
    def test_generated_files_are_current(self):
        r = subprocess.run([sys.executable, str(ROOT / "tools/build.py"), "--check"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, "Run python tools/build.py\n" + r.stdout + r.stderr)

    def test_ids(self):
        self.assertEqual(len(IDS), len(set(IDS)))
        for i in IDS:
            self.assertIsInstance(i, str)
            self.assertRegex(i, r"^\d{16,20}$")

    def test_counts(self):
        self.assertEqual(DATA["total"], len(IDS))
        for p in DATA["packs"]:
            self.assertEqual(p["count"], len(p["emojis"]), p["name"])
            self.assertEqual(p["link"], "https://t.me/addemoji/" + p["name"])

    def test_fields(self):
        spec = SCHEMA["properties"]["packs"]["items"]["properties"]["emojis"]["items"]
        colors = set(spec["properties"]["colors"]["items"]["enum"])
        for p, e in ALL:
            self.assertLessEqual(set(spec["required"]), set(e), e["id"])
            self.assertLessEqual(set(e), set(spec["properties"]), e["id"])
            self.assertLessEqual(set(e["colors"]), colors, e["id"])
            self.assertTrue(e["look"].strip() and e["emoji"].strip(), e["id"])
            self.assertIsInstance(e["animated"], bool)
            for k in ("look", "ar", "tags", "emoji"):
                self.assertNotRegex(e[k], r"[\t\n]", e["id"])
        for p in DATA["packs"]:
            n = [e["n"] for e in p["emojis"]]
            self.assertEqual(n, sorted(set(n)), p["name"])

    def test_same_as(self):
        for _, e in ALL:
            if "same_as" in e:
                self.assertIn(e["same_as"], set(IDS))
                self.assertNotEqual(e["same_as"], e["id"])

    def test_every_pack_has_a_category(self):
        cats = json.loads((ROOT / "data/categories.json").read_text(encoding="utf-8"))
        self.assertEqual(sorted(p["name"] for p in DATA["packs"]), sorted(x for c in cats for x in c["packs"]))
        for p in DATA["packs"]:
            self.assertIn(p["name"], next(c for c in cats if c["key"] == p["category"])["packs"])
        for c in cats:
            self.assertIn(c["cover"], IDS)

    def test_copies_agree(self):
        lines = [json.loads(x) for x in (ROOT / "emojis.jsonl").read_text(encoding="utf-8").splitlines()]
        with open(ROOT / "emojis.csv", encoding="utf-8", newline="") as f:
            table = list(csv.DictReader(f))
        self.assertEqual([x["id"] for x in lines], IDS)
        self.assertEqual([x["id"] for x in table], IDS)
        self.assertEqual([x["look"] for x in table], [e["look"] for _, e in ALL])

    def test_examples_use_real_ids(self):
        for f in [*(ROOT / "examples").glob("*_bot.*"), ROOT / "README.md", ROOT / "README.ar.md", ROOT / "llms.txt", ROOT / "CONTRIBUTING.md"]:
            for i in re.findall(r"\b\d{19}\b", f.read_text(encoding="utf-8")):
                self.assertIn(i, IDS, f.name)

    def test_no_token(self):
        for f in ROOT.rglob("*"):
            if f.is_file() and ".git" not in f.parts and f.suffix in {".py", ".js", ".mjs", ".md", ".json", ".jsonc", ".html", ".txt", ".yml", ".toml"}:
                self.assertNotRegex(f.read_text(encoding="utf-8"), r"\b\d{8,10}:[A-Za-z0-9_-]{35}\b", f.name)


class Search(unittest.TestCase):
    def test_queries(self):
        for q, want in json.loads((ROOT / "tests/queries.json").read_text(encoding="utf-8")).items():
            with self.subTest(q):
                got = [e.look for e in tpe.search(q, limit=3)]
                self.assertTrue(got)
                self.assertTrue(all(re.search(want, x, re.I) for x in got), got)

    def test_filters(self):
        self.assertTrue(all(e.animated for e in tpe.search("star", animated=True)))
        self.assertTrue(all("blue" in e.colors for e in tpe.search("heart", color="blue")))
        self.assertTrue(all(e.pack == "NewsEmoji" for e in tpe.search("arrow", pack="NewsEmoji")))
        self.assertTrue(all(e.safe for e in tpe.search("photo", limit=100)))
        self.assertEqual(tpe.search("qqqqzz"), [])

    def test_tools(self):
        e = tpe.get(IDS[2])
        self.assertIn(f'emoji-id="{IDS[2]}"', tpe.tag(e))
        s = tpe.pick_set(["back", "home", "الإعدادات"])
        self.assertTrue(all(s.values()))


if __name__ == "__main__":
    unittest.main()
