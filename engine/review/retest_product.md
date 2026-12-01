# Re-test after fixes (product, rankings, Claire)

Checked 1280 and 390, Petite off and on (5'0" US 2 EU 36, then 4'10" US 0 EU 34), every view, all 12 categories, all 262 ranked drawers (text scan), Compare and the petite panel. Shots: /tmp/rt/s/ (d0/d1/m0/m1 = desktop/phone, petite off/on). Text dumps: /tmp/rt/t/, drawers: /tmp/rt/drawers.json. No page errors.

## Earlier findings

**Product audit**
1. Research notes on screen: **PARTLY FIXED.** "this pass", "null", "(WWW)", "bot check" are gone. Still there: "v2 reference" (25 drawers, e.g. The Row and Loro Piana trousers), "terms not read" / "not read" (19), "Returns: Not captured" (Citizens, Frame), "Not verified" (6), "Not checked (boutique policy)" (Hermès boots, Herrera), "per its policy" (4), "Made in: unknown", Hermès "Scored the Picotin... allocation-gated", tees "(first pass)" and "(first-pass follow-up)". /tmp/rt/t/d0_tees_and_tops_advise.txt, /tmp/rt/drawers.json
2. Deals disagree with the guide: **MOSTLY FIXED.** All 29 rank labels and totals now match. Agolde is gone. Full prices still differ from the guide for Joseph ($595 vs $665), Tod's ($775 vs $995), Lisa Yang ($505 vs $550) and Vivier ($995 vs $985). /tmp/rt/s/d0_deals.png
3. T-shirts ranked and not ranked: **FIXED.** The Deals card now says "compared on fabric, not ranked", and the Full ranking tab is gone.
4. Copy contradictions: **PARTLY FIXED.** Fixed: Catullo price, N.Peal on the edit, Prada Monolith, the "Well documented" badge. Still open: Saint Laurent is "Better made than famous" for handbags on the map but "Paying for the name" for jeans on the edit (different categories, but it still reads as a clash). The method now says bags are 30% make, but adds "the handbag list keeps the earlier version of this method", which is an internal note.
5. Map: **PARTLY FIXED.** Strathberry, Métier and Dior are now placed consistently, and the Dior label sits on its dot. Still 17 of 29 dots have no label, including every "Better made than famous" house. The table says "Hard to justify" for Gucci, Goyard, Fendi, Balenciaga and Prada, but the chart and legend call that group "Neither stands out". /tmp/rt/s/d0_map_chart_crop.png
6. Drawer Close on phone: **FIXED.** /tmp/rt/s/m_drawer_citizens.png
7. Accessibility: **PARTLY FIXED.** Grid text is now dark on tan and the cells can be focused. Map dots still cannot be reached by keyboard. /tmp/rt/s/d0_houses_crop.png
8. "Fit. Not stated" before data: **FIXED** on cards. It survives in Compare (Polène).
9. Uneven petite notes: **PARTLY FIXED.** Only 3 cards still say "could not find measurements". Max Mara is still "Needs a hem" for an 8 in take-up plus a re-made cuff. T-shirts, Houses and Labels still look the same with Petite on and give no feedback.
10. Budget ladder clash: **STILL BROKEN.** "Up to $3,000: Khaite $2,900" next to the under-$2,500 list led by The Row at $1,850.
11. Phone header: **FIXED.** About 235px. The Coats chip is still cut off. Deals is 17,400px tall with no verdict filter. /tmp/rt/s/m0_header.png
12. Compare: **FIXED.** Rows line up, it shows made and admired scores, and it stacks on phones. /tmp/rt/s/d_compare.png, /tmp/rt/s/m_compare.png
- Low items: store names are now capitalised (fixed). Still open: "Final sale" three times per card, "€3,000" (Khaite label) and "€200" (Paraboot), British spellings, raw URL sources in drawers.

**Rankings audit**
- **FIXED:** Cashmere "Holds its value" Hermès, Monique Lhuillier headline (the diffusion line is still ranked separately at #26), the Khaite Danielle as jeans #1, the Valli and Wickstead pieces, the Phoebe Philo coat name, RL coat price, card vs row prices (0 mismatches), and the Chanel Mini note.
- **STILL BROKEN:** Dior heels admired 2.58 (below Schutz), Polène 6.88 above Celine and Dior, Oscar 4.71 and Elie Saab 4.21, Rixo #16 above Elie Saab #17, Self-Portrait #21 above Valli, Burberry trench as coats Best value, Toteme sock boot as Easiest to wear, the floor-pooling maxi as day dress #1, Tod's Gommino, Loewe Puzzle Edge, Herrera with no admired score, Cucinelli coats 3.5 vs cashmere 6.04. DVF is only partly fixed: it is a wrap now, but still a mini.

**Claire:** One price per piece is fixed. The "Well documented" badge is fixed. The house grid now includes Max Mara, Manolo, Valentino and Gucci. Same house with opposite verdicts is partly fixed (Saint Laurent, see 4).

## New problems from the fixes

**High**
- **"Works as sold" when the key measurement is unknown.** 22 pieces pass with an unknown length or shaft. Examples: The Row Dender ("Inseam not published... expect a hem of 4 in or more"), Loro Piana trousers, Hermès Jumping knee boot (no shaft height) and Dior evening (no length). These then appear in the edit's "Best at 5'0" (no hem)" section and pass the "Works as sold" filter. Sure. /tmp/rt/t/d1_edit.txt, /tmp/rt/s/d1_trousers_advise.png
- **Petite rows contradict their own tips.** Citizens says "Take up about 6 in", then "else hem about 4 in". Khaite says "Take up about 3 in", then "small hem if any". The Row maxi "lands at the ankle" on her, while the card says it pools on a 5'10" model. Sure.

**Medium**
- Petite panel: each chip click re-renders the page and drops keyboard focus to the body. On phones the panel fills the whole first screen. The first tap turns petite on before she picks anything.
- The static text "expect a hem of 4 in or more" does not change at 4'10".
- Compare shows "Works as sold:" with an empty colon. The handbag "Fit" row is about capacity, which is confusing next to the petite fit.
- Handbags "Holds its value" is Miu Miu Wander (#15). Check its resale figure.

## Looks good
Rank consistency across Deals, the contrast of the house grid, the Compare layout, the phone header, and the clear copy of the panel.
