# Senior buyer final read, site_v3/data.json (2026-12-01)

Lens: 20+ years womenswear buying (Bergdorf, Net-a-Porter). Reader: fashion-literate women of any age, quiet-luxury leaning. Ship bar: rubric_v3 Revision (3). Tees excluded (ships as a fabric table).

## Verdicts at a glance

| Category | Verdict | Main reason |
|---|---|---|
| Handbags | PASS WITH NOTE | Top 10 is right. Goyard #23 and Prada #28, both below Strathberry, are embarrassing; Loro Piana #3 rests on a pouch. |
| Cashmere knits | FAIL | Lisa Yang #3 and Jenni Kayne #5 (mid-tier) above Barrie, Johnstons and The Row (#13). Hermès missing. |
| Coats | PASS WITH NOTE | Burberry trench at #3 (q 9.19) next to wool/cashmere coats. Several headline/summary mismatches. |
| Tailored trousers | PASS WITH NOTE | Brunello's headline piece is the one its own summary says to skip. 55% polyester Toteme scores above pure-wool Celine on quality. |
| Jeans | PASS WITH NOTE | Specialist denim labels in the top 3 is defensible but needs a written reason. Khaite's scored jean and the jean described don't match. Paige has no copy. |
| Day dresses | FAIL | 5 rows have no summary or caution (4 of them in the top 10). Chanel has no price. Ageist copy. |
| Evening dresses | FAIL | 7 rows have no summary or caution (#7, #8 in the top 10). Oscar scores 8.3 on quality in a mostly polyester gown. Ageist copy. |
| Heels | PASS WITH NOTE | Dior #21 with desirability 2.58 is absurd for the J'Adior. Hermès #6 rests on nothing but reputation. |
| Loafers | FAIL (fix takes an hour) | Hermès copy leads with the Oran sandal. 4 of the top 9 rest on reputation, Saint Laurent #4 included, which is "nobody has reported how it wears". |
| Ballet flats | PASS WITH NOTE | The Row (#4) has no summary, caution or price. Otherwise the order holds. |
| Boots | FAIL | 9 rows have no copy (Chanel #6 and Manolo #9 among them), 2 null prices, and 7 of the top 10 rest on reputation. |

## Systemic findings (apply to every category)

1. **The scored piece and the piece described are often different.** In about 60 rows the summary names a different piece or price from `pieces[0]` and `price`. A reader sees the scored item's price in the table and a different item's price in the copy. Worst cases:
   - Loafers / Hermès: scored Paris loafer ($1,500), but the summary leads with the Oran **sandal** ($700) and the caution is about the sandal.
   - Trousers / Brunello Cucinelli: scored the Monili wool-blend wide-leg ($3,000), while the caution says "Skip the signature monili wide-leg... nearly half viscose".
   - Day dresses / The Row: scored a ribbed knit maxi, but the summary describes the Vadira sheath and the caution calls the scored maxi a trip risk.
   - Jeans / Khaite: scored the Kerrie barrel jean, summary is the Danielle. The Danielle is the house's real core piece, so the summary is right and the scoring is wrong.
   - Coats: Loro Piana scored Scotty $9,850, copy is Francesca $9,250. Khaite scored Deena, copy is Lea. Celine $5,400 vs $7,400. Jil Sander $5,450 vs $2,890. RL Collection $5,990 vs $7,000. Agnona $6,798 vs $4,785.
   - Evening: Valentino $10,500 vs $7,200. The Row Merita vs Stefos. Khaite Catto vs Roxanne. Giambattista Valli cocktail shift vs chiffon maxi.
   - Heels: Louboutin Kate 70 vs Kate 85. Hermès Nicoletta 70 vs Jackie 50. Dior J'Adior 100 vs 65. Amina Muaddi $1,315 vs $840.
   - Boots: Larroudé scored the Kate stiletto knee boot, copy is the Milan flat bootie. Prada Monolith $1,990 vs $1,650. Celine $1,515 vs $1,079. Jimmy Choo $1,595 vs $1,075.
2. **Blank rows are published.** 26 rows have no `plain` and no `pwatch`: day dresses 5 (Akris, Armani, Chanel, Herrera, Wickstead), evening 7 (Armani, Lhuillier, Dior, Mouret, Naeem Khan, Elie Saab, Akris), heels 3, ballet flats 1 (The Row), boots 9, jeans 1 (Paige). Prices are null for Chanel day, The Row flats, Chanel boots and By Far boots. Desirability is null for Chanel day/evening, Dior evening, Altuzarra, Proenza and Gucci boots.
3. **Reputation-only rows outrank evidence and are presented as if measured.** Prior-only rows sit at exactly q 7.6 or 8.3 but display two decimals. In boots, 7 of the top 10 are reputation-only, so the top 10 is essentially the consensus list fed back in. Some copy for these rows makes evidence claims the row doesn't have: Gianvito boots "best line and leather finish of the boots" is a reputation row, and Hermès heels sits at #6 while its own copy says "we could not confirm their materials or find owner reports".
4. **The fibre content in the cautions is not reaching the quality score.** Oscar de la Renta's evening quality is 8.3 while its caution says "mostly polyester and acetate". Khaite evening sits last for "100% polyester at a silk price". Same defect, opposite outcomes. Toteme trousers (55% polyester) score q 6.98, above pure-wool Celine at 6.84.
5. **Evidence from other pieces leaks in.** Ferragamo heels cites 125 Nordstrom reviews of the 30 mm Vara to support the Vara 70, and is tagged "reputation" anyway. That breaks rubric rule 2 (evidence counts only for the piece it is about).

## Per category

### Handbags: PASS WITH NOTE
- Top 10: Hermès, The Row, Loro Piana, Chanel, Loewe, Bottega, Phoebe Philo, Celine, LV, Dior. Every reference house is present. Hermès scored on the Picotin is explained (Birkin/Kelly allocation), so that's fine.
- Loro Piana at #3 rests on "some" evidence and the Extra Pocket L19, which is a pouch on a strap, not the house's core bag (Extra Bag, Bale, Sesia). The market treats LP bags as strong, not top 3 above Chanel. This trips the "mid-tier in top 3" spirit even if LP isn't mid-tier as a house.
- Bottom 5 problem: Goyard #23 and Prada #28 rank below Strathberry. Both are reference houses for this reader. They sank because of the piece chosen (coated-canvas Saïgon; Saffiano Galleria with peeling reports). Fendi was scored on the FF-embossed Baguette, and its own caution says the logo hides the grain. Peekaboo or plain-leather Baguette is the quiet-luxury core.
- Method fix: score each house on its best open-sale core leather piece for the category (best of up to 2 named core pieces), and extend the ship bar to the bottom quintile: a reference house there needs a written reason.

### Cashmere knits: FAIL
- Top 3 includes Lisa Yang. Jenni Kayne ($325) at #5 and Vince at #10 sit above Barrie (Chanel-owned Scottish knitter, #7), Johnstons of Elgin (#6), The Row (#13), Max Mara (#11) and Gabriela Hearst (#12). Hermès is absent. No buyer would sign Jenni Kayne above Barrie.
- Brunello caution "the house shares almost no detail about the knit" reads oddly for the house most associated with yarn. It is a gap in our sourcing, not a fault of the house.
- It looks as if retailer-review volume for DTC labels is doing the work of hand-feel evidence. The n/(n+20) shrinkage rewards brands with lots of reviews, which is the popularity effect in reverse.
- Method fix: score Fabric on measured knit spec (garment weight in grams, ply, gauge, fibre grade) for every piece, apply the consensus prior, and add Hermès as a reference house.

### Coats: PASS WITH NOTE
- Top 10 is credible: Loro Piana, Max Mara, Burberry, RL Collection, The Row, Khaite, Brunello, Celine, SL, Jil Sander. Toteme #11 and Agnona #12 are fine.
- Burberry trench at q 9.19, effectively tied with LP and Max Mara on make, while its caution reports loose stitches and a refused repair. A cotton trench and a cashmere coat are being scored on one scale.
- Headline/summary mismatches (see systemic #1) are concentrated here: 6 of the top 12.
- Method fix: split trench/raincoat from wool and cashmere coats, or score Fabric against a sub-type benchmark.

### Tailored trousers: PASS WITH NOTE
- The Row, Loro Piana, Max Mara top 3 is right. Joseph at #4 is generous but outside the top 3.
- Brunello: the scored piece contradicts the advice (systemic #1).
- Toteme #8: the copy says "suits a woman who values the look over the fabric", and it still out-scores pure wool on quality.
- Vince last: the scored piece (Ivy Pleated) differs from the copy (High Waist Wide Leg).
- Method fix: a fibre gate. If the main fabric is majority synthetic or viscose, cap the Fabric criterion, for every brand.

### Jeans: PASS WITH NOTE
- Citizens of Humanity #2 and Re/Done #3 are defensible because denim specialists lead this market. Ship that reason as a written note, or this reads as a mid-tier in the top 3.
- Khaite: score the Danielle, which is the piece the copy is about and the house's real core jean.
- The Row's denim desirability of 8.69 is brand halo, not a denim signal. A.P.C. (#13) is the reference raw-denim label and deserves a note on why it isn't higher.
- Paige has no copy. "Read/check the label" repeats across 5+ brands; say it once in the category intro.
- Method fix: measure desirability within the category (as already done for shoes), not brand-wide.

### Day dresses: FAIL
- Akris #5, Armani #6, Chanel #9 and Herrera #10 have no summary or caution. Chanel also has no price or desirability, and still ranks.
- The Row #1 is scored on a floor-length ribbed maxi that its own caution calls a trip hazard, while the copy sells a different dress.
- Altuzarra is scored on the Kim knit sheath, but the copy is about the Paulina shirt dress.
- Tone: "St. John is the label most suited to an older buyer" is the worst line in the guide. Renter ages appear three times ("in their 50s", "up to age 74", "50s and 60s"), and Proenza is "youthful details". Remove all age framing.
- Method fix: a build-time completeness assert (price, des, plain, pwatch non-null) before a row can be ranked.

### Evening dresses: FAIL
- Top 10 houses are right (Herrera, Valentino, Alaïa, Oscar, The Row, Chanel, Armani, Lhuillier, SL, Erdem), but #7 and #8 are blank. Dior #11 has no copy or desirability.
- Oscar scores 8.3 on quality in a mostly polyester and acetate gown, while Khaite is last for polyester crepe. Same defect, opposite outcomes.
- Tone: Erdem "one of the best houses here for an older woman" and Giambattista Valli "too short for most women over 60". Replace both with coverage facts (sleeve, neckline, length in cm).
- Method fix: the fibre gate, as in trousers.

### Heels: PASS WITH NOTE
- Manolo, Gianvito, Roger Vivier top 3 is correct. Chanel #5, Louboutin #9 and Ferragamo #10 are fine.
- Dior #21 with desirability 2.58: the J'Adior slingback is one of the most recognised heels of the decade, so this is a measurement bug. It is also scored on the 100 mm embroidered variant, not the 65 mm core.
- Hermès #6 on reputation with nothing confirmed, above Gucci, SL and Louboutin. Hermès is not a heel reference house; the prior is too strong here.
- Ferragamo: evidence from a different heel height is used (rule 2 breach), and the tag says "reputation" despite 125 reviews.
- Method fix: within-category desirability (Lyst shoe products, editor consensus) must include named icons. Audit any icon-holding house whose shoe desirability is below 4.

### Loafers: FAIL (copy error, quick fix)
- The Hermès summary leads with a sandal in a loafer ranking.
- Saint Laurent #4 ("nobody has reported how it wears"), The Row #5 ("closer to a house shoe"), Bottega #8 and Prada #9 all rest on reputation and sit above or among Tod's and Weston, which have real evidence.
- Gucci #1 is right. Weston #7 with its build note is right.
- Method fix: in a tie band, a documented row ranks above a reputation-only row of the same consensus tier, and reputation-only rows show the tier, not a two-decimal score.

### Ballet flats: PASS WITH NOTE
- Chanel, Alaïa, Loro Piana, The Row, Le Monde Béryl, Miu Miu, Ferragamo, Repetto, Vivier, Manolo is a credible order.
- The Row #4 is blank with no price. Alaïa ($1,190 vs $990) and Valentino ($1,190 vs $890) have price conflicts.
- Method fix: the completeness assert.

### Boots: FAIL
- Chanel #6 (no copy, no price), Manolo #9 (no copy), and 7 more blank rows further down.
- 7 of the top 10 are reputation-only. Gianvito's copy claims "the best line and leather finish" without evidence.
- Brunello: "practical for an older woman". Larroudé's copy describes a different boot from the one scored.
- Celine (documented) at #22 sits below Frye. That needs a reason or a different piece.
- Method fix: reputation-only rows are listed in a separate "rests on reputation" band, or capped below documented rows of the same tier.

## Tone scan
- **Ageist or condescending, rewrite:** St. John "most suited to an older buyer"; Erdem "for an older woman"; Valli "women over 60"; Brunello boots "practical for an older woman"; renter ages (Khaite, Altuzarra, Ulla Johnson); Proenza "youthful details"; Still Here "a young, fit-focused label". State the fact (coverage, closure, heel height) and let the reader decide.
- **Age-coded accessibility:** "tired hands" (LP bag), "stiff hands" (Mackage), "unsteady feet" (Hermès). Use neutral wording such as "needs a firm grip" or "no heel counter or arch support".
- **Mixed voice:** "a side zip she can close alone" sits next to "you" elsewhere. Pick second person.
- **Repetition:** "It suits a woman who..." opens the second sentence in about 200 of ~250 rows. Sizing advice (size up/down, runs large/small) repeats about 55 times; move it to a fit field. "Read/check the label" repeats; say it once per category.
- **Jargon** is mostly acceptable for this reader. Gloss "satinated", "barathea", "Cady Couture", "Mikado", "vachetta" and "Goyardine" in a tooltip.

## Top 5 fixes
1. **One piece per row, enforced.** Generate summary, caution and price from `pieces[0]` only, and fail the build if the summary's piece name or price differs from the scored piece (~60 rows today). Where the copy has the better piece (Khaite Danielle, Hermès Paris loafer), rescore that piece.
2. **Completeness gate.** No row is ranked or shipped with null plain, pwatch, price or des (26 blank rows, 4 null prices, 6 null des).
3. **Reputation-only rows.** Show the tier, not a fake two-decimal q. Rank them below documented rows in the same tier band. Forbid evidence-type claims in their copy. This fixes boots, loafers and Hermès heels.
4. **Fibre gate plus core-piece rule.** Majority-synthetic main fabric caps the Fabric criterion for everyone (Oscar, Toteme, Khaite evening). Each house is scored on its category-defining core piece, best of up to 2 (Goyard, Prada bags, Fendi, Dior heels, LP bags). Extend the ship bar to a bottom-quintile check for reference houses.
5. **Within-category desirability and a measured cashmere spec.** Apply the shoe-style category desirability to apparel too (removes The Row's denim halo, fixes Dior heels). Score cashmere on garment weight, ply and gauge, and add Hermès. Then strip all age framing from the copy.
