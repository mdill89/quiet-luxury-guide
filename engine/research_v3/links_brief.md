# Link check for the buying guide

Each item has a url and the pieces that use it (category, house, piece name). Readers tap "Shop it at ..." and must land on a live US product page for that piece.

For each url, WebFetch it and classify:
- "ok": a live product page for the same piece (any colour), shows a USD price or a US store.
- "sold_out": the right product page, but every size sold out.
- "wrong_product": a live page for a different item.
- "not_product": a category, search, home or returns page, or a redirect to one.
- "dead": 404, "page not found", or an empty page.
- "non_us": the right piece but a non-US store (EUR, GBP, other region).
- "blocked": a bot wall, CAPTCHA or access-denied page. Never bypass it; mark it and move on.

For every url that is not "ok", look for a working replacement: the same piece on the brand's US site, Mytheresa US (mytheresa.com/us/en/...), Net-a-Porter US (net-a-porter.com/en-us/...), Saks, Nordstrom, Bergdorf, Shopbop or Moda Operandi. Confirm the replacement with WebFetch before giving it. If none can be confirmed, set replacement to null.

Rules: WebSearch cap given in your task; WebFetch as needed. Never sign in, never buy, never bypass bot pages. No em dashes.
Output: {"checked": "2026-12-01", "items": [{"url", "status", "note" (under 15 words), "replacement", "replacement_status", "price_usd" (if seen on the working page)}]} in input order, saved every 15 items to your output path. Finish with a 3-line summary.
