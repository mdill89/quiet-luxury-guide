# Category criteria audit: does the rubric measure what buyers, editors and owners judge?

Checked 2026-12-01. Inputs read only: `rubric.md`, the WEIGHTS / REF_W / QUALITY_BLEND / DESIRE_W settings in `pipeline.py`, `scored.json`, `research/*.json`, `research/refinement/*.json`. Neither rubric.md nor pipeline.py was modified. Impact numbers come from a throwaway copy of the pipeline in /tmp (it reproduces `scored.json` exactly, max difference 0.00 in every category) with only the proposed weights changed.

How to read "effective weight": for categories with a Build/Refinement blend, a criterion's real share of quality = its build weight x build share (plus any refinement sub-criterion x refinement share). Example: heels "Comfort and fit" is 25% of build, build is 40% of quality, so comfort is 10% of heel quality.

Source counts below are per category and per source *type* (buyer/retail expert, editor buying guide or long-term review, specialist publication, owner community). The tally column gives how many of the sources read for that category stress the factor. Search budget was 23 of 25 web searches; source depth is honest but not exhaustive, and is thinnest for boots and coats.

## Summary: gaps ranked by how much they distort the current ranking

| Rank | Category | Gap | Type | Measured distortion if fixed (overall rank) | Proposed fix |
|---|---|---|---|---|---|
| 1 | Denim | No fit or cut dimension; Fabric 40% and heritage Construction anchors reward rigid selvedge over what women buy jeans for | Missing dimension + Fabric/Construction over-weighted | Mean move 2.7 places, max 6 (conservative fit priors); mean 4.3, max 10 (wider priors). A.P.C. and Levi's MIJ fall from 1-2 to 3-7; Agolde, Toteme, Abercrombie, Citizens, Khaite rise 4 to 10 | Add "Fit and cut" 25%; Fabric 40 to 30; Construction 25 to 15; Durability 25 to 20 (adds stretch recovery) |
| 2 | Tees and tops | No fit or cut dimension; opacity not in anchors | Missing dimension | Mean 1.65, max 6. Leset and Éterne/Skims/James Perse up; Kotn and COS down. Top 4 holds | Add "Fit and cut" 20%; Fabric 35 to 30; Construction 25 to 15; Finishing 15 to 10; opacity into Fabric anchors |
| 3 | Heels | Comfort is 10% of quality while owners and editors put it first | Under-weighted | Mean 0.84, max 3. Stuart Weitzman 9 to 6, Sarah Flint 12 to 10, Miu Miu 5 to 3; Louboutin, Prada, Gianvito Rossi slip 1 to 2 | Build comfort 25 to 40%, blend 40/60 to 50/50 (comfort 20% effective) |
| 4 | Trousers | Cut and fit is only 12% effective and is scored for 12 of 29 brands; refinement is used for only 11 of 28 ranked trousers, so cut is absent for most of the list | Under-weighted, and missing in practice | Reweighting alone moves nothing (max 1 place) because the cut scores do not exist. True distortion unknown; concentrated in mid-table brands with no cut evidence (Max Mara, Victoria Beckham, Khaite, Prada, Bottega Veneta, Giuliva Heritage) | REF_W trousers: Cut 40 to 55%, Tailoring finish 40 to 25%; blend 70/30 to 60/40 (cut 22% effective); require a cut score for every ranked brand |
| 5 | Boots | Comfort is 4% of quality; refinement (mostly looks) is 60% | Under-weighted | Mean 0.2, max 2 (comfort scores are clamped 3 to 4.5 and evidenced for 14 of 31) | Build comfort 10 to 20%, Upper 25 to 20, Construction 35 to 30; blend 40/60 to 55/45 |
| 6 | Flats and loafers | Comfort is 7.5% of quality; editors rate comfort first | Under-weighted, low distortion | Mean 0.19, max 1 | Build comfort 15 to 25%, Upper 25 to 20, Finishing 15 to 10; blend 50/50 to 60/40 |
| 7 | Coats | Cut 12% effective, scored for 16 of 32 | Fine on weights; coverage gap | Reweighting moves max 1 place | Weights fine as is; score cut for all 32 |
| 8 | Handbags | Lining/interior and shape retention not named in anchors | Fine (anchor wording only) | None measurable (quality is 30% of overall) | Weights fine as is; add lining to Construction anchors, shape retention to Durability anchors |
| 9 | Cashmere knit | None | Fine | None | Fine as is |

**Known gap confirmed.** Denim and tees have no fit or cut dimension, and nothing in `research/denim.json` or `research/tees_and_tops.json` records fit evidence (0 to 3 passing mentions per brand, none scored). Every editorial source read for denim puts fit first, and fit ties with fabric weight as the most-cited tee factor. The prior method review (`review/method_review.md`, Denim face-validity) reached the same suspicion; this audit confirms it with sources and measures it.

**Housekeeping (not a criteria gap, but it misleads readers of the rubric).** `rubric.md` says coats and trousers blend Build/Refinement 55/45 and the apparel refinement includes "Hand and surface of cloth" 15%. `pipeline.py` uses 70/30 and drops Hand and surface (cloth is already scored in Cloth). The pipeline is the defensible version; the rubric text should be brought in line.

**What I deliberately did not add:** "style", "versatility", "silhouette as trend" (desirability), "price per wear" (price), "brand heritage" (desirability), "wash colour" as its own criterion (it is a finishing question). Fit is not desirability: it is a property of the pattern that owners report consistently across bodies, and it is scorable from returns-for-fit, fit polls and try-on reviews without reference to hype. The guard is in the anchors: score pattern quality and consistency, never "flattering on the editor".

---

## 1. Cashmere knit

**What matters (sources: 1 specialist, 2 editor, 1 owner community, 1 academic/expert roundup)**

| Factor | Sources stressing it (of 5) |
|---|---|
| Fiber length, fineness, purity | 3 (Permanent Style, Fashionista experts, editor roundup via fiber talk) |
| Pilling / performance over time | 4 (Permanent Style, Who What Wear, Fashionista, PurseForum) |
| Density, weight, ply | 3 (Permanent Style density; Fashionista ply; WWW weight) |
| Softness / hand | 2 (WWW most-mentioned; Permanent Style warns instant softness can signal shortcuts) |
| Fit / silhouette | 2 (WWW 3 of 7 picks, framed as oversize vs boxy style; PurseForum 1 post) |
| Finishing / consistency | 1 (PurseForum, House of Bruar inconsistency) |

**Comparison.** Fiber 35, Yarn and knit 25, Durability 25, Finishing 15 matches the sources: Permanent Style names fiber length, density and purity as what decides quality and says behaviour after wear and washing is the real test, which is the Durability criterion. Softness is already covered by the Fiber anchors. Fit appears only as a style choice (oversized vs boxy) on a plain crewneck reference: that is taste, not quality.

**Gaps:** none. **Proposed weights:** fine as is.

**Impact:** none.

**Sources**
- Permanent Style, value for money in cashmere: https://www.permanentstyle.com/2009/12/get-value-for-money-in-cashmere.html
- Who What Wear, viral cashmere sweaters tested (Bailey Burke, Dec 2025): https://www.whowhatwear.com/fashion/jumpers-sweaters/viral-cashmere-sweaters-winter-2025
- Fashionista, knitwear fabric content guide (FIT, SCAD faculty quoted): https://fashionista.com/2023/12/knitwear-fabric-content-sweater-shopping-guide
- PurseForum, high-quality cashmere thread: https://forum.purseblog.com/threads/recommendations-for-high-quality-cashmere.1060416/page-5

---

## 2. Tees and tops

**What matters (sources: 4 editor tests, 1 owner/insider roundup)**

| Factor | Sources stressing it (of 5) |
|---|---|
| Fit and cut (true to description, length, boxy vs fitted, sleeve) | 5 (NBC Select formal criterion; CNN Underscored formal; WWW; Best Edit substack 4 of 5 respondents; WWW non-sheer) |
| Post-wash performance (shrink, collar warping, twist) | 4 (NBC formal; CNN formal; WWW; Best Edit 3 of 5) |
| Fabric weight / substance | 4 (WWW non-sheer; Best Edit 4 of 5; CNN; NBC) |
| Opacity | 3 (CNN formal; WWW non-sheer is the whole premise; Best Edit 2 of 5) |
| Neckline shape | 3 (NBC; WWW; Best Edit 2 of 5) |
| Softness / hand | 2 (NBC; Best Edit) |

**Comparison**
- Fit and cut: **missing dimension.** It is a formal test criterion at NBC Select and CNN Underscored and the most-cited factor among insiders. Not in WEIGHTS, not in the research files.
- Fabric 35%: slightly **over-weighted** once fit exists; keep it first.
- Opacity: not a separate dimension; fold into Fabric anchors (an opaque white at its weight is a fabric property).
- Construction 25%: **over-weighted.** Sources discuss neck binding mainly through how it survives washing, which Durability already scores. Stitch density and coverstitching are rarely what owners report.
- Durability 25%: fine. Post-wash shrink and collar are formal tests.
- Finishing and consistency 15%: slightly over-weighted once sizing consistency moves into Fit.

**Proposed weights (sum 100)**
| Criterion | Old | New | Why |
|---|---|---|---|
| Fabric | 35 | 30 | Still the top single quality factor; add opacity to anchors |
| Fit and cut | 0 | 20 | Formal criterion at two testing desks and top insider factor |
| Construction | 25 | 15 | Overlaps Durability on collars; low owner salience |
| Durability | 25 | 25 | Shrink, collar and twist after washing are the core tests |
| Finishing and consistency | 15 | 10 | Sizing consistency now scored under Fit |

**Fabric anchor addition:** 5 includes "opaque in white at its weight under daylight"; 1 includes "sheer in white".

**New dimension: Fit and cut (tees)**
- 5: Pattern consistently praised across independent try-ons and owner reviews for shoulder placement, body width, length and neckline proportion; true to the stated fit (boxy, regular, slim); sizing consistent across colours and seasons.
- 4: Widely praised with one recurring caveat (runs long, sizes down, neckline wider than expected).
- 3: Ordinary block; mixed fit reviews; works for some builds.
- 2: Frequent fit complaints (shoulder seam falls wrong, boxy where sold as regular, short body), notable returns for fit.
- 1: Widely reported poor or inconsistent pattern; fit changes noticeably after first wash.
- Evidence: editorial try-on tests with stated methodology (NBC Select, CNN Underscored, Who What Wear), retailer fit-feedback bars and review fit tags (Nordstrom, Net-a-Porter size notes), owner reviews with height and size, on-body photos. Shrink-driven fit change counts in Durability, not here. Require 2 independent sources; brand copy alone caps at 3.5 (same as the unverified-claim rule).

**Likely impact** (fit priors from the sources above: Leset 4.5; The Row, Skims, James Perse, Éterne 4.0; Khaite, Asket, Uniqlo, Sunspel, Jil Sander+, Petit Bateau, Jenni Kayne 3.5; COS, Kotn, Madewell, Everlane, Gap 3.0. These are estimates for sizing the change, not scores.)
- Mean overall rank move 1.65, max 6. Top 4 unchanged in membership: Asket 1, Leset 3 to 2, Uniqlo 2 to 3, Sunspel 4.
- Up: Éterne 14 to 9, Skims 11 to 7, James Perse 13 to 11. The Row quality +0.28 (rank 5 holds).
- Down: Kotn 7 to 13, COS 8 to 12, Madewell 12 to 15.
- Uniqlo at #2 overall is not caused by the missing fit criterion; it comes from desirability (flagged in method_review F9).

**Sources**
- NBC Select, 50+ white tees tested (Jordan Bowman, May 2025): https://www.nbcnews.com/select/shopping/best-white-t-shirt-tested-reviewed-rcna207331
- CNN Underscored, best white tees for women (how we tested): https://amp.cnn.com/cnn/cnn-underscored/reviews/best-white-t-shirts-for-women
- Who What Wear, non-see-through white tees (Sierra Mayhew, updated Feb 2025): https://www.whowhatwear.com/non-see-though-white-t-shirts
- The Best Edit (substack), insiders on their white tees: https://thebestedit.substack.com/p/asking-cool-girls-about-their-white

---

## 3. Trousers

**What matters (sources: 1 specialist, 3 editor guides)**

| Factor | Sources stressing it (of 4) |
|---|---|
| Fit / cut / rise / leg shape | 4 (Permanent Style ranks fit first and rise, leg shape next; Marie Claire ~10 cut mentions; WWW designer trousers names fit with fabric; WWW tailored trousers) |
| Cloth | 4 (all; Marie Claire ~12 mentions) |
| Construction (pleats, waistband, inlay for alteration) | 3 (Permanent Style lists inlay as a hallmark; Marie Claire pleating; WWW tailoring) |
| Hand finishing | 1 (Permanent Style says it is often not a deal-breaker) |
| Durability | 2 (passing, "wear for years") |
| Drape | 2 |

**Comparison.** Effective weights now (70/30 blend, REF_W apparel): Cloth 24.5, Construction 21, Durability 14, Finishing 10.5, Cut and drape 12, Tailoring finish 12, Details and lining 6. Construction plus tailoring finish is 33%; cut is 12%. Permanent Style's ready-made trouser guide puts fit first and finishing last.
- Cut and fit: **under-weighted**, and **missing in practice**: cut is scored for 12 of 29 brands, and refinement is applied to only 11 of 28 ranked trousers (17 are marked not rankable in `research/refinement/trousers.json`). For those 17, cut has zero weight.
- Construction plus Tailoring finish: **over-weighted** relative to sources.
- Cloth: fine (composition gates are doing real work, e.g. Toteme 55% recycled polyester, Vince 63% polyester).
- Durability: fine in weight; evidenced for only 2 of 29 (already flagged in method_review).

**Proposed weights.** Keep the structure, move weight to cut, and make cut a required score:
- REF_W for trousers: Cut and drape 40 to **55**, Tailoring finish 40 to **25**, Details and lining **20**.
- QUALITY_BLEND trousers 70/30 to **60/40**. Build criteria unchanged (Cloth 35, Construction 30, Durability 20, Finishing 15).
- Effective result: Cloth 21, Construction 18, Durability 12, Finishing 9, Cut 22, Tailoring finish 10, Details 8 (sum 100). Cut becomes the largest single factor alongside cloth, as in the sources.
- Rule change: a trouser without a cut score is not "refined"; score cut for all 28 before ranking. Cut anchors already exist in the rubric ("proportion, balance, how the cloth falls"); evidence: on-body editorial photos, editor try-ons, Permanent Style-type reviews, owner reviews on rise and leg shape, retailer fit notes.
- Guard against echo: the pipeline notes refinement correlates .85 to .91 with build in apparel. Cut must come from on-body or fit evidence, not inferred from cloth or price.

**Likely impact.** With today's data the reweight moves nothing (max 1 place; Brunello Cucinelli 6 to 5, Celine 5 to 6), because 17 brands have no usable cut score. Once cut is scored: the top 3 (Loro Piana, The Row, RL Collection, all cut 4.5) should hold; movement will be in places 5 to 16. Brands known for their trouser cut but with no cut score (Max Mara, Victoria Beckham, Khaite, Giuliva Heritage) likely gain 1 to 3 places if cut evidence is 4 or better. Toteme stays near the bottom: its cut 4.0 cannot offset a Cloth 2 composition gate, which is correct.

**Sources**
- Permanent Style, shopping guide to ready-made trousers (Manish Puri): https://www.permanentstyle.com/?p=86035
- Who What Wear, designer trousers worth the investment (Harriet Davey): https://whowhatwear.com/best-designer-trousers
- Marie Claire UK, best tailored trousers (Oct 2024, upd. Aug 2025): https://marieclaire.co.uk/best-trousers-edit
- Who What Wear, best tailored trousers: https://whowhatwear.com/fashion/pants-trousers/best-tailored-trousers

---

## 4. Denim

**What matters (sources: 1 stylist/expert, 1 luxury retailer, 3 editor pieces incl. a 94-years-combined editors' guide, 1 long-term brand review)**

| Factor | Sources stressing it (of 6) |
|---|---|
| Fit (waist, seat, thigh; no gaping) | 6 (Quality Edit stylist says fit outranks price; WWW best jeans ~12 mentions; WWW how-to-buy ranks fit first; WWW Khaite review centres on fit; The Outnet; WWW editors on Citizens, Khaite) |
| Rise / silhouette / length | 4 (WWW best jeans, every pick lists rise; WWW how-to-buy; Khaite review; The Outnet) |
| Fabric (weight, cotton content) | 5 (Quality Edit names fabric and wash as top quality giveaways; The Outnet; WWW; WWW how-to-buy favours 100% cotton; Khaite review) |
| Stretch and recovery (sag, bagging) | 3 (WWW best jeans; WWW how-to-buy at-home sag test; The Outnet "keep their shape") |
| Wash (natural vs artificial-looking) | 4 (Quality Edit; WWW; WWW how-to-buy; Khaite review) |
| Durability | 3 (The Outnet first; WWW how-to-buy; WWW best jeans ~2) |
| Construction (stitching, hardware, seams) | 2 (The Outnet; Quality Edit as cost factor). WWW how-to-buy: passing only |
| Sizing consistency across washes | 2 (Khaite review; WWW how-to-buy) |

**Comparison**
- Fit and cut: **missing dimension**, and the most-stressed factor in every source.
- Fabric 40%: **over-weighted.** It is the second factor, not the dominant one. The anchor (named mill, shuttle-loom selvedge, rope dye, heavy weight) reflects menswear raw-denim priorities more than what women's luxury buyers report.
- Construction 25%: **over-weighted.** Felled seams and chain-stitched hems rarely appear in women's sources; editors mention construction in passing.
- Durability 25%: fine in concept, but should explicitly include **stretch recovery** (bagging by end of day), which owners test for.
- Finishing 10%: fine; add wash quality to its anchors (natural, even wash vs artificial-looking distressing).

**Proposed weights (sum 100)**
| Criterion | Old | New | Why |
|---|---|---|---|
| Fabric | 40 | 30 | Second factor in every source; gates stay |
| Fit and cut | 0 | 25 | First factor in every source read |
| Construction | 25 | 15 | Low salience for women's denim buyers |
| Durability | 25 | 20 | Keep; add stretch recovery and bagging to anchors |
| Finishing and consistency | 10 | 10 | Add wash quality and sizing consistency across washes |

**New dimension: Fit and cut (denim)**
- 5: Pattern consistently praised across independent try-ons and owner reviews for waist-to-hip ratio (no back-waist gap), seat shape and thigh; rise matches its label; leg line clean; fit consistent across sizes and washes of the same style; holds its fit through a day's wear.
- 4: Widely praised with one recurring caveat (runs small, long inseam that needs hemming, fit varies a little by wash).
- 3: Ordinary pattern; mixed reviews; fits some builds; occasional waist gap or rise not as labelled.
- 2: Frequent fit complaints (waist gap, flat or saggy seat, rise mislabelled), returns for fit common.
- 1: Widely reported poor or inconsistent pattern; sizing unpredictable between washes; loses shape within a wear.
- Evidence: editorial try-on reviews (Who What Wear, The Strategist, Vogue), Rent the Runway reviews (carry fit verdict plus body stats, so n can be counted), retailer fit polls and size notes (Nordstrom, Net-a-Porter, Shopbop), owner reviews with measurements, on-body photos. Score the pattern, not how flattering one reviewer found it: require 2 independent sources and n of at least 20 for a 5; brand copy alone caps at 3.5. Stretch-out over the day counts under Durability, not here, to avoid double counting.

**Likely impact.** Fit priors from the sources (Khaite, Agolde, Citizens of Humanity, Toteme, Abercrombie Curve Love, The Row 4.0; Re/Done, Mother, Frame, Celine, Saint Laurent, Madewell, Good American, Moussy, Still Here 3.5; Loro Piana, Brunello Cucinelli, A.P.C., Levi's MIJ, Levi's 3.0). Estimates, not scores.
- Conservative priors: mean move 2.7 places, max 6. The Row 3 to 1; A.P.C. 1 to 3; Levi's MIJ holds 2; Abercrombie 11 to 5; Agolde 14 to 9; Toteme 10 to 6; Khaite 15 to 11; Citizens 16 to 12; Loro Piana 9 to 15 and Moussy 8 to 14 (fabric-led entries with no fit evidence).
- Wider priors (fit leaders 4.5, A.P.C. and MIJ 2.5): mean 4.3, max 10. Agolde 14 to 4, Toteme 10 to 3, Citizens 16 to 8, Khaite 15 to 9; A.P.C. 1 to 7, MIJ 2 to 6.
- Khaite moves less than its fit reputation suggests because its quality is shrunk toward the median for low confidence and its reference is the stretch Danielle with no mill disclosed. That is the method working, not a fit problem.

**Sources**
- The Quality Edit, cheap vs expensive jeans (stylist Ari Goldwasser): https://www.thequalityedit.com/articles/best-jeans-cheap-vs-expensive-jeans
- The Outnet, why buy designer denim: https://theoutnet.com/en-us/editorial/why-buy-designer-denim
- Who What Wear, 5 pairs to wear on repeat (methodology section; updated Oct 2026): https://www.whowhatwear.com/best-jeans-for-women
- Who What Wear, editors on buying jeans (Mar 2026): https://www.whowhatwear.com/fashion/denim/how-to-buy-jeans
- Who What Wear, Khaite jeans review (Nikki Chwatt, upd. May 2025): https://www.whowhatwear.com/fashion/denim/best-khaite-jeans-review
- Rent the Runway Khaite reviews (fit plus body stats; evidence source for scoring): https://www.renttherunway.com/product_reviews/KHT13

---

## 5. Coats

**What matters (sources: 2 editor pieces, 1 resale-platform expert, plus Max Mara icon editorial)**

| Factor | Sources stressing it (of 4) |
|---|---|
| Fiber composition (wool vs synthetic blends) | 3 (WWW 100% wool coats ~7 mentions; 1stDibs; WWW Max Mara) |
| Cut / silhouette / proportion | 2 (WWW Max Mara: shape and fit over layers; WWW wool coats, 2 explicit) |
| Construction / lining | 3 (WWW wool coats ~3; WWW Max Mara; 1stDibs stitching, fasteners) |
| Durability / longevity | 2 (WWW wool coats ~3; Max Mara decades in production) |
| Warmth / cloth weight | 1 |

**Comparison.** Effective weights: Cloth 24.5, Construction 21 + Tailoring finish 12, Durability 14, Finishing 10.5, Cut 12, Details and lining 6. The sources put composition first (already 24.5% plus hard gates) and give cut and construction roughly equal second place. Cut at 12% vs construction-plus-tailoring at 33% leans the wrong way, but the simulated fix (REF_W coats Cut 50 / Tailoring 30 / Details 20) moves no brand more than 1 place. Sources for coats were the thinnest of the nine; I would not change weights on this evidence.

**Gaps:** weights fine as is. Coverage gap: cut is scored for 16 of 32 coats and refinement is applied to 16 of 32, so half the list is ranked on build only. Score cut for all 32.

**Impact:** none from weights; unknown from coverage, likely small for the top 6 (Max Mara, Loro Piana, The Row, RL Collection, Saint Laurent, Celine all have cut scores).

**Sources**
- Who What Wear, the best 100% wool coats (Erin Fitzpatrick, Nov 2026): https://www.whowhatwear.com/fashion/outerwear/best-100-percent-wool-coats-women
- Who What Wear, Max Mara forever coat (Emily Dawes, upd. Dec 2024): https://www.whowhatwear.com/max-mara-coat
- 1stDibs expert answer, quality wool coat: https://www.1stdibs.com/answers/how-can-you-tell-if-a-wool-coat-is-high-quality

---

## 6. Handbags

**What matters (sources: 1 PurseBlog construction piece, 1 PurseBlog owner thread, 1 editor checklist; prior review also cites PurseForum defects threads)**

| Factor | Sources stressing it (of 3) |
|---|---|
| Leather quality and aging | 3 (PurseBlog sensory/leather; owner thread ~5 mentions of cracking, fading, patina; Marie Claire) |
| Stitching / construction | 3 |
| Lining / interior | 2 (owner thread: most common complaint, ~6 of 21 comments; Marie Claire) |
| Hardware (plating wear, function of closures) | 2 (owner thread 4; Marie Claire) |
| Handles and strap attachment | 2 |
| Shape retention / structure | 2 (owner thread; Marie Claire) |
| Repair service | 1 (owner thread 3) |
| Weight and carry comfort | 2 (PurseBlog comfort; Marie Claire) |

**Comparison.** Leather 35, Construction 30, Durability 20, Finishing 15 covers these. Lining and shape retention are real owner concerns that the anchors do not name, so they risk being skipped by scorers. Carry comfort is minor and partly design taste; not worth a dimension. Quality is only 30% of the handbag overall score (DESIRE_W 0.70), so even a real criteria gap moves little.

**Proposed weights:** fine as is. Anchor wording only:
- Construction 5 adds "leather or durable textile lining set without puckering; reinforced handle attachments". Construction 1 adds "lining that peels, tears or goes sticky".
- Durability 5 adds "holds its shape without stuffing; hardware plating intact after years". Durability 1 adds "slumps or creases out of shape; plating wears through".

**Impact:** none measurable.

**Sources**
- PurseBlog, ABCs of designer bags: construction: https://www.purseblog.com/real-talk/the-abcs-of-designer-bags-c-is-for-construction
- PurseBlog asks, what we expect from designer bags over time (owner comments): https://www.purseblog.com/purseblog-asks/what-do-we-expect-from-our-designer-bags-over-time/
- Marie Claire Australia, how to spot a quality handbag: https://www.marieclaire.com.au/shopping/how-to-spot-a-quality-handbag/

---

## 7. Flats and loafers

**What matters (sources: 2 editor tests incl. a 10,000-step test, 1 podiatrist/stylist panel; specialist loafer test cited in method_review)**

| Factor | Sources stressing it (of 3) |
|---|---|
| Comfort in wear | 3 (Zoe Report: every pair scored on comfort; Grazia testers scored fit, support, comfort; podiatrist on cushioning and support) |
| Break-in | 2 (Zoe Report ~5 mentions) |
| Look / silhouette | 2 (Zoe Report style score; Grazia design score) |
| Materials (leather vs fabric/PVC) | 2 |
| Sizing consistency | 2 |
| Construction (sole, toe box) | 2 |
| Durability | 1 (occasional) |

**Comparison.** Effective weights: Upper 12.5 + refinement leather 15, Construction 12.5, Durability 10, Comfort 7.5, Finishing 7.5 + refinement detailing 12.5, Last and silhouette 15, Weight and flexibility 7.5. Comfort (7.5%) is **under-weighted** relative to sources that rank it first. Leather is counted twice (build and refinement, already flagged as F6 in method_review).

**Proposed weights.** Build: Upper 20, Construction 25, Durability 20, Comfort and wear 25, Finishing 10 (sum 100); blend 50/50 to 60/40. Effective comfort 15% plus weight/flexibility 6%.

**Impact:** small. Mean move 0.19, max 1 place (Crockett & Jones 8 to 7, Manolo Blahnik 7 to 8, Church's 19 to 18). The reason is evidence, not weight: comfort is evidenced for 18 of 26, and 13 of those have review samples under 20, so the pipeline clamps them to 3 to 4.5. The bigger lever is collecting review samples of 20 or more.

**Sources**
- The Zoe Report, ballet flats 10,000-step comfort test (Aug 2026): https://www.thezoereport.com/fashion/ballet-flats-comfort-test
- Grazia US, podiatrists and stylists on ballet flats (Jul 2026): https://graziamagazine.com/us/articles/podiatrists-and-celebrity-stylists-agree-here-are-the-only-13-ballet-flats-worth-buying-this-summer-25497/
- Gentleman's Gazette loafer test (specialist; cited in method_review): https://www.gentlemansgazette.com/best-loafers-at-every-price/

---

## 8. Heels

**What matters (sources: 1 owner forum thread, 1 PurseBlog guide with reader comments, 1 editors' vote, 1 resale-platform answer)**

| Factor | Sources stressing it (of 4) |
|---|---|
| Comfort (all-day wear, padding, heel placement) | 4 (PurseForum 3 of 5 posts; PurseBlog readers on Gianvito Rossi, Stuart Weitzman, Saint Laurent, Jimmy Choo; WWW editors' vote is about comfort; 1stDibs on Manolo) |
| Leather softness / moulding to foot | 2 (WWW on Manolo leather; PurseForum quality) |
| Pitch / heel shape | 2 |
| Toe box | 1 |
| Elegance / silhouette | 2 (PurseForum; WWW) |
| Durability | 0 to 1 |

**Comparison.** Effective weights: Comfort and fit 10%, Last and silhouette 18%, leather 8 + 18 = 26%, Construction 10, Durability 6, Finishing 6, Detailing 15, Weight 9. Owners judge pumps first on whether they can wear them; the current split gives looks (refinement 60%) three times the weight of comfort. **Comfort under-weighted.** Last and silhouette is legitimately important in heels (it is what separates a Manolo last), so keep it substantial.

**Proposed weights.** Build: Upper 15, Construction 20, Comfort and fit 40, Durability 15, Finishing 10 (sum 100); blend 40/60 to 50/50. Effective: comfort 20%, last and silhouette 15%, leather 7.5 + 15.

**Impact:** mean 0.84, max 3. Stuart Weitzman 9 to 6 (comfort 4.5 on n=30, matches PurseForum), Miu Miu 5 to 3, Sarah Flint 12 to 10 (comfort 4 on n=513). Down 1 to 2: Christian Louboutin 6 to 8, Prada 3 to 4, Gianvito Rossi 4 to 5, Saint Laurent 8 to 9. Manolo Blahnik stays 1. Direction matches the owner sources (Saint Laurent and Prada ranked behind on comfort).

Note: method_review F10 flags heel heights from 30 to 105mm compared on one comfort scale; with comfort at 20% that comparability issue matters more. Record heel height and compare comfort within the 70 to 100mm band.

**Sources**
- PurseForum, best pointed-toe pumps: https://forum.purseblog.com/threads/the-best-pointed-toe-pumps.901416
- PurseBlog, classic designer shoes guide (reader comfort comments): https://www.purseblog.com/guides/classic-shoes-price-heel-height-guide/
- Who What Wear, editors vote most comfortable heels (Meghan Blalock): https://www.whowhatwear.com/most-comfortable-heels-ever
- 1stDibs, are Manolo Blahnik pumps comfortable: https://www.1stdibs.com/answers/are-manolo-blahnik-shoes-stiletto-pumps-comfortable

---

## 9. Boots

**What matters (sources: 1 owner community roundup, 1 editor/brand review; specialist resoleability norms from the rubric's own sources; thin)**

| Factor | Sources stressing it |
|---|---|
| Comfort and break-in | Mumsnet ~15 mentions (top factor) |
| Fit and sizing (width, calf, half sizes) | Mumsnet ~10 |
| Style / versatility | Mumsnet ~10 (desirability; excluded) |
| Soles and grip | Mumsnet ~6 |
| Materials (leather) | Mumsnet ~6 |
| Waterproofing | Mumsnet ~5 |
| Durability | Mumsnet ~5 |
| Resoleability / welt | Specialist norm (rubric's Goodyear/Norwegian anchors); not mentioned by Mumsnet owners |

**Comparison.** Effective weights: Comfort 4%, Construction 14%, Upper 10 + refinement leather 18, Last and silhouette 18, Durability 8, Finishing 4, Detailing 15, Weight 9. Refinement (appearance) is 60% of boot quality. Owners put comfort and fit first; specialists put construction first. **Comfort under-weighted**; Construction is about right for a specialist view but 14% effective is low against a 60% looks share.

**Proposed weights.** Build: Upper 20, Construction 30, Durability 20, Comfort and wear 20, Finishing 10 (sum 100); blend 40/60 to 55/45. Effective: comfort 11%, construction 16.5%, last and silhouette 13.5%.

**Impact:** small. Mean 0.2, max 2 (Clarks Originals 13 to 15; Isabel Marant, Thursday 1 up). Comfort is evidenced for 14 of 31 and clamped for thin samples, which caps the effect. Confidence in this proposal is moderate: boot sources were the thinnest, and Mumsnet skews toward practical rather than luxury buyers.

**Sources**
- Mumsnet Swears By, best boots for women (owner community): https://www.mumsnet.com/swearsby/best-boots-for-women
- R.M. Williams Lady Yearling long-term review (regional press): https://www.edinburghnews.scotsman.com/recommended/rmwilliams-lady-yearling-boots-rmwilliams-lady-yearling-review-chelsea-boots-womens-chelsea-boots-leather-boots-womens-leather-boots-rmwilliams-boots-lady-yearling-review-wide-fit-boots-8948036 (listed, not fetched)
- Who What Wear, editors' boot brands (cited in method_review): https://whowhatwear.com/best-designer-boots

---

## Method notes and limits

- Impact runs used `/tmp/sim/pipeline_sim.py`, a copy of `pipeline.py` with BASE pointed at the workspace, output returned instead of written, and a hook to inject fit scores into both the first-pass and blind criteria. With no changes it reproduces `scored.json` exactly.
- Fit priors for denim and tees are my estimates from the cited editorial and owner sources, used only to size the impact. They must not be entered as scores. Real fit scoring needs the evidence listed under each anchor.
- Comfort reweights move little because `anecdote_clamp` squeezes thin-sample comfort scores into 3 to 4.5 and coverage is partial. That clamp is reasonable; the fix for shoes is more review samples, then the weights.
- Not fetched due to tool limits: Wirecutter (mirror blocked), a Time boots guide (returned the homepage). The Strategist and Styleforum were not reached within budget; r/femalefashionadvice threads did not surface in search, so owner-community evidence leans on PurseForum, PurseBlog comments, Mumsnet and an insider substack.
