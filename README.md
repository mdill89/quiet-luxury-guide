# Quiet Luxury Buying Guide

A guide to designer womenswear that ranks houses on how well each piece is made and how admired the house is, with prices, deals and a petite fit mode.

Live site: https://mdill89.github.io/quiet-luxury-guide/

## What is in this repo

```
index.html, data.json, deals.json, links.json, deals_log.json   the website (GitHub Pages serves these)
engine/                                                         everything that produces data.json
  rubric_v3.md            the scoring method: criteria, weights, evidence rules (start here)
  rubric.md               the earlier method it builds on (composition gates, review mining)
  research_v3/            the research, one JSON file per category batch, every score with its sources
  review/                 expert reputation tiers, audit and user-test reports
  research/vintage/       resale and vintage evidence
  pipeline_v3.py          scores every piece and rolls it up to a house ranking  -> scored_v3.json
  build_v3.py             turns scores and research into the site's data          -> site_v3/data.json
  build_post.py           tidies copy, unifies prices, applies fixes and link checks (run by build_v3)
  build_petite.py         petite fit data for every piece (run by build_v3)
  build_ranks.py          re-runs the ranking 300 times with noise to find close calls (run by build_v3)
  build_deals.py          turns price checks into deals.json
  site_v3/tools/deals_tool.py   the standalone deals builder the twice-weekly check uses
  site_v3/index.html      working copy of the page
```

## Rebuild the rankings

Python 3 only, no packages to install.

```
cd engine
python3 pipeline_v3.py     # scores and ranks every category
python3 build_v3.py        # writes site_v3/data.json (also runs build_post, build_petite, build_ranks)
python3 build_deals.py     # writes site_v3/deals.json
cp site_v3/data.json site_v3/deals.json site_v3/index.html ..
```

Then commit and push; the site updates within a minute or two.

## How the ranking works, in short

- Each house is judged on two or three of its core pieces per category, never on its name.
- Quality ("how well made") scores fibre or leather, construction, fit or comfort, durability and finishing, with weights per category (pipeline_v3.py `W`). A score only counts when it is backed by a spec sheet, owner reviews, editor wear tests or resale evidence; thin evidence is pulled toward the expert reputation tier.
- Desirability ("how admired") blends resale value, demand, insider opinion, full-price selling, staying power and how quiet the branding is (`DES_W`).
- The overall score mixes the two with a per-category weight (`DESIRE_W`): make counts most in clothing, admiration counts most in handbags.
- Value is quality minus 0.75 points per tenfold price, using the typical price of the pieces judged.
- Handbags keep an earlier locked ranking (review/scored_locked_handbags.json).

## Common changes

- **Add a house or a piece:** add a file `engine/research_v3/<category>_add_<house>.json` in the same format as the other research files, then rebuild. New pieces merge into an existing house.
- **Change a weight:** edit `W`, `DES_W` or `DESIRE_W` in pipeline_v3.py and rebuild.
- **Fix a price, fact or lining:** add it to `engine/research_v3/fix_corrections.json` and rebuild.
- **Change the page:** edit `engine/site_v3/index.html`, copy it to the repo root.

## Deals

A scheduled check re-reads prices and links twice a week in sale season and updates deals.json, links.json and deals_log.json here. deals_log.json keeps every check by date, including whether small sizes are still in stock.
