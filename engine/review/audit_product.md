# Product and copy QA audit (site_v3)

Covered: every view and all 12 categories at 1280 and 390, Petite off and on, six drawers, Compare, shortlist, Deals filters, map categories, price filters and dots, House by house, keyboard, larger text, dark mode. Screenshots: S = /tmp/qa/shots/, I = /tmp/qa/i/.

## Looks off

**High**

1. **Research notes show on screen.**
   - Trousers: "(general knowledge, not re-verified this pass)", "(WWW)", "per its policy (not checked)", "(seen 2026-12-01 on Kelsey page)".
   - Jeans: "Returns: Not captured (null)", with "unknown" in the drawer.
   - Hermès drawer: "Scored the Picotin... allocation-gated... Resale above 100%…".
   - Also "v2 reference", a deal card's "browser hit bot check", and tees' "(first-pass follow-up)".
   - About 24 "this pass" strings across 6 categories. Sure.
   - S/d_trousers_p1__s1.png, I/d_dlg_denim_null.png, I/d_dlg_hermes_internal.png, S/d_deals_p0__s0.png
2. **Deals disagree with the guide.**
   - Rank totals are out of date: trousers "of 23" against 24, coats 25/26, cashmere 22/24, ballet flats 14/15.
   - Nine ranks are off by one (Agnona 9/8, Max Mara cashmere 16/17).
   - Full prices differ: Joseph $595/$665, Tod's $775/$995, Agnona $4,785/$6,798, Akris $6,290/$7,760, Larroudé $350/$395 (the edit says $395), Citizens $260/$248, Vince $118/$148.
   - Agolde's "70% off" is for another wash ("Chapter $248 full price").
   - Sure. S/d_deals_p0__s0.png, S/d_deals_p0__s3.png
3. **T-shirts are both ranked and not ranked.** The category and method say "a fair ranking is not possible", yet deals say "Ranked 3 of 8 in t-shirts". Sure. I/d_deals_T-shirts.png
4. **The copy contradicts itself.** Sure.
   - Max Mara Catullo: "we could not find a US price" beside $895. (S/d_trousers_p1__s1.png)
   - Prada Monolith is "the most expensive boots here, $1,650 to $1,990", but the Hermès Jumping boot is $3,175. (S/d_labels_p0__s1.png)
   - N.Peal "rates as well made as Hermès", yet the label note says it "wears thinner". (S/d_home__s1.png, S/d_home__s3.png)
   - Saint Laurent is "better made than famous" on the map but "paying for the name" on the edit. (S/d_map_p0__s0.png)
   - The method says "Make comes first" but weights handbags 70% admired. (S/d_method_p0__s1.png)
   - Citizens is badged "Well documented" while its copy says "construction and wear are undocumented". (I/d_dlg_denim_null.png)

**Medium**

5. **Map quadrants look arbitrary.**
   - Strathberry, Métier and Dior all score made 7.0, yet they land in three different quadrants.
   - About 18 of 29 handbag dots have no label, and the Dior and Celine labels sit on the wrong dots.
   - On phones a dot covers "Hard to justify".
   - Moderately sure. S/d_map_p0__s0.png, S/m_map_p0__s0.png, S/d_map_p0__s2.png
6. **On phones the drawer's "Close" text spills out of its button.** I/m_dlg_close_zoom.png
7. **Accessibility.**
   - House grid cells use white text on light tan, about 2.2 to 2.7:1 (The Row evening "11").
   - Grid cells and map dots cannot be reached by keyboard.
   - On phones the grid scrolls sideways with no hint and no fixed name column.
   - S/d_houses_p0__s0.png, S/m_houses_p0__s0.png
8. **"Fit. Not stated" comes before data**, e.g. The Row: "Not stated (10 × 7 × 7.5 in...)". S/d_handbags_p0__s1.png
9. **Petite notes are uneven.**
   - The Row and Loro Piana trousers get no verdict; Max Mara gets "needs a tailor" for re-making a cuff, which is the method's own "Hard to make work".
   - Four categories show only "could not find measurements".
   - Petite does nothing on T-shirts, Deals or Houses, with no feedback.
   - S/d_trousers_p1__s0.png
10. **Budget ladder clash.** "Up to $3,000: Khaite $2,900", while the under-$2,500 list ranks The Row first at $1,850. The filter says "Under", the ladder says "Up to". S/d_handbags_p0__s2.png
11. **The phone header is heavy.**
    - It takes about 450px, about 550px with Larger text.
    - The active category chip is cut off ("Coa").
    - Deals is 18,900px tall with no verdict filter.
    - I/m_large_handbags.png, I/m_map_coats.png
12. **Compare rows do not line up**, and on phones the third column is off-screen. I/d_cmp3__s0.png, I/m_cmp3__s0.png

**Low**

- One idea has three names: "Before you buy", "Watch for" and "Caveat".
- Drawer field names vary between houses.
- Sources are raw URLs.
- Store names appear lowercase ("at bloomingdales") and duplicated.
- "Final sale" appears three times on one card.
- British spellings and "€3,000" sit in a US guide.
- "Most ballet flats" is used as a house name.
- The decorative circle on each pick card looks like an unlabelled radio button.
- The house dropdown is not in alphabetical order.
- "Thinner recent hides" appears 3 times in one drawer.
- The tees "Made in" cell is cut off ("Italy (FWRD,…").

## Looks good

- "Before you buy", "When it arrives: what to check" and the shortlist order plan are useful.
- Petite notes with real inseams are concrete.
- The deals grouping (Worth it / Fair / Skip) with resale %, and its honest coverage stats.
- The T-shirt fabric table is an honest call. The label notes are crisp.
- Accessibility basics are good: 18px base, 44px chips, visible focus outlines, aria-pressed toggles, a table fallback for the chart, and no page overflow at 390.
- Dark mode works. No em dashes anywhere. The Compare and Shortlist empty states read well.
