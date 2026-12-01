# Method audit (quantitative reviewer), 2026-12-01

Scope: rubric_v3.md, pipeline_v3.py, build_v3.py, build_petite.py, the #method page (renderMethod in index.html). I reran the pipeline on a copy in /tmp/wa (output identical to scored_v3.json) and ran 10 perturbations (scripts in /tmp/sens). Nothing in /home/claude/w was changed.

## Looks off

**1. HIGH: "Well documented" is close to automatic (sure).** ev_level gives "documented" when w >= 0.33, where w = coverage x piece factor. A piece is only scored when coverage >= 0.5, and the piece factor is at least 0.7, so every evidence-ranked brand clears 0.33. The only exceptions are 3 boots (R.M. Williams, Paraboot, Crockett & Jones), and only because the unisex rule halves their coverage. The page says the label shows "how much owner and tester evidence" there is, but coverage counts spec and photo evidence too. 77 of 192 "Well documented" brands in the v3 categories have no owner sample (n = 0) on any scored piece, for example Joseph, Khaite and Phoebe Philo trousers, Lisa Yang and Toteme cashmere, and Saint Laurent denim. The "Well documented only" filter removes nothing in 9 of 13 categories. Handbags use a different rule: the label maps the old "conf" field (high or medium becomes documented), which is also not owner evidence.

**2. HIGH: Handbag "Best value" uses a formula the page does not describe (sure).** The page says value = quality minus 1.5 points per tenfold price. Handbag values come from the locked scored.json, which uses overall (70% desirability) minus 4.0 points per tenfold. Applying the page's formula to the same pool (priced at or below the $3,800 median) changes the pick from Polène to Mansur Gavriel. Chanel's value was also computed on the old Classic Flap price, while the row now shows $6,200 for the Mini. The Limits note covers the ranking but not value or the evidence label.

**3. HIGH: Demand scored 1/10 for "named in no list" in some categories and not others (sure).** The pipeline rule is that, with fewer than 15 dated lists, being named in none means demand is unknown (null). Brands added later in *_add.json files bypass this: the research agents hard-coded 1.0 "by formula", and shoe_des returns early for brands missing from the category file. This hits Chanel boots (whose note says the rule likely undercounts it), Tod's, Ferragamo, Roger Vivier, Santoni and Aquatalia boots, and Tom Ford, Casadei and Malone Souliers heels. If the stated rule is applied, Chanel boots goes from #6 to #3 and Tom Ford heels from #19 to #14. This also contradicts the page's claim that missing evidence is never scored as bad.

**4. MEDIUM: The evidence formula differs from the rubric, and the tier prior dominates (sure).** The rubric says q = prior + (q_evidence - prior) x coverage x n/(n+20). The code uses q = prior + (q_raw - category median) x coverage, with no n term, and rubric_v3.md was never updated. In practice the ranking is mostly the blind tier list. The spread of the prior is far larger than the spread of the evidence shift: heels 0.65 vs 0.15, loafers 0.65 vs 0.20, ballet flats 0.42 vs 0.16, denim 0.57 vs 0.24. "Owner and tester evidence then moves it up or down" is true, but only by small amounts. Under the rubric's own written formula, the evening top 3 becomes Chanel (reputation only), Valentino, Dior, and denim #1 becomes Levi's Made in Japan.

**5. MEDIUM: The reputation label and penalty (sure).** Status "reputation" is triggered when less than half the weight is evidenced or a required criterion (comfort, cut) is missing, not by a lack of owner reports. Despite that, the label and dialog say "owners have not reported enough". These houses also get a flat 0.35 penalty, which conflicts with "missing evidence is never scored as bad". They take 22 of 35 boot slots, including The Row at #2.

**6. MEDIUM: The handbag ranking is on the old method (sure, disclosed).** Under v3 rules (tier prior, more pieces): Delvaux 11 to 16, Dior 10 to 13, Loro Piana 3 to 5, Celine 8 to 6. The "Best made" priority uses the old raw q for bags but prior-anchored q for every other category, so "made" means different things across categories. The same applies to the Made vs. admired map: outside handbags, its "made" axis already includes expert reputation.

**7. LOW (sure):**
- Value is computed on the brand's prior-anchored q and median price, not "how well a piece is made".
- handbags_under is missing from the page's weights table.
- LOW_COVERAGE is defined but never used.
- blind_v3 does not exist, so the second-scorer averaging never runs.
- The rubric's "comfort first re-weights to 40%" is implemented as a sort by comfort score.
- The desirability card omits the insider and taste (tackiness) components.
- Petite: trousers with no published inseam get a generalised "expect to hem 4 in" note, despite "we say so instead of guessing". The +3 cm size adjustment on hems is undocumented.

## Sensitivity (10 small, defensible changes)

Changes tested: the rubric's formula; tier spacing halved; reputation penalty at 0 or 0.7; N0 = 10; desirability share 10 points lower or higher; adding n/(n+20) to w; single-piece factor 1.0; the demand fix from item 3.

- **Robust:** cashmere #1 and #2 (Loro Piana, Brunello Cucinelli), coats #1 Max Mara, heels #1 and #2 (Manolo Blahnik, Gianvito Rossi), loafers #1 Gucci, ballet flats #1 and #2 (Chanel, Alaïa), bags under $2,500 #1 The Row, boots #1 Hermès.
- **Fragile #1:** trousers, The Row vs Loro Piana (flips under 3 of 10). Day dresses, The Row vs Loro Piana (2 of 10).
- **Coin-flip #3 almost everywhere:**
  - Ballet flats: Le Monde Béryl loses to Miu Miu or The Row (6 of 10).
  - Boots: Loro Piana loses to Khaite or Chanel (5 of 10).
  - Cashmere: Khaite loses to Johnstons, The Row or Lisa Yang (4 of 10).
  - Denim: Re/Done loses to Levi's MIJ or Agolde (4 of 10).
  - Loafers: Hermès loses to Tod's or Jamie Haller (4 of 10).
  - Evening: Carolina Herrera at #2 drops when reputation or desirability changes (4 of 10).
  - Heels: Roger Vivier loses to Prada or Chanel (3 of 10).
- **Largest single moves:** adding the n term to w (the rubric's intent) moves Victoria Beckham trousers 19 to 7, Agnona coats 8 to 18, and Phoebe Philo trousers 8 to 15.

Implication: present the top 3 as "top tier" rather than a strict order, or show score bands. Gaps under about 0.15 are noise.

## Looks good
- The category weights and admired shares on the page match W and DESIRE_W exactly, including the revised heels weights.
- Rate-based complaints, two-way shrinkage, the synthetic fabric cap, the men's comfort exclusion and the undoing of the mill-disclosure deduction are implemented as described.
- Petite never touches rank. Help me choose drops "hard" rows only while the switch is on, as stated.
- The bestVal tie rule (within 0.2 points and no more than 30% dearer) matches the page.

## Fix order
1. Base the evidence label on owner and tester n, not coverage.
2. Apply the null-demand rule to every brand.
3. Recompute handbag value with the stated formula, or disclose it.
4. Reconcile the rubric, the code and the page on the evidence formula.
5. Reword the "rests on reputation" text.
