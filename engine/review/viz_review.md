# Quiet Luxury Buying Guide: visualization and experience review

Reviewer lens: the dataviz skill (form first, then encoding, labels, hover, accessibility, anti-patterns). Tested on site_v3 at 1280 px and 390 px, light and dark, with Petite fit on at 5'0", US 0. Screenshots are in `viz_shots/`; scripts in `viz_scripts/`. No app files were changed.

## Executive summary

- **The charts answer "who is famous and who is well made", not "which one should I buy".** Price and fit, the two things that decide a purchase, are missing from the main chart. A quality-vs-price frontier chart is already written in the code (`drawFrontier`) but nothing calls it, and the Made vs admired copy promises "Price has its own chart below" and then shows a bar chart.
- **Petite fit is the app's best idea, but it only appears as text.** The verdicts never show up on any chart, the ladder or the house heatmap, and no picture shows where a hem lands. A 5'0" silhouette with the hem, inseam, shaft and bag drawn on it is the single most valuable addition, and the measurements are already in data.json for about 230 pieces.
- **The scatter's labelling and hit targets let it down.** On Coats, Loro Piana (ranked #2) has no label. On Day dresses, the most-admired dot has no label. Phone labels only 5 of about 26 dots, and the dots are 16 px targets. Keyboard focus shows no tooltip, and on a phone a tap jumps straight into the drawer.
- **Three encodings undermine trust.** The ranking bars start at 5, not 0. In "What the name costs", the important part of each bar (the premium) is drawn in a 1.4:1 near-invisible beige, and the "fair price" part is the same for every row. Ranks 8.6 against 8.5 are shown as a firm ordering when the code itself treats gaps under 0.2 as noise.
- **The phone experience is answer-last.** On a phone you scroll a full screen of filter chips before you see a pick or the chart. The pick cards are 1,000+ px walls of text, and the drawer runs about 9,800 px with no section index. Put the answer first, the reasoning second, and the logistics (care, returns, where to try) behind a tap.

## What works

- The palette is restrained and on-brand. Camel, ink and one bar colour give the app a quiet-luxury feel. Dark mode is designed rather than flipped (shot `60_map_dark_d.png`).
- The fibre strip (green natural, ochre semi-synthetic, hatched synthetic, grey other) passes the CVD validator. The gap between green and ochre is ΔE 9.3 in protan, and synthetic gets texture, not just a colour. This is the best encoding in the app.
- The scatter's quadrant names ("Worth the hype", "Better made than famous") are plain English and they are the right framing. A table twin sits under the chart, and hollow dots mark reputation-only evidence.
- The House by house heatmap (`30_houses_d.png`) is the right form for "where is this house best": ranks in cells, darker means higher, top-three cells boxed.
- Petite verdict badges use icon plus text plus colour, never colour alone ("Try it on first", "Hard to make work", ✓ ! ✂ ✕ ?).
- The tooltip content is good: price, rank, both scores and a verdict line (`21_map_hover_d.png`).
- The price ladder ("Our ranking against price") is the right question asked the right way: "what does each step up buy me?"

## Problems, ranked by severity

### 1. The headline chart does not answer "which should I buy?" (High)
`20b_map_top_d.png`, `crop_scatter_d.png`
- The made-vs-admired scatter has no price. The tooltip shows price only on hover, and dot size is a constant `rad=8`. A shopper's first filter is budget, and her second (for the two first users) is fit. Neither is on the chart.
- `drawFrontier()` (a step-line frontier of price against how well made, titled "Above $X, coats stop getting better made") is fully written, but `#fig2` is never rendered and the function is never called. It is the chart that answers the buying question, and it is dead code.
- The copy says "Price has its own chart below." The chart below is "What the name costs", a bar chart with problems of its own (see #5).
- The axes have no numeric ticks, and the quadrant lines are medians, so "Neither stands out" in coats includes houses scoring 6.9 out of 10 on make. The quadrants are relative, but they read as absolute verdicts.

### 2. Petite fit is text only, and two verdicts mislead (High)
`crop_pet_coats_picks_d.png`, `crop_pet_coats_p.png`, `crop_pet_rank_dresses_d.png`, `54_pet_drawer_d.png`, `crop_pet_map_d.png`
- "Lands mid-calf on you (from a 107 cm length)" is exactly the kind of fact a picture makes instant, and for a 5'0" woman it is the whole reason she is here. There is no visual anywhere.
- Petite verdicts are missing from the scatter, the ladder, the name-cost chart, the heatmap and House by house. Petite mode re-sorts the picks and adds badges to the ranking, but every chart looks identical with it on or off.
- **Accuracy:** with petite on, the coat pick becomes "Our pick at 5'0"" for the Burberry cotton trench. The same card says it is "a spring and autumn coat, not a winter one". Re-sorting by fit verdict promoted a seasonal coat to the category headline.
- **Accuracy:** The Row's knit maxi (#1 day dress) reads "roughly at the ankle on you". The drawer's own "Before you buy" note says it "pools on the floor even on a 5'10" model". The estimate from the `wl` text is shifted by 0 steps at 152 cm, so it reports the model's hem position as hers. It should shift the other way, by the model's height minus hers.
- The panel copy mixes voices ("a fit read for her ... whether your size is made").

### 3. Scatter labelling, hit targets and hover (Medium-high)
`crop_scatter_d.png`, `crop_pet_map_d.png`, `crop_map_p_a.png`, `crop_home_minimap_p.png`
- Labels go to the top 12 by score and are dropped on collision. So on Coats, Loro Piana (#2), which overlaps Burberry, gets no label. On Day dresses, the top-left dot (the most admired house in the chart) has no label. The skill's rule is to label the extremes and the ones that matter, and here the most interesting point in each chart is the one left blank.
- In the day-dress cluster (Giorgio Armani, Chloé, Carolina Herrera) a label sits between two dots and could belong to either.
- Phone labels only 5 dots (`lim=W<520?5:12`). On the home mini-map, a dot sits on top of the "Neither stands out" quadrant label.
- Dots are 16 px across with no larger hit area or nearest-point layer, which is below the roughly 24 px minimum, and Loro Piana/Burberry overlap with no 2 px surface ring.
- The tooltip is mouse-only. Focusing a dot with the keyboard shows nothing (verified). On a phone, a tap opens the full drawer with no lightweight peek first.

### 4. Truncated score bars and false precision (Medium)
`crop_rank_d.png`
- In the Full ranking, bar width = (score − 5) / 5. A 7.0 is drawn at 40% and a 9.2 at 84%, so a 1.3x difference looks like 2.1x. This is the classic non-zero-baseline bar. Either start the bars at 0, or switch to a dot on a labelled 5 to 10 scale.
- 8.6, 8.5 and 8.5 are presented as ranks 2, 3 and 4. The code (`bestVal`) says gaps under 0.2 are "inside the measurement noise", but the display never tells the user that.

### 5. "What the name costs" encodes the wrong thing (Medium-high, trust)
`crop_namecost_d.png`
- The dark "fair price" segment is the same $2,850 width on every row, because every house is compared with the same cheapest house made at least as well. The chart is really a sorted price bar with a constant stub.
- The quantity the chart is about (the premium) is drawn in `--line`-like beige at 1.39:1 against white. The validator warns on it. The headline number is the faintest mark on the page.
- On Coats, the comparison house is the Burberry cotton trench. "Brunello Cucinelli costs $5,847 more for the name than Burberry" compares a cashmere winter coat with a cotton trench. The copy elsewhere flags the trench as seasonal, but this chart does not.

### 6. On a phone the answer comes last (Medium)
`crop_shop_p_a.png`, `crop_map_p_a.png`, `13_drawer_p.png`
- On Shop, the first pick starts about 1,150 px down, after the budget, priority and material chips. On Made vs admired, the chart starts about 880 px down, after the filter chips.
- The view tabs scroll sideways with no cue: "e edit" is clipped and later tabs are hidden.
- The drawer on a phone is a centred modal about 9,800 px tall with no section index or sticky "Shop it" button.
- The heatmap on a phone shows 4 of its 11 columns, the house column is not obviously pinned, and the column widths vary.

### 7. Pick cards are walls of text (Medium)
`10_shop_coats_d.png`
- Each pick card is about 1,050 px tall at 1,280 wide: reasons, before-you-buy, fit, on-sale, care, where to try, returns, then "when it arrives". The decision facts (price, make, admired, fit verdict, one line of why) are buried among logistics. Nothing on the card is visual except the fibre strip.

### 8. Small issues (Low)
- Ladder (`crop_ladder_d.png`): coats get only 3 steps, the price bar repeats information already printed as a number, and the thick top rules are decoration. It would work better as a small step chart with price across and rank up.
- Compare (`12_compare_coats_d.png`): a plain text table with no per-row winner highlight and no mini-bars for price, make or admired.
- Heatmap ramp: the lower ranks are near-white beige. The numbers carry it, but the "where is this house strong" pattern is faint.
- "% off" uses the "natural fibre" green, so one colour carries two meanings.

## New ideas, ranked by payoff against effort

| # | Idea | What it shows | Why it helps this audience | Effort | Data in data.json? |
|---|---|---|---|---|---|
| 1 | **Petite silhouette ("where it lands on you")** | A simple 5'0" figure (scaled to her chosen height) with knee, mid-calf, ankle and hip lines from the proportions `landAt()` already uses. Draw the coat or dress hem; the trouser hem against the inseam she needs ("take up 2 in"); the boot shaft against her knee; the bag width against her torso; knit length against her hip. A dashed line means an estimate from description text. Optionally show a 5'10" model ghost beside her. | It is the one question a store website never answers for a petite woman, and the two first users are 5'0". It turns a paragraph into a glance and is the most shareable, delightful part of the app. | M (2 to 3 days of SVG and one component reused in the card, drawer and compare) | Yes: `L` on 79 pieces, `wl` estimates on 50, `ins` 49, `rise` 45, `shaft` 22, bag `w` 84, knit `kl` 28, `sleeve` 26 |
| 2 | **Wire up the price-vs-make frontier as the Shop hero ("what the money buys")** | Price across (log scale), how well made up, the step line of best make at each price, the user's budget band shaded, and petite verdict as a ring on each dot. Label the frontier houses. | This is the "which should I buy?" chart. You can see immediately where paying more stops buying better make. It replaces the broken "name costs" logic with an honest picture. | S (the code exists in `drawFrontier`; add the budget band and petite rings) | Yes: `price`, `q`, `ev` |
| 3 | **Fix and enrich the Made vs admired scatter** | Always label the extremes, the frontier and the named quadrant houses, and use leader lines for clusters. Add numeric ticks. Map dot size or fill shade to price (one hue, light to dark). Add a Voronoi or nearest-point hit layer with 24 px targets, a tooltip on focus, and tap-to-peek on a phone (a bottom card with "See details"). In petite mode, dim pieces that are "hard to make work". | It is the owner's favourite chart. These fixes make it trustworthy and add the price dimension without a second axis. | S | Yes |
| 4 | **Tie bands / rank uncertainty** | Group ranks into tiers where scores fall within 0.2 ("these three are effectively tied"). Show a dot with a small interval whose width comes from evidence depth: `owners` count and `ev` (owner reports vs specs vs reputation). | It stops users agonising over 8.6 against 8.5 and lets price or fit break the tie, which is how a smart shopper actually decides. It also matches the app's own honesty about evidence. | S | Partly: `owners` on 231 rows and `ev` on all; no explicit interval, so derive one |
| 5 | **Answer-first phone layout** | Lead with one pick card showing price, make, admired, fit verdict and one line of why. Move the questions into a sticky "Budget · Priority · Material" bar that opens a sheet. The drawer becomes a bottom sheet with jump links (Fit, Why admired, Pieces, Care and returns) and a sticky Shop button. Add a fade on the tab row to show it scrolls. | Most of these users will browse on a phone. Right now the first screen is chips. | M | n/a |
| 6 | **"My closet" capsule view** | Shortlisted pieces across categories laid out as a capsule grid with their icons, total spend, fit verdicts, which pieces are on sale now, and a return-window timeline from the order date. | It turns a list into a wardrobe plan, and it is what a fashion-obsessed user actually builds. The order plan already exists as text. | M | Yes (shortlist in localStorage, returns text in `g`, deals.json) |
| 7 | **House profile small multiples** | On House by house, one strip per category showing where the house sits (a dot on a 1 to N rank line, ticks for every other house), with its signature category called out. Replace the text-card grid with this strip, and keep the cards behind a tap. | It answers "is The Row good at everything or only trousers?" at a glance, and makes the brand-loyal shopper's next purchase obvious. | S | Yes (`rank` and category size) |
| 8 | **Small multiples of Made vs admired across all 11 categories** | A grid of mini scatters with the same quadrant lines. Highlight one chosen house in every panel (emphasis form: one hue, the rest grey). | It is a strong home-page or editorial visual, and it shows a house's reputation moving across categories. | S to M | Yes |
| 9 | **Deal-quality chart** | Discount % against rank for current markdowns, with a "Worth it" zone. Mark final-sale deals hollow. | It makes "Markdowns, judged" visual: a great discount on a mediocre house becomes obvious. | S | Yes (deals.json `off`, `verdict`, `final`, plus rank) |
| 10 | **Cost of owning / cost per wear** | Net cost after resale, spread over expected wears per category (an assumption you would need to set: coat 60 wears a year, evening dress 3). Show it as ranked bars starting at zero. | It is a powerful quiet-luxury argument ("the $4,490 coat costs $11 a wear"), but it rests on assumptions you would need to state. | M | Partly: `resale` on only 103 of 281 rows; wear rates not in data. Ship last. |
| 11 | **"Why it scores" make breakdown** | In the drawer, mirror the admired breakdown with the make criteria (cloth, construction, durability, finishing) as bars on a 0 to 5 scale. | Users can see why a house ranks well, not just that it does. | S | Yes (`crit` on 577 pieces) |

### Recommended top 3
1. **Petite silhouette (idea 1).** It gives the most delight and solves the two first users' actual problem. While building it, fix the `wl` estimate direction and stop seasonal trenches from becoming the petite coat headline.
2. **Turn on the price-vs-make frontier and make it the Shop hero (idea 2), with petite rings and the budget band.** It is about a day of work because the code exists, and it finally answers "which should I buy?" Retire or rebuild "What the name costs" once it is live.
3. **Scatter fixes plus tie bands (ideas 3 and 4).** Label the extremes, add price as shade, 24 px hit targets, focus tooltips and a phone peek. Zero-base or dot-ify the ranking bars, and show near-ties as ties.

Do the answer-first phone layout (idea 5) right after these; it is the biggest pure-UX gain.
