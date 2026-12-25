import { readFileSync } from "node:fs";
import * as core from "./core.mjs";

const read = f => readFileSync(new URL("../telegram_premium_emoji/" + f, import.meta.url), "utf8");
let rows, roles;
const all = () => rows ??= core.parse(read("emoji.tsv"));

export const { tag, button } = core;
export const search = (query, options) => core.search(all(), query, options);
export const get = id => all().find(e => e.id === String(id));
export const pickSet = (names, pack) => core.pickSet(all(), roles ??= JSON.parse(read("roles.json")), names, pack);
