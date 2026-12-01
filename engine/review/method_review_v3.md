# Method review v3 (independent, 2026-12-01 ~01:45)

Scope: rubric_v3.md (with all three dated revisions), pipeline_v3.py, scored_v3.json, ship_bar.md, v3_open_issues.md, the three consensus files, research_v3/*.
How it was checked: I copied the pipeline to /tmp/rv. The copy reads /home/claude/w and writes to /tmp, and its output matched the shipped scored_v3.json byte for byte. Sensitivity scripts are in /tmp/rv/sens*.py. No file under /home/claude/w was changed.

**Stale output.** boots_add.json (01:37), dresses_evening_add.json (01:38) and heels_add.json landed after scored_v3.json (01:32). The shipped scores and the ship-bar reads therefore predate them. Finding 3 shows what they do when the pipeline is re-run.

Ranked by severity.

---

## 1. CRITICAL: Evidence lowers a brand's score, so rankings again reward having no evidence (the popularity bias, back in a new form)

**Problem.** The tier priors (top 8.3, strong 7.6, middle 6.9, weak 6.2) sit on a different scale from the evidence scores (q_raw, which is 2 x the mean of the 1-5 criteria). Top-tier brands' evidence averages 7.19, and no evidenced brand reaches 8.3. Line 276 shrinks q_raw toward the prior, so every evidenced brand in the top tier is pulled down. A brand with no scored piece (status "reputation") keeps its full prior. More evidence (higher w) means a bigger loss.

**Evidence.**
- Top tier: 28 of 28 evidenced brands end below their prior. Strong tier: 34 of 37. All tiers: 83 of 108. Mean change -0.15.
- Correlation between w and (q - prior): -0.33. The best-documented brands lose the most: Tod's loafers (n=62, w .53) -0.65; Re/Done denim -1.05; Carolina Herrera -0.43; Agolde -0.60.
- Brands with no evidence outrank evidenced brands of the same or a higher tier:
  - Boots: The Row #1 and Khaite #2 have no scored piece, yet sit above Hermès (top tier, evidence).
  - Loafers: Saint Laurent and The Row (strong, no evidence) sit above Tod's (top, n=62).
  - Ballet flats: Loro Piana and Roger Vivier (strong, no evidence) sit above Manolo, Repetto (n=25) and Ferragamo (n=106), all strong.
- This is exactly the user's 00:50 complaint ("popular brands get penalized just for having reviews"), now produced by the prior.

**Smallest fix (tested).** Centre the evidence on the category, not on the prior. Line 276 becomes:
`r["q"] = round(prior + (r["q_raw"] - med) * r["w"], 2)`, where `med` is the evidence median the code already computes.
- Evidence above the category median now lifts a brand and evidence below it lowers it. Reputation-only brands get no free advantage.
- Top-5s barely move (scenario in /tmp/rv/sens4.py), so the ship-bar passes survive. Two examples: loafers gives Gucci, Hermès, Loro Piana, Saint Laurent, Tod's; ballet flats moves Repetto and Manolo above Roger Vivier.
- Also apply finding 5 (des None).

## 2. HIGH: The evidence barely affects the ranking. Order is set by tier plus desirability, and N0 or tier spacing hardly matter for the same reason

**Problem.** Median w per category is 0.14 to 0.31, and most brands sit at 0.09 to 0.20. Three things compound:
- (a) n is applied twice. Piece-level outcome shrinkage n/(n+20) (line 110) is followed by a brand-level n_strength n/(n+20) (line 272). An outcome deviation keeps about (n/(n+20))² x coverage, roughly 0.08 at n=10.
- (b) n_strength multiplies the whole q. That includes Cloth, Construction and Upper, which come from specs, teardowns and photos, not from owner counts. Coats, whose evidence is mostly expert-evaluable, end at w ~0.17.
- (c) Coverage and the 1-piece factor (0.7) multiply again.

**Evidence.**
- Turning the evidence off entirely (w=0 for everyone) leaves the top-5 set unchanged in heels, coats (the whole top 10 is identical), boots, ballet flats and tees. In denim, dresses and loafers only the order inside the top 5 shifts.
- Spearman correlation between the final overall score and the evidence score, among evidenced brands: loafers -0.10, ballet flats 0.13, heels 0.21, boots 0.26, denim 0.29.
- Requested sensitivity:
  - N0 = 10 vs 40: no top-5 set changes. Order swaps only: denim Re/Done/Toteme (N0=10), heels Chanel/Gianvito (N0=10), evening Herrera/Valentino (N0=10).
  - Tier spacing 0.5 vs 0.9: 0.9 changes nothing. With 0.5, one top-5 set changes: dresses_evening, where The Row replaces Oscar de la Renta (N0=10 does the same). The rest are order swaps: denim Toteme/Re/Done, heels Chanel/Gianvito, boots Loro Piana/Gianvito.
  - This stability is not robustness. Only the tier order matters, because w is too small to let anything else count.
- What the evidence says when it is allowed to speak (w=1): VB trousers falls from #7 to #21 (its q_raw of 5.24 is near the bottom of trousers), Toteme trousers #6 to #17, Brunello trousers #4 to #15, Miu Miu ballet flats #3 to #12. J.M. Weston rises from #10 to #1 in loafers, Agnona from #17 to #5 in coats.
- The tool will show piece criteria that contradict the headline. For example, VB trousers is #7 at 7.22 while its pieces score about 2.6 out of 5.
- Rubric §8 ("score what the evidence shows, not reputation") is now effectively inverted. The UI copy implies otherwise: "Well documented" is shown when w ≥ .33, which only a handful of brands reach.

**Smallest fix.**
- Apply n once. Keep the piece-level outcome shrinkage and set `w = coverage * pf` (drop nstr), or floor nstr at 0.5. With w ~0.5-0.7 plus the fix in finding 1, the reputation prior still anchors the list but the evidence can move a brand about one tier.
- Re-run the ship bar after the change.
- If the team keeps w this small, say so on the page: "Ranked mainly on expert reputation and desirability; our evidence adjusts within a tier." The evidence-vs-consensus disagreements above (Weston, Frye, Paraboot, RL Collection and Agnona high; VB, Toteme and Brunello trousers low) should be diagnosed under rule 5b, not hidden by a small w.

## 3. HIGH: Reference brands added from the consensus "missing" lists get no tier, so they land unranked or at the median. The boots ship bar will fail on the next run

**Problem.** consensus() (lines 172-190) reads only `brands`. Brands the reviewer listed under `missing` never get a tier. When they have no evidence they are "not_enough_evidence" and unranked. When they do have evidence they get the "no consensus" median prior.

**Evidence (re-run including the new files).**
- Boots: Manolo Blahnik, Roger Vivier, Chanel, Ferragamo, Santoni, Tod's and Aquatalia are all unranked. The consensus file itself calls Manolo "a Bergdorf boot floor anchor".
- Meanwhile Jimmy Choo (middle tier, zero scored pieces) ranks #9 in boots and Brunello (zero scored pieces) #10.
- Heels: the additions Tom Ford, Malone Souliers and Casadei are unranked.
- Evening: Armani is unranked. Monique Lhuillier, Naeem Khan, Elie Saab and Akris get the median prior (6.44).
- Ship-bar rule 2 (a reference brand outside the top 10 means the list does not ship) will fail boots as soon as the pipeline re-runs. Akris in day dresses will hit the same wall.

**Smallest fix.** Have the consensus reviewer put a tier on every `missing` entry, or have consensus() map a missing entry to "strong" when its `why` calls it a reference. Then the existing reputation path handles them. This is a method rule applied to all brands, not a per-brand move.

## 4. HIGH: Shoe desirability turns "not named in editor lists" into demand 1/10, a placeholder floor

**Problem.** shoe_desirability_cat sets demand_cat = 1.0 when a brand appears in none of the dated lists. Rubric §4 says unknown stays null, never a placeholder. The LOW_COVERAGE rescue (line 162) only works when the research file holds a different, higher value. For boots the research agents already copied the 1.0, so the rescue does nothing. LOW_COVERAGE is also a hand-picked brand list, which goes against rule 5c.

**Evidence.**
- Boots: Hermès demand 1, Brunello 1.
- Heels (sdc): Bottega Veneta 1 (research had 7), Miu Miu 1 (research had 10), Ferragamo 1, Stuart Weitzman 1.
- boots_add: Chanel, Roger Vivier, Ferragamo, Tod's, Santoni and Aquatalia all 1.0 "by formula". The agent itself flagged the conflict for Chanel and Roger Vivier.
- Demand is 25% of desirability, and desirability is 45% of the overall score for heels and boots. Khaite boots (demand 10, no evidence) beats Hermès boots for #2 on this alone.

**Smallest fix.** Set demand_cat to null when lists_naming == 0, and let des_score re-weight over the components that are present. Delete LOW_COVERAGE.

## 5. MEDIUM: When desirability is missing, the brand gets its raw quality score instead of the blend

**Problem.** Line 286: `overall = q if des is None`. Every other brand gets (1-dw)·q + dw·(mean + z·sd). An above-average q therefore escapes the pull toward the mean.

**Evidence.**
- Chanel is #1 in evening dresses with no evidence (reputation) and no desirability. Its only piece is an archival dress (see 11).
- With z=0 imputation it drops to #4.
- Lady White Co. tees (#2) and Lemaire tees are affected the same way.

**Smallest fix.** `overall = (1-dw)*q + dw*mq` when des is None.

## 6. MEDIUM: Price handling drops brands and mis-reads prices

**Evidence.**
- Ranking requires a price (line 251), and the label then wrongly says "not_enough_evidence". This drops:
  - The Row ballet flats (strong tier; the Ava is a reference flat for this buyer), because its price is CA$1,160 and FX has no CAD;
  - Roland Mouret evening (strong; q 6.41) and Dior evening (strong);
  - Gucci boots (middle);
  - Paige denim (q 6.29).
- The parser takes the first EUR/GBP figure even when it is a markdown. The Gianvito Rossi Glen boot is read from "EUR 570 (likely markdown)" as $621, which becomes the brand's price_min. Ninety Percent is read from a Cyber Week GBP 22.
- EU and UK figures include VAT and are converted at spot. That is a small bias, about 0.1 on value.

**Smallest fix.**
- Don't require a price to rank (the site already prints "price not published").
- Add CAD to FX.
- Skip a currency figure followed within ~20 characters by markdown, sale, "% off" or "seen".

## 7. MEDIUM: The value metric gives "Best value" to brands with no quality evidence

**Problem.** value = q - 1.5·log10(price/1000), and q is mostly the tier prior (finding 2). So value works out as tier minus log price. For reputation-only brands it is the prior minus price. The site's picks() shows "Best value" from any row.

**Evidence.**
- The boots value leaders are Gianvito Rossi and The Row, both reputation-only. Gianvito's price range also includes the $621 mis-parse.
- The Row trousers ($1,450) is trousers' best value. The Row ($2,890) is dresses_day's best value.

**Smallest fix.** Set value = None for status "reputation" and for prices taken from sale figures. Once finding 2 is fixed, value will track evidence again.

## 8. MEDIUM: Hermès's loafer score rests on a sandal

**Problem.** The piece_type regex (line 142) routes "oran" to loafers. The Oran sandal is Hermès's only scored loafer piece (Paris and Royal have q None), so Hermès #2 in loafers rests on a sandal. "mule" and "slide" also route to loafers. build_v3.py keeps a second, different regex copy (line 93), so the two can drift.

**Smallest fix.** Sandals belong in neither sub-type, so drop pieces matching `sandal`. Better: have research files carry an explicit `piece_type`, and use one shared function.

## 9. MEDIUM: Tees still use the consensus prior the ship bar ruled off-spec

**Evidence.**
- ship_bar.md says the "Loro Piana top" tees tier was about knit and cashmere, so it should not be used as a tee prior. The pipeline uses it anyway: Loro Piana is #1 in tees on reputation alone.
- The Jil Sander+ 3-pack is #6 on reputation.
- The UI renders tees as a table, so exposure is limited. But data.json still carries ranks 1-13, plus top-3 text built from c.rows.

**Smallest fix.** Remove tees_and_tops from the prior, or drop Loro Piana's tees tier to "no consensus". Don't emit ranks for tees.

## 10. LOW-MEDIUM: "No consensus" maps to a different tier in each category

**Problem.** The no-consensus prior is the category's evidence median, which sits on the evidence scale. Heels gives 7.58 (about strong), loafers 7.49, denim 6.55 (below middle) and evening 6.44.

**Evidence.**
- Gucci heels (no consensus) effectively counts as strong and ranks #7.
- RL Collection coats has the highest evidence score in coats (7.91, the same as Burberry's) but ends at 7.10 against Burberry's 8.16.

**Smallest fix.** After the finding 1 fix, use a single rule. Either use the middle tier, or make tier priors evidence-scale quantiles (top 85th percentile, strong 65th, middle 40th, weak 15th) with no consensus at the median.

## 11. LOW: Code and data nits (checked; mostly latent)

- **Hard-coded N0.** Line 272 hard-codes 20 instead of N0. Changing N0 changes only half the method.
- **n=0 vs n=None.** A piece with n=0 has its outcome scores fully shrunk (nn=0), while n=None uses 5. That is inconsistent.
- **Mill-penalty undo.**
  - It worked: 43 fixes in denim, 17 in trousers, 37 in coats. I checked them against composition caps, and only one looked off (Citizens Daphne, where the cap applies to a different wash, so it is fine).
  - No false positives found.
  - The key tuple on line 78 lacks "Upper and lining", the heels key. That is latent; no heels evidence records a penalty.
- **Taste penalty.** `TASTE_PEN.get(int(round(t)), 2.25)`: a taste of 5.5 rounds to 6 and gets the maximum penalty of -2.25. Latent; no current values in [5.5, 6).
- **Heel filter.** It is correct: the 30mm Vara, Vesta and Tabi ballerina are dropped. The Liisa kitten (no mm) passes, but it is unscored.
- **Aliases.** Every criterion key in every research file matches a weight key. No criterion is silently ignored.
- **raw_score and raw_before_shrinkage.** Both are read correctly (boots_a, flats_a, flats_b).
- **Stale combined category.** scored_v3.json still writes the old flats_loafers category with menswear tiers (J.M. Weston #1). build_v3 doesn't use it, but it is a trap. Drop it from W in main().
- **Status mismatches.** Agent said not_enough_evidence but the pipeline ranks: denim Celine, Acne, Frame and Rag & Bone (open issue, still unresolved). In heels, agents' evidenced_weight disagrees with the pipeline on 4 pieces because the heel weights changed after the research.

## 12. LOW: Chanel evening's only piece is an archival dress

Chanel's core piece in evening dresses is "Long silk dress with tweed trim (archival example)" at $9,300. That breaks rubric §2 (a permanent or best-selling style a buyer can actually get). It is also the brand ranked #1.

---

## Senior-buyer read of the current top 10s (after re-running with the add files)

- **Boots.** 7 of the top 10 rest on reputation (The Row #1, Khaite #2, Gianvito, Saint Laurent, Bottega, Jimmy Choo, Brunello). Manolo, Chanel, Roger Vivier and Ferragamo are missing (finding 3). Would not ship.
- **Loafers.**
  - Sarah Flint ($425, no consensus) is #9 and Bottega #8 on reputation alone.
  - Celine, Dior, Loewe and Jamie Haller are in the consensus missing list and not researched. Celine is the nearest to a reference for this buyer.
  - Hermès rests on a sandal.
- **Ballet flats.** The Row is absent (CAD price).
- **Evening.** Chanel is #1 on reputation, with no desirability and an archival piece.
- **Trousers, coats, heels, day dresses, denim.** These read right, but only because tier order is doing the ranking (finding 2). VB trousers #7 carries piece scores that contradict its rank.
