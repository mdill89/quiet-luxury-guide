// "Ask the guide": answers shopping questions from the guide's own data.
// POST {q: string, cat?: string, petite?: {on, h, us, eu}} -> {answer: string}
// The Anthropic key lives in the Cloudflare secret ANTHROPIC_API_KEY and never reaches the browser.

const MAX_Q = 600;

const SYSTEM = `You are the shopping assistant inside the Quiet Luxury Buying Guide, a guide to designer womenswear.
Answer only from the guide data provided. If the data does not cover something, say so plainly; never invent prices, fabrics, sizes or rankings.
Be direct and opinionated: name the piece you would buy and why, in a few short sentences or a short list, then one alternative if useful.
Use the guide's own words: "how well made" (quality, out of 10), "how admired", "best value".
If petite settings are given, the reader is that height: favour pieces whose fit read works at her height and say when a hem is needed.
Prices are US dollars, typical full price; mention a current sale only if it is in the deals data.
Never use em dashes. Keep it under 180 words.`;

const CAT_WORDS = {
  handbags: /\bbag|tote|clutch|purse|handbag/i,
  cashmere_knit: /cashmere|sweater|knit|jumper|cardigan|turtleneck/i,
  coats: /coat|trench|outerwear|winter|puffer|parka/i,
  trousers: /trouser|pant|slacks|tailored/i,
  denim: /jean|denim/i,
  dresses_day: /day dress|sundress|midi|work dress|\bdress\b/i,
  dresses_evening: /evening|gown|black tie|wedding guest|gala|formal/i,
  tees_and_tops: /\btee|t-shirt|tshirt|top\b/i,
  heels: /heel|pump|slingback|stiletto/i,
  loafers: /loafer/i,
  ballet_flats: /ballet|flat\b|flats\b/i,
  boots: /boot/i,
};

function cors(origin, env) {
  const ok = (env.ALLOWED_ORIGINS || "").split(",").map(s => s.trim()).filter(Boolean);
  const allow = ok.includes(origin) ? origin : ok[0] || "*";
  return { "Access-Control-Allow-Origin": allow, "Access-Control-Allow-Methods": "POST, OPTIONS", "Access-Control-Allow-Headers": "Content-Type", "Vary": "Origin" };
}

async function getJSON(url) {
  const r = await fetch(url, { cf: { cacheTtl: 1800, cacheEverything: true } });
  if (!r.ok) throw new Error("fetch " + url + " " + r.status);
  return r.json();
}

const fib = p => (p.fib || []).map(x => `${Math.round(x.p)}% ${x.f}`).join(", ");

function pieceLine(p) {
  const raw = (p.pt && p.pt.raw) || {};
  const fit = [raw.L ? `length ${raw.L} cm` : "", raw.ins ? `inseam ${raw.ins.join("/")} in` : "", raw.rise ? `rise ${raw.rise} in` : "",
    raw.shaft ? `shaft ${raw.shaft} cm` : "", raw.w ? `width ${raw.w} cm` : "", raw.eu != null ? `from EU ${raw.eu}` : "", raw.us != null ? `from US ${raw.us}` : "",
    raw.peti ? `petite: ${raw.peti}` : ""].filter(Boolean).join("; ");
  return `  - ${p.n}${p.p ? ` $${p.p}` : ""}${p.q != null ? `, made ${p.q.toFixed(1)}` : ""}${fib(p) ? `, ${fib(p)}` : ""}${p.lin ? `, lining ${p.lin}` : ""}${fit ? ` [fit: ${fit}]` : ""}`;
}

function catBlock(c, deals, full) {
  const rows = full ? c.rows : c.rows.slice(0, 6);
  const out = [`## ${c.name} (${c.rows.length} houses ranked)`];
  for (const r of rows) {
    const d = deals.find(x => x.cat === c.id && x.b === r.b);
    out.push(`${r.rank}. ${r.b}: overall ${r.score.toFixed(1)}, how well made ${r.q.toFixed(1)}, how admired ${r.des != null ? r.des.toFixed(1) : "n/a"}, typical price $${r.price || "n/a"}${r.value != null ? `, value ${r.value}` : ""}${r.ev === "reputation" ? " (ranked on reputation only)" : ""}`);
    if (full) {
      if (r.plain) out.push(`  ${r.plain}`);
      if (r.pwatch) out.push(`  Before you buy: ${r.pwatch}`);
      if (r.fit) out.push(`  Fit: ${r.fit}`);
      for (const p of r.pieces) out.push(pieceLine(p));
    } else out.push(pieceLine(r.pieces[0]));
    if (d) out.push(`  On sale: ${d.n} $${d.now} (was $${d.full}) at ${d.store}${d.final ? ", final sale" : ""}`);
  }
  return out.join("\n");
}

export default {
  async fetch(req, env) {
    const origin = req.headers.get("Origin") || "";
    const H = cors(origin, env);
    if (req.method === "OPTIONS") return new Response(null, { headers: H });
    if (req.method !== "POST") return new Response("POST only", { status: 405, headers: H });
    if (!env.ANTHROPIC_API_KEY) return Response.json({ error: "The assistant is not set up yet." }, { status: 503, headers: H });
    let body;
    try { body = await req.json(); } catch { return Response.json({ error: "Bad request" }, { status: 400, headers: H }); }
    const q = String(body.q || "").trim().slice(0, MAX_Q);
    if (q.length < 3) return Response.json({ error: "Ask a question first." }, { status: 400, headers: H });

    let D, deals = [];
    try {
      D = await getJSON(new URL("data.json", env.SITE).href);
      deals = (await getJSON(new URL("deals.json", env.SITE).href)).deals || [];
    } catch (e) { return Response.json({ error: "Could not load the guide." }, { status: 502, headers: H }); }

    const cats = D.categories.filter(c => c.id !== "handbags_under");
    const wanted = new Set(cats.filter(c => CAT_WORDS[c.id] && CAT_WORDS[c.id].test(q)).map(c => c.id));
    if (!wanted.size && body.cat && cats.some(c => c.id === body.cat)) wanted.add(body.cat);
    const ctx = cats.map(c => catBlock(c, deals, wanted.has(c.id))).join("\n\n");
    const pt = body.petite && body.petite.on ? `\nReader's petite settings: height ${body.petite.h} cm, usual US size ${body.petite.us}, shoe EU ${body.petite.eu}.` : "";

    const r = await fetch("https://api.anthropic.com/v1/messages", {
      method: "POST",
      headers: { "x-api-key": env.ANTHROPIC_API_KEY, "anthropic-version": "2023-06-01", "content-type": "application/json" },
      body: JSON.stringify({
        model: env.MODEL || "claude-sonnet-5-5",
        max_tokens: 2000,
        system: SYSTEM,
        messages: [{ role: "user", content: `Guide data (categories in detail where relevant, top six elsewhere):\n\n${ctx}${pt}\n\nQuestion: ${q}` }],
      }),
    });
    if (!r.ok) return Response.json({ error: "The assistant is busy. Try again in a minute." }, { status: 502, headers: H });
    const out = await r.json();
    let answer = (out.content || []).filter(b => b.type === "text").map(b => b.text).join("\n").replace(/—/g, ",");
    // If the model ran out of room, end on the last full sentence rather than mid-word.
    if (out.stop_reason === "max_tokens") { const k = answer.lastIndexOf(". "); if (k > 40) answer = answer.slice(0, k + 1); }
    return Response.json({ answer }, { headers: H });
  },
};
