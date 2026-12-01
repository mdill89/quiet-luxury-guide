"""Turn price checks (research_v3/deals_check_*.json) into site_v3/deals.json with a worth-it verdict per markdown.
Run after build_v3.py:  python3 -I build_deals.py"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_post import clean_text, LINKS

B = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(B, "site_v3", "data.json")))
rows = {(c["id"], r["b"]): (c, r) for c in data["categories"] for r in c["rows"]}

items = []
for f in sorted(glob.glob(os.path.join(B, "research_v3", "deals_check_*.json"))):
    try:
        d = json.load(open(f))
    except Exception as e:
        print("skip", f, e)
        continue
    checked = d.get("checked")
    for it in d.get("items", []):
        it["checked"] = checked
        items.append(it)

# Multi-store checks: one row per store listing, tagged with the store.
for f in sorted(glob.glob(os.path.join(B, "research_v3", "multistore_check_*.json"))):
    try:
        d = json.load(open(f))
    except Exception as e:
        print("skip", f, e)
        continue
    for it in d.get("items", []):
        for st in it.get("stores", []):
            items.append({"cat": it.get("cat"), "b": it.get("b"), "n": it.get("n"), "list_price": it.get("list_price"), "url": st.get("url"),
                          "status": st.get("status"), "current_price_usd": st.get("current_price_usd"), "was_price_usd": st.get("was_price_usd"),
                          "on_sale": st.get("on_sale"), "final_sale": st.get("final_sale"), "note": st.get("note"), "store": st.get("store"),
                          "checked": d.get("checked"), "multi": True})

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


def not_a_real_markdown(cat, note):
    """Outlet 'comparable value' prices and a different denim wash are not markdowns on the ranked piece."""
    t = str(note or "")
    if re.search(r"comparable value|\boutlet\b|\brack\b", t, re.I):
        return True
    return cat == "denim" and bool(re.search(r"\bwash\b", t, re.I))

status = {}
for it in items:
    status[it.get("status") or "unknown"] = status.get(it.get("status") or "unknown", 0) + 1


def natural(r):
    f = (r["pieces"][0].get("fib") or [])
    if not f:
        return None
    return not any(x["g"] == "syn" and x["p"] >= 5 for x in f) and sum(x["p"] for x in f if x["g"] == "semi") < 40


deals = []
for it in items:
    if it.get("status") != "ok" or not it.get("current_price_usd"):
        continue
    full = it.get("was_price_usd")  # a markdown counts only with a struck-through price on the page
    now = it["current_price_usd"]
    if not full or not it.get("on_sale") or now >= full * 0.97 or not_a_real_markdown(it.get("cat"), it.get("note")):
        continue
    lk = LINKS.get(it.get("url")) or {}
    if lk.get("status") in ("dead", "not_product", "wrong_product", "sold_out", "non_us"):
        if lk.get("replacement") and lk.get("replacement_status") in (None, "ok"):
            it["url"] = lk["replacement"]
        else:
            continue  # the sale page is gone
    key = (it["cat"], it["b"])
    if key not in rows:
        continue
    c, r = rows[key]
    n = len(c["rows"])
    pct = 1 - (r["rank"] - 1) / max(1, n - 1)
    nat = natural(r)
    final = it.get("final_sale") is True
    credit_only = bool(re.search(r"credit|exchange only|no refund|not eligible for a refund", str(it.get("note") or ""), re.I))
    final = final or credit_only
    off = round((1 - now / full) * 100)
    why = []
    if c.get("table"):
        v = "Fair"
        why.append("T-shirts are compared on fabric, not ranked; see the fabric table." + (" Final sale." if final else ""))
    elif pct >= .5 and nat is not False and not final:
        v = "Worth it"
        why.append(f"Ranked {r['rank']} of {n} in {c['name'].lower()}" + (", and returnable." if it.get("final_sale") is False else "; return terms not confirmed, so check before buying."))
    elif pct >= .5 and nat is not False and final:
        v = "Only if you know your size"
        why.append(f"Ranked {r['rank']} of {n}, but this markdown is final sale.")
    elif nat is False or pct < .33:
        v = "Skip"
        why.append("The main fabric is mostly synthetic or viscose." if nat is False else f"Ranked {r['rank']} of {n}: most houses in this category make it better.")
        if final:
            why.append("Final sale.")
    else:
        v = "Fair"
        why.append(f"Ranked {r['rank']} of {n}; a reasonable buy at this price, not a standout.")
    if r.get("resale"):
        why.append(f"Resells for about {round(r['resale'])}% of retail.")
    deals.append({"cat": c["id"], "cn": c["name"], "b": r["b"], "n": it.get("n"), "url": it.get("url"), "full": round(full), "now": round(now),
                  "off": off, "final": final, "credit_only": credit_only and it.get("final_sale") is not True, "verdict": v, "why": " ".join(why), "note": clean_text(it.get("note")), "checked": it.get("checked"), "store": store_name(it.get("store"), it.get("url")) or f"{r['b']} site"})

best = {}
for dd in deals:
    k = (dd["cat"], dd["b"])
    if k not in best or dd["now"] < best[k]["now"] or (dd["now"] == best[k]["now"] and not dd["final"] and best[k]["final"]):
        best[k] = dd
others = {}
for it in items:
    if it.get("status") == "ok" and it.get("current_price_usd"):
        others.setdefault((it["cat"], it["b"]), []).append({"store": store_name(it.get("store"), it.get("url")) or f"{it['b']} site",
                                                          "price": round(it["current_price_usd"]), "sale": bool(it.get("on_sale") and it.get("was_price_usd")), "final": it.get("final_sale") is True, "url": it.get("url")})
deals = list(best.values())
for dd in deals:
    seen, alt = set(), []
    for o in sorted(others.get((dd["cat"], dd["b"]), []), key=lambda o: o["price"]):
        if o["url"] != dd["url"] and o["store"] not in seen:
            seen.add(o["store"]); alt.append(o)
    dd["elsewhere"] = alt[:5]
order = {"Worth it": 0, "Only if you know your size": 1, "Fair": 2, "Skip": 3}
deals.sort(key=lambda d: (order[d["verdict"]], -d["off"]))
out = {"checked": max([i.get("checked") or "" for i in items] or [""]), "pieces_checked": len({(i.get("cat"), i.get("b")) for i in items}), "store_pages": len(items), "status": status, "deals": deals}
json.dump(out, open(os.path.join(B, "site_v3", "deals.json"), "w"), ensure_ascii=False, indent=1)
print(status, len(deals), "markdowns;", {k: sum(1 for d in deals if d["verdict"] == k) for k in order})
