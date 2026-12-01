"""Standalone deals builder for the weekly scheduled check. No dependencies beyond Python 3.
Usage: python3 -I deals_tool.py deals_targets.json checks_dir out_deals.json [deals_log.json]
The optional log keeps every check, by date, so markdown timing and small-size stock can be modelled later.
Items may carry "small_sizes": in-stock sizes at or below US 2 / EU 36, as listed on the page.
checks_dir holds check files written during the run:
  single store:  {"checked": "YYYY-MM-DD", "items": [{cat, b, n, url, status, current_price_usd, was_price_usd, on_sale, final_sale, note, store}]}
  multi store:   {"checked": "YYYY-MM-DD", "items": [{cat, b, n, stores: [{store, url, status, current_price_usd, was_price_usd, on_sale, final_sale, note}]}]}
Verdict rules (same as the guide): a markdown counts only with a crossed-out price on the page.
  Worth it: top half of its category, natural main fabric, returnable.
  Only if you know your size: same, but final sale or store credit only.
  Skip: mostly synthetic or viscose main fabric, or bottom third of its category.
  Fair: everything else."""
import glob, json, os, re, sys

targets_path, checks_dir, out_path = sys.argv[1:4]
log_path = sys.argv[4] if len(sys.argv) > 4 else None
T = {(t["cat"], t["b"]): t for t in json.load(open(targets_path))["targets"]}
items = []
for f in sorted(glob.glob(os.path.join(checks_dir, "*.json"))):
    try:
        d = json.load(open(f))
    except Exception as e:
        print("skip", f, e)
        continue
    for it in d.get("items", []):
        if "stores" in it:
            for st in it["stores"]:
                items.append(dict(st, cat=it.get("cat"), b=it.get("b"), n=it.get("n"), checked=d.get("checked")))
        else:
            items.append(dict(it, checked=d.get("checked")))

STORES = {"net-a-porter": "Net-a-Porter", "mytheresa": "Mytheresa", "saks": "Saks", "saksfifthavenue": "Saks", "nordstrom": "Nordstrom",
          "bloomingdales": "Bloomingdale's", "modaoperandi": "Moda Operandi", "shopbop": "Shopbop", "farfetch": "Farfetch", "ssense": "SSENSE",
          "therow": "The Row", "theoutnet": "The Outnet", "fwrd": "FWRD", "revolve": "Revolve", "bergdorfgoodman": "Bergdorf Goodman"}


def store_name(store, url):
    """A readable store name: from the check, or from the link when the check left it blank."""
    s = (store or "").lower()
    if not s:
        m = re.findall(r"https?://(?:www\.|us\.|en\.)?([^/]+)", url or "")
        s = m[0] if m else ""
    key = re.sub(r"\.(com|co\.uk|net|fr|it)$", "", s.split("/")[0]).replace("www.", "")
    return STORES.get(key) or STORES.get(key.split(".")[0])  # None: the house's own site, named by the caller


def tidy(note):
    """Keep shopper-useful notes; drop how-the-check-went notes."""
    parts = [p.strip() for p in re.split(r";", str(note or "")) if p.strip() and not re.search(r"bot|browser|fetch|blocked|captcha|search|agent", p, re.I)]
    return "; ".join(parts) or None


def not_a_real_markdown(cat, note):
    """Outlet 'comparable value' prices and a different denim wash are not markdowns on the ranked piece."""
    t = str(note or "")
    if re.search(r"comparable value|\boutlet\b|\brack\b", t, re.I):
        return True
    return cat == "denim" and bool(re.search(r"\bwash\b", t, re.I))

status = {}
for it in items:
    status[it.get("status") or "unknown"] = status.get(it.get("status") or "unknown", 0) + 1


def host(u):
    m = re.findall(r"https?://(?:www\.|us\.)?([^/]+)", u or "")
    return m[0] if m else ""


cand = []
for it in items:
    t = T.get((it.get("cat"), it.get("b")))
    now, full = it.get("current_price_usd"), it.get("was_price_usd")
    if not t or it.get("status") != "ok" or not now or not full or not it.get("on_sale") or now >= full * .97 or not_a_real_markdown(it.get("cat"), it.get("note")):
        continue
    pct = 1 - (t["rank"] - 1) / max(1, t["of"] - 1)
    credit = bool(re.search(r"credit|exchange only|no refund|not eligible for a refund", str(it.get("note") or ""), re.I))
    final = it.get("final_sale") is True or credit
    nat = t.get("natural")
    if t.get("table"):
        v, why = "Fair", "T-shirts are compared on fabric, not ranked; see the fabric table." + (" Final sale." if final else "")
    elif pct >= .5 and nat is not False and not final:
        v, why = "Worth it", f"Ranked {t['rank']} of {t['of']} in {t['cn'].lower()}" + (", and returnable." if it.get("final_sale") is False else "; return terms not confirmed, so check before buying.")
    elif pct >= .5 and nat is not False:
        v, why = "Only if you know your size", f"Ranked {t['rank']} of {t['of']}, but this markdown is final sale."
    elif nat is False or pct < .33:
        v = "Skip"
        why = "The main fabric is mostly synthetic or viscose." if nat is False else f"Ranked {t['rank']} of {t['of']}: most houses in this category make it better."
        why += " Final sale." if final else ""
    else:
        v, why = "Fair", f"Ranked {t['rank']} of {t['of']}; a reasonable buy at this price, not a standout."
    if t.get("resale"):
        why += f" Resells for about {round(t['resale'])}% of retail."
    cand.append({"cat": t["cat"], "cn": t["cn"], "b": t["b"], "n": it.get("n") or t["n"], "url": it.get("url"), "store": store_name(it.get("store"), it.get("url")) or f"{t['b']} site",
                 "full": round(full), "now": round(now), "off": round((1 - now / full) * 100), "final": final, "verdict": v, "why": why,
                 "note": tidy(it.get("note")), "checked": it.get("checked")})

best = {}
for c in cand:
    k = (c["cat"], c["b"])
    if k not in best or c["now"] < best[k]["now"] or (c["now"] == best[k]["now"] and not c["final"] and best[k]["final"]):
        best[k] = c
deals = list(best.values())
for dd in deals:
    seen, alt = set(), []
    for it in sorted([i for i in items if (i.get("cat"), i.get("b")) == (dd["cat"], dd["b"]) and i.get("status") == "ok" and i.get("current_price_usd")], key=lambda i: i["current_price_usd"]):
        st = store_name(it.get("store"), it.get("url")) or f"{dd['b']} site"
        if it.get("url") != dd["url"] and st not in seen:
            seen.add(st)
            alt.append({"store": st, "price": round(it["current_price_usd"]), "sale": bool(it.get("on_sale") and it.get("was_price_usd")), "final": it.get("final_sale") is True, "url": it.get("url")})
    dd["elsewhere"] = alt[:5]
order = {"Worth it": 0, "Only if you know your size": 1, "Fair": 2, "Skip": 3}
deals.sort(key=lambda d: (order[d["verdict"]], -d["off"]))
out = {"checked": max([i.get("checked") or "" for i in items] or [""]), "pieces_checked": len({(i.get('cat'), i.get('b')) for i in items}), "store_pages": len(items), "status": status, "deals": deals}
json.dump(out, open(out_path, "w"), ensure_ascii=False, indent=1)
print(status, len(deals), "markdowns;", {k: sum(1 for d in deals if d["verdict"] == k) for k in order})


# Dated history (data science review, Dec 1): one entry per check date; a re-run on the same date replaces it.
if log_path:
    try:
        L = json.load(open(log_path))
    except Exception:
        L = {"about": "Every deals check, by date. One row per store page.", "checks": []}
    day = max([i.get("checked") or "" for i in items] or [""])
    rows = [{"cat": i.get("cat"), "b": i.get("b"), "store": i.get("store"), "url": i.get("url"), "status": i.get("status"),
             "price": i.get("current_price_usd"), "was": i.get("was_price_usd"), "sale": bool(i.get("on_sale")),
             "final": i.get("final_sale") is True, "small_sizes": i.get("small_sizes")} for i in items]
    L["checks"] = [c for c in L["checks"] if c.get("date") != day] + [{"date": day, "rows": rows}]
    L["checks"].sort(key=lambda c: c["date"])
    json.dump(L, open(log_path, "w"), ensure_ascii=False, separators=(",", ":"))
    print("log:", len(L["checks"]), "checks")
