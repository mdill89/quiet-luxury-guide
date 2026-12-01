# Petite fit research (women about 5'0" / 152 cm)

You are filling in proportion facts for a women's luxury buying guide. Readers are about 5'0". Quality scores are NOT your job; only measurable fit facts for the exact headline piece listed (same style; any colour).

For each item in your input file, find from the brand page, a major retailer product page (Net-a-Porter, Mytheresa, Saks, Nordstrom, Bergdorf, Matches archive, Farfetch, Moda Operandi), or a size guide:

Common fields (all categories):
- smallest_size: smallest size the piece is made in, as printed (e.g. "IT 36", "XXS", "US 0", "EU 34.5"). Say if only seen at one retailer.
- petite_option: "petite line", "short length", "multiple inseams", "multiple bag sizes" etc, or null if none found.
- model: model height and size worn, if the product page gives it (e.g. "model 177 cm wears IT 38").
- alteration: "easy" | "moderate" | "hard" | "not advised", plus alter_note (under 20 words) for what a 5'0" woman would need done.
- sources: list of URLs you actually read. confidence: high | medium | low.

Category-specific measurements (record the size they were measured on):
- coats, dresses_day, dresses_evening: length_cm (back neck or shoulder to hem; say which) and/or the page's stated length words (e.g. "falls below the knee on a 177 cm model"); shoulder: "dropped" | "set-in" | "oversized" | null; waist_seam: true/false/null.
- trousers, denim: inseam_in (list of every inseam sold), rise_in, leg ("wide", "straight", "barrel", "slim", "flare"), hem ("finished", "raw", "unfinished for tailoring").
- cashmere_knit, tees_and_tops: length_cm (shoulder to hem), sleeve_cm if given, fit ("oversized", "relaxed", "fitted").
- handbags, handbags_under: w_cm, h_cm, d_cm, strap_drop_cm (and whether adjustable), smaller_size (name and dims of any smaller version of the same model, with US price if shown).
- heels, loafers, ballet_flats: smallest_size (EU), heel_mm, half sizes yes/no; note if the brand runs large or small per retailer fit notes.
- boots: shaft_cm (from arch, for which size), calf_circ_cm, heel_mm, smallest_size (EU). Note any shorter-shaft version (mid-calf/ankle) of the same model.

Do not guess. If a value cannot be found, put null and say what you tried in note. Use the "known" field in your input as a starting point but verify it.

Rules: WebSearch cap given in your task. Never bypass a CAPTCHA, bot check or access-denied page (move on); never sign in; never buy or add to cart. Paraphrase; quote nothing over 10 words. No em dashes.

Output: write JSON to the path given, {"checked": "2026-12-01", "items": [ {cat, b, n, ...fields above..., note} ]}, one entry per input item in the same order. Save progress to the file every 8 items so work is not lost. Finish with a 3-line summary: items done, items mostly null, anything surprising.
