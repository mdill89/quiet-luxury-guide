# Method review: women's designer quality / desirability / price ranking

Reviewer: independent methodology review, 2026-11-30.
Scope: rubric.md (all revisions), pipeline.py, scored.json, research/ (base, additions, refinement, desirability_8b), blind_scored/.

How the numbers below were produced. The original pipeline.py was not edited. A copy with switches for each rule lives at `review/pipeline_rev.py`; `review/scen.py` runs a scenario and compares it to baseline; `review/robust.py` runs the weight grid; `review/out/*.json` holds every scenario's output. Research files were still being written while this review ran (the 8b desirability files for flats, heels and boots, and `additions/loro_piana_bag_check.json`, landed between 23:00 and 23:07). All figures use a frozen snapshot taken at 23:08 (`review/snap/`). With no switches set, the copy reproduces the live pipeline exactly. "rho" means Spearman rank correlation with baseline. "q" means final quality after shrinkage.

---

## 1. Systemic flaws, ranked by impact

### F1. Brands with insufficient evidence get ranked anyway, through a refinement "rescue" plus imputation from tiny samples split by price tier
**What the code does.** Rubric Step 3 says a brand with only materials evidence is `insufficient_evidence` and drops out of the rankings. In `score()`, any brand with q1 = None that has a refinement score is pushed back through `quality()` with a fake zero-weight criterion (`"__ref": {"score": 3}`) so it clears the `n_known >= 2` test. Every other build criterion is then filled with `impute_table()` values. Those are medians of evidenced peers in the same price quartile, falling back to the category median when the tier has fewer than 3 peers. In thin categories that median rests on 1 to 4 brands:
- Heels, Construction: 4 of 30 evidenced (Sarah Flint, Larroudé, Sam Edelman, Schutz). All 26 others, Manolo and Gianvito included, inherit 3.0 from those four contemporary brands.
- Coats, Finishing: 1 of 32 evidenced (Max Mara's 4.0). The other 31 coats get 4.0.
- Boots, Construction: the tier-1 ($468 to $842) median is **5.0**, because Goodyear-welted heritage boots fill that tier. Fashion boots at the same price inherit a welted-boot score: Aeyde 8.5 build, Isabel Marant 8.5, By Far 8.25.

Rubric Step 3 says missing criteria should be dropped and the rest re-weighted. The code imputes instead, so code and rubric disagree. The `impute_table` docstring also promises a 0.5 non-disclosure discount that the code never applies.

**Distortion (measured).** With the rescue turned off (`no_rescue`):
- Boots quality top 10: only 4 of 10 survive. Gianvito Rossi (#1), Aeyde (#3), Paris Texas, By Far, Toteme and Louboutin are all rescued brands.
- Heels: 9 of 30 brands have no rankable build evidence. That includes **The Row, #1 overall in heels**, and Alaïa (#3 by quality).
- Flats: 5 of 26 (Roger Vivier #3 by quality, Le Monde Béryl #6, Khaite, Miu Miu, Aeyde).

With category-wide imputation instead of tiers, Isabel Marant boots fall 11 to 18 and Aeyde 3 to 7. Re-weighting (the rubric's own rule) gives rho 0.90 to 0.95 in heels, boots, cashmere and handbags.

**Fix.** Drop the `__ref` rescue. Show such brands as "unrated: build evidence missing". Impute only from category-wide medians, and only when at least 8 peers are evidenced; otherwise re-weight as the rubric says. Never impute by price tier. Show the share of weight that is imputed next to every score.

### F2. Shrinkage toward the price-tier median puts a price prior inside a price-vs-quality tool, and compresses the scale
**What the code does.** Every q is shrunk toward the median of its price quartile: weight 0.8 for medium confidence, 0.6 for low. **No brand in any category is rated "high" confidence**, so every score is shrunk, and 40 to 80% of brands per category get the heavy 0.6. A low-evidence expensive brand is pulled toward expensive peers and a cheap one toward cheap peers. That is a prior that price predicts quality, and the value score then subtracts price again. It also compresses scores. Loro Piana cashmere goes from 8.70 to 8.34. Spread from the top score to the median is 0.5 points in flats and 0.6 in heels. The value list's `FLOOR = 8.0` is cleared by 0 brands in denim, tees and flats and by 1 to 3 elsewhere, so the printed value lists are mostly empty.

**Distortion.** Shrinking to the category median instead (`shrink=category`): rho 0.95 to 0.99, with moves like Abercrombie denim 12 to 8, Studio Nicholson trousers 12 to 6, and Carmina flats 7 to 3.

**Fix.** Shrink toward the category median, or don't shrink and show confidence bands instead. Calibrate confidence so that "high" exists. Set FLOOR as a percentile, not an absolute number.

### F3. The mill "addback" rewards non-disclosure and is driven by free-text matching
**What the code does.** `mill_addback()` adds +0.5 to the materials score of any brand whose mill or tannery is unknown, unless a "binding" composition gate shows up in the gate text. It assumes a -0.5 deduction was applied earlier. That deduction was only systematically recorded for coats and trousers (`anchor_before_mill_penalty`). In handbags, cashmere, tees, flats, boots and heels, scorers did not deduct (the handbag blind pass, for example, has no mill penalty), so the addback is a free +0.5. It lands on 75 to 90% of brands and skips exactly the brands that name their mill.

Two more defects:
- The addback can break disclosure caps. Cashmere "grade undisclosed -> max 3.5" becomes 4.0 for Khaite and Gabriela Hearst.
- The "binding" test is a substring search over gate notes. Notes that say a gate did **not** fire still block the addback: Khaite denim ("elastane over 2% ... not fired: exactly 2%"), Agolde ("lyocell gate ... would fire on ... v1"), Mother, Citizens of Humanity, RRL, Weekend Max Mara and Theory coats ("not fired"), Valextra ("unconfirmed, not applied").

**Example.** Barrie names Todd & Duncan as its spinner, so it gets no addback and stays at the 3.5 grade cap. Vince (spinner and grade unknown) goes 3 to 3.5, and Khaite cashmere goes 3.5 to 4.0. Johnstons of Elgin, which spins in-house, also gets nothing.

**Distortion.** Turning the addback off where no deduction was recorded: cashmere rho 0.94, Barrie 12 to 6, Chinti and Parker 18 to 9, Johnstons 8 to 5. Tees rho 0.95. Fixing only the parser: Valextra 14 to 9 in handbags, and +0.25 to 0.31 q for Agolde, Khaite denim, Weekend Max Mara and Theory.

**Fix.** Apply the addback only where `anchor_before_mill_penalty` or an equivalent field records a deduction. Store gates as structured `{gate, fired: bool, binding: bool}`. Never let the addback lift a score above a disclosure cap.

### F4. Desirability's wider scale makes it dominate "overall", well past its nominal weight
**What the code does.** Overall = (1 - w) x q + w x des, on raw scales. After shrinkage and imputation, q has a standard deviation of 0.4 to 0.85. Desirability's is 1.0 to 1.5. The weight that actually drives the ranking is much larger than the one set:

| category | nominal desirability weight | SD q | SD des | effective desirability weight | resale imputed |
|---|---|---|---|---|---|
| handbags | 0.50 | 0.58 | 1.36 | **0.70** | 19/33 |
| heels | 0.45 | 0.40 | 1.09 | **0.69** | 0/30 |
| flats_loafers | 0.40 | 0.50 | 1.22 | **0.62** | 2/26 |
| boots | 0.45 | 0.84 | 1.13 | 0.53 | 0/28 |
| coats | 0.40 | 0.85 | 1.14 | 0.47 | 21/32 |
| denim | 0.15 | 0.48 | 1.50 | 0.36 | 0/20 |
| cashmere_knit | 0.20 | 0.51 | 1.03 | 0.33 | 23/26 |
| trousers | 0.20 | 0.75 | 1.49 | 0.33 | 0/28 |
| tees_and_tops | 0.15 | 0.51 | 1.25 | 0.30 | 0/17 |

**Example.** Manolo Blahnik is #1 on quality in heels but 8th overall. Standardizing both axes before blending (`zblend`) moves Manolo 8 to 2, Gianvito boots 9 to 6, and Delvaux handbags 15 to 9.

**Fix.** Z-score q and des within each category before blending, or reset the nominal weights so the effective weights match intent. Publish the effective weights.

### F5. Missing resale is treated as bad resale; resale sources and years are mixed; one recorded figure is ignored
**What the code does.** In categories that use resale, a brand with no resale data gets the category's 25th-percentile resale score. In handbags that is 6.0 against a median of 8.8, and it applies to 19 of 33 brands: Loro Piana, Phoebe Philo, Delvaux, Launer, Alaïa, Khaite and others. Resale data exists mainly for famous brands, so the penalty lands on brands that are simply less traded, not on brands that hold value badly. Sources are also mixed by year and type:
- Gucci, Saint Laurent and Prada use Rebag Clair 2021 brand charts.
- The Row, Goyard and Miu Miu use Clair 2025, a year when The Row's figure jumped from 59% (2023) to 97% (2025).
- Chanel uses SACLAB item-level 74% against EU retail, even though the same file cites Rebag's brand-level 92%.
- Shoes use TRR asking prices, not sold prices.

**Bug.** `additions/*_check.json` sets `resale_retention_pct` (Loro Piana bag: 92%), but `desirability_rows()` only reads `resale_score`. Loro Piana's 92% is ignored and it gets the 6.0 imputed value.

**Distortion.** Wiring in Loro Piana's 92%: handbags overall 9 to **3**. Using Rebag's 92% for Chanel instead of SACLAB's 74%: Chanel 10 to **5**. Dropping imputed resale instead of using p25: Loro Piana bags 9 to 5, Prada coats 8 to 15, The Frankie Shop coats 31 to 22.

**Fix.** Impute missing resale at the category median, flagged, or drop it and re-weight. Use one source and one year per category (Rebag Clair 2025 for bags), at item level only if it exists for every brand. Convert any recorded pct to a score in the loader.

### F6. One fact is counted several times: a defect thread across criteria, and build re-scored as refinement
**What the code and rubric do.**
1. Step 6b scores Durability **and** Finishing "primarily from defect-mention rates", so one complaint thread hits 35 to 40% of the weight. Scorers also let the same anecdotes into Construction and Leather, which the anecdote clamp does not cover. Before its targeted check, one PurseForum thread set Loro Piana's handbag Construction (3/2.5), Durability (2.5) and Finishing (3). Chanel's construction and durability both cite the same plating-fade and stitching reports, and one source sits under three criteria. A scan found 70 brand records with the same source cited under 3 or more criteria, or negative wording in 2 or more criteria.
2. Refinement re-scores build. Correlation between paired build and refinement sub-scores, same brands:

   | pair | r |
   |---|---|
   | coats Cloth vs Hand and surface of cloth | 0.91 |
   | trousers Cloth vs Hand and surface of cloth | 0.89 |
   | trousers Construction vs Tailoring finish | 0.91 |
   | trousers Construction vs Details and lining | 0.85 |
   | boots Upper leather vs Leather selection and finish | 0.72 |
   | heels Upper leather vs Leather selection and finish | 0.65 |
   | flats Upper leather vs Leather selection and finish | 0.66 |

   In coats, Construction's effective weight is about 0.39, against the 0.30 the rubric sets.
3. The same fact pulls opposite ways. In flats, Construction (Goodyear or welted earns credit) and "Weight and flexibility" (stiff welted shoes are penalized) correlate at r = -0.68 (n = 9).

**Distortion.** Scoring Loro Piana's bag Construction from the build only (3.5) moves it from 19 to 12 on handbag quality. The later targeted check did exactly this for Loro Piana alone and moved it to 6. That shows the size of the effect, and that it was corrected for one brand only (see F8).

**Fix.** Each defect report goes into exactly one outcome criterion. Durability and Finishing either get disjoint evidence rules or are merged into one weighted criterion. Construction is scored from build evidence only. Refinement keeps only what build does not measure (cut and drape, last and silhouette, pressing), or its blend weight is cut to 0.2 to 0.3.

### F7. Negative evidence is searched for harder than positive, so visibility is penalized while missing outcomes score as "average"
**What the method does.** The red-team step requires an active search for decline and defects on every brand, but there is no matching search for positive long-term reports. Brands with big owner communities (Chanel, Loro Piana, Louis Vuitton, Johnstons, Agolde) produce defect threads. Obscure brands produce nothing, get null outcomes, and then get imputed medians (F1). Delvaux and Launer are #2 and #3 on handbag quality with Durability and Finishing **imputed**, and with Construction 4.5 resting on brand copy ("64-piece build", "one craftsperson per bag"). The unverified-claim rule (cap 3.5) was applied to Brunello Cucinelli and Max Mara coats but not to these later additions. Fiber claims are also taken at face value (Lisa Yang "14 micron", Jenni Kayne "Grade A 15.5 micron", leading to Fiber 4.5 to 5.0), while construction claims are capped.

The anecdote clamp (3.0 to 4.5 when n < 20) actually softens single bad reviews in the outcome criteria. So the owner's "harsh on negative reviews" complaint is real, but it comes from the double counting in F6 and from searching only for negatives, not from the clamp.

**Fix.** Require a matching positive-evidence search (long-term owner reports, repair-shop comments) and record both counts. Apply the unverified-claim cap to every criterion, materials included (spec claims with no third-party source cap at 4). Score outcomes from defect *rates* with a denominator; a count of hits from a thread titled about quality decline is not a rate.

### F8. The scoring passes are not consistent: blind pass, targeted checks, calibration step
- **The blind pass is harsher on average** (mean q1 - q2: +0.37 boots, +0.31 denim, +0.27 flats, +0.26 heels, +0.19 handbags). Brands that skip it keep the higher first-pass score. These are `_locked` targeted checks (Brunello Cucinelli coats, Loro Piana bags), late additions (Alaïa and Manolo flats, Miu Miu heels, Pringle, Moussy, Gabriela Hearst, Burberry, J.Crew, Stella McCartney and Fleurette coats) and rescued brands. That is worth roughly +0.1 to 0.2 q.
- **The blind pass is not independent.** It re-scores the first pass's own evidence text, so it tests scorer calibration, not whether the evidence is reliable. Refinement and desirability have no second pass at all.
- **Targeted checks go one way.** Re-checks are run on brands the owner thinks are too low (the Brunello Cucinelli coat check, the Loro Piana bag check). Step 7 only re-checks when Loro Piana or Brunello Cucinelli score *low*, never when a contemporary brand scores high. One-directional checks will drift the rankings toward the owner's priors.
- **Brand-level desirability varies by category.** The Row's full-price discipline is 9 in trousers, denim and tees but 5 in coats, cashmere and flats, under the same brand-wide sale policy.

**Fix.** Run the blind pass on every scored brand, including locked ones, and re-run the blind pass after any targeted check. Whenever a brand gets a targeted check, run the same protocol on its two nearest competitors. Score brand-wide desirability components once per brand.

### F9. Desirability measures popularity in places and taste in a way that barely discriminates
- "Demand" uses the Lyst brand ranking, which is driven by bags, even for shoes and apparel. Prada's boot demand cites Prada's bag-led Lyst #1, and Uniqlo has demand 8. In tees, Uniqlo's desirability (6.27) beats Sunspel's (4.87).
- "Taste" is mostly logo absence, so mass brands score 9 to 10 (COS 10, Uniqlo 9, Zara-tier), and it separates mainly by penalizing house branding (Chanel 5, Goyard 3, LV 4). For a quiet-luxury buyer, logo absence is necessary but not sufficient.
- Before the 8b shoe files landed (23:00 to 23:03), shoes were scored on the hype profile (Lyst plus resale only). Any output generated before then is from a different method.

**Fix.** Measure demand within the category (product-level Lyst or retailer sell-through), not brand-level. Split "taste" into logo discretion and canon recognition, or merge the canon part into insider recognition.

### F10. Reference items and prices that don't represent the brand or aren't comparable
- Heel heights fall outside the rubric's 70 to 100mm band: Ferragamo Vara 30mm, Roger Vivier 45mm, Aeyde 35mm kitten, Reformation 38mm. These are compared on "Comfort and fit" against 85 to 100mm stilettos. Dior's reference is an embroidered cotton slingback scored on an *upper leather* criterion.
- Boots: Hermès is a knee-high Jumping boot at $3,175, Loro Piana is the beaver-fur-lined Open Walk at $2,950, Stuart Weitzman is the 5050 over-the-knee, and Prada is the Monolith combat with a nylon pouch (which scores 1.5 on Last and silhouette by design). These are not core ankle boots.
- Handbags: Loro Piana's L19 is a small pouch, not the "mid size" the rubric asks for. Hermès's Picotin is a defensible choice given Birkin and Kelly aren't buyable at retail, but it should be flagged.
- Brunello Cucinelli coat price is CHF converted **including Swiss VAT**, where US prices exclude tax. That overstates price by about $700, which affects tier, value and shrink.

**Fix.** Enforce the reference-item spec (heel band, ankle height, mid size) or score two items. Strip VAT from converted prices.

---

## 2. Face-validity check by category

Consensus sources used (paraphrased): Wallpaper's best-knitwear list ([wallpaper.com](https://wallpaper.com/fashion-beauty/worlds-best-knitwear-brands)); Rebag Clair 2025 coverage ([FashionUnited](https://fashionunited.com/news/retail/second-hand-the-row-follows-close-behind-hermes-and-goyard-with-97-percent-retention-rate/2025121169605)); PurseBlog and PurseForum on Chanel quality and price ([PurseBlog price increase](https://www.purseblog.com/chanel/chanel-price-increase-2025/), [PurseForum defects thread](https://forum.purseblog.com/threads/chanels-rise-stall-defects-difficulties-deflection-formerly-the-19-tote-saga-thread.1054427/page-49), [Who What Wear on the Classic Flap](https://whowhatwear.com/chanel-classic-flap-bag)); Gentleman's Gazette loafer test ([link](https://www.gentlemansgazette.com/best-loafers-at-every-price/)); Tatler Asia classic shoe investments ([link](https://www.tatlerasia.com/style/fashion/classic-luxury-shoes-worth-the-investment)); Who What Wear on Manolo ([link](https://www.whowhatwear.com/best-manolo-blahnik-shoes)), Max Mara coats ([link](https://www.whowhatwear.com/max-mara-coat)), white tees ([link](https://www.whowhatwear.com/best-white-t-shirts-for-women-uk)), designer denim ([link](https://whowhatwear.com/womens-designer-jeans)) and editors' boot brands ([link](https://whowhatwear.com/best-designer-boots)).

Classification: **(a)** backed by evidence, keep; **(b)** method artifact, with the rule responsible.

**Cashmere knit.** Current quality top 10: Loro Piana, Brunello Cucinelli, Lisa Yang, Jenni Kayne, Khaite, Vince, Gabriela Hearst, Johnstons, Prada, Allude. Consensus (Wallpaper; specialist forums) puts Loro Piana, Brunello Cucinelli, Johnstons and Barrie at the top.
- Loro Piana and Brunello Cucinelli at #1 and #2: (a).
- Jenni Kayne and Vince above Johnstons and Barrie, and Barrie at 12: **(b)**. Causes: the mill addback inversion (F3), fiber marketing claims accepted uncapped (F7), Jenni Kayne given Durability 3.5 for a style launched in 2026 with no 6-month reports (breaks rubric Step 4), and Johnstons' durability lowered by a larger review sample (F7). With F3 fixed: Johnstons 8 to 5, Barrie 12 to 6.
- The Row at 20th on quality: mostly (b), a disclosure gate plus no addback benefit. Overall rank swings 3 to 16 under weight changes, the most fragile entry here.

**Tees.** Quality: Asket, Leset, Uniqlo, Sunspel, Kotn. Who What Wear's months-long test names Leset best luxury tee and recommends COS, Uniqlo and Asket, so the quality list is (a). Uniqlo at #2 *overall* for a quiet-luxury tool is (b): the desirability weight is 0.15, and Uniqlo's hype-driven demand of 8 puts its desirability above Sunspel's (F9).

**Trousers.** Loro Piana, The Row, Ralph Lauren Collection, Celine, Saint Laurent at the top: (a), and robust (top 3 stays inside ranks 1 to 4 in every scenario). Caveat: Durability is evidenced for 2 of 29 brands, so this is a materials plus construction ranking presented as full quality.

**Denim.** Quality: A.P.C., Levi's Made in Japan, Re/Done, The Row, Toteme. Editors' investment list is Agolde, Citizens of Humanity, Re/Done, Khaite, Mother, Frame, Toteme. A.P.C. and Levi's MIJ leading on fabric is (a) on a fabric rubric. Khaite and Agolde low is partly (b): the gate-parser bug (F3) costs them 0.24 to 0.31. Partly it is a weighting choice: Fabric at 40% rewards rigid selvedge, while this clientele buys denim for fit. Consider adding a fit or cut criterion.

**Coats.** Quality: Max Mara, RL Collection, Celine, Loro Piana, 'S Max Mara, Agnona, Saint Laurent, The Row, Brunello Cucinelli (9). Overall: The Row, Max Mara, Loro Piana, RLC, Brunello Cucinelli (5). Max Mara's 101801 as the benchmark investment coat is (a), and it matches editors. The owner's hypothesis on Brunello Cucinelli is **mostly not supported**:
- Its reference coat is 90/10 wool-cashmere against 100% cashmere for Celine and RLC: (a).
- The unverified-claim cap was applied to it and to Max Mara alike: (a).
- Its measured resale (19%) and outlet presence are real: (a).
- Artifacts are small: VAT-inclusive price (F10), Finishing imputed from one brand (F1), Max Mara alone having outcome evidence. Overall rank holds at 5 to 6 in every scenario.

The weak spot in coats is that **Construction is 3.5 for every luxury coat**, so the criterion doesn't discriminate and refinement does the work (F6).

**Handbags.** Quality: Hermès, Delvaux, Launer, Loewe, Louis Vuitton, Loro Piana (post-check), The Row. Overall: Hermès, The Row, Loewe, Phoebe Philo, Bottega Veneta, Celine, LV, Goyard, Loro Piana, Chanel.
- Hermès #1 and The Row #2 overall: (a). Rebag 2025 puts The Row at about 97% average retention, behind only Hermès and Goyard.
- Delvaux and Launer at #2 and #3 on quality: **(b)**. Construction 4.5 rests on brand copy, and outcomes are imputed (F1, F7).
- Chanel at 22 of 33 on quality: largely (a). PurseForum and PurseBlog document QC complaints and price rises without quality change, though editors still treat the flap as an investment icon. The triple counting (F6) and the 74% vs 92% resale source choice (F5) push it lower than the evidence supports. On the Rebag figure it moves 10 to 5 overall.
- Loro Piana at 9 to 10 overall: **(b)**. The ignored 92% resale (F5 bug) and pre-check triple counting (F6) caused it. Fixed, it is #3 overall. The owner's hypothesis holds for Loro Piana; for Chanel only on desirability.

**Flats and loafers.** Quality: Crockett & Jones, Manolo, Roger Vivier, Alaïa, Hermès, Le Monde Béryl, Carmina, Loro Piana, The Row, J.M. Weston. Overall: Chanel, The Row, Alaïa, Hermès, Loro Piana.
- Heritage makers at the top of quality: (a). Specialist testers (Gentleman's Gazette) say the Gucci loafer is bought for its design, not its workmanship, and Goodyear or welted build is documented for Crockett & Jones, Carmina and Weston. The owner's "heritage over-ranked" hypothesis is **rejected** for flats. Heritage makers sit at 8 to 13 overall, which is where the quiet-luxury desirability weight should leave them.
- Roger Vivier and Le Monde Béryl in the quality top 6: (b), the F1 rescue.
- Gucci at #3 overall in the earlier hype-profile output: (b), F9; the 8b profile fixed it.

**Heels.** Quality: Manolo, Gianvito, Alaïa, The Row, Stuart Weitzman. Overall: The Row, Chanel, Prada, Khaite, Miu Miu, Bottega, Alaïa, Manolo (8).
- Manolo and Gianvito at the top of quality: (a). Classic-investment lists name Manolo, Louboutin, Chanel slingbacks and Ferragamo Vara.
- The Row #1 overall with no build evidence: **(b)**, F1.
- Manolo 8th overall: partly (a), since it is discounted 30 to 50% at NAP and Mytheresa and its resale is about 32%. Mostly **(b)**: desirability's effective weight is 0.69 (F4). Under z-blend it is #2, and after all fixes #1.
- Heel quality also barely discriminates (SD 0.40) because Construction, Durability and Finishing are evidenced for only 4 or 5 of 30 brands. A build-only ranking has rho 0.37 with the current one, so heel "quality" is mainly photo-judged refinement.

**Boots.** Quality: Gianvito, Khaite, Aeyde, Crockett & Jones, Paris Texas, By Far, Toteme, R.M. Williams, Louboutin, Paraboot. Overall: Khaite, The Row, Loro Piana, Brunello Cucinelli, Aeyde.
- Khaite and The Row leading overall: (a). Editors' go-to boot brands are Khaite, The Row, Prada, Toteme and Jimmy Choo.
- Six of the quality top 10 rescued from insufficient evidence, Aeyde, By Far and Isabel Marant inheriting a welted-boot construction score, Prada 24th via a combat-boot reference: **(b)**, F1 and F10.
- Heritage makers: they are *under*-ranked overall, not over. With fixes, R.M. Williams, Crockett & Jones and Paraboot enter the overall top 7. That partly reflects excluded fashion brands awaiting evidence, so present them as unrated, not as worse.

---

## 3. Sensitivity analysis

Scenarios (all on the 23:08 snapshot): desirability weight ±0.15; z-scored blend; desirability component weights (original 8b, equal, low-demand); missing resale at the median; build/refinement share 0.3 and 0.7; plus the rule changes from section 1. Full output: `review/scen_results.txt` and `review/robust.txt`.

**Rank range of the current overall top 10 across 10 weight scenarios** (current rank: min to max):
- Robust (moves 2 places or fewer): Hermès 1:1-1 and The Row 2:2-2 (handbags); Loro Piana 1:1-1 and Brunello Cucinelli 2:2-2 (cashmere); The Row and Max Mara 1:1-2, Loro Piana 3:3-3, RLC 4:4-4, Brunello Cucinelli 5:5-6 (coats); Loro Piana and The Row 1:1-2, RLC 3:3-4, Brunello Cucinelli and Bottega 6/7 fixed (trousers); Khaite and The Row 1:1-2 (boots); Asket, Uniqlo, Leset (tees); The Row 1:1-1 (heels, robust to weights but not to the evidence rule).
- Fragile: The Row cashmere 5:3-16; Gianvito boots 9:3-14; Manolo heels 8:2-10; Prada coats 8:8-15; Levi's MIJ denim 3:2-8; Goyard 8:5-11 and Chanel 10:6-12 (handbags); Miu Miu flats 7:6-12; Kotn tees 10:5-12. Chanel also moves 10 to 5 on the resale-source choice alone.

**Quality vs desirability blend.** ±0.15 on the desirability weight gives rho 0.91 to 0.98 per category. The most sensitive are tees (0.91) and denim (0.92), where The Row swings 1 to 4 (denim) and 4 to 1 (tees). The larger issue is that nominal weights understate desirability's real influence by 15 to 25 points in handbags, heels and flats (F4).

**Build vs refinement blend.** Apparel is insensitive (coats rho ≥ 0.97 at 0.3 / 0.7 / 1.0 build share; trousers ≥ 0.99). Shoes are not:

| category | build share 0.7 | build share 1.0 |
|---|---|---|
| boots | rho 0.91 | rho 0.73 (Isabel Marant #1, from imputation) |
| flats | rho 0.92 | rho 0.60 (Carmina, Weston, C&J top 3; Manolo 2 to 19) |
| heels | rho 0.92 | rho 0.37 (Sarah Flint #1; Gianvito 2 to 22) |

Shoe quality rankings are mostly refinement. Refinement is mostly photo-read "Last and silhouette" and "Leather selection", which is close to a taste judgment. Treat shoe quality as provisional until there is Construction evidence.

**Desirability component weights.** Equal weights, the original 8b weights and the low-demand variant all give rho ≥ 0.96 in every category except tees (0.96). The component weights matter much less than the scale problem (F4) and the resale imputation and source choices (F5).

**Rule changes vs weight changes.** The evidence rules (rescue, imputation, addback, resale handling) move rankings more than any reasonable re-weighting. Fix the rules before tuning weights.

---

## Top 5 fixes to make before publishing

1. **Stop ranking brands that lack build evidence, and stop imputing by price tier.** Remove the `__ref` rescue. Impute only from category-wide medians with at least 8 evidenced peers, otherwise re-weight as rubric Step 3 says. Shrink toward the category median, not the price-tier median. Show the imputed share next to each score. This changes 6 of the boots quality top 10 and the #1 overall in heels.
2. **Fix the mill addback.** Apply it only where a deduction was recorded. Store gates as structured fired/binding flags instead of matching text. Never let it break a disclosure cap. Today it rewards non-disclosure: Barrie 12 to 6 and Johnstons 8 to 5 in cashmere when fixed. The parser bug costs Khaite and Agolde denim, Valextra and others about 0.25 q.
3. **Repair the desirability blend and resale data.** Z-score q and des before blending, or reset the weights so effective weights match intent (handbags and heels are now about 70% desirability, not 45 to 50%). Impute missing resale at the median, flagged, not p25. Use one resale source and year per category. Load recorded `resale_retention_pct` (Loro Piana bag 92% is ignored: 9 to 3 overall when fixed).
4. **Count each fact once.** A defect thread goes into one outcome criterion. Construction is scored on build only. Strip the refinement sub-criteria that re-score build (r = 0.85 to 0.91 in apparel), or cut refinement to 20 to 30%. Apply the unverified-claim cap to materials claims too (Lisa Yang, Jenni Kayne) and to late additions (Delvaux, Launer).
5. **Make the process symmetric and complete.** Blind-score every brand, including locked and late-added ones, and re-run the blind pass after targeted checks. Pair every owner-prompted re-check with the same check on two competitors. Add a positive-evidence search to the red-team step. Score brand-wide desirability components once per brand. Enforce the reference-item spec: 70 to 100mm heels, core ankle boots, mid-size bags, VAT-free converted prices.
