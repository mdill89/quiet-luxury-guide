# Rubric v3 (rebuild): designer quality, desirability and buying guidance

Audience: a discerning, quiet-luxury buyer (picture a 70-year-old woman with means and taste) using the tool to decide what to buy. Every field should help her decide: is it worth it, will it suit me, will it last, where do I try it, what should I watch for.

This file supersedes rubric.md where they differ. Read /home/claude/w/review/category_criteria_audit.md for the per-category evidence and the full 1-5 anchors of the new dimensions (Fit and cut for denim and tees; comfort emphasis for shoes; cut for trousers and coats).

## 1. Scope
- Rank only brands marked "ranked" in /home/claude/w/review/universe_draft.json. Mass-market brands ("benchmark") are not researched here.

## 2. Brand-level, not one item
- For each brand, pick 2 to 3 CORE pieces in the category: permanent or best-selling styles that represent what a buyer of that brand actually gets (not a one-season runway piece). Say why each was chosen. If a brand has only one real core piece, use one and say so.
- Score each piece separately; the brand score is the mean of its pieces, and record the spread. If pieces differ a lot, note which to buy and which to avoid.

## 3. Criteria and weights (quality, per piece)
- Denim: Fabric 30 (gates as rubric.md; anchor from women's sources, not raw-denim menswear priorities), Fit and cut 25, Construction 15, Durability 20 (includes stretch recovery and bagging), Finishing and consistency 10 (includes wash quality and sizing consistency).
- Tees and tops: Fabric 30 (add opacity: sheer in white = 1), Fit and cut 20, Construction 15, Durability 25 (shrink, collar, twist after washing), Finishing and consistency 10.
- Trousers: Cloth 30, Cut and drape 25, Construction 20, Durability 15, Finishing 10. Cut and drape is REQUIRED for every brand.
- Coats: Cloth 30, Cut and drape 20, Construction 25, Durability 15, Finishing 10. Cut and drape is REQUIRED.
- Heels: Upper and lining 15, Construction 20, Comfort and fit 35, Durability 15, Finishing 15.
- Flats and loafers: Upper and lining 20, Construction 25, Comfort and wear 30, Durability 15, Finishing 10. Judge construction against the style.
- Boots: Upper and lining 20, Construction 30, Comfort and wear 20, Durability 20, Finishing 10.
Refinement (silhouette, last, finish) is folded into these: shoes score silhouette and finish within Finishing (rename "Finishing and silhouette" for shoes), apparel scores it within Cut and drape. No separate blend.
Anchors: rubric.md for existing criteria; the audit file for Fit and cut and comfort. Composition gates from rubric.md v2 still apply as hard caps.

## 4. What counts as evidence (in priority order)
1. Hands-on expert evaluation with a stated method: editor try-on and wear tests (NBC Select, CNN Underscored, Who What Wear long-term, The Strategist, Wirecutter), specialist reviews and teardowns (Permanent Style, Die Workwear, Tanner Leatherstein, Rose Anvil, Gentleman's Gazette), tailors, cobblers and restorers.
2. Retailer fit data: fit bars, size notes, review fit tags (Nordstrom, Net-a-Porter, Saks, Shopbop), Rent the Runway reviews (fit plus body stats).
3. Long-term owner reports (6+ months), counted with n; a single source with n under 20 is anecdotal (moves the score at most half a point from 3).
4. Brand specs and copy: composition and origin are fine from the brand; construction, fit or hand-work claims from brand copy alone cap at 3.5.
5. Close-up product photos (as before), named as photo evidence.
Unknown stays null. Never a placeholder. A brand with fewer than half of the quality weight evidenced is "not enough evidence to rank" and is shown, not ranked.

## 5. Desirability among luxury buyers (brand-level, per category)
Components (1 to 10), weights: luxury resale retention 20 (brand-level within the category; null where no market, then dropped for all brands in that category), luxury demand 25, insider recognition 20, full-price discipline 15, staying power 10, taste and discretion 10 (with the tackiness penalty: taste 5 = minus 0.25, 4 = minus 0.75, 3 = minus 1.25, 2 = minus 1.75, 1 = minus 2.25).
- Luxury demand = presence and sell-through at luxury retailers (Bergdorf, Saks, Net-a-Porter, Mytheresa, Moda Operandi), waitlists, brand revenue growth, Lyst as one input. Mass sales volume does NOT count.
- Full-price discipline must be verified (sale presence and depth, outlets, off-price). If not checked, null, not 5. Note if checked during a holiday sale period.
- Staying power: years the core piece or line has been sold, sustained demand.

## 6. Buying guidance fields (per piece; what the buyer needs)
Record from evidence, null if unknown, with a source:
- All: fit notes in plain words (runs small or large, size advice, roomy or close cut, length), care (dry clean only, hand wash, machine wash), weight or warmth where relevant, alteration ease, repair service (brand repairs, or a good cobbler or tailor can), where to try in person in the US (brand boutiques in NYC, Bergdorf, Saks, Neiman Marcus, Nordstrom), returns policy at the main US channel, one plain caveat ("beautiful but stiff for the first month").
- Handbags: weight (grams or "light / medium / heavy"), closure type and ease for hands (magnetic, zip, turn-lock, push-lock), strap options (top handle, removable shoulder strap, crossbody), stands on its own, fits essentials (phone, wallet, glasses).
- Shoes: heel height (mm), toe-box room, cushioning, break-in time, sizing advice (half size up or down), slip risk of sole, whether a cobbler can add rubber soles.
- Coats and trousers: warmth and weight, lining, length and rise, how it alters (hem, waist), care.
- Knitwear: weight (lightweight, midweight, heavy), itch or softness reports, pilling behavior, care.
- Denim and tees: rise and inseam options, stretch or rigid, opacity, shrinkage after washing.

## 7. Output schema (per category file)
{"category","checked_date":"2026-12-01","brands":[{"brand","pieces":[{"name","why_core","price_usd","price_source","spec_sheet":{composition, mill, made_in, construction, disclosure, sources},"criteria":{criterion:{score,basis,evidence,sources}},"review_sample":{sources,n,defect_mentions,long_term_positive,long_term_negative},"guidance":{fit_notes, care, weight_or_warmth, alteration, repair, where_to_try, returns, caveat, plus category-specific fields},"sources"}],"brand_quality_note","desirability":{resale_pct,resale_source,resale_score,demand_score,insider_score,fullprice_score,staying_power,since_year,taste_score,evidence:{component:{note,sources}},confidence},"red_team","positive_evidence","confidence","status":"ranked"|"not_enough_evidence"}]}

## 8. Discipline
- Score what the evidence shows, not reputation or price. Do not aim at any expected order.
- Search for positive and negative evidence equally.
- Paraphrase; no quote over 15 words. Never bypass CAPTCHA or bot pages.
- Unknown is null. Say what you could not find.

## Addendum: Dresses (added 2026-12-01, user request)
Dresses split into two categories, like shoes, because they fail in different ways.

**dresses_day** (knit, jersey, shirt, slip, wrap, day sheath). Quality weights: Fabric 30, Fit and cut 25 (required), Construction 15, Durability 20, Finishing and consistency 10. Under Fabric, note whether it washes or needs dry cleaning and whether it is lined or sheer. Desirability share 0.25, with no resale component.
**dresses_evening** (cocktail, gown, occasion). Quality weights: Fabric 20, Cut and drape 30 (required), Construction 25 (lining, boning, seam allowances, zip), Durability 10, Finishing and consistency 15. Desirability share 0.45; resale counts if evidenced.
Guidance fields: the apparel set, plus sleeve and length options, how easy it is to alter (seam allowance, whether the hem can be let down), the closure (back zip she can't reach alone? side zip?), whether it needs a slip or special undergarments, and packability.
Benchmarks (not ranked): Diane von Furstenberg, Zimmermann, Reformation, Sézane, J.Crew, Banana Republic, Aritzia.

## Revision 2026-12-01: heels weights
Heels quality: Upper 15, Construction 20, Comfort and fit 25 (was 35), Durability 15, Finishing and silhouette 25 (was 15). A heel is bought partly for line and silhouette, so 35% comfort over-weighted it. Comfort-first buyers get a "comfort matters most" priority in the tool, which re-weights to 40%.
Shoe desirability: brand-wide indices (the Lyst top 20, group revenue) undercount specialist shoemakers (Manolo, Louboutin, Gianvito Rossi). Demand and insider recognition for shoe categories are re-measured within the category: editor "best heels" consensus across outlets, Lyst hottest products in shoes, waitlists, and named-icon status (Hangisi, So Kate, Gianvito 105).

## Revision 2026-12-01 (2): popularity bias and the market-reputation gate
Problem (user): popular brands get penalized just for having reviews. A brand with 300 reviews shows 15 complaints; a niche brand with 4 reviews shows none and looks cleaner. Exposure is not a defect.
Rules:
1. Complaints are rates, never counts: defect mentions / n, compared with the category's typical rate for that defect. Report n beside every rate.
2. A complaint counts only against the piece it is about. Complaints about a different style or height (e.g. 120mm So Kate pain counted against the Kate 85) are excluded or kept in a separate note.
3. Sample-size shrinkage on outcome criteria (comfort, durability, consistency): score = category median + (raw - median) * n / (n + 20). This applies both ways: a thin rave is shrunk as much as a thin complaint, so silence gets no edge.
4. "Quality has slipped recently" claims need a dated before-and-after from 3+ independent owners, and they go into a caveat or the vintage note, not into the current score, unless the same complaint shows up in at least the category's typical rate.
5. MARKET-REPUTATION GATE (an independent reviewer, run per category before anything ships):
   a. Blind to our scores, it builds a reputation consensus from sources a field expert would trust: cobblers and repair shops, stylists and personal shoppers, editor consensus lists, resale-desk commentary, long-running enthusiast forums. Output: tiers (top, strong, middle, weak), with sources.
   b. It then compares our ranking with that consensus. Every brand more than one tier off gets a written diagnosis: either (i) an evidence-backed reason we differ, which ships in the tool as a "what the label doesn't tell you" note, or (ii) a method bug (popularity bias, wrong level of measurement, off-spec piece, thin sample), which gets fixed in the METHOD and applied to every brand.
   c. Never fixed by moving a single brand. The reviewer never sees the user's or Nicole's views.

## Clarification 2026-12-01: mill and tannery disclosure
Naming a mill or tannery is transparency, shown in the tool. It never moves a score. (Several agents applied the old v2 0.5 deduction; the pipeline undoes it wherever the evidence text records it.)

## Revision 2026-12-01 (3): reputation prior and the ship bar (user, 01:22: "you lose trust when you put something that is obviously wrong")
1. Expert reputation is evidence (top of the hierarchy: hands-on expert evaluation). Each brand starts from a prior set by its blind consensus tier for that category: top 8.3, strong 7.6, middle 6.9, weak 6.2, no consensus = category median. Our piece evidence then moves it: q = prior + (q_evidence - prior) * w, w = coverage * n_strength, where n_strength = n/(n+20) over the pieces' outcome samples (minimum 0.25 when only spec and photo evidence exists). Brands without enough evidence to score are ranked on the prior and labeled "rests on reputation".
2. Ship bar, applied before ANY ranking is shown to the user, including provisional ones: a blind senior-buyer read of the top 10. If a reference brand of the category sits outside the top 10, or a brand the market treats as mid-tier sits in the top 3, without a written, evidence-backed reason, it does not ship; it is a method bug. Provisional rankings are not shared before passing this bar.
3. Coverage of the category: the brand list must include the category's reference brands (from the consensus "missing" lists).

## Addendum 2026-12-01 (user request): second core piece for handbags and cashmere
Both lists were built on one reference item per house. To smooth single-item noise, each house gets 1 to 2 more CORE pieces, scored with the same criteria as the locked lists:
- handbags: Leather 35, Construction 30, Durability 20, Finishing and consistency 15. Core means the house's defining leather bag for this buyer (Goyard: a leather piece if one is core, otherwise the Saint Louis/Saïgon honestly scored with the canvas fibre rule; Prada: the Galleria in a non-Saffiano leather if sold; Fendi: the Peekaboo; Loro Piana: the Extra Bag or Bale).
- cashmere_knit: Fiber 35, Yarn and knit 25, Durability 25, Finishing and consistency 15. Record garment weight (g), ply and gauge wherever published. Add Hermès.
Output goes to research_v3/handbags_*.json and research_v3/cashmere_knit_*.json in the v3 schema. The locked lists stay live until the user signs off on a before-and-after comparison.
