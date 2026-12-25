// Search used by the npm package, the search API and the MCP server.
const F = ["id", "look", "ar", "tags", "emoji", "colors", "animated", "category", "pack", "n", "safe", "same_as"];
const NEAR = { gold: ["gold", "yellow", "orange"], golden: ["gold", "yellow", "orange"], grey: ["gray"], silver: ["gray", "white"], violet: ["purple"], teal: ["cyan", "green"] };
const FEM = { زرقاء: "ازرق", زرقه: "ازرق", حمراء: "احمر", حمره: "احمر", خضراء: "اخضر", خضره: "اخضر", صفراء: "اصفر", صفره: "اصفر", سوداء: "اسود", سوده: "اسود", بيضاء: "ابيض", بيضه: "ابيض", ذهبيه: "ذهبي", ورديه: "وردي", بنفسجيه: "بنفسجي", برتقاليه: "برتقالي", متحركه: "متحرك" };
const STOP = new Set("a an the of for with and in on icon emoji sticker premium telegram-emoji ملصق ايموجي ايقونه اريد".split(" "));
const PICS = "https://emojis-bot.omerjihad230.workers.dev/";

const index = new WeakMap(); // search text of each row

export const norm = s => String(s).toLowerCase().replace(/[\u064b-\u0652\u0640]/g, "").replace(/[أإآ]/g, "ا").replace(/ى/g, "ي").replace(/ة/g, "ه");
const pad = s => " " + norm(s).replace(/[^\p{L}\p{N}+-]+/gu, " ").trim() + " ";

export function parse(tsv, clean = "") {
  const ready = clean.split("\n");
  return tsv.split("\n").filter(Boolean).map((line, at) => {
    const v = line.split("\t"), r = {};
    for (let i = 0; i < F.length; i++) r[F[i]] = v[i];
    r.colors = r.colors ? r.colors.split(" ") : []; r.animated = r.animated === "1"; r.n = Number(r.n); r.safe = r.safe !== "0";
    r.sheet = `${PICS}sheet/${r.pack}/${Math.floor((r.n - 1) / 20) + 1}.jpg`; r.number = (r.n - 1) % 20 + 1;
    if (ready[at]?.startsWith(r.id + "\t")) index.set(r, ready[at]);
    return r;
  });
}

function texts(r) {
  let t = index.get(r);
  if (typeof t === "string") { const [, head, look, ar, tags, rest] = t.split("\t"); index.set(r, t = { head, look, ar, tags, rest }); }
  if (!t) index.set(r, t = { head: pad(r.look.split(" with ")[0]), look: pad(r.look), ar: pad(r.ar), tags: pad(r.tags), rest: pad([...r.colors, r.animated ? "animated moving متحرك" : "still static ثابت", r.category, r.pack.replace(/_/g, " ")].join(" ")) });
  return t;
}

function grade(t, forms) {
  let best = 0;
  for (const f of forms) {
    const w = ` ${f} `, s = ` ${f}s `;
    if (t.head.includes(w) || t.head.includes(s)) return 5;
    if (t.look.includes(w) || t.look.includes(s)) best = Math.max(best, 3);
    else if (t.ar.includes(w)) best = Math.max(best, 4);
    else if (t.tags.includes(w)) best = Math.max(best, 2);
    else if (t.rest.includes(w)) best = Math.max(best, 1);
    else if (f.length > 2 && (t.look.includes(" " + f) || t.ar.includes(" " + f))) best = Math.max(best, 0.8);
  }
  return best;
}

/** Find emoji by meaning, in English or Arabic. */
export function search(rows, q = "", { color, animated, category, pack, limit = 10, unsafe = false } = {}) {
  const colors = color ? NEAR[norm(color)] || [norm(color)] : null;
  const all = pad(q).trim().split(" ").filter(Boolean), some = all.filter(w => !STOP.has(w) || (w === "a" && all.some(x => x === "letter" || x === "حرف")));
  const words = (some.length ? some : all).map(w => {
    const o = [w], x = w.replace(/^(ال|لل|بال)(?=.{2})/, "");
    if (x !== w) o.push(x);
    if (FEM[x]) o.push(FEM[x]);
    if (/^.{3,}ات$/.test(x)) o.push(x.slice(0, -2), x.slice(0, -2) + "ه");
    if (/^[a-z]{4,}s$/.test(w)) o.push(w.slice(0, -1));
    if (w === "gold") o.push("golden"); if (w === "grey") o.push("gray"); if (w === "gray") o.push("grey");
    return o;
  });
  const hits = [];
  for (const r of rows) {
    if ((!unsafe && !r.safe) || (colors && !colors.some(c => r.colors.includes(c))) || (animated !== undefined && r.animated !== animated) || (category && r.category !== category) || (pack && r.pack !== pack)) continue;
    let found = 0, score = 0;
    const t = texts(r);
    for (const w of words) { const g = grade(t, w); if (g) { found++; score += g; } }
    if (!words.length || found) hits.push([found, score - r.look.length / 100, r]);
  }
  const most = hits.reduce((a, h) => Math.max(a, h[0]), 0), seen = new Set(), out = [];
  for (const [, , r] of hits.filter(h => h[0] === most).sort((a, b) => b[1] - a[1])) {
    const same = r.same_as || r.id;
    if (seen.has(same) || seen.has(r.look)) continue;
    seen.add(same); seen.add(r.look); out.push(r);
    if (out.length >= limit) break;
  }
  return out;
}

/** One emoji for each button, from one pack where possible. */
export function pickSet(rows, roles, names, pack) {
  const list = names.map(n => String(n).trim()).filter(Boolean);
  const key = n => { const k = norm(n).replace(/\s+/g, "-"); return roles[k] ? k : Object.keys(roles).find(r => norm(roles[r].ar) === norm(n)); };
  const byId = new Map(rows.map(r => [r.id, r]));
  const from = (n, p) => { const k = key(n), x = k && roles[k].picks.find(q => q.pack === p); return x ? byId.get(x.id) : search(rows, k ? k.replace(/-/g, " ") : n, { pack: p, limit: 1 })[0]; };
  const packs = pack ? [pack] : ["GiftNews_icons", "NewsEmoji", "IconsInTg", "business_emojis"];
  const best = packs.map(p => [p, list.filter(n => from(n, p)).length]).sort((a, b) => b[1] - a[1])[0][0];
  return { pack: best, items: list.map(n => { const k = key(n), r = from(n, best) || (k ? byId.get(roles[k].picks[0].id) : search(rows, n, { limit: 1 })[0]); return { button: n, emoji: r || null, same_pack: r?.pack === best }; }) };
}

const esc = s => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;");
/** HTML for a message. */
export const tag = e => `<tg-emoji emoji-id="${e.id}">${esc(e.emoji)}</tg-emoji>`;
/** A button with the emoji as its icon. */
export const button = (e, text, rest = {}) => ({ text, icon_custom_emoji_id: e.id, ...rest });
