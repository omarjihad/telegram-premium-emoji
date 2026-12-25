#!/usr/bin/env python3
"""Ask the picture service for every emoji and list the ones Telegram no longer returns. No token needed."""
import json
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://emojis-bot.omerjihad230.workers.dev/pv/"
ids = json.loads((ROOT / "tools/ids.json").read_text(encoding="utf-8"))
gone, failed = [], []
for pack, row in ids["packs"].items():
    for c in range(-(-len(row) // 20)):
        want = [i for i in row[c * 20 : c * 20 + 20] if i]
        if not want:
            continue
        for wait in (3, 15, 0):
            try:
                req = urllib.request.Request(f"{API}{pack}/{c}", headers={"User-Agent": "telegram-premium-emoji check"})
                with urllib.request.urlopen(req, timeout=60) as r:
                    have = json.load(r)
                gone += [f"{i} {pack}" for i in want if not have.get(i)]
                break
            except Exception as e:  # network trouble is reported apart from missing emoji
                err = e
                time.sleep(wait)
        else:
            failed.append(f"{pack}/{c}: {err}")
        time.sleep(0.3)
print(f"{len(gone)} emoji not found, {len(failed)} groups could not be checked")
print("\n".join(gone + failed))
sys.exit(1 if gone or len(failed) > 10 else 0)
