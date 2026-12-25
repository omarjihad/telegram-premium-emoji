// Search API and MCP server for telegram-premium-emoji. Read only, no token, no user data.
// The PICS binding is the service that serves the numbered pictures.
import { parse, search, pickSet, tag } from "../js/core.mjs";

const SITE = "https://omarjihad.github.io/telegram-premium-emoji/";
const SOURCES = ["https://raw.githubusercontent.com/omarjihad/telegram-premium-emoji/main/", "https://cdn.jsdelivr.net/gh/omarjihad/telegram-premium-emoji@main/"];
const VERSIONS = ["2026-07-28", "2025-11-25", "2025-06-18", "2025-03-26"];
const INFO = { name: "telegram-premium-emoji", title: "Telegram Premium Emoji", version: "1.0.0", websiteUrl: SITE };
const NOTE = "Use only IDs returned by these tools. Keep IDs as strings. The bot's owner needs Telegram Premium for private chats, groups and supergroups; channels need a username bought on Fragment.";
const CORS = { "access-control-allow-origin": "*", "access-control-allow-methods": "GET, POST, OPTIONS", "access-control-allow-headers": "*", "access-control-expose-headers": "*", "x-content-type-options": "nosniff" };

let cache = null, until = 0;
async function data() {
  if (cache && Date.now() < until) return cache;
  for (const s of SOURCES) try {
    const [t, r, c] = await Promise.all(["emoji.tsv", "roles.json", "search.tsv"].map(f => fetch(s + "telegram_premium_emoji/" + f, { cf: { cacheTtl: 3600 } })));
    if (!t.ok || !r.ok || !c.ok) continue;
    cache = { rows: parse(await t.text(), await c.text()), roles: await r.json() }; until = Date.now() + 3600e3;
    return cache;
  } catch {}
  if (cache) return cache;
  throw new Error("The emoji list could not be loaded. Try again in a minute.");
}

const view = e => ({ id: e.id, emoji: e.emoji, look: e.look, colors: e.colors, animated: e.animated, pack: e.pack, category: e.category, sheet: e.sheet, number: e.number, html: tag(e), ...(e.safe ? {} : { safe: false }) });
const bool = v => v === undefined || v === null || v === "" ? undefined : v === true || v === "true" || v === "1";
const cap = v => Math.min(Math.max(Number.parseInt(v) || 5, 1), 20);
const text = v => v === undefined || v === null ? undefined : String(v).slice(0, 200) || undefined;
const options = a => ({ color: text(a.color), animated: bool(a.animated), category: text(a.category), pack: text(a.pack), limit: cap(a.limit) });

async function find(a) {
  const { rows } = await data(), q = text(a.query ?? a.q) || "";
  const results = search(rows, q, options(a)).map(view);
  return { query: q, count: results.length, results, ...(results.length ? {} : { hint: "Nothing fits. Try a simpler word, or remove the color, animated or pack filter." }) };
}
async function set(a) {
  const { rows, roles } = await data(), names = (Array.isArray(a.buttons) ? a.buttons : String(a.buttons || "").split(",")).slice(0, 30).map(x => text(x) || "");
  const r = pickSet(rows, roles, names, text(a.pack));
  return { pack: r.pack, items: r.items.map(i => ({ button: i.button, same_pack: i.same_pack, emoji: i.emoji && view(i.emoji) })) };
}
async function one(id) { const e = (await data()).rows.find(e => e.id === String(id)); return e ? { ...view(e), ar: e.ar, tags: e.tags, telegram: "https://t.me/addemoji/" + e.pack } : null; }
async function packs() {
  const m = new Map();
  for (const e of (await data()).rows) { const p = m.get(e.pack) || { pack: e.pack, category: e.category, count: 0, telegram: "https://t.me/addemoji/" + e.pack, page: `${SITE}packs/${e.pack}.html` }; p.count++; m.set(e.pack, p); }
  return { packs: [...m.values()] };
}

const filters = {
  color: { type: "string", description: "Main color: red, orange, yellow, green, cyan, blue, purple, pink, brown, white, gray, black, gold" },
  animated: { type: "boolean", description: "true for emoji that move, false for still ones. Leave out for both" },
  pack: { type: "string", description: "Only this pack. Use it to make icons match" },
  category: { type: "string", description: "gifts, business, games, payment, crypto, stars, verified, birthday, faces, frogs, dark, news, letters, names, icons, decor, mono, logos, loading or mix" },
  limit: { type: "integer", minimum: 1, maximum: 20, description: "How many results, 5 if left out" },
};
const hints = { readOnlyHint: true, destructiveHint: false, idempotentHint: true, openWorldHint: false };
const TOOLS = [
  { name: "search_emoji", title: "Search Telegram emoji", description: "Find Telegram premium (custom) emoji IDs by meaning, brand or color, in English or Arabic. Use whenever you write a Telegram bot message or button that needs an icon. Never invent emoji IDs.",
    inputSchema: { type: "object", properties: { query: { type: "string", description: "What the picture shows, such as \"gold crown\", \"paypal\" or \"تاج ذهبي\"" }, ...filters }, required: ["query"] }, annotations: hints },
  { name: "pick_set", title: "Pick matching button icons", description: "Get one Telegram premium emoji for each bot button, in one matching style. Give the names of the buttons, such as back, home, pay, cart, settings, support.",
    inputSchema: { type: "object", properties: { buttons: { type: "array", items: { type: "string" }, minItems: 1, maxItems: 30, description: "Button names or meanings, in English or Arabic" }, pack: filters.pack }, required: ["buttons"] }, annotations: hints },
  { name: "get_emoji", title: "Look up an emoji ID", description: "Show what a Telegram custom emoji ID looks like, and its pack. Use it to check an ID before you put it in code.",
    inputSchema: { type: "object", properties: { id: { type: "string", description: "The custom emoji ID, as a string" } }, required: ["id"] }, annotations: hints },
  { name: "preview", title: "See the pictures", description: "Return the numbered picture that shows an emoji, so you can look at it before you choose.",
    inputSchema: { type: "object", properties: { id: { type: "string", description: "The custom emoji ID, as a string" } }, required: ["id"] }, annotations: hints },
];

async function call(name, a, env) {
  const ok = o => ({ content: [{ type: "text", text: JSON.stringify(o) }], structuredContent: o }), bad = t => ({ content: [{ type: "text", text: t }], isError: true });
  if (name === "search_emoji") return text(a.query) ? ok(await find(a)) : bad("Give a query, such as \"gold crown\".");
  if (name === "pick_set") return Array.isArray(a.buttons) && a.buttons.length ? ok(await set(a)) : bad("Give a list of button names in buttons.");
  if (name === "get_emoji") { const e = await one(a.id); return e ? ok(e) : bad("This ID is not in the list. Use search_emoji to find one."); }
  if (name === "preview") {
    const e = await one(a.id); if (!e) return bad("This ID is not in the list. Use search_emoji to find one.");
    const r = env.PICS && await env.PICS.fetch(e.sheet).catch(() => null), say = { type: "text", text: `Emoji ${e.id} is number ${e.number} on this picture: ${e.look}. Link: ${e.sheet}` };
    if (!r?.ok) return { content: [say] };
    const d = new Uint8Array(await r.arrayBuffer()); let x = ""; for (let i = 0; i < d.length; i += 8000) x += String.fromCharCode(...d.subarray(i, i + 8000));
    return { content: [{ type: "image", data: btoa(x), mimeType: "image/jpeg" }, say] };
  }
  return null;
}

async function rpc(m, env) {
  const fail = (code, message, more) => ({ jsonrpc: "2.0", id: m?.id ?? null, error: { code, message, ...(more ? { data: more } : {}) } });
  if (!m || m.jsonrpc !== "2.0" || typeof m.method !== "string") return fail(-32600, "Invalid request");
  if (m.id === undefined) return null;
  const p = m.params || {}, want = p._meta?.["io.modelcontextprotocol/protocolVersion"], done = r => ({ jsonrpc: "2.0", id: m.id, result: { resultType: "complete", ...r } }), keep = { ttlMs: 3600000, cacheScope: "public" };
  if (want && !VERSIONS.includes(want)) return fail(-32022, "Unsupported protocol version", { supported: VERSIONS, requested: want });
  switch (m.method) {
    case "initialize": return { jsonrpc: "2.0", id: m.id, result: { protocolVersion: VERSIONS.slice(1).includes(p.protocolVersion) ? p.protocolVersion : VERSIONS[1], capabilities: { tools: {} }, serverInfo: INFO, instructions: NOTE } };
    case "server/discover": return done({ supportedVersions: VERSIONS, capabilities: { tools: {} }, instructions: NOTE, _meta: { "io.modelcontextprotocol/serverInfo": INFO }, ...keep });
    case "ping": return done({});
    case "tools/list": return done({ tools: TOOLS, ...keep });
    case "tools/call": try { const r = await call(p.name, p.arguments || {}, env); return r ? done(r) : fail(-32602, "Unknown tool"); } catch (e) { return done({ content: [{ type: "text", text: e.message }], isError: true }); }
  }
  return fail(-32601, "Method not found");
}

const q = (name, schema, description) => ({ name, in: "query", schema, description });
const OPENAPI = u => ({
  openapi: "3.1.0", info: { title: INFO.title, version: INFO.version, description: "Find Telegram premium (custom) emoji IDs by meaning, in English or Arabic. Free, no key." }, servers: [{ url: u }],
  paths: {
    "/search": { get: { operationId: "searchEmoji", summary: "Search by meaning", parameters: [{ ...q("q", { type: "string" }, "What the picture shows"), required: true }, ...Object.entries(filters).map(([k, { description, ...s }]) => q(k, s, description))], responses: { 200: { description: "Best matches first" } } } },
    "/set": { get: { operationId: "pickSet", summary: "One matching emoji for each button", parameters: [{ ...q("roles", { type: "string" }, "Button names separated by commas"), required: true }, q("pack", { type: "string" }, filters.pack.description)], responses: { 200: { description: "One item for each button" } } } },
    "/emoji/{id}": { get: { operationId: "getEmoji", summary: "One emoji", parameters: [{ name: "id", in: "path", required: true, schema: { type: "string" } }], responses: { 200: { description: "The emoji" }, 404: { description: "Not in the list" } } } },
    "/packs": { get: { operationId: "listPacks", summary: "All packs", responses: { 200: { description: "Packs with their counts" } } } },
  },
});

export default {
  async fetch(req, env) {
    const u = new URL(req.url), path = u.pathname.replace(/\/+$/, "") || "/";
    const json = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { ...CORS, "content-type": "application/json; charset=utf-8", "cache-control": status === 200 && req.method !== "POST" ? "public, max-age=3600" : "no-store" } });
    if (req.method === "OPTIONS") return new Response(null, { status: 204, headers: CORS });
    try {
      if (path === "/mcp") {
        if (req.method !== "POST") return new Response(null, { status: 405, headers: { ...CORS, allow: "POST" } });
        const body = await req.text(); let m; if (body.length > 65536) return json({ jsonrpc: "2.0", id: null, error: { code: -32600, message: "Request too large" } }, 413);
        try { m = JSON.parse(body); } catch { return json({ jsonrpc: "2.0", id: null, error: { code: -32700, message: "Parse error" } }, 400); }
        const out = Array.isArray(m) ? (await Promise.all(m.slice(0, 20).map(x => rpc(x, env)))).filter(Boolean) : await rpc(m, env);
        if (!out || (Array.isArray(out) && !out.length)) return new Response(null, { status: 202, headers: CORS });
        return json(out, out.error?.code === -32022 || out.error?.code === -32600 ? 400 : 200);
      }
      if (req.method !== "GET" && req.method !== "HEAD") return json({ error: "Use GET" }, 405);
      const a = Object.fromEntries(u.searchParams);
      if (path === "/search") return a.q ? json(await find(a)) : json({ error: "Add ?q= with a word, such as /search?q=gold+crown" }, 400);
      if (path === "/set") return a.roles || a.buttons ? json(await set({ ...a, buttons: a.roles || a.buttons })) : json({ error: "Add ?roles= with button names, such as /set?roles=back,home,pay" }, 400);
      if (path.startsWith("/emoji/")) { const e = await one(path.slice(7)); return e ? json(e) : json({ error: "This ID is not in the list" }, 404); }
      if (path === "/packs") return json(await packs());
      if (path === "/openapi.json") return json(OPENAPI(u.origin));
      if (path === "/") return json({ about: "Telegram premium emoji IDs by meaning, in English or Arabic", search: u.origin + "/search?q=gold+crown", set: u.origin + "/set?roles=back,home,pay", packs: u.origin + "/packs", mcp: u.origin + "/mcp", openapi: u.origin + "/openapi.json", gallery: SITE, guide: SITE + "llms.txt" });
      return json({ error: "Not found", see: u.origin + "/" }, 404);
    } catch (e) { return json({ error: e.message }, 503); }
  },
};
