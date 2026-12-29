const TO = "desire.studio.agency@gmail.com";
const FROM = { email: "desire-contact@desire-studio-agency.workers.dev", name: "Desire Agency Website" };
const ALLOWED = new Set(["https://desire-agency.com", "https://www.desire-agency.com", "https://maximussoroka.github.io"]);
const LIMITS = { name: 120, email: 160, negocio: 200, pacote: 120, message: 3000, simulacao: 2000, origem: 1500, landing_page: 500, utm_source: 300, utm_medium: 300, utm_campaign: 300, utm_content: 300, utm_term: 300, _subject: 200 };
const hits = new Map();

function esc(s) {
  return String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
}

async function limited(request, env) {
  const ip = request.headers.get("CF-Connecting-IP") || "unknown";
  if (env.RATE_LIMITER) {
    try {
      const r = await env.RATE_LIMITER.limit({ key: ip });
      if (!r.success) return true;
    } catch (e) { console.error("rate limiter", e && e.message); }
  }
  const now = Date.now();
  if (hits.size > 2000) {
    for (const [k, v] of hits) if (now - v.start > 60000) hits.delete(k);
    if (hits.size > 2000) hits.clear();
  }
  let h = hits.get(ip);
  if (!h || now - h.start > 60000) { h = { start: now, count: 0 }; hits.set(ip, h); }
  h.count++;
  return h.count > 5;
}

export default {
  async fetch(request, env) {
    const origin = request.headers.get("Origin") || "";
    const cors = {
      "Vary": "Origin",
      "Cache-Control": "no-store",
      "X-Content-Type-Options": "nosniff",
      ...(ALLOWED.has(origin) ? {
        "Access-Control-Allow-Origin": origin,
        "Access-Control-Allow-Methods": "POST, OPTIONS",
        "Access-Control-Allow-Headers": "Content-Type",
        "Access-Control-Max-Age": "86400"
      } : {})
    };
    const json = (status, body) => new Response(JSON.stringify(body), { status, headers: { ...cors, "Content-Type": "application/json; charset=utf-8" } });

    if (request.method === "OPTIONS") return new Response(null, { status: ALLOWED.has(origin) ? 204 : 403, headers: cors });
    if (request.method === "GET" || request.method === "HEAD") return json(200, { ok: true, service: "desire-contact" });
    if (request.method !== "POST") return json(405, { ok: false, error: "method" });

    let fd;
    try {
      const len = Number(request.headers.get("Content-Length") || 0);
      if (len > 40000) return json(413, { ok: false, error: "too_large" });
      const raw = await request.text();
      if (raw.length > 40000) return json(413, { ok: false, error: "too_large" });
      fd = new URLSearchParams(raw);
    } catch (e) {
      return json(400, { ok: false, error: "bad_request" });
    }

    const ajax = fd.get("_ajax") === "1";
    const data = {};
    let tooLong = false;
    for (const [k, max] of Object.entries(LIMITS)) {
      data[k] = String(fd.get(k) || "").trim();
      if (data[k].length > max) tooLong = true;
    }

    let next = "https://desire-agency.com/en/?enviado=1#obrigado";
    try {
      const n = new URL(fd.get("_next") || "");
      if (ALLOWED.has(n.origin)) next = n.href;
    } catch (e) {}

    const fail = (status, error) => {
      if (ajax) return json(status, { ok: false, error });
      const body = compose(data);
      const mail = "mailto:" + TO + "?subject=" + encodeURIComponent(data._subject || "Website enquiry") + "&body=" + encodeURIComponent(body);
      const html = '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Enquiry not sent – Desire Agency</title></head><body style="font-family:system-ui,sans-serif;max-width:40rem;margin:3rem auto;padding:0 1rem;line-height:1.5"><h1>We could not confirm that your enquiry was sent.</h1><p>Please send it directly by email. Your message is prefilled.</p><p><a href="' + esc(mail) + '">Send by email to ' + TO + '</a></p><pre style="white-space:pre-wrap;overflow-wrap:anywhere">' + esc(body) + '</pre></body></html>';
      return new Response(html, { status, headers: { ...cors, "Content-Type": "text/html; charset=utf-8", "Content-Security-Policy": "default-src 'none'; style-src 'unsafe-inline'" } });
    };
    const success = () => ajax ? json(200, { ok: true }) : new Response(null, { status: 303, headers: { ...cors, Location: next } });

    if (!ALLOWED.has(origin)) return fail(403, "origin");
    if (String(fd.get("_honey") || "").trim()) return success();
    if (tooLong) return fail(400, "too_long");
    if (!data.name || !data.message || !/^[^\s@<>]+@[^\s@<>]+\.[^\s@<>]+$/.test(data.email)) return fail(400, "invalid");
    if (await limited(request, env)) return fail(429, "rate_limit");

    try {
      await env.EMAIL.send({
        to: TO,
        from: FROM,
        replyTo: { email: data.email, name: data.name.replace(/[\r\n]+/g, " ") },
        subject: (data._subject || "New enquiry – Websites").replace(/[\r\n]+/g, " "),
        text: compose(data)
      });
      return success();
    } catch (e) {
      console.error("send failed", e && e.code, e && e.message);
      return fail(502, "send_failed");
    }
  }
};

function compose(d) {
  const rows = [
    ["Name", d.name], ["Email", d.email], ["Business", d.negocio], ["Package", d.pacote],
    ["Message", d.message], ["Calculator", d.simulacao], ["Page", d.landing_page], ["Source", d.origem],
    ["utm_source", d.utm_source], ["utm_medium", d.utm_medium], ["utm_campaign", d.utm_campaign],
    ["utm_content", d.utm_content], ["utm_term", d.utm_term]
  ];
  return rows.filter(r => r[1]).map(r => r[0] + ": " + r[1]).join("\n");
}
