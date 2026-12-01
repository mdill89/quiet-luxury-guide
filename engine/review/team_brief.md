# Review team brief: Quiet Luxury Buying Guide

The product: a web app for fashion-obsessed women of all ages that ranks designer houses by how well their core pieces are made and how admired they are, with shopping help, a deals tab, a petite-fit switch (about 5'0"), a "Made vs. admired" chart, house pages, label notes and a methodology page.

Where it is:
- App files: /home/claude/w/site_v3/index.html (all code), /home/claude/w/site_v3/data.json (all rankings and copy), /home/claude/w/site_v3/deals.json (markdowns).
- Method: /home/claude/w/rubric_v3.md (scoring rubric), /home/claude/w/pipeline_v3.py (scoring), /home/claude/w/build_v3.py (site data).
- Live local copy: http://localhost:8765/ . If it does not respond, start it: `cd /home/claude/w/site_v3 && nohup python3 -m http.server 8765 >/dev/null 2>&1 &`.
- To see and use it, write small Playwright scripts (Python, `from playwright.async_api import async_playwright`, `p.chromium.launch(executable_path="/usr/bin/google-chrome")`), take screenshots, and look at them with the Read tool. Desktop 1280 wide and phone 390 wide. Views are reachable by hash: #edit, #deals, #map, #houses, #labels, #method, or a category id (#handbags, #coats, #cashmere_knit, #trousers, #denim, #dresses_day, #dresses_evening, #tees_and_tops, #heels, #loafers, #ballet_flats, #boots). The "Petite fit" button has id "pet". Fonts from Google may fail to load in this sandbox; ignore font fallback.

Rules: read only. Do not edit any file except your own report. Do not publish anything. Never bypass a CAPTCHA or bot page, never sign in, never buy. No em dashes in your report. Be specific: name the category, house, piece, view and what you saw, and say how sure you are. Separate "looks off" (with severity: high, medium, low) from "looks good". Keep the report under 900 words, most important first.
