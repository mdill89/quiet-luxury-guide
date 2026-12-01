# Data science review: Quiet Luxury Buying Guide scoring model

Date: 2026-12-01. Scope: rubric_v3.md, pipeline_v3.py, scored_v3.json, build_v3.py, build_post.py, build_petite.py, build_deals.py, site_v3/index.html, site_v3/data.json, site_v3/deals.json, research_v3/*. Read-only: all checks import pipeline_v3 in memory and patch weights or inputs there; nothing outside /home/claude/w/review/ was written (one exception noted in the appendix: Python's bytecode cache). Scripts: review/ds_checks.py, output review/ds_checks_out.txt.

## Executive summary

- **Weights are not the problem. Measurement noise is.** Perturbing every weight by about 30% barely moves the order (mean Spearman 0.93 to 0.98 against the shipped ranks). Realistic noise in the inputs (half a point on criteria, one point on admiration parts, 1 in 5 reputation tiers one step off) leaves the #1 unchanged only 54% of the time in denim, 57% in trousers, 61% in day dresses and 63% in evening. The top-3 set survives only 18% to 36% of the time in most categories. In 9 of 13 categories the gap between #3 and #4 is 0.01 to 0.08 points. The app shows these ranks as exact ("ranked 3 of 26", "+$400 for a house ranked 2 places higher").
- **"How well made" is mostly the reputation prior, not our evidence.** For brands we have evidence on, the prior accounts for 77% to 91% of the variance in q in denim, loafers, ballet flats, day dresses and heels. In loafers, the final rank correlates negatively with the evidence score (Spearman -0.45). This also contaminates the "Made vs. admired" chart: reputation sits on the make axis and correlates 0.2 to 0.5 with admiration. 73 of 228 evidenced houses would switch between the better-made and worse-made halves if that axis used evidence only (12 of 18 in denim).
- **One user-facing bug brings back the small-sample bias the rubric banned.** "Comfort first" and the "Easiest to wear" pick use raw, unshrunk comfort scores. Jamie Haller (3 owner reports) wins loafers on comfort, and Le Monde Béryl (1 report) wins ballet flats. That breaks rubric revision (2), rule 3. Fix it before anything else here.
- **The value formula is too harsh on price, but the guardrails mostly protect the picks.** The 1.5-points-per-tenfold-price penalty is about twice the price-to-quality slope in our own data (fitted slope 0.56 to 1.53, median about 0.75; negative in denim, tees and loafers). Value correlates negatively with price in 12 of 13 categories. The top-half and at-or-below-median-price filters keep the Best value pick the same in 12 of 13 categories (loafers flips from Sarah Flint to Gucci). The real flaw is the mismatch: value sets the brand-mean q against the headline piece's price. 36 houses have a headline price more than 25% off their median piece price (Louis Vuitton: -0.69 value points from that alone).
- **Top 3 new modelling ideas:** (1) show rank confidence and statistical ties, using the Monte Carlo already in this review; (2) petite fit as a probability, calibrated to each user's own four body measurements, because 36 of 77 hem verdicts sit within the file's own stated 3 cm error of a band edge; (3) resale-adjusted cost per wear, which turns the existing "Cost of owning it" box into a real comparison. Start logging deal snapshots today: the "deals history" is one snapshot, taken on Cyber Monday, so markdown modelling has no data yet.

## Issues with the current model (ranked by severity)

### 1. HIGH: Rank order below #2 is largely noise, and the UI presents it as precise
- Check D (measurement noise only, 300 draws): P(#1 unchanged) is 0.54 for denim, 0.57 trousers, 0.61 day dresses, 0.63 evening, 0.71 ballet flats, 0.75 loafers. It is 0.94 or higher for coats, boots, cashmere and both handbag lists. P(top-3 set unchanged) is 0.18 to 0.36 in 9 of 13 categories.
- The 80% rank bands for the base top 5 commonly span 4 to 7 places. Examples: evening Saint Laurent #5 (4 to 13), handbags (v3) Loro Piana #5 (3 to 12), loafers Tod's #4 (2 to 8).
- Gaps: #3 vs #4 is 0.01 in evening and ballet flats, 0.02 in denim and day dresses, and 0.06 in handbags.
- Places that consume these ranks as hard numbers: priceSteps() ("ranked N places higher"), build_deals.py verdicts (percentile cutoffs at 0.5 and 0.33, so a house near rank n/2 flips between "Worth it" and "Fair" on noise), the top-half filter in bestVal(), and the house-by-house grid's bold top-3 cells.
- Fix: publish ranks as tiers or with ties (see idea 1). The deals verdict should use P(top half), not rank.

### 2. HIGH: The quality score is mostly the reputation prior, and the "Made vs. admired" chart double counts reputation
- Check B: the prior's share of q variance among evidenced brands is 0.90 in denim, 0.91 loafers, 0.88 ballet flats, 0.83 day dresses, 0.77 heels, 0.70 evening. Only trousers (0.37) and coats (0.41) are evidence-led.
- Spearman(overall rank, evidence score q_raw): loafers -0.45, denim 0.17, ballet flats 0.23, heels 0.32. The rubric says "score what the evidence shows". In these categories the score mostly shows the consensus tier.
- That is a defensible Bayesian choice when evidence is thin (w is 0.45 to 0.58 in shoes and denim). It is not defensible to then plot q against admiration and label the quadrants "Better made than famous" and "Admired more than made". The reputation tier comes from cobblers, stylists, editors and resale desks. Admiration's insider component draws on the same people. Spearman(prior, des) is 0.21 to 0.53.
- Effect: 73 of 228 evidenced houses switch between the better-made and worse-made halves of the chart if it uses the evidence-only score (denim 12 of 18, coats 11 of 26, trousers 8 of 23, heels 7 of 16, loafers 6 of 8). The chart structurally under-finds "better made than famous", which is the most interesting quadrant for this audience.
- Fix: keep the prior in the ranking, but draw the chart with an evidence-only make axis, or with the prior shown as a separate marker. Show the evidence weight w on every house ("how much of this score is our own evidence").

### 3. HIGH (bug, user-facing): "Comfort first" and "Easiest to wear" ignore sample-size shrinkage
- index.html comfort() averages the raw stored Comfort criterion. The pipeline's n/(n+20) shrinkage happens inside piece_quality() and never reaches data.json.
- Current winners by raw comfort (owner n in brackets): loafers Jamie Haller 4.5 (n=3), ahead of Tod's 4.0 (n=62); ballet flats Le Monde Béryl 4.0 (n=1), ahead of Ferragamo 3.75 (n=106); boots R.M. Williams 4.0 (n=1) tied with Stuart Weitzman (n=117).
- This is exactly the popularity bias the user flagged at 00:50, back in the shoe tool's headline pick. Also, the rubric says comfort-first "re-weights to 40%", but the code sorts lexicographically on comfort (comfort*10 + score/10), so make and admiration barely matter.
- Fix: export the shrunk comfort per piece from the pipeline (median + (raw - median) * n/(n+20)) and use it in comfort(). Implement comfort-first as a real re-weight, as the rubric states.

### 4. MEDIUM: Reputation-only houses sit at the top of shoe lists with no uncertainty attached
- Boots: 22 of 35 ranked houses have no scored piece; #2 The Row, #3 Chanel and #5 Khaite are reputation-only. Loafers: 7 of 15, including #3 Hermès and #5 Saint Laurent. Ballet flats: 6 of 15. Evening: Chanel #3.
- Their q is prior - 0.35, a fixed offset. Under noise, Chanel boots' 80% band is 2 to 11. A fixed haircut is not an uncertainty model; the honest statement is "somewhere in the top half".
- Fix: rank them, but show a wide interval and a "rests on reputation" badge in the list as well as the detail view. Or list them in a separate band below evidenced houses of the same tier.

### 5. MEDIUM: The value metric
- The coefficient is too steep. Fitted slope of q on log10(price) per category: handbags 0.56, heels 0.59, cashmere 0.78, boots 0.92, trousers 0.97, coats 1.20, evening 1.26, day dresses 1.53; denim, tees and loafers are negative. At 1.5, value correlates negatively with log price in 12 of 13 categories (r -0.13 to -0.70), so the "Value for money" sort is partly a cheapness sort. In handbags, value-sort #2 and #3 are Mansur Gavriel and Strathberry; at the fitted slope they are Loewe and Loro Piana.
- Price and quality are at different levels. q is the mean over a house's pieces, but price is the headline piece's (build_post step 3). 36 houses differ by more than 25%. Examples: Louis Vuitton $7,450 headline vs $2,600 median piece (-0.69 value points), The Row bags -0.44, Chanel +0.41. Value should be computed per piece (piece q and piece price), then summarised.
- Value ignores resale and lifespan, though the data for both exist (resale on 103 of 281 rows, durability on nearly every piece). See idea 3.
- The prior is inside q, so value partly rewards reputation. That is acceptable for ranking, but say so.
- Mitigation that already works: bestVal() limits candidates to the top half and to prices at or below the median. That is why the pick changes only in loafers at the fitted slope. Better: define value as the residual from a per-category fit (quality above what the price predicts), with partial pooling of the slope across categories because n is 8 to 29.

### 6. MEDIUM: Handbags run on a different method and scale from everything else
- The shipped handbag list is the locked v2 scored.json, not v3: desirability share 0.70 and older components. It also feeds cross-category views (house-by-house grid, the smartest-money tiles). Run under v3, handbags give Hermès, The Row, Chanel, Loewe, Loro Piana; the shipped order is Hermès, The Row, Loro Piana, Chanel.
- That is a product decision the user made ("looks perfect"), but statistically the grid now compares ranks from two models. Footnote it or exclude handbags from cross-category aggregates.

### 7. LOW: Desirability details
- Taste counts twice: 10% weight in the mean, plus a penalty below 6. Removing the penalty moves 59 brand ranks but no top-3 set, so it is mild. The penalty also jumps: 5.9 gets -0.25 (or worse, see next point) and 6.0 gets 0.
- Latent bug: des_score uses TASTE_PEN.get(int(round(t)), 2.25) after `t >= 6` fails. A taste of 5.5 to 5.99 rounds to 6, misses the table, and takes the maximum penalty, 2.25. All current taste values are integers except Tod's 6.5, so nothing is hit today. It will bite the first time an agent writes 5.5.
- Missing desirability is imputed at the category mean, which silently gives an unknown house average admiration. Fine for ranking; it should be marked in the chart, where it currently plots as a real dot.

### 8. LOW: Petite verdicts are hard calls inside their own error bars
- build_petite.py states landings carry about +/-3 cm. 36 of 77 coat and dress hem landings fall within 3 cm of a band edge (at the knee, mid-calf and so on), and 19 of 49 trouser and denim inseams fall within 1 inch of a "works / take up / needs hem" threshold. Recomputing at 4'11" (149.9 cm) gives 34 of 77 and 17 of 49.
- Landmarks are fixed proportions of stature (crotch 0.45, knee 0.26). Leg-to-stature ratio varies person to person by roughly the size of these margins, and shorter women tend to have slightly lower ratios, so a proportional model is biased for exactly these users. See idea 2.

### 9. LOW: Price inputs are a single holiday snapshot
- Every deals_check and multistore_check file is dated 2026-12-01 (Cyber Monday), with 255 ok pages and 29 markdowns. Full-price discipline and the "worth it" markdowns were both measured during peak sale season, and there is no history to model drift or seasonality yet. The rubric already asks for a note when full-price discipline is checked in a holiday period; the deals page should carry it too.

## New modelling ideas (ranked by payoff over effort)

| # | Idea | Data needed | Have it? | Effort | Payoff |
|---|------|-------------|----------|--------|--------|
| 1 | Rank confidence and ties | criteria, priors, des parts, noise assumptions | Yes | Low | High |
| 2 | Petite fit as a probability, calibrated to the user | garment measurements (have 262 of 587 pieces), 4 body measurements per user | Mostly; need users to measure once | Low-med | Very high for the first two users |
| 3 | Resale-adjusted cost per wear | price (have), resale % (103 of 281 rows), lifespan from durability (have), wears per year (user input) | Partly | Medium | High |
| 4 | "What you pay for": brand premium in dollars | price, q, des (have) | Yes | Low | Medium-high |
| 5 | Personal weights | criteria and des parts in data.json (crit and dc already shipped) | Yes | Medium | Medium-high |
| 6 | Markdown timing and small-size sell-out model | repeated price and size-availability snapshots | No (one snapshot) | Low to start logging, medium to model | High in 3 to 6 months |
| 7 | House consistency across categories | q per category (have) | Yes | Low | Medium |
| 8 | Efficient frontier and "dominated" flag | q, price (have) | Yes | Low | Medium |
| 9 | Research value of information (internal) | the Monte Carlo from idea 1 | Yes | Low | Medium (for the team) |
| 10 | Archetype clustering | des parts, q | Yes | Low | Low |

**Recommended top 3: ideas 1, 2 and 3.** Start the logging half of idea 6 now as well, because it costs nothing and its value grows with every week of history.

### 1. Rank confidence and statistical ties (recommended)
- What: Monte Carlo over input noise (as in check D), giving each house a rank interval and P(top 3). Houses whose intervals overlap heavily are shown as a tie ("Khaite, Citizens and Re/Done are effectively tied for the top of denim").
- Why it matters here: the user's standing complaint is "you lose trust when you put something that is obviously wrong". Most of the "obviously wrong" orderings in this list sit inside noise. Saying "tied" is more honest and more defensible to a fashion-literate reader than a false #3 vs #4.
- Build: ds_checks.py already does the simulation in about 0.1 s per pass. Ship p_top3 and rank_lo/rank_hi per row, render ties in the list and ladder, and base deal verdicts on P(top half).
- Calibrate the noise sigmas from the blind re-scores: blind/ and blind_scored/ hold independent re-scores of the same pieces. The q1 vs q2 gap gives the real inter-rater sd. I used 0.4, which should be checked against that.

### 2. Petite fit as a probability, personalised (recommended)
- What: replace the categorical verdict with P(hem lands where she wants it) and P(needs a hem). Error sources: garment measurement (+/-1.5 cm), size grading (her size vs the measured size, about 1.5 cm per size), and her own landmark heights.
- The big win: the two first users can measure themselves once (nape-to-floor, inseam, knee height, calf-widest height; a 5-minute tape measure job). That removes the largest error term, the stature-proportion assumption, which matters most at 4'11" to 5'0". With personal landmarks, most of the 36 coin-flip hem verdicts become confident ones.
- Output reads naturally: "lands mid-calf on you (80%); 1 in 5 chance it reads ankle-length".
- Data: garment measurements exist for 262 pieces (raw L, ins, shaft, w, kl in data.json); the app already re-runs the read client-side at any height (ptEval), so this is a change to client maths plus a profile form.

### 3. Resale-adjusted cost per wear (recommended)
- What: net cost = price - expected resale value at exit (price x resale % x condition haircut), divided by expected wears = wears per year x expected years. Years come from durability (a 1 to 5 criterion score mapped to a lifespan prior per category, for example a coat at durability 4 lasting about 10 seasons).
- Why: it is the question this audience actually asks ("is the $4,490 Max Mara coat cheaper to own than the $1,925 Joseph?"), and it reframes value around use rather than sticker price. The app already has a half-version, own(r) ("Cost of owning it"), which ignores wear count and lifespan.
- Data: price yes; resale on 103 of 281 rows (bags and shoes mostly; apparel resale is NO_RESALE by design). Collecting sold comps for coats and knits from The RealReal or Vestiaire is feasible. Wear frequency should be a user input with category defaults. Show ranges, not points, because the lifespan prior is soft.

### 4. "What you pay for": brand premium in dollars
- Check: pooled regression of log10(price) on make, admiration and category (207 houses). Category alone explains R² 0.465; adding make and admiration lifts it to only 0.575. Within a category, our two scores explain about 21% of price variance. Each make point is worth about 1.32x the price, each admiration point about 1.16x.
- The residual is a house's premium over what its make and admiration predict. Most over: Brunello Cucinelli denim (5.0x predicted), Gabriela Hearst cashmere (3.5x), Brunello coats (3.3x), Saint Laurent denim (3.2x). Most under: Polène and Mansur Gavriel bags (0.19x), Self-Portrait evening (0.22x), Harris Wharf coats (0.24x).
- This quantifies the existing "Paying for the name" section in dollars. Cheap to build, and fun for the audience. Caveat: make includes the prior, so use the evidence-only make score once issue 2 is addressed.

### 5. Personal weights
- Presets beat sliders for this audience: "Comfort first", "Investment (resale and staying power)", "Quietest taste", "Make only". Recompute client-side from crit and dc, which data.json already ships.
- Show how stable the user's #1 is under her weights. Weight changes move ranks far less than noise (check C: Spearman 0.94 to 0.98), so presets will feel subtle unless they are strong. That is a fact to design around, not a reason to skip it.

### 6. Markdown timing and small-size sell-out (start logging now)
- What: per brand and category, P(markdown within N weeks), typical depth, and whether XS/00/EU 35 to 36 survive into the sale. The small-size question is the petite-relevant one: small sizes are often what is left in a sale, or what sells out first, depending on the house.
- Data: today there is one snapshot (2026-12-01). Change build_deals to append each check to a dated log (url, price, was-price, sizes in stock) instead of keeping the latest only. After 8 to 12 weeks of twice-weekly checks, a simple discrete-time hazard model per brand is feasible. Full-price discipline then becomes measured rather than judged.

### 7. House consistency across categories
- Check J: mean within-category z of q, houses in 4+ categories. Loro Piana +1.66 (8 categories, sd 0.91), Hermès +1.34 (sd 1.40), Alaïa +0.96 (sd 0.64), Chanel +0.75 (sd 0.68), Celine 0.00 but very consistent (sd 0.28), Prada -0.58, Vince -0.74 (sd 1.15; trousers -2.17).
- Use: "houses you can buy blind" (high mean, low sd) vs "pick the category" (high sd: Hermès, Max Mara, Vince). Use evidence-only q here, or it mostly measures consistency of reputation.

### 8. Efficient frontier
- Check K: only 3 to 11 houses per category are on the price-quality frontier (coats 6 of 26, cashmere 5 of 24, trousers 5 of 24). Every other house is beaten by a cheaper house of equal or better make. That is a crisp, explainable flag ("For less, Burberry is made at least as well"). priceSteps() already does this on overall rank; doing it on make, with ties from idea 1, is more useful for value shoppers.

### 9. Value of information for research (internal)
- From the Monte Carlo: which single house's evidence, if doubled, would most reduce uncertainty in the top 5? Today the answer points at reputation-only boots and loafers houses and thin-n shoe comfort. This directs agent research hours to where they change what users see.

### 10. Archetype clustering (low priority)
- With 15 to 35 houses per category and six correlated admiration parts, clusters will be unstable and mostly rediscover the quadrant chart. Skip unless needed for marketing copy.

## Appendix: checks run

All from review/ds_checks.py (python3 -I -B, imports pipeline_v3 and calls score_cat in memory with patched globals). Output: review/ds_checks_out.txt. Ad-hoc checks used python3 -I -B one-liners on scored_v3.json and site_v3/data.json.

- **A. Reproduction.** score_cat with current parameters reproduces the shipped scored_v3.json ranks in all 13 categories.
- **B. Prior vs evidence decomposition.** For evidenced brands, q = prior_used + (q_raw - median) * w. Reported: sd of each term, the prior's variance share, and Spearman of overall with prior and with q_raw, of q with des, and of prior with des.
- **C. Weight sensitivity.** 300 draws. Criteria weights and DES_W ~ Dirichlet(30 x base), giving each weight a CV of about 0.25 to 0.35; DESIRE_W +/- U(0.10). Result: mean Spearman with base 0.93 to 0.98; P(#1 same) 0.77 to 1.00 (tees 0.61); top-3 set same 0.43 to 1.00.
- **D. Measurement noise.** 300 draws. Each criterion score + N(0, 0.4) on the 1 to 5 scale, clipped; each desirability part + N(0, 1.0) on 1 to 10; each consensus tier moved one step with probability 0.2. Result: mean Spearman 0.78 to 0.91; P(#1 same) and top-3 stability as quoted above.
- **E. C and D together.** Mean Spearman 0.75 to 0.89; P(#1 same) from 0.42 (tees) and 0.54 (denim) to 1.00 (handbags).
- **F. Value slope.** OLS of q on log10(price) per category over evidenced, priced houses in data.json; correlation of shipped value with log price; Best value pick (replicating bestVal and its filters) under 1.5 vs the fitted slope; value-sort top 3 under both.
- **G. Price-level mismatch.** Headline price vs median piece price: 36 houses differ by more than 25%.
- **H. Missing n.** 0 of 160 pieces with an outcome score lack a review n, so the n=5 default is unused today. Taste penalty removed: 59 rank moves, 0 top-3 changes.
- **I. Score ranges and gaps** per category (#1 to #2 and #3 to #4).
- **J. Cross-category z of q** for houses in 4+ categories.
- **K. Pareto frontier** of q vs price.
- **Comfort pick check.** Ranked raw comfort per shoe category with owner n (issue 3).
- **Quadrant flips.** Make-axis side (q vs category mean) compared with the evidence-only side (q_raw vs evidenced mean) for evidenced houses with a desirability score: 73 of 228.
- **Petite boundary check.** Recomputed build_petite's landing maths from raw fields at 152 cm and 149.9 cm; counted hems within 3 cm of a band edge and inseams within 1 inch of a threshold.
- **Hedonic regression.** log10(price) ~ q + des + category fixed effects, numpy lstsq, n=207 (tees and handbags_under excluded; reputation-only excluded).

Caveats: the noise sigmas are assumptions; calibrate them from blind/ vs main scores before shipping intervals. Check C and D run handbags on the v3 pipeline, while the shipped handbag list is v2. Slopes in F use 8 to 29 points per category and are themselves noisy (denim, tees and loafers have very few houses, or a narrow price range).

Write note: importing pipeline_v3.py once without -B refreshed /home/claude/w/__pycache__/pipeline_v3.cpython-313.pyc (bytecode cache only, regenerated automatically by Python; no source or data file was touched). All later runs used -B.
