# Adding a house to an existing category (women's quiet-luxury buying guide)

Read /home/claude/w/rubric_v3.md first (the scoring rubric, including its dated revisions). Then read the example entry for your category in /home/claude/w/research_v3/example_<category>.json. Your output must have exactly the same structure, field names and score scales as that example: brand, pieces (2 to 3 core pieces, each with name, why_core, price_usd, price_source, spec_sheet, criteria with score/basis/evidence/sources per criterion, review_sample, guidance, sources, evidenced_weight_pct, quality_score_0_5, evidence_flag, rankable), brand_quality_note, desirability, red_team, positive_evidence, confidence, status.

Key rubric points (the rubric wins if anything here differs):
- Score the women's pieces a buyer would actually choose (core, permanent or long-running styles), current US full price in USD from the brand or a major US retailer.
- Brand copy alone caps a criterion at 3.5. Owner and editor wear reports, expert teardowns and retailer fit data lift it. Complaints count as rates, only against the piece they concern.
- Record raw scores; do not apply sample-size shrinkage yourself (the pipeline does it). Mill or tannery disclosure never moves a score. A mostly synthetic main fabric caps the fabric score at 3. Men's wear tests do not count for women's fit or comfort.
- No evidence = null, not a guess. Say what you searched.
- guidance: fit_notes, care, weight_or_warmth, alteration, repair, where_to_try (US), returns, caveat, as in the example.
- desirability: fill resale_pct (The RealReal or Vestiaire, asking vs retail, say how many listings), resale_score, fullprice_score, staying_power, since_year, taste_score, tackiness_penalty with evidence and sources, like the example. demand_score and insider_score for coats, trousers and ballet flats are measured separately (below), so leave them null there; for cashmere_knit fill them as the example does.

Category desirability (coats, trousers, ballet flats only): open the category's list file and use ONLY the dated lists already used there:
- coats and trousers: /home/claude/w/research_v3/apparel_desirability_cat_1.json (keys "coats", "trousers"), field lists_used.
- ballet flats: /home/claude/w/research_v3/shoe_desirability_cat.json, key "flats_loafers", field lists_used.
For each list, WebFetch it and record whether your house is named for a women's piece in that category. Then write, in the same format as the existing brand entries in that file: demand_cat = 1 + 12 x (lists naming / lists used), capped at 10, plus 1 per Lyst hottest-product entry if the file's lyst_quarters show one; insider_cat on the same 0 to 10 scale the existing entries use (read three existing entries and their notes to calibrate); lists_naming, lists_naming_ids, icons, note, sources. Do not invent list hits.

Rules: hard WebSearch cap given in your task (WebFetch not capped, but be efficient). Never bypass a CAPTCHA, bot check or access-denied page; never sign in; never buy. Paraphrase; no quote over 10 words. No em dashes. Do not set or guess a reputation tier: that is judged separately.

Output: write each category to its own file, path given in your task, as {"category": "<cat>", "checked_date": "2026-12-01", "brands": [<entry>]}. Write category desirability to the path given, as {"<cat>": {"<brand>": {...}}}. Save as you go. Finish with a short summary: pieces chosen and prices, the strongest and weakest evidence, anything surprising.
