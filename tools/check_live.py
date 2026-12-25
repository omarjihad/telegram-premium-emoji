#!/usr/bin/env python3
"""Ask the picture service for every emoji and list the ones Telegram no longer returns. No token needed."""
import json
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://emojis-bot.omerjihad230.workers.dev/live/"
ids = json.loads((ROOT / "tools/ids.json").read_text(encoding="utf-8"))
total = sum(1 for p, row in ids["packs"].items() if p != "c" for i in row if i)
gone, failed = [], []
for part in range(-(-total // 200)):  # 200 emoji in one question to Telegram
    for wait in (5, 30, 0):
        try:
            req = urllib.request.Request(f"{API}{part}", headers={"User-Agent": "telegram-premium-emoji check"})
            with urllib.request.urlopen(req, timeout=60) as r:
                gone += json.load(r)["missing"]
            break
        except Exception as e:  # network trouble is reported apart from missing emoji
            err = e
            time.sleep(wait)
    else:
        failed.append(f"part {part}: {err}")
    time.sleep(2)
print(f"{total} emoji checked, {len(gone)} not found, {len(failed)} parts failed")
print("\n".join(gone + failed))
sys.exit(1 if gone or failed else 0)
