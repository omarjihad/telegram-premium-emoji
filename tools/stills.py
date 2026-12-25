"""Draw the still pictures of the website and store them next to the bot (not in this repository).

Each file holds up to 20 WebP pictures: one part of a pack.
The page's own drawing code is used, so a still looks the same as the animated emoji.
Only parts whose emoji changed are drawn again. Runs in .github/workflows/stills.yml, which
proves with a GitHub token that it is this repository. No secret is needed.
"""
import base64, functools, hashlib, http.server, json, os, sys, threading, time, urllib.request
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
PICS = os.environ.get("PICS", "https://emojis-bot.omerjihad230.workers.dev/")
STYLE = "1"  # change it to draw everything again
AGENT = {"user-agent": "telegram-premium-emoji stills"}
DRAW = """async ([k, ids]) => {
  await full(k);
  const c = cv(184), x = c.getContext('2d'), out = [];
  for (const id of ids) {
    const a = id && await still(id);
    if (!a) { out.push(null); continue; }
    const i = new Image(); i.src = a.u; await i.decode();
    x.clearRect(0, 0, 184, 184); x.drawImage(i, 0, 0);
    out.push([c.toDataURL('image/webp', .85), a.lt]);
  }
  for (const i of ids) { pic.delete(i); art.delete(i); mini.delete(i); }
  fulls.delete(k);
  return out;
}"""


def pack(pics):
    """20 little-endian numbers, then the WebP pictures. A number is the size; bit 31 = dark, bit 30 = no picture."""
    pics += [None] * (20 - len(pics))
    pics = [p and (base64.b64decode(p[0].split(",")[1]), p[1]) for p in pics]
    return b"".join((len(p[0]) | p[1] << 31 if p else 1 << 30).to_bytes(4, "little") for p in pics) + b"".join(p[0] for p in pics if p)


class Token:
    text, until = "", 0

    def __call__(self):
        url = os.environ.get("ACTIONS_ID_TOKEN_REQUEST_URL")
        if url and time.time() > self.until:
            q = urllib.request.Request(url + "&audience=emoji-stills", headers={"authorization": "bearer " + os.environ["ACTIONS_ID_TOKEN_REQUEST_TOKEN"]})
            self.text, self.until = json.load(urllib.request.urlopen(q, timeout=30))["value"], time.time() + 180
        return self.text


token = Token()


def put(path, body):
    for wait in (2, 8, 20, 0):
        try:
            q = urllib.request.Request(PICS + "st/" + path, body, {**AGENT, "authorization": "Bearer " + token()}, method="PUT")
            return urllib.request.urlopen(q, timeout=60).read()
        except Exception as e:
            if not wait or getattr(e, "code", 0) == 403:
                raise
            time.sleep(wait)


def main():
    packs = json.loads((ROOT / "tools/ids.json").read_text())["packs"]
    parts = {f"{p}/{n // 20}": v[n:n + 20] for p, v in packs.items() for n in range(0, len(v), 20)}
    parts = dict(sorted(parts.items(), key=lambda x: x[0][:2] != "c/"))
    sums = {k: hashlib.sha256((STYLE + ",".join(i or "" for i in v)).encode()).hexdigest()[:8] for k, v in parts.items()}
    try:
        meta = json.load(urllib.request.urlopen(urllib.request.Request(PICS + "st/meta?t=%d" % time.time(), headers=AGENT), timeout=30))
    except urllib.error.HTTPError as e:
        if e.code != 404:
            raise
        meta = {}
    done = {k: h for k, h in meta.get("done", {}).items() if sums.get(k) == h}
    todo, bad = [k for k in parts if k not in done], []
    print(len(todo), "of", len(parts), "parts to draw", flush=True)

    def save():
        put("meta", json.dumps({"done": done}, separators=(",", ":")).encode())

    quiet = type("H", (http.server.SimpleHTTPRequestHandler,), {"log_message": lambda *a: None})
    web = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(quiet, directory=str(ROOT)))
    threading.Thread(target=web.serve_forever, daemon=True).start()
    with sync_playwright() as pw:
        page = pw.chromium.launch(channel=os.environ.get("BROWSER") or None).new_page()
        if "PICS" in os.environ:
            page.route("https://emojis-bot.omerjihad230.workers.dev/**", lambda r: r.fulfill(response=r.fetch(url=PICS + r.request.url.split("/", 3)[3])))
        page.goto(f"http://127.0.0.1:{web.server_port}/index.html")
        page.wait_for_selector(".cat", timeout=180000)
        size = 0
        for at, k in enumerate(todo, 1):
            t = time.time()
            try:
                r = page.evaluate(DRAW, [k, parts[k]])
                b = pack(r)
                put(k, b)
            except Exception as e:
                bad.append(k)
                print(k, "failed:", str(e)[:200], flush=True)
                time.sleep(5)
                continue
            blank = [i for i, x in zip(parts[k], r) if i and not x]
            done[k], size = sums[k], size + len(b)
            print(f"{at}/{len(todo)} {k} {len(b) // 1000} kB {time.time() - t:.1f} s", *(["blank:"] + blank if blank else []), flush=True)
            if at % 25 == 0:
                save()
    if todo:
        save()
    print(len(todo) - len(bad), "drawn,", len(bad), "failed,", size // 1000, "kB in all")
    sys.exit(bool(bad))


if __name__ == "__main__":
    main()
