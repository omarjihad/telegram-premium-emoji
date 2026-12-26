#!/usr/bin/env node
// Try the live search API and MCP server.
import assert from "node:assert/strict";

const API = process.env.API || "https://telegram-emoji.omerjihad230.workers.dev";
const AGENT = "telegram-premium-emoji check"; // left out of the public counts
const get = async p => { const r = await fetch(API + p, { headers: { "user-agent": AGENT } }); assert.equal(r.status, 200, p); return r.json(); };
const mcp = async (method, params, id = 1) => {
  const r = await fetch(API + "/mcp", { method: "POST", headers: { "user-agent": AGENT, "content-type": "application/json", accept: "application/json, text/event-stream" }, body: JSON.stringify({ jsonrpc: "2.0", ...(id ? { id } : {}), method, params }) });
  return r.status === 202 ? null : r.json();
};

const s = await get("/search?q=" + encodeURIComponent("تاج ذهبي"));
assert.ok(s.count && /crown/.test(s.results[0].look));
assert.equal((await get("/set?roles=back,home,pay")).items.length, 3);
assert.equal((await get("/emoji/" + s.results[0].id)).id, s.results[0].id);
const i = await mcp("initialize", { protocolVersion: "2025-11-25", capabilities: {}, clientInfo: { name: "check", version: "1" } });
assert.equal(i.result.serverInfo.name, "telegram-premium-emoji");
assert.equal(await mcp("notifications/initialized", undefined, null), null);
assert.equal((await mcp("tools/list")).result.tools.length, 4);
const f = await mcp("tools/call", { name: "search_emoji", arguments: { query: "gold crown", limit: 2 } });
assert.equal(f.result.structuredContent.count, 2);
let p; for (let n = 0; n < 4 && p?.result.content[0].type !== "image"; n++) { if (n) await new Promise(r => setTimeout(r, 10000)); p = await mcp("tools/call", { name: "preview", arguments: { id: f.result.structuredContent.results[0].id } }); }
assert.equal(p.result.content[0].type, "image");
assert.ok(p.result.content[0].data.length > 5000);
console.log("The API and the MCP server work.");
