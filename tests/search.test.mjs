import test from "node:test";
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { readFileSync } from "node:fs";
import { search, get, pickSet, tag, button } from "../js/index.mjs";
import { parse, search as find } from "../js/core.mjs";
import worker from "../worker/index.js";

const root = new URL("..", import.meta.url), read = f => readFileSync(new URL(f, root), "utf8"), queries = JSON.parse(read("tests/queries.json"));

test("search finds what was asked", () => {
  for (const [q, want] of Object.entries(queries)) {
    const got = search(q, { limit: 3 }).map(e => e.look);
    assert.ok(got.length && got.every(x => new RegExp(want, "i").test(x)), `${q}: ${got}`);
  }
});

test("Python and JavaScript give the same answers", { skip: !process.env.CI && !process.env.PYTHON }, () => {
  const code = "import json,sys;sys.path.insert(0,'.');import telegram_premium_emoji as t;print(json.dumps({q:[e.id for e in t.search(q,limit=5)] for q in json.load(open('tests/queries.json',encoding='utf-8'))}))";
  const py = JSON.parse(execFileSync(process.env.PYTHON || "python3", ["-c", code], { cwd: root, encoding: "utf8" }));
  for (const q in queries) assert.deepEqual(search(q, { limit: 5 }).map(e => e.id), py[q], q);
});

test("ready search text gives the same answers", () => {
  const rows = parse(read("telegram_premium_emoji/emoji.tsv"), read("telegram_premium_emoji/search.tsv"));
  for (const q in queries) assert.deepEqual(find(rows, q, { limit: 5 }).map(e => e.id), search(q, { limit: 5 }).map(e => e.id), q);
});

test("helpers", () => {
  const e = search("gold crown")[0];
  assert.equal(get(e.id), e);
  assert.ok(tag(e).includes(`emoji-id="${e.id}"`));
  assert.equal(button(e, "Top", { callback_data: "top" }).icon_custom_emoji_id, e.id);
  const s = pickSet(["back", "home", "pay", "settings"]);
  assert.ok(s.items.every(i => i.emoji));
});

globalThis.fetch = async u => new Response(read(String(u).split("/main/")[1]));
const env = { PICS: { fetch: async () => new Response(new Uint8Array([255, 216, 255])) } };
const get_ = p => worker.fetch(new Request("https://x.test" + p), env);
const post = async m => { const r = await worker.fetch(new Request("https://x.test/mcp", { method: "POST", body: JSON.stringify(m) }), env); return [r.status, r.status === 202 ? null : await r.json()]; };

test("API", async () => {
  const r = await (await get_("/search?q=" + encodeURIComponent("تاج") + "&limit=2&animated=true")).json();
  assert.equal(r.count, 2); assert.ok(r.results.every(e => e.animated && typeof e.id === "string"));
  assert.equal((await get_("/search")).status, 400); assert.equal((await get_("/emoji/1")).status, 404); assert.equal((await get_("/nope")).status, 404);
  assert.equal((await (await get_("/emoji/" + r.results[0].id)).json()).id, r.results[0].id);
  assert.equal((await (await get_("/set?roles=back,home")).json()).items.length, 2);
  assert.equal((await (await get_("/packs")).json()).packs.length, 37); assert.equal((await get_("/openapi.json")).status, 200);
});

test("MCP", async () => {
  const [, i] = await post({ jsonrpc: "2.0", id: 1, method: "initialize", params: { protocolVersion: "2025-06-18", capabilities: {}, clientInfo: { name: "t", version: "1" } } });
  assert.equal(i.result.protocolVersion, "2025-06-18");
  assert.equal((await post({ jsonrpc: "2.0", method: "notifications/initialized" }))[0], 202);
  const [, l] = await post({ jsonrpc: "2.0", id: 2, method: "tools/list" });
  assert.deepEqual(l.result.tools.map(t => t.name), ["search_emoji", "pick_set", "get_emoji", "preview"]);
  const [, s] = await post({ jsonrpc: "2.0", id: 3, method: "tools/call", params: { name: "search_emoji", arguments: { query: "gold crown", limit: 3 } } });
  assert.equal(s.result.structuredContent.count, 3);
  const [, p] = await post({ jsonrpc: "2.0", id: 4, method: "tools/call", params: { name: "preview", arguments: { id: s.result.structuredContent.results[0].id } } });
  assert.equal(p.result.content[0].type, "image");
  const [, b] = await post({ jsonrpc: "2.0", id: 5, method: "tools/call", params: { name: "get_emoji", arguments: { id: "1" } } });
  assert.equal(b.result.isError, true);
  const [c, v] = await post({ jsonrpc: "2.0", id: 6, method: "tools/list", params: { _meta: { "io.modelcontextprotocol/protocolVersion": "1900-01-01" } } });
  assert.equal(c, 400); assert.equal(v.error.code, -32022);
  const [, d] = await post({ jsonrpc: "2.0", id: 7, method: "server/discover", params: {} });
  assert.ok(d.result.supportedVersions.includes("2026-07-28"));
  assert.equal((await get_("/mcp")).status, 405);
});
