var __defProp = Object.defineProperty;
var __name = (target, value) => __defProp(target, "name", { value, configurable: true });

// src/privado.json
var privado_default = {
  repo: "theoldman1278-afk/theoldmanchannel-apoiantes",
  items: {}
};

// src/worker.js
var MAX_MSG = 5e3;
var MAX_LOG = 3 * 1024 * 1024;
var FROM = { email: "site@theoldmanchannel.com", name: "The Old Man Channel (site)" };
function json(status, body) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "content-type": "application/json; charset=utf-8" }
  });
}
__name(json, "json");
var clean = /* @__PURE__ */ __name((v, max = 200) => String(v ?? "").replace(/[\r\n]+/g, " ").trim().slice(0, max), "clean");
var isEmail = /* @__PURE__ */ __name((v) => /^[^\s@<>"]+@[^\s@<>"]+\.[^\s@<>"]+$/.test(v), "isEmail");
async function report(request, env) {
  if (request.method !== "POST") return json(405, { ok: false, error: "method" });
  if (!env.REPORT_TO) return json(503, { ok: false, error: "not_configured" });
  let form;
  try {
    form = await request.formData();
  } catch {
    return json(400, { ok: false, error: "form" });
  }
  if (clean(form.get("website"))) return json(200, { ok: true });
  const t0 = Number(form.get("t0") || 0);
  if (t0 && Date.now() - t0 < 3e3) return json(200, { ok: true });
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
      disposition: "attachment"
    });
  }
  const text = [
    `Mod: ${mod}`,
    `Vers\xE3o / Version: ${version}`,
    `Tipo / Type: ${kind}`,
    `Nome / Name: ${name || "-"}`,
    `Email: ${email || "-"}`,
    `L\xEDngua / Language: ${lang || "-"}`,
    `Pa\xEDs (Cloudflare): ${request.cf?.country || "-"}`,
    "",
    message
  ].join("\n");
  try {
    await env.EMAIL.send({
      to: env.REPORT_TO,
      from: FROM,
      ...email ? { replyTo: email } : {},
      subject: `[${kind}] ${mod} ${version}${name ? " - " + name : ""}`.slice(0, 150),
      text,
      ...attachments.length ? { attachments } : {}
    });
  } catch (e) {
    console.log("send failed", e && (e.code || e.message));
    return json(502, { ok: false, error: "send" });
  }
  return json(200, { ok: true });
}
__name(report, "report");
var CHANNEL_ID = "UCXv84znayAD-ySZVs4FlfpQ";
var unxml = /* @__PURE__ */ __name((v) => v.replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&amp;/g, "&"), "unxml");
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
    headers: { "content-type": "application/json; charset=utf-8", "cache-control": "public, max-age=1800" }
  });
  if (videos.length || shorts.length) ctx.waitUntil(cache.put(key, res.clone()));
  return res;
}
__name(latest, "latest");
var COOKIE = "omc_ap";
var DAYS = 180;
var enc = new TextEncoder();
function codes(env) {
  const m = /* @__PURE__ */ new Map();
  for (const part of String(env.ACCESS_CODES || "").split(/[,\n]/)) {
    const i = part.lastIndexOf(":");
    if (i < 1) continue;
    const name = part.slice(0, i).trim(), code = part.slice(i + 1).trim();
    if (name && code.length >= 6) m.set(name, code);
  }
  return m;
}
__name(codes, "codes");
async function hmac(key, msg) {
  const k = await crypto.subtle.importKey("raw", enc.encode(key), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const sig = await crypto.subtle.sign("HMAC", k, enc.encode(msg));
  return btoa(String.fromCharCode(...new Uint8Array(sig))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
}
__name(hmac, "hmac");
function same(a, b) {
  if (a.length !== b.length) return false;
  let d = 0;
  for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return d === 0;
}
__name(same, "same");
async function who(request, env) {
  const c = (request.headers.get("cookie") || "").split(/;\s*/).find((x) => x.startsWith(COOKIE + "="));
  if (!c) return null;
  const [n64, exp, sig] = c.slice(COOKIE.length + 1).split(".");
  if (!n64 || !exp || !sig || Number(exp) < Date.now() / 1e3) return null;
  let name;
  try {
    name = decodeURIComponent(escape(atob(n64)));
  } catch {
    return null;
  }
  const code = codes(env).get(name);
  if (!code) return null;
  return same(await hmac(code, name + "." + exp), sig) ? name : null;
}
__name(who, "who");
async function login(request, env) {
  if (request.method !== "POST") return json(405, { ok: false });
  let code = "";
  try {
    code = String((await request.json()).code || "").trim();
  } catch {
  }
  let name = null;
  for (const [n, c] of codes(env)) if (code && same(c, code)) name = n;
  if (!name) {
    await new Promise((r) => setTimeout(r, 800));
    console.log("apoiantes: wrong code", request.cf?.country || "-");
    return json(401, { ok: false });
  }
  const exp = Math.floor(Date.now() / 1e3) + DAYS * 86400;
  const n64 = btoa(unescape(encodeURIComponent(name)));
  const val = `${n64}.${exp}.${await hmac(code, name + "." + exp)}`;
  console.log("apoiantes: login", name);
  return new Response(JSON.stringify({ ok: true }), {
    headers: {
      "content-type": "application/json; charset=utf-8",
      "set-cookie": `${COOKIE}=${val}; Path=/; Max-Age=${DAYS * 86400}; HttpOnly; Secure; SameSite=Lax`
    }
  });
}
__name(login, "login");
function logout(url) {
  const to = url.searchParams.get("l") === "en" ? "/en/supporters/" : "/apoiantes/";
  return new Response(null, { status: 302, headers: { location: to, "set-cookie": `${COOKIE}=; Path=/; Max-Age=0; HttpOnly; Secure; SameSite=Lax` } });
}
__name(logout, "logout");
var esc = /* @__PURE__ */ __name((v) => String(v).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]), "esc");
async function area(request, env, url) {
  const en = url.pathname.startsWith("/en/");
  const name = await who(request, env);
  if (!name) return Response.redirect(new URL(en ? "/en/supporters/" : "/apoiantes/", url).toString(), 302);
  const page = await env.ASSETS.fetch(new Request(new URL(en ? "/en/supporters/area/" : "/apoiantes/area/", url), request));
  const html = (await page.text()).replace("{{NOME}}", esc(name));
  return new Response(html, { status: page.status, headers: { "content-type": "text/html; charset=utf-8", "cache-control": "private, no-store" } });
}
__name(area, "area");
async function download(request, env, id) {
  const name = await who(request, env);
  if (!name) return Response.redirect(new URL("/apoiantes/", request.url).toString(), 302);
  const item = privado_default.items[id];
  if (!item) return new Response("Not found", { status: 404 });
  if (!env.GH_TOKEN) return new Response("Not configured", { status: 503 });
  const gh = { authorization: `Bearer ${env.GH_TOKEN}`, "user-agent": "theoldmanchannel-site", "x-github-api-version": "2022-11-28" };
  const rel = await fetch(`https://api.github.com/repos/${privado_default.repo}/releases/tags/${encodeURIComponent(item.tag)}`, { headers: { ...gh, accept: "application/vnd.github+json" } });
  if (!rel.ok) {
    console.log("apoiantes: release", rel.status);
    return new Response("Unavailable", { status: 502 });
  }
  const asset = ((await rel.json()).assets || []).find((a) => a.name === item.asset);
  if (!asset) return new Response("Unavailable", { status: 502 });
  const r = await fetch(asset.url, { headers: { ...gh, accept: "application/octet-stream" }, redirect: "manual" });
  const loc = r.headers.get("location");
  if (!loc) {
    console.log("apoiantes: asset", r.status);
    return new Response("Unavailable", { status: 502 });
  }
  console.log("apoiantes: download", id, name);
  return new Response(null, { status: 302, headers: { location: loc, "cache-control": "no-store" } });
}
__name(download, "download");
var worker_default = {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    if (url.pathname === "/api/report") return report(request, env);
    if (url.pathname === "/api/latest") return latest(request, ctx);
    if (url.pathname === "/api/entrar") return login(request, env);
    if (url.pathname === "/api/sair") return logout(url);
    if (url.pathname.startsWith("/api/privado/")) return download(request, env, decodeURIComponent(url.pathname.slice(13)));
    if (/^\/(en\/supporters|apoiantes)\/area(\/|\/index\.html)?$/.test(url.pathname)) return area(request, env, url);
    return env.ASSETS.fetch(request);
  }
};

// ../../../tmp/wr/node_modules/wrangler/templates/middleware/middleware-ensure-req-body-drained.ts
var drainBody = /* @__PURE__ */ __name(async (request, env, _ctx, middlewareCtx) => {
  try {
    return await middlewareCtx.next(request, env);
  } finally {
    try {
      if (request.body !== null && !request.bodyUsed) {
        const reader = request.body.getReader();
        while (!(await reader.read()).done) {
        }
      }
    } catch (e) {
      console.error("Failed to drain the unused request body.", e);
    }
  }
}, "drainBody");
var middleware_ensure_req_body_drained_default = drainBody;

// ../../../tmp/wr/node_modules/wrangler/templates/middleware/middleware-miniflare3-json-error.ts
function reduceError(e) {
  return {
    name: e?.name,
    message: e?.message ?? String(e),
    stack: e?.stack,
    cause: e?.cause === void 0 ? void 0 : reduceError(e.cause)
  };
}
__name(reduceError, "reduceError");
var jsonError = /* @__PURE__ */ __name(async (request, env, _ctx, middlewareCtx) => {
  try {
    return await middlewareCtx.next(request, env);
  } catch (e) {
    const error = reduceError(e);
    const body = JSON.stringify(error);
    const headers = {
      "Content-Type": "application/json",
      "MF-Experimental-Error-Stack": "true"
    };
    const encoded = encodeURIComponent(body);
    if (encoded.length <= 8192) {
      headers["MF-Experimental-Error-Stack-Payload"] = encoded;
    }
    return new Response(body, { status: 500, headers });
  }
}, "jsonError");
var middleware_miniflare3_json_error_default = jsonError;

// .wrangler/tmp/bundle-QF0sSZ/middleware-insertion-facade.js
var __INTERNAL_WRANGLER_MIDDLEWARE__ = [
  middleware_ensure_req_body_drained_default,
  middleware_miniflare3_json_error_default
];
var middleware_insertion_facade_default = worker_default;

// ../../../tmp/wr/node_modules/wrangler/templates/middleware/common.ts
var __facade_middleware__ = [];
function __facade_register__(...args) {
  __facade_middleware__.push(...args.flat());
}
__name(__facade_register__, "__facade_register__");
function __facade_invokeChain__(request, env, ctx, dispatch, middlewareChain) {
  const [head, ...tail] = middlewareChain;
  const middlewareCtx = {
    dispatch,
    next(newRequest, newEnv) {
      return __facade_invokeChain__(newRequest, newEnv, ctx, dispatch, tail);
    }
  };
  return head(request, env, ctx, middlewareCtx);
}
__name(__facade_invokeChain__, "__facade_invokeChain__");
function __facade_invoke__(request, env, ctx, dispatch, finalMiddleware) {
  return __facade_invokeChain__(request, env, ctx, dispatch, [
    ...__facade_middleware__,
    finalMiddleware
  ]);
}
__name(__facade_invoke__, "__facade_invoke__");

// .wrangler/tmp/bundle-QF0sSZ/middleware-loader.entry.ts
var __Facade_ScheduledController__ = class ___Facade_ScheduledController__ {
  constructor(scheduledTime, cron, noRetry) {
    this.scheduledTime = scheduledTime;
    this.cron = cron;
    this.#noRetry = noRetry;
  }
  scheduledTime;
  cron;
  static {
    __name(this, "__Facade_ScheduledController__");
  }
  #noRetry;
  noRetry() {
    if (!(this instanceof ___Facade_ScheduledController__)) {
      throw new TypeError("Illegal invocation");
    }
    this.#noRetry();
  }
};
function wrapExportedHandler(worker) {
  if (__INTERNAL_WRANGLER_MIDDLEWARE__ === void 0 || __INTERNAL_WRANGLER_MIDDLEWARE__.length === 0) {
    return worker;
  }
  for (const middleware of __INTERNAL_WRANGLER_MIDDLEWARE__) {
    __facade_register__(middleware);
  }
  const fetchDispatcher = /* @__PURE__ */ __name(function(request, env, ctx) {
    if (worker.fetch === void 0) {
      throw new Error("Handler does not export a fetch() function.");
    }
    return worker.fetch(request, env, ctx);
  }, "fetchDispatcher");
  return {
    ...worker,
    fetch(request, env, ctx) {
      const dispatcher = /* @__PURE__ */ __name(function(type, init) {
        if (type === "scheduled" && worker.scheduled !== void 0) {
          const controller = new __Facade_ScheduledController__(
            Date.now(),
            init.cron ?? "",
            () => {
            }
          );
          return worker.scheduled(controller, env, ctx);
        }
      }, "dispatcher");
      return __facade_invoke__(request, env, ctx, dispatcher, fetchDispatcher);
    }
  };
}
__name(wrapExportedHandler, "wrapExportedHandler");
function wrapWorkerEntrypoint(klass) {
  if (__INTERNAL_WRANGLER_MIDDLEWARE__ === void 0 || __INTERNAL_WRANGLER_MIDDLEWARE__.length === 0) {
    return klass;
  }
  for (const middleware of __INTERNAL_WRANGLER_MIDDLEWARE__) {
    __facade_register__(middleware);
  }
  return class extends klass {
    #fetchDispatcher = /* @__PURE__ */ __name((request, env, ctx) => {
      this.env = env;
      this.ctx = ctx;
      if (super.fetch === void 0) {
        throw new Error("Entrypoint class does not define a fetch() function.");
      }
      return super.fetch(request);
    }, "#fetchDispatcher");
    #dispatcher = /* @__PURE__ */ __name((type, init) => {
      if (type === "scheduled" && super.scheduled !== void 0) {
        const controller = new __Facade_ScheduledController__(
          Date.now(),
          init.cron ?? "",
          () => {
          }
        );
        return super.scheduled(controller);
      }
    }, "#dispatcher");
    fetch(request) {
      return __facade_invoke__(
        request,
        this.env,
        this.ctx,
        this.#dispatcher,
        this.#fetchDispatcher
      );
    }
  };
}
__name(wrapWorkerEntrypoint, "wrapWorkerEntrypoint");
var WRAPPED_ENTRY;
if (typeof middleware_insertion_facade_default === "object") {
  WRAPPED_ENTRY = wrapExportedHandler(middleware_insertion_facade_default);
} else if (typeof middleware_insertion_facade_default === "function") {
  WRAPPED_ENTRY = wrapWorkerEntrypoint(middleware_insertion_facade_default);
}
var middleware_loader_entry_default = WRAPPED_ENTRY;
export {
  __INTERNAL_WRANGLER_MIDDLEWARE__,
  middleware_loader_entry_default as default
};
//# sourceMappingURL=worker.js.map
