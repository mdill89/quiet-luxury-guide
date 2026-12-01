# Petite measurement pass (every piece, not just the headline)

You are filling in body-fit measurements for a women's luxury buying guide whose readers are petite (4'10" to 5'3"). The app turns these numbers into "where the hem lands on you", "how much to take up", "will the boot catch behind your knee" and "is your size made". Numbers matter more than adjectives: a verdict is only shown as "works as sold" when a real measurement backs it.

For each item in your input file, find the exact piece (same style; any colour) on the brand's site, a major retailer product page (Mytheresa US, Net-a-Porter US, Saks, Nordstrom, Bergdorf, Moda Operandi, Farfetch, Shopbop, Selfridges, Harrods, MatchesFashion archive) or Rent the Runway (it lists shoulder-to-hem length and sizes), or a brand size guide. Items marked "only": "sleeve_cm" already have their length: just find the sleeve length.

Record (null when not found; never guess):
- length_cm: garment length, and length_from ("back neck", "shoulder" or "high point shoulder", "waist" for skirts) and length_size (the size it was measured on). Convert inches to cm (x 2.54) and keep the original in note.
- sleeve_cm (coats, dresses, knits): sleeve length from shoulder seam or from centre back (say which in sleeve_from).
- inseam_in (trousers, jeans): every inseam sold, as a list; rise_in; leg; hem ("finished", "raw", "unhemmed").
- shaft_cm and heel_mm (boots), and shaft_size.
- w_cm, h_cm, d_cm, strap_drop_cm (bags); smaller_size {name, dims_cm, price_usd} if a smaller version of the same model exists.
- smallest_size (as printed, e.g. "IT 36", "US 0", "XXS", "EU 34"), and for shoes half_sizes and sizing_direction.
- petite_option (petite line, short length, multiple inseams, petite length on RTR...).
- fit (retailer fit notes in under 15 words: runs large/small, oversized, relaxed).
- model: model height and size worn, if given (useful when no length is published).
- alteration ("easy", "moderate", "hard", "not advised") and alter_note (under 20 words, height-neutral: do not write "at 5'0"").
- sources (URLs you actually read), confidence.

Rules: WebSearch cap is in your task; WebFetch freely but efficiently. Never bypass a CAPTCHA, bot check or access-denied page; never sign in; never buy. Paraphrase. No em dashes. If the exact piece is gone, you may use a current sibling of the same pattern and say so in note (confidence medium).

Output: write {"checked": "2026-12-01", "items": [{cat, b, n, ...fields...}]} to your output path, one entry per input item in the same order, with cat, b and n copied exactly. Save every 10 items. Finish with a 3-line summary.
