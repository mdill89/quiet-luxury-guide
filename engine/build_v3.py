"""Assemble site_v3/data.json for the tool from scored_v3.json, research_v3/*, the locked handbags and cashmere rankings,
guidance, vintage notes, tees fabric facts and benchmark lists. Run: python3 -I build_v3.py"""
import glob, json, os, re

B = os.path.dirname(os.path.abspath(__file__))
J = lambda *p: json.load(open(os.path.join(B, *p)))
OUT = os.path.join(B, "site_v3")
os.makedirs(OUT, exist_ok=True)

CATS = [  # id, name, group, priorities offered in Advise
    ("handbags", "Handbags", "Bags and knits"), ("handbags_under", "Bags under $2,500", "Bags and knits"), ("cashmere_knit", "Cashmere knits", "Bags and knits"),
    ("coats", "Coats", "Clothing"), ("trousers", "Tailored trousers", "Clothing"), ("denim", "Jeans", "Clothing"),
    ("dresses_day", "Day dresses", "Clothing"), ("dresses_evening", "Evening dresses", "Clothing"),
    ("tees_and_tops", "T-shirts", "Clothing"),
    ("heels", "Heels", "Shoes"), ("loafers", "Loafers", "Shoes"), ("ballet_flats", "Ballet flats", "Shoes"), ("boots", "Boots", "Shoes"),
]
SHOES = {"heels", "loafers", "ballet_flats", "boots"}
BASE = {"loafers": "flats_loafers", "ballet_flats": "flats_loafers"}
universe = J("review", "universe_draft.json")
old = {c["id"]: c for c in J("site", "data.json")["categories"]}
guid = J("research_v3", "guidance_handbags_cashmere.json")
scored = J("scored_v3.json")


def clip(s, n=420):
    if s is None:
        return None
    if isinstance(s, (list, dict)):
        s = "; ".join(f"{k}: {v}" for k, v in s.items()) if isinstance(s, dict) else "; ".join(map(str, s))
    s = re.sub(r"\s+", " ", str(s)).strip()
    if len(s) <= n:
        return s
    cut = s[:n]
    end = max(cut.rfind(". "), cut.rfind("; "))
    return cut[:end + 1].rstrip(";") if end > n * .45 else cut.rsplit(" ", 1)[0] + "…"  # end on a sentence where possible


def clean_name(n):
    n = re.sub(r"\s*\((?:[^()]*?(?:\d{4,}|_|also issued|Mytheresa|SKU|style)[^()]*)\)", "", n or "")
    n = re.sub(r"\s*\b[A-Z]{1,4}\d{4,}[A-Z0-9_]*\b", "", n)
    return re.sub(r"\s{2,}", " ", n).strip(" ,;")


SHOP = re.compile(r"net-a-porter|mytheresa|nordstrom|saksfifthavenue|bergdorfgoodman|neimanmarcus|modaoperandi|ssense|shopbop|revolve|farfetch|bloomingdales|fwrd|24s\\.com|selfridges|harrods|\\.com/(?:us|en-us|eng-us)|louisvuitton|chanel\\.com|hermes\\.com|loropiana|brunellocucinelli|therow|khaite|toteme|maxmara|burberry|celine|dior\\.com|prada\\.com|gucci\\.com|bottegaveneta|loewe|valentino|ysl\\.com|saintlaurent|manoloblahnik|gianvitorossi|christianlouboutin|jimmychoo|rogervivier|ferragamo|sarahflint|tods\\.com|aeyde|maison-alaia|miumiu|ralphlauren|theory\\.com|joseph-fashion|vince\\.com|frame-store|agolde|citizensofhumanity|shopredone|levi|leset|sunspel|jennikayne|lisayang|johnstonsofelgin|barrie|akris|carolinaherrera|oscardelarenta|emiliawickstead|erdem|moniquelhuillier|rmwilliams|paraboot|stuartweitzman|polene|valextra|launer|goyard|delvaux|metier|markcross|mansurgavriel|strathberry|fendi|balenciaga|chloe\\.com|ullajohnson|altuzarra|proenzaschouler|jilsander|victoriabeckham|stjohnknits|armani\\.com|naeemkhan|eliesaab|safiyaa|rolandmouret|giambattistavalli|repetto|jmweston|carmina|crockettandjones|church-footwear|trickers|grenson|thefryecompany|isabelmarant|paristexas|larroude|byfar|aquatalia|santoni|tomford|malone|casadei|schutz|aminamuaddi|lemondeberyl|porselli|gabrielahearst|studionicholson|me-and-em|reiss|thefrankieshop|giulivaheritage|agnona|harriswharflondon|cinziarocca|mackage|fleurette|acnestudios|stellamccartney|lady-white|wardrobe\\.nyc|bassike|lemaire|ninetypercent|hanro|jamesperse|eterne|mother denim|motherdenim|paige|rag-bone|apc|rrl|stillhere|moussy", re.I)
NOTSHOP = re.compile(r"purseforum|purseblog|reddit|whowhatwear|vogue|strategist|nymag|youtube|instagram|trustpilot|renttherunway|therealreal|fashionphile|rebag|vestiaire|lyst|permanentstyle|styleforum|substack|blog|wikipedia|google|baguseek|1stdibs|cnn|purewow|marieclaire|harpersbazaar|elle\\.com|instyle|townandcountry|sothebys|pursebop|forum|review", re.I)


def shop_url(*objs):
    for u in urls(*objs):
        if SHOP.search(u) and not NOTSHOP.search(u):
            return u
    return None


NAT = r"cashmere|wool|merino|silk|cotton|linen|leather|calf|lamb|kid|goat|suede|alpaca|camel|mohair|yak|vicu|hemp|nappa|caviar|cowhide|yearling|shearling|box|taurillon|clemence|togo|epsom|swift|nubuck|patent|pima|supima|cady|faille|chiffon|organza|crepe de chine|denim|vacchetta|veg"
SEMI = r"viscose|lyocell|modal|cupro|triacetate|acetate|rayon|tencel"
SYN = r"polyester|polyamide|nylon|elastane|spandex|polyurethane|acrylic|metallis|metalliz|pvc|coated|lurex|microsuede|synthetic"
OTHER = r"mesh|satin|fabric|canvas|rubber"


def fgroup(f):
    f = f.lower()
    return "syn" if re.search(SYN, f) else "semi" if re.search(SEMI, f) else "nat" if re.search(NAT, f) else "oth" if re.search(OTHER, f) else None


def fname(f):
    f = re.sub(r"\bdouble[- ]?faced?\b|-weave\b|-gauze\b|\b(virgin|baby|organic|extra[- ]fine|fine|pure|recycled|grained|smooth|brushed|double|face|shell|body|upper)\b", "", f.lower())
    f = re.sub(r"\s{2,}", " ", f).strip(" ,.()-")
    return f if len(f) <= 26 else f[:26].rsplit(" ", 1)[0]  # cut at a word, never mid-word


def fibres(mat):
    """Main material as [{f, p, g}] summing to ~100, from text like '90% virgin wool, 10% cashmere; lining ...'."""
    if not mat:
        return None
    first = re.split(r";|\blining\b|\bsole\b|\binsole\b|\btrim", mat, flags=re.I)[0]
    pairs = re.findall(r"(\d{1,3}(?:\.\d)?)\s?%\s*([A-Za-z\u00C0-\u017F\- ]{3,28})", first)
    out = []
    for pc, f in pairs:
        g = fgroup(f)
        if g:
            out.append({"f": fname(f) or f.strip(), "p": float(pc), "g": g})
    if not out:
        m = re.search(SYN + "|" + SEMI + "|" + OTHER + "|" + NAT, first, re.I)
        if m:
            out = [{"f": m.group(0).lower(), "p": 100.0, "g": fgroup(m.group(0))}]
    merged = {}
    for x in out:  # "79% organic cotton, 20% recycled cotton" is one fibre
        if x["f"] in merged:
            merged[x["f"]]["p"] += x["p"]
        else:
            merged[x["f"]] = dict(x)
    out = list(merged.values())
    tot = sum(x["p"] for x in out)
    if not out or tot < 50 or tot > 101:
        return None
    for x in out:
        x["p"] = round(x["p"] * 100 / tot, 1)
    return out


def part(mat, word):
    m = re.search(word + r"[^;]*", mat or "", re.I)
    if not m:
        return None
    t = m.group(0).lower()
    if word.startswith("lining") and re.search(r"unlined|no lining|not lined", t):
        return "no"
    if word.startswith("lining") and "rubber" in t and not re.search(r"leather|calf|lamb|suede|textile|cotton|silk", t):
        return None  # a sole material copied into the lining field
    return "leather" if re.search(r"leather|calf|kid|lamb|goat|suede|nappa|cowhide", t) else "rubber" if "rubber" in t else "cupro or viscose" if re.search(SEMI, t) and not re.search(r"polyester|polyamide|nylon", t) else "synthetic" if re.search(SYN, t) else "fabric" if re.search(r"cotton|textile|canvas|fabric|silk|linen|microsuede", t) else None


def label(k):
    k = k.replace("_", " ").strip()
    fix = {"cobbler rubber sole": "rubber half-sole", "heel height mm": "heel height (mm)", "toe box room": "toe box",
           "where to try": "where to try in the US", "weight or warmth": "weight and warmth"}
    k = fix.get(k, k)
    return k[:1].upper() + k[1:]


def guidance(g):
    out = []
    for k, v in (g or {}).items():
        if v in (None, "", [], {}) or k in ("sources",):
            continue
        out.append([label(k), clip(v, 300)])
    return out


def urls(*objs):
    seen = []
    for o in objs:
        for u in re.findall(r"https?://[^\s\"'<>)\]]+", json.dumps(o or "")):
            u = u.rstrip(".,;")
            if u not in seen:
                seen.append(u)
    return seen[:12]


def research_records(cat):
    recs = {}
    for f in sorted(glob.glob(os.path.join(B, "research_v3", cat + "*.json"))):
        try:
            d = json.load(open(f))
        except Exception:
            continue
        for b in d.get("brands", []):
            recs[b["brand"]] = b
    return recs


def vintage_for(cat):
    p = os.path.join(B, "research", "vintage", cat + ".json")
    out = {}
    if os.path.exists(p):
        for b in json.load(open(p)).get("brands", []):
            eras = b.get("best_eras") or []
            if b.get("market") in ("meaningful", "some", "preowned", "vintage_and_preowned") and eras:
                out[b["brand"]] = {"era": clip(eras[0].get("era"), 140), "why": clip(eras[0].get("why"), 260)}
    return out


def ev_level(r):
    if r["status"] == "reputation":
        return "reputation"
    w = r.get("w") or 0
    return "documented" if w >= .33 else "some"


def piece_type(cat, name):
    n = (name or "").lower()
    if cat == "flats_loafers":
        return "Loafers" if re.search(r"loafer|mule|slide|oran|gommino|180|1953|jordaan|horsebit|penny|moccasin|walk", n) else "Ballet flats"
    return None


def v3_rows(cat):
    recs = research_records(BASE.get(cat, cat))
    vin = vintage_for(BASE.get(cat, cat))
    rows = []
    for r in scored.get(cat, []):
        if r.get("overall") is None:
            continue
        rec = recs.get(r["brand"], {})
        rp = {p.get("name"): p for p in rec.get("pieces", [])}
        pieces = []
        for x in r["pieces"]:
            p = rp.get(x["name"], {})
            spec = p.get("spec_sheet") or {}
            if isinstance(spec, str):
                spec = {"composition": spec}
            crit = [[k, (v or {}).get("score") if isinstance(v, dict) else v, clip((v or {}).get("evidence") if isinstance(v, dict) else None, 260)]
                    for k, v in (p.get("criteria") or {}).items()]
            pieces.append({"n": clean_name(x["name"]), "q": x["q"], "p": round(x["price"]) if x["price"] else None, "url": shop_url(p.get("price_source"), p.get("sources"), p.get("spec_sheet")), "conv": x.get("price_converted"), "why": clip(p.get("why_core"), 220),
                           "mat": clip(spec.get("composition") or spec.get("upper") or spec.get("fiber"), 200),
                           "made": clip(spec.get("made_in"), 80), "fib": fibres(spec.get("composition") or spec.get("upper") or spec.get("fiber")),
                           "lin": part(json.dumps(spec), "lining"), "sole": part(json.dumps(spec), "sole"), "cons": clip(spec.get("construction"), 200),
                           "g": guidance(p.get("guidance")), "crit": crit, "scored": x["q"] is not None,
                           "heel": x.get("heel_mm"), "hb": x.get("band"), "type": piece_type(cat, x["name"])})
        pieces.sort(key=lambda p: -(p["q"] if p["q"] is not None else -1))
        des = rec.get("desirability") or {}
        rows.append({"b": r["brand"], "score": r["overall"], "q": r["q"], "des": r["des"], "ev": ev_level(r), "tier": r.get("tier"),
                     "price": r["price"], "pmin": r["price_min"], "pmax": r["price_max"], "value": r.get("value"),
                     "resale": des.get("resale_pct") if isinstance(des.get("resale_pct"), (int, float)) else None,
                     "note": clip(rec.get("brand_quality_note"), 360), "watch": clip(rec.get("red_team"), 360),
                     "good": clip(rec.get("positive_evidence"), 300), "vintage": vin.get(r["brand"]),
                     "pieces": pieces, "src": urls(rec.get("pieces"))})
    return rows


def locked_rows(cat):
    """Handbags and cashmere: rankings and method stay as they are (user: 'that handbag list looks perfect'), minus benchmarks."""
    g = guid.get(cat, {})
    rows = []
    for o in old[cat]["rows"]:
        if universe.get(o["brand"]) == "benchmark":
            continue
        gd = g.get(o["brand"], {})
        v = o.get("vintage") or {}
        rows.append({"b": o["brand"], "score": None, "q": o["q"], "des": o["des"], "ev": {"high": "documented", "medium": "documented"}.get(o.get("conf"), "some"),
                     "tier": None, "price": o["price"], "pmin": o["price"], "pmax": o["price"], "value": None, "resale": o.get("resale"),
                     "note": clip(o.get("note") or o.get("notes"), 360), "watch": clip(o.get("red"), 360), "good": None,
                     "vintage": {"era": clip(v.get("era"), 140), "why": clip(v.get("reason"), 260)} if v.get("era") else None,
                     "pieces": [{"n": clean_name(o["item"]), "q": o["q"], "url": shop_url(o.get("psrc"), gd.get("sources"), [c.get("src") for c in (o.get("crit") or [])]), "p": o["price"], "conv": False, "why": clip(o.get("notes"), 220), "mat": clip(o.get("comp"), 200),
                                 "made": clip(o.get("made"), 80), "fib": fibres(o.get("comp")), "lin": part(o.get("comp"), "lining|interior"), "sole": None, "cons": clip(o.get("cons"), 200), "g": guidance(gd),
                                 "crit": [[c.get("k"), c.get("s"), clip(c.get("ev"), 260)] for c in (o.get("crit") or [])], "scored": True,
                                 "heel": None, "hb": None, "type": None}],
                     "src": urls(o.get("psrc"), gd.get("sources"))})
    # overall from the locked scored.json
    sc = {r["brand"]: r for r in J("scored.json")[cat]}
    for r in rows:
        s = sc.get(r["b"], {})
        r["score"], r["value"] = s.get("overall"), s.get("value")
    if cat == "handbags":
        # Selection bias (user 08:48): Hermès's scored bag is the Picotin because Birkin and Kelly are not on open sale,
        # so its "typical price" understated the house. Show the icon price beside the walk-in price.
        for r in rows:
            if r["b"] == "Hermès":
                r["icon"] = {"n": "Birkin 25 in Togo", "p": 13500, "note": "Birkin 25 $13,500 and Kelly 28 $14,400 at US retail after the January 2026 increase. Neither is on open sale: boutiques offer them to established clients, so the Picotin is the Hermès bag you can walk in and buy.",
                             "src": "https://www.sothebys.com/en/articles/higher-hermes-bag-prices-in-2026-what-you-need-to-know"}
            if r["b"] == "Chanel":
                # user 09:02: compare Chanel on the Mini flap (same design and leather, closer in size and price to the
                # Picotin and Lady Dior). US price $6,200 after the 22 Sept 2026 increase (PurseBop). Scores carried over
                # from the Classic 11.12, which is the same construction; the Medium stays listed at $11,700.
                flap = dict(r["pieces"][0])
                flap["p"] = 11700
                mini = dict(flap, n="Mini Classic Flap (same design and leather as the 11.12)", p=6200,
                            why="The Classic Flap in its smallest regular size: the same quilted leather, CC turn-lock and chain. Scored on the Classic 11.12 evidence, which shares its construction.")
                r["pieces"] = [mini, flap] + r["pieces"][1:]
                r["price"] = r["pmin"] = 6200
                r["pmax"] = 11700
    return [r for r in rows if r["score"] is not None]


def tees_table():
    ff = J("research_v3", "tees_fabric_facts.json")
    rows = []
    recs = research_records("tees_and_tops")
    sc = {r["brand"]: r for r in scored.get("tees_and_tops", [])}
    for b, pieces in ff.items():
        rec = recs.get(b, {})
        for name, f in (pieces or {}).items():
            if not isinstance(f, dict):
                continue
            price = None
            for p in rec.get("pieces", []):
                if p.get("name") and (p["name"][:12].lower() in name.lower() or name[:12].lower() in p["name"].lower()):
                    price = p.get("price_usd")
            rows.append({"b": b, "n": name, "p": price, "gsm": clip(f.get("gsm"), 60), "yarn": clip(f.get("yarn"), 80),
                         "fiber": clip(f.get("fiber"), 90), "made": clip(f.get("made_in"), 50), "opac": clip(f.get("opacity_white"), 140),
                         "wash": clip(f.get("wash"), 140), "ranked": (sc.get(b) or {}).get("status") == "ranked"})
    return rows


def benchmarks(cat):
    names = [o["brand"] for o in old.get(BASE.get(cat, cat), {}).get("rows", []) if universe.get(o["brand"]) == "benchmark"]
    return sorted(set(names))


cats = []
for cid, name, group in CATS:
    if cid == "handbags":  # user 08:33: keep the previous handbag ranking; v3 pieces are shown as extra pieces only
        rows = locked_rows(cid)
        extra = {r["b"]: r["pieces"] for r in v3_rows(cid)}
        for r in rows:
            have = {p["n"].lower() for p in r["pieces"]}
            r["pieces"] += [p for p in extra.get(r["b"], []) if p["n"].lower() not in have and not any(p["n"].lower()[:14] in h for h in have)]
    else:
        rows = v3_rows(cid)
    rows.sort(key=lambda r: -(r["score"] or 0))
    for i, r in enumerate(rows, 1):
        r["rank"] = i
    c = {"id": cid, "name": name, "group": group, "shoe": cid in SHOES, "rows": rows, "bench": benchmarks(cid)}
    if cid != "tees_and_tops":
        _sv = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "scored_v3.json"))).get(cid, [])
        c["unrated"] = sorted(r["brand"] for r in _sv if r.get("status") == "not_enough_evidence" and r["brand"] not in {x["b"] for x in rows})
    if cid == "tees_and_tops":
        c["table"] = tees_table()
    cats.append(c)
    print(f"{cid:16} {len(rows):3} rows  top: {', '.join(r['b'] for r in rows[:6])}")

# Price audit (user 09:03): remove prices that are not current full retail.
BAD_PRICE = {("boots", "Gianvito Rossi", "Glen"): "a markdown, not full price", ("dresses_evening", "Chanel", "Long silk dress"): "a 2008 archive price"}
for c in cats:
    for r in c["rows"]:
        for (cid, b, pn), why in BAD_PRICE.items():
            if c["id"] == cid and r["b"] == b:
                for p in r["pieces"]:
                    if p["n"].startswith(pn):
                        p["p"] = None
                ps = sorted(p["p"] for p in r["pieces"] if p.get("p"))
                r["price"] = ps[len(ps) // 2] if ps else None
                r["pmin"], r["pmax"] = (ps[0], ps[-1]) if ps else (None, None)
# Price refresh from the latest deals check: full-price items whose list price moved (not markdowns, not other sizes).
upd = 0
for f in sorted(glob.glob(os.path.join(B, "research_v3", "deals_check_*.json"))):
    try:
        dc = json.load(open(f))
    except Exception:
        continue
    for it in dc.get("items", []):
        cp = it.get("current_price_usd")
        if it.get("status") != "ok" or not cp or it.get("on_sale") or it.get("was_price_usd") or re.search(r"different|size|grace 18|category|search", str(it.get("note") or ""), re.I):
            continue
        for c in cats:
            if c["id"] != it.get("cat"):
                continue
            for r in c["rows"]:
                if r["b"] == it.get("b") and r["pieces"] and r["pieces"][0].get("url") == it.get("url") and r["pieces"][0].get("p") and abs(cp - r["pieces"][0]["p"]) / r["pieces"][0]["p"] > .03:
                    r["pieces"][0]["p"] = round(cp)
                    r["pieces"][0]["price_checked"] = dc.get("checked")
                    upd += 1
print("price refresh:", upd, "headline prices updated from the latest check")
pp = os.path.join(OUT, "plain2.json") if os.path.exists(os.path.join(OUT, "plain2.json")) else os.path.join(OUT, "plain.json")
plain = json.load(open(pp)) if os.path.exists(pp) else {}
for c in cats:
    for r in c["rows"]:
        x = (plain.get(c["id"]) or {}).get(r["b"]) or (plain.get(BASE.get(c["id"], "")) or {}).get(r["b"]) or {}
        r["plain"], r["pwatch"], r["sale"], r["fit"] = x.get("summary"), x.get("watch"), x.get("sale"), x.get("fit")
missing = [(c["id"], r["b"]) for c in cats if not c.get("table") for r in c["rows"] if not r.get("plain")]
print("COMPLETENESS: rows without copy:", len(missing), missing[:10])
json.dump({"generated": "2026-12-01", "categories": cats}, open(os.path.join(OUT, "data.json"), "w"), ensure_ascii=False, separators=(",", ":"))
print("bytes", os.path.getsize(os.path.join(OUT, "data.json")))


# Petite lens (read-only add-on; never changes rank)
import subprocess as _sp, sys as _sys
_sp.run([_sys.executable, "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_post.py")], check=True)
_sp.run([_sys.executable, "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_petite.py")], check=False)
_sp.run([_sys.executable, "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_ranks.py")], check=True)
