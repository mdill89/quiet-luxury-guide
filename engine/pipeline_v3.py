"""Rebuild scoring (rubric_v3.md). Reads research_v3/<category>*.json, scores pieces, rolls up to brands.

Usage: python3 -I pipeline_v3.py            -> writes scored_v3.json and prints a summary
Blind pass (optional): blind_v3/<category>.json with {"brands":[{"brand","pieces":[{"name","criteria":{k:{"score"}}}]}]}
"""
import glob, json, math, os, re

BASE = os.path.dirname(os.path.abspath(__file__))
W = {
    "handbags": {"Leather": .35, "Construction": .30, "Durability": .20, "Finishing and consistency": .15},
    "cashmere_knit": {"Fiber": .35, "Yarn and knit": .25, "Durability": .25, "Finishing and consistency": .15},
    "denim": {"Fabric": .30, "Fit and cut": .25, "Construction": .15, "Durability": .20, "Finishing and consistency": .10},
    "tees_and_tops": {"Fabric": .30, "Fit and cut": .20, "Construction": .15, "Durability": .25, "Finishing and consistency": .10},
    "trousers": {"Cloth": .30, "Cut and drape": .25, "Construction": .20, "Durability": .15, "Finishing and consistency": .10},
    "coats": {"Cloth": .30, "Cut and drape": .20, "Construction": .25, "Durability": .15, "Finishing and consistency": .10},
    "heels": {"Upper and lining leather": .15, "Construction": .20, "Comfort and fit": .25, "Durability": .15, "Finishing and silhouette": .25},
    "flats_loafers": {"Upper and lining leather": .20, "Construction": .25, "Comfort and wear": .30, "Durability": .15, "Finishing and silhouette": .10},
    "dresses_day": {"Fabric": .30, "Fit and cut": .25, "Construction": .15, "Durability": .20, "Finishing and consistency": .10},
    "dresses_evening": {"Fabric": .20, "Cut and drape": .30, "Construction": .25, "Durability": .10, "Finishing and consistency": .15},
    "boots": {"Upper and lining leather": .20, "Construction": .30, "Comfort and wear": .20, "Durability": .20, "Finishing and silhouette": .10},
}
ALIASES = {"Finishing and consistency": ["Finishing", "Finishing and silhouette"], "Finishing and silhouette": ["Finishing and consistency", "Finishing"],
           "Upper and lining leather": ["Upper", "Upper and lining"], "Comfort and wear": ["Comfort"], "Comfort and fit": ["Comfort"],
           "Cut and drape": ["Cut"], "Fit and cut": ["Fit"]}
W["handbags_under"] = W["handbags"]  # "Under $2,500: worth knowing" section, current method, shown beside the locked bag list
SUBTYPE = {"loafers": "flats_loafers", "ballet_flats": "flats_loafers"}  # women's buyers never compare a loafer with a ballet flat
W["loafers"] = W["ballet_flats"] = W["flats_loafers"]
DESIRE_W = {"handbags_under": .70, "handbags": .70, "cashmere_knit": .30, "loafers": .40, "ballet_flats": .40, "denim": .15, "tees_and_tops": .15, "trousers": .20, "coats": .40, "heels": .45, "flats_loafers": .40, "boots": .45, "dresses_day": .25, "dresses_evening": .45}
DES_W = {"resale": .20, "demand": .25, "insider": .20, "fullprice": .15, "staying": .10, "taste": .10}
TASTE_PEN = {5: .25, 4: .75, 3: 1.25, 2: 1.75, 1: 2.25}
HEEL_MIN_MM = 40  # user: a 30mm heel does not count as a heel; under 40mm is out of the heels category


def heel_mm(p):
    v = num(p.get("heel_height_mm"))
    return v if v is not None else num((p.get("guidance") or {}).get("heel_height_mm"))


def heel_band(mm):
    return None if mm is None else ("low" if mm < 60 else "mid" if mm < 85 else "high")


REQUIRED = {"heels": "Comfort and fit", "flats_loafers": "Comfort and wear", "loafers": "Comfort and wear", "ballet_flats": "Comfort and wear", "trousers": "Cut and drape", "coats": "Cut and drape",
            "dresses_day": "Fit and cut", "dresses_evening": "Cut and drape"}


NO_RESALE = {"denim", "tees_and_tops", "trousers", "dresses_day"}


FX = {"EUR": 1.0894, "GBP": 1.3048, "CHF": 1.190}  # ECB 2026-11-30, as used in the research files


def piece_price(p):
    """USD price; falls back to the first EUR/GBP/CHF figure in price_source (flagged as converted)."""
    v = num(p.get("price_usd"))
    if v is not None:
        return v, False
    m_ = re.search(r"(EUR|GBP|CHF)\s?([0-9][0-9,]*)", str(p.get("price_source") or ""))
    if m_:
        return round(float(m_.group(2).replace(",", "")) * FX[m_.group(1)]), True
    return None, False


def num(x):
    return float(x) if isinstance(x, (int, float)) and not isinstance(x, bool) else None


def crit_score(crit, k):
    for key in [k] + ALIASES.get(k, []):
        v = (crit or {}).get(key)
        s = num(v.get("score")) if isinstance(v, dict) else num(v)
        # Agents that pre-shrank stored the raw value; the pipeline does the shrinking, so use raw.
        if isinstance(v, dict):
            for rk in ("raw_score", "raw_before_shrinkage"):
                if num(v.get(rk)) is not None:
                    s = num(v[rk])
                    break
        # Mill disclosure is transparency only (decided earlier); undo any agent-applied mill penalty.
        if isinstance(v, dict) and isinstance(v.get("fabric_rescore"), dict) and num(v["fabric_rescore"].get("anchor_before_mill_penalty")) is not None and s is not None:
            s = max(s, num(v["fabric_rescore"]["anchor_before_mill_penalty"]))
        elif isinstance(v, dict) and s is not None and key in ("Cloth", "Fabric", "Upper and lining leather", "Upper") \
                and re.search(r"mill|tanner", str(v.get("evidence", "")) + str(v.get("basis", "")), re.I) \
                and re.search(r"(minus|-|less)\s*0\.5", str(v.get("evidence", "")) + str(v.get("basis", "")), re.I):
            s = min(5.0, s + 0.5)
        if s is not None:
            return s
    return None


UNISEX = re.compile(r"unisex|men'?s siz|men'?s last|sold in men'?s", re.I)
MENS_ONLY = re.compile(r"men'?s (testers?|owners?|wear tests?|reviewers?|sample)|by men\b|from men'?s|men'?s 180 owners|both are men", re.I)
OUTCOME = ("Comfort and fit", "Comfort and wear", "Durability")
N0 = 20  # rubric revision (2): score = median + (raw - median) * n / (n + N0)


def piece_n(piece):
    rs = piece.get("review_sample") or {}
    n = num(rs.get("n")) if isinstance(rs, dict) else None
    # Men's-owner evidence says little about a women's last and fit: it counts at half weight.
    blob = json.dumps({k: v for k, v in (piece.get("criteria") or {}).items() if k.startswith("Comfort")})
    if n is not None and re.search(r"\bmen'?s\b", blob, re.I):
        n = n / 2
    return n


SYN = r"(polyester|polyamide|nylon|acrylic|acetate|triacetate|elastane|spandex|polyurethane)"


def synthetic_share(piece):
    """Sum of synthetic-fibre percentages in the main composition (first 'x% fibre' run), or None if unknown."""
    sp = piece.get("spec_sheet") or {}
    comp = sp if isinstance(sp, str) else (sp.get("composition") or sp.get("fiber") or "")
    comp = str(comp).lower().split("lining")[0]
    parts = re.findall(r"(\d{1,3})\s?%\s*([a-z\- ]{3,30})", comp)
    if not parts:
        return None
    return sum(int(p) for p, f in parts if re.search(SYN, f))


def piece_quality(piece, w, med=None):
    """Re-weight over evidenced criteria; None if under half the weight is evidenced (rubric_v3 section 4).
    Outcome criteria are shrunk toward the category median by sample size, both ways."""
    tot = wsum = 0.0
    n = piece_n(piece)
    for k, wt in w.items():
        s = crit_score(piece.get("criteria"), k)
        if s is not None and k.startswith("Comfort") and MENS_ONLY.search(json.dumps((piece.get("criteria") or {}).get(k) or "")):
            s = None  # user, 08:28: men's wear tests say nothing about a women's foot; comfort from men's evidence does not count
        if s is not None and med and k in OUTCOME and med.get(k) is not None:
            nn = n if n is not None else 5
            s = med[k] + (s - med[k]) * nn / (nn + N0)
        if s is not None and k in ("Fabric", "Cloth"):
            sh = synthetic_share(piece)
            if sh is not None and sh > 50:
                s = min(s, 3.0)  # senior-buyer read: a mostly synthetic main fabric caps fabric for every brand
        if s is not None:
            tot += wt * s
            wsum += wt
    if wsum < .5:
        return None, wsum
    return round(2 * tot / wsum, 2), wsum


def des_score(d, cat):
    d = d or {}
    rs = num(d.get("resale_score"))
    if rs is None and num(d.get("resale_pct")) is not None:
        rs = min(10.0, num(d.get("resale_pct")) / 10)  # same scale as the other files (about 1 point per 10% of retail)
    c = {"resale": rs, "demand": num(d.get("demand_score")), "insider": num(d.get("insider_score")),
         "fullprice": num(d.get("fullprice_score")), "staying": num(d.get("staying_power")), "taste": num(d.get("taste_score"))}
    tot = wsum = 0.0
    for k, wt in DES_W.items():
        if k == "resale" and cat in NO_RESALE:
            continue
        if c[k] is not None:
            tot += wt * c[k]
            wsum += wt
    if wsum < .45:
        return None, c
    t = c["taste"]
    pen = 0 if t is None or t >= 6 else TASTE_PEN.get(int(round(t)), 2.25)
    return round(tot / wsum - pen, 2), c


CAT_DES = {"coats", "trousers", "denim", "dresses_day", "dresses_evening"}  # desirability measured within the category (user 09:08)
SHOE_CATS = {"heels", "flats_loafers", "boots", "loafers", "ballet_flats"}


def piece_type(name):
    n = (name or "").lower()
    if "sandal" in n:
        return None  # a sandal is neither a loafer nor a ballet flat (method review v3)
    return "loafers" if re.search(r"loafer|mule|slide|oran|paris|royal|gommino|driver|\b180\b|1953|jordaan|horsebit|penny|moccasin|summer|walk|monolith|pembrey|le loafer|astaire", n) else "ballet_flats"
# Boutique-only houses and heritage makers get little women's-edit coverage; for them demand_cat understates demand.
LOW_COVERAGE = {"Hermès", "Chanel", "Loro Piana", "Church's", "Carmina", "Crockett & Jones", "J.M. Weston", "R.M. Williams",
                "Paraboot", "Tricker's", "Grenson"}
_SDC = None


def shoe_des(cat, brand, d):
    """Rubric revision 2026-12-01: shoe demand and insider measured within the category."""
    global _SDC
    if _SDC is None:
        fp = os.path.join(BASE, "research_v3", "shoe_desirability_cat.json")
        _SDC = json.load(open(fp)) if os.path.exists(fp) else {}
        for f in sorted(glob.glob(os.path.join(BASE, "research_v3", "apparel_desirability_cat_*.json"))):
            try:
                _SDC.update(json.load(open(f)))
            except Exception as e:
                print("skip", f, e)
    sec = _SDC.get(SUBTYPE.get(cat, cat)) or {}
    c = (sec.get("brands") or {}).get(brand)
    if not c:
        # Method audit, Dec 1: houses added later carried a demand of 1.0 for "named on no list". With fewer than
        # 15 lists that is unknown, not low, the same rule every other house gets.
        if d and num((d or {}).get("demand_score")) == 1.0 and len(sec.get("lists_used") or []) < 15:
            d = dict(d, demand_score=None)
        return d
    d = dict(d or {})
    dc, ic = num(c.get("demand_cat")), num(c.get("insider_cat"))
    if dc is not None and (c.get("lists_naming") or 0) > 0:
        d["demand_score"] = dc
    elif len(sec.get("lists_used") or []) >= 15:
        d["demand_score"] = 1.0  # broad coverage (15+ dated lists): named in none of them is real evidence of low demand
    elif dc is not None:
        d["demand_score"] = None  # thin coverage: named in no list = unknown, not low (method review v3 #4)
    if ic is not None and not re.search(r"not source-verified|not verified", str(c.get("note") or ""), re.I):
        d["insider_score"] = ic
    elif ic is not None:
        d["insider_score"] = None
    return d


TIER_PRIOR = {"top": 8.3, "strong": 7.6, "middle": 6.9, "weak": 6.2}
_CONS = None


def _consensus_raw(key):
    consensus("handbags")
    out = {}
    for b, v in (_CONS.get(key) or {}).items():
        t = str((v or {}).get("tier", "")).lower().strip()
        out[b] = (t, TIER_PRIOR.get(t))
    return out


def consensus(cat):
    global _CONS
    if cat == "tees_and_tops":
        return {}
    if _CONS is None:
        _CONS = {}
        for f in ("reputation_consensus.json", "reputation_consensus_2.json", "reputation_consensus_3.json", "reputation_consensus_4.json", "reputation_consensus_5.json", "reputation_consensus_6.json", "reputation_consensus_7.json"):
            fp = os.path.join(BASE, "review", f)
            if os.path.exists(fp):
                for c, v in json.load(open(fp)).items():
                    if isinstance(v, dict):
                        _CONS.setdefault(c, {}).update(v.get("brands") or {})
    if cat in SUBTYPE and "_flats_w" not in _CONS:
        fp = os.path.join(BASE, "review", "reputation_flats_womens.json")
        _CONS["_flats_w"] = json.load(open(fp)) if os.path.exists(fp) else {}
    if cat == "handbags_under":
        return {b: v for b, v in dict(consensus("handbags"), **_consensus_raw("handbags_under")).items()}
    src = dict(((_CONS.get("_flats_w") or {}).get(cat) or {}).get("brands") or {}, **(_CONS.get(cat) or {})) if cat in SUBTYPE else _CONS.get(cat)
    out = {}
    MENS_SRC = re.compile(r"esquire|gq\b|permanent ?style|styleforum|gear ?patrol|heddels|die workwear|\bmen'?s\b", re.I)
    KNOW = re.compile(r"field knowledge|own knowledge|judg", re.I)
    for b, v in (src or {}).items():
        t = str((v or {}).get("tier", "")).lower().strip()
        srcs = [str(x) for x in ((v or {}).get("sources") or []) if not KNOW.search(str(x))]
        if cat in SHOE_CATS and srcs and all(MENS_SRC.search(x) for x in srcs):  # lasts and fit are gendered; cloth is not
            t = "no consensus"  # a women's tier needs at least one women's-relevant source (user, 08:28: R.M. Williams)
        out[b] = (t, TIER_PRIOR.get(t))
    return out


def load(cat):
    if cat in SUBTYPE:
        out = {}
        for name, b in load(SUBTYPE[cat]).items():
            ps = [p for p in b.get("pieces", []) if piece_type(p.get("name")) == cat]
            if ps:
                out[name] = dict(b, pieces=ps)
        return out
    brands = {}
    files = sorted(glob.glob(os.path.join(BASE, "research_v3", cat + "*.json")))
    if cat == "handbags":
        files = [f for f in files if "handbags_under" not in f]
    for f in files:
        if f.endswith("jobs.json") or f.endswith("brand_lists.json"):
            continue
        try:
            d = json.load(open(f))
        except Exception as e:
            print("skip", f, e)
            continue
        for b in d.get("brands", []):
            if b["brand"] in brands and "_add_" in os.path.basename(f):
                # A piece added to a house already in the guide: keep the house's record, add the piece.
                old = brands[b["brand"]]
                have = {p.get("name") for p in old.get("pieces", [])}
                merged = dict(old)
                merged["pieces"] = old.get("pieces", []) + [p for p in b.get("pieces", []) if p.get("name") not in have]
                brands[b["brand"]] = merged
            else:
                brands[b["brand"]] = b
    if cat == "dresses_evening" and "Monique Lhuillier" in brands:
        # Rankings audit, Dec 1: the diffusion line has its own row; the main house is scored on main-line gowns only.
        b = brands["Monique Lhuillier"]
        ps = [p for p in b.get("pieces", []) if not re.search(r"\bML Monique|diffusion", p.get("name") or "")]
        if ps:
            brands["Monique Lhuillier"] = dict(b, pieces=ps)
    if cat == "handbags_under":
        # A price list, not a list of smaller houses (user, Dec 1: The Row N/S Park). Every bag house with a core bag at
        # $2,500 or less competes, scored on those bags only.
        for name, b in load("handbags").items():
            ps = [p for p in b.get("pieces", []) if (piece_price(p)[0] or 1e9) <= 2500]
            if ps and name not in brands:
                brands[name] = dict(b, pieces=ps)
    return brands


def score_cat(cat):
    w = W[cat]
    blind = {}
    bp = os.path.join(BASE, "blind_v3", cat + ".json")
    if os.path.exists(bp):
        for b in json.load(open(bp)).get("brands", []):
            blind[b["brand"]] = {p.get("name"): p for p in b.get("pieces", [])}
    data = load(cat)
    med = {}
    for k in w:
        if k in OUTCOME:
            v = sorted(x for b in data.values() for p in b.get("pieces", []) for x in [crit_score(p.get("criteria"), k)] if x is not None)
            med[k] = v[len(v) // 2] if v else None
    rows = []
    for name, b in data.items():
        pq = []
        for p in b.get("pieces", []):
            if cat == "heels" and heel_mm(p) is not None and heel_mm(p) < HEEL_MIN_MM:
                continue
            q1, cov = piece_quality(p, w, med)
            if UNISEX.search(json.dumps(p.get("spec_sheet") or "") + json.dumps((p.get("guidance") or {})) + json.dumps((p.get("criteria") or {}).get("Finishing and silhouette") or "")):
                cov = cov * .5  # a men's or unisex piece on a men's last is a weaker read for a women's guide
            if cat in REQUIRED and crit_score(p.get("criteria"), REQUIRED[cat]) is None:
                q1 = None
            bpz = blind.get(name, {}).get(p.get("name"))
            q2 = piece_quality(bpz, w, med)[0] if bpz else None
            q = q1 if (q1 is None or q2 is None) else round((q1 + q2) / 2, 2)
            pr, conv = piece_price(p)
            pq.append({"name": p.get("name"), "price": pr, "price_converted": conv, "q": q, "q1": q1, "q2": q2, "coverage": round(cov, 2), "n": piece_n(p),
                       "heel_mm": heel_mm(p) if cat == "heels" else None, "band": heel_band(heel_mm(p)) if cat == "heels" else None})
        scored = [x for x in pq if x["q"] is not None]
        q = round(sum(x["q"] for x in scored) / len(scored), 2) if scored else None
        prices = [x["price"] for x in pq if x["price"]]
        dd = shoe_des(cat, name, b.get("desirability")) if cat in SHOE_CATS | CAT_DES else b.get("desirability")
        if cat in SHOE_CATS and pq and all(UNISEX.search(json.dumps(p.get("spec_sheet") or "") + json.dumps(p.get("guidance") or "")) for p in b.get("pieces", [])):
            sec = (_SDC or {}).get(SUBTYPE.get(cat, cat)) or {}
            if not ((sec.get("brands") or {}).get(name) or {}).get("lists_naming"):
                dd = dict(dd or {}, demand_score=1.0)  # user, Dec 1: a men's-sized boot named on no women's list is not in demand with women
        des, comp = des_score(dd, cat)
        rows.append({"brand": name, "q": q, "pieces": pq, "spread": round(max(x["q"] for x in scored) - min(x["q"] for x in scored), 2) if len(scored) > 1 else 0,
                     "price": round(sorted(prices)[len(prices) // 2]) if prices else None, "price_min": min(prices) if prices else None,
                     "price_max": max(prices) if prices else None, "des": des, "des_comp": comp, "conf": b.get("confidence"),
                     "status": "ranked" if q is not None else "not_enough_evidence"})
    cons = consensus(cat)
    for r in rows:
        t, pr = cons.get(r["brand"], (None, None))
        r["tier"] = t
        r["prior"] = pr
        if r["status"] == "not_enough_evidence" and pr is not None:
            r["status"] = "reputation"
    ranked = [r for r in rows if r["status"] in ("ranked", "reputation")]
    if ranked:
        evq = sorted(r["q"] for r in ranked if r["status"] == "ranked" and r["q"] is not None)
        med = evq[len(evq) // 2] if evq else 7.0
        for r in ranked:
            prior = r["prior"] if r["prior"] is not None else med
            if r["status"] == "reputation":
                r["coverage"], r["q_raw"], r["w"] = 0, None, 0
                r["q"] = round(prior - .35, 2)  # below evidenced brands of the same tier (senior-buyer read)
                continue
            scored = [x for x in r["pieces"] if x["q"] is not None]
            pf = {1: .7, 2: .9}.get(len(scored), 1.0)
            r["coverage"] = round(sum(x["coverage"] for x in scored) / len(scored) * pf, 2)
            # Method review v3 #1-2: evidence is measured against the category median (not the prior), and sample size is
            # applied once (already inside the outcome criteria), so w = coverage x piece factor.
            r["w"] = r["coverage"]
            r["q_raw"] = r["q"]
            r["q"] = round(prior + (r["q_raw"] - med) * r["w"], 2)
        m = lambda a: sum(a) / len(a)
        sd = lambda a, mu: (m([(x - mu) ** 2 for x in a])) ** .5 or 1
        qs = [r["q"] for r in ranked]
        ds = [r["des"] for r in ranked if r["des"] is not None]
        mq, sq = m(qs), sd(qs, m(qs))
        md, sdd = (m(ds), sd(ds, m(ds))) if ds else (0, 1)
        dw = DESIRE_W[cat]
        floor = sorted(qs)[len(qs) // 2]
        for r in ranked:
            r["overall"] = round((1 - dw) * r["q"] + dw * (mq if r["des"] is None else mq + (r["des"] - md) * sq / sdd), 2)
            r["value"] = round(r["q"] - 0.75 * math.log10(r["price"] / 1000), 2) if (r["price"] and r["status"] == "ranked") else None
            r["below_floor"] = r["q"] < floor
    return rows


def main():
    out = {}
    for cat in [c for c in W if c != "flats_loafers"]:
        if not glob.glob(os.path.join(BASE, "research_v3", SUBTYPE.get(cat, cat) + "*.json")):
            continue
        rows = score_cat(cat)
        out[cat] = rows
        rk = sorted([r for r in rows if r.get("overall") is not None], key=lambda r: -r["overall"])
        print(f"\n== {cat}: {len(rk)} ranked ({sum(r['status']=='reputation' for r in rk)} on reputation), {len(rows) - len(rk)} unranked")
        for i, r in enumerate(rk[:12], 1):
            print(f" {i:>2}. {r['brand']:<26} tier={r['tier']} q_raw={r.get('q_raw')} w={r.get('w')} q={r['q']} des={r['des']} overall={r['overall']} {r['status']}")
    json.dump(out, open(os.path.join(BASE, "scored_v3.json"), "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
