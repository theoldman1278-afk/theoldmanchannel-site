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

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    if (url.pathname === "/api/report") return report(request, env);
    if (url.pathname === "/api/latest") return latest(request, ctx);
    return env.ASSETS.fetch(request);
  },
};
