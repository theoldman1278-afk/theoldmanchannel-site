// The Old Man Channel: static site (public/) + bug/feedback form (/api/report).
// Reports go by email to the address in the REPORT_TO secret (set in the
// Cloudflare dashboard, never in this repo).

const MAX_MSG = 5000;
const MAX_LOG = 3 * 1024 * 1024; // 3 MB
const FROM = { email: "site@theoldmanchannel.com", name: "The Old Man Channel (site)" };

function json(status, body) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "content-type": "application/json; charset=utf-8" },
  });
}

const clean = (v, max = 200) => String(v ?? "").replace(/[\r\n]+/g, " ").trim().slice(0, max);
const isEmail = (v) => /^[^\s@<>"]+@[^\s@<>"]+\.[^\s@<>"]+$/.test(v);

async function report(request, env) {
  if (request.method !== "POST") return json(405, { ok: false, error: "method" });
  if (!env.REPORT_TO) return json(503, { ok: false, error: "not_configured" });

  let form;
  try { form = await request.formData(); } catch { return json(400, { ok: false, error: "form" }); }

  // honeypot + too-fast submit = bot; pretend success
  if (clean(form.get("website"))) return json(200, { ok: true });
  const t0 = Number(form.get("t0") || 0);
  if (t0 && Date.now() - t0 < 3000) return json(200, { ok: true });

  const mod = clean(form.get("mod"), 80) || "?";
  const version = clean(form.get("version"), 40) || "?";
  const kind = clean(form.get("kind"), 40) || "?";
  const name = clean(form.get("name"), 60);
  const email = clean(form.get("email"), 120);
  const lang = clean(form.get("lang"), 5);
  const message = String(form.get("message") ?? "").trim().slice(0, MAX_MSG);
  if (message.length < 10) return json(400, { ok: false, error: "message" });
  if (email && !isEmail(email)) return json(400, { ok: false, error: "email" });

  const attachments = [];
  const log = form.get("log");
  if (log && typeof log === "object" && log.size > 0) {
    if (log.size > MAX_LOG) return json(400, { ok: false, error: "log_size" });
    attachments.push({
      content: await log.arrayBuffer(),
      filename: clean(log.name, 80) || "log.txt",
      type: "text/plain",
      disposition: "attachment",
    });
  }

  const text = [
    `Mod: ${mod}`,
    `Versão / Version: ${version}`,
    `Tipo / Type: ${kind}`,
    `Nome / Name: ${name || "-"}`,
    `Email: ${email || "-"}`,
    `Língua / Language: ${lang || "-"}`,
    `País (Cloudflare): ${request.cf?.country || "-"}`,
    "",
    message,
  ].join("\n");

  try {
    await env.EMAIL.send({
      to: env.REPORT_TO,
      from: FROM,
      ...(email ? { replyTo: email } : {}),
      subject: `[${kind}] ${mod} ${version}${name ? " - " + name : ""}`.slice(0, 150),
      text,
      ...(attachments.length ? { attachments } : {}),
    });
  } catch (e) {
    console.log("send failed", e && (e.code || e.message));
    return json(502, { ok: false, error: "send" });
  }
  return json(200, { ok: true });
}

// Latest channel videos from the public YouTube RSS feed (cached 30 min).
const CHANNEL_ID = "UCXv84znayAD-ySZVs4FlfpQ";
const unxml = (v) => v.replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&amp;/g, "&");

async function latest(request, ctx) {
  const cache = caches.default;
  const key = new Request(new URL("/api/latest?v=1", request.url).toString());
  const hit = await cache.match(key);
  if (hit) return hit;
  let videos = [], shorts = [];
  try {
    const r = await fetch(`https://www.youtube.com/feeds/videos.xml?channel_id=${CHANNEL_ID}`, { cf: { cacheTtl: 900 } });
    const xml = await r.text();
    for (const e of xml.split("<entry>").slice(1)) {
      const id = (e.match(/<yt:videoId>([\w-]{6,20})<\/yt:videoId>/) || [])[1];
      const title = unxml((e.match(/<title>([\s\S]*?)<\/title>/) || [])[1] || "");
      const href = (e.match(/<link rel="alternate" href="([^"]+)"/) || [])[1] || "";
      const published = (e.match(/<published>([^<]+)<\/published>/) || [])[1] || "";
      if (!id) continue;
      const item = { id, title: title.slice(0, 150), published };
      (href.includes("/shorts/") ? shorts : videos).push(item);
    }
  } catch (e) {
    console.log("feed failed", e && e.message);
  }
  const res = new Response(JSON.stringify({ videos: videos.slice(0, 3), shorts: shorts.slice(0, 4) }), {
    headers: { "content-type": "application/json; charset=utf-8", "cache-control": "public, max-age=1800" },
  });
  if (videos.length || shorts.length) ctx.waitUntil(cache.put(key, res.clone()));
  return res;
}

// ---- Supporters area -------------------------------------------------------
// Codes live in the ACCESS_CODES secret (dashboard only), one per supporter:
//   "Nome:codigo, Outro Nome:outrocodigo"
// Removing a line revokes that person at once. Files are release assets in a
// PRIVATE GitHub repo (src/privado.json), fetched with the GH_TOKEN secret.
import PRIV from "./privado.json";

const COOKIE = "omc_ap";
const DAYS = 180;
const enc = new TextEncoder();

function codes(env) {
  const m = new Map();
  for (const part of String(env.ACCESS_CODES || "").split(/[,\n]/)) {
    const i = part.lastIndexOf(":");
    if (i < 1) continue;
    const name = part.slice(0, i).trim(), code = part.slice(i + 1).trim();
    if (name && code.length >= 6) m.set(name, code);
  }
  return m;
}

async function hmac(key, msg) {
  const k = await crypto.subtle.importKey("raw", enc.encode(key), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const sig = await crypto.subtle.sign("HMAC", k, enc.encode(msg));
  return btoa(String.fromCharCode(...new Uint8Array(sig))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
}

function same(a, b) {
  if (a.length !== b.length) return false;
  let d = 0;
  for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return d === 0;
}

// Returns the supporter's name or null.
async function who(request, env) {
  const c = (request.headers.get("cookie") || "").split(/;\s*/).find((x) => x.startsWith(COOKIE + "="));
  if (!c) return null;
  const [n64, exp, sig] = c.slice(COOKIE.length + 1).split(".");
  if (!n64 || !exp || !sig || Number(exp) < Date.now() / 1000) return null;
  let name;
  try { name = decodeURIComponent(escape(atob(n64))); } catch { return null; }
  const code = codes(env).get(name);
  if (!code) return null;
  return same(await hmac(code, name + "." + exp), sig) ? name : null;
}

async function login(request, env) {
  if (request.method !== "POST") return json(405, { ok: false });
  let code = "";
  try { code = String((await request.json()).code || "").trim(); } catch {}
  let name = null;
  for (const [n, c] of codes(env)) if (code && same(c, code)) name = n;
  if (!name) {
    await new Promise((r) => setTimeout(r, 800)); // slow down guessing
    console.log("apoiantes: wrong code", request.cf?.country || "-");
    return json(401, { ok: false });
  }
  const exp = Math.floor(Date.now() / 1000) + DAYS * 86400;
  const n64 = btoa(unescape(encodeURIComponent(name)));
  const val = `${n64}.${exp}.${await hmac(code, name + "." + exp)}`;
  console.log("apoiantes: login", name);
  return new Response(JSON.stringify({ ok: true }), {
    headers: {
      "content-type": "application/json; charset=utf-8",
      "set-cookie": `${COOKIE}=${val}; Path=/; Max-Age=${DAYS * 86400}; HttpOnly; Secure; SameSite=Lax`,
    },
  });
}

function logout(url) {
  const to = url.searchParams.get("l") === "en" ? "/en/supporters/" : "/apoiantes/";
  return new Response(null, { status: 302, headers: { location: to, "set-cookie": `${COOKIE}=; Path=/; Max-Age=0; HttpOnly; Secure; SameSite=Lax` } });
}

const esc = (v) => String(v).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);

async function area(request, env, url) {
  const en = url.pathname.startsWith("/en/");
  const name = await who(request, env);
  if (!name) return Response.redirect(new URL(en ? "/en/supporters/" : "/apoiantes/", url).toString(), 302);
  const page = await env.ASSETS.fetch(new Request(new URL(en ? "/en/supporters/area/" : "/apoiantes/area/", url), request));
  const html = (await page.text()).replace("{{NOME}}", esc(name));
  return new Response(html, { status: page.status, headers: { "content-type": "text/html; charset=utf-8", "cache-control": "private, no-store" } });
}

async function download(request, env, id) {
  const name = await who(request, env);
  if (!name) return Response.redirect(new URL("/apoiantes/", request.url).toString(), 302);
  const item = PRIV.items[id];
  if (!item) return new Response("Not found", { status: 404 });
  if (!env.GH_TOKEN) return new Response("Not configured", { status: 503 });
  const gh = { authorization: `Bearer ${env.GH_TOKEN}`, "user-agent": "theoldmanchannel-site", "x-github-api-version": "2022-11-28" };
  const rel = await fetch(`https://api.github.com/repos/${PRIV.repo}/releases/tags/${encodeURIComponent(item.tag)}`, { headers: { ...gh, accept: "application/vnd.github+json" } });
  if (!rel.ok) { console.log("apoiantes: release", rel.status); return new Response("Unavailable", { status: 502 }); }
  const asset = ((await rel.json()).assets || []).find((a) => a.name === item.asset);
  if (!asset) return new Response("Unavailable", { status: 502 });
  const r = await fetch(asset.url, { headers: { ...gh, accept: "application/octet-stream" }, redirect: "manual" });
  const loc = r.headers.get("location");
  if (!loc) { console.log("apoiantes: asset", r.status); return new Response("Unavailable", { status: 502 }); }
  console.log("apoiantes: download", id, name);
  // short-lived signed link straight from GitHub's storage
  return new Response(null, { status: 302, headers: { location: loc, "cache-control": "no-store" } });
}

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    if (url.pathname === "/api/report") return report(request, env);
    if (url.pathname === "/api/latest") return latest(request, ctx);
    if (url.pathname === "/api/entrar") return login(request, env);
    if (url.pathname === "/api/sair") return logout(url);
    if (url.pathname.startsWith("/api/privado/")) return download(request, env, decodeURIComponent(url.pathname.slice(13)));
    if (/^\/(en\/supporters|apoiantes)\/area(\/|\/index\.html)?$/.test(url.pathname)) return area(request, env, url);
    return env.ASSETS.fetch(request);
  },
};
