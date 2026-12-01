"""Post-build fixes from the Dec 1 audit. Runs after build_v3.py writes site_v3/data.json, before build_petite.py.
Never changes a quality or admiration score; it fixes what readers see and makes numbers agree across views.
1. Strips research-process notes from every visible string.
2. Puts each house's best-known piece first where the audit found the wrong headline piece.
3. One price per house: the headline piece's price, used everywhere; value recomputed from it with the stated formula.
4. Evidence labels from owner reports, not from how many criteria have any evidence.
5. A house that is ranked is never also listed as "compared against, not ranked".
"""
import json, math, os, re
VALUE_SLOPE = 0.75  # points of quality per tenfold price (median fitted slope, Dec 1 review)

B = os.path.dirname(os.path.abspath(__file__))
DP = os.path.join(B, "site_v3", "data.json")

# --- 1. research notes out of the copy ---------------------------------------------------------------
STRONG = re.compile(r"this pass|this job|re-verified|not re-read|bot check|bot page|locked v2|kept as piece|gate kept|gate fired|brand mean|"
                    r"inferred from mechanism|mirror page|general knowledge|earlier research|in the brief|named in the brief|\bthe brief\b|"
                    r"\bcoats_[ab]\b|_[ab]\.json|research_v3|piece_3_added|search result|search snippet|kelsey page|not source-verified|per brief|automated|"
                    r"v2 reference|terms not read|allocation-gated|first pass|locked reference|could not be read|site errors?\b|not fetchable|automated fetch|could not fetch|scored on|leather score|scoring|criteria|the rubric|\bcap(?:ped)?\b at", re.I)
SOFT_PAREN = re.compile(r"\s*\((?=[^()]*(?:not verified|not read|not checked|not confirmed on|unverified|\bWWW\b|piece[ -]?\d|seen 20\d\d|checked 20\d\d|"
                        r"20\d\d-\d\d-\d\d|null|n=\d|sibling|per agent|not re-checked|stock not))[^()]*\)", re.I)
SENT = re.compile(r"(?<=[.!?;])\s+")


def clean_text(s):
    if not isinstance(s, str) or not s:
        return s
    t = s
    t = re.sub(r"^Not stated\s*\((.*)\)\s*$", r"\1", t)
    t = re.sub(r"^Not (?:stated|captured)\.?\s*(?:\(null\))?$", "", t, flags=re.I)
    for _ in range(2):
        t = SOFT_PAREN.sub("", t)
    parts = [p for p in SENT.split(t) if p and not STRONG.search(p)]
    t = " ".join(parts)
    t = re.sub(r"\b(Durability|Finishing(?: and \w+)?|Repair|Returns|Comfort(?: and \w+)?)[:\s]+null\b[.;,]?\s*", "", t)
    t = re.sub(r"(?i)^(?:not checked|not verified|null|not published|not captured)\.?$", "", t)
    t = re.sub(r"(?i)\bnot captured\b", "not published", t)
    t = re.sub(r"(?i)\bnull\b\.?", "", t)
    t = re.sub(r"\bnot verified\b", "not confirmed", t)
    t = re.sub(r"\bunverified\b", "unconfirmed", t)
    t = re.sub(r"\bnot checked\b", "not confirmed", t)
    t = re.sub(r"\bpiece[- ]1\b", "the main piece", t, flags=re.I)
    t = re.sub(r"\bpiece[- ]2\b", "the second piece", t, flags=re.I)
    t = re.sub(r"\bpiece[- ]3\b", "the third piece", t, flags=re.I)
    t = re.sub(r"\bNAP\b", "Net-a-Porter", t)
    t = re.sub(r"\bWWW\b", "Who What Wear", t)
    t = re.sub(r"\bTRR\b", "The RealReal", t)
    t = re.sub(r"\s+([.,;:])", r"\1", t)
    t = re.sub(r"\(\s*\)", "", t)
    t = re.sub(r"\s{2,}", " ", t).strip(" ;,")
    return t or None


def clean_row(r):
    for k in ("plain", "pwatch", "note", "watch", "good", "fit", "sale"):
        r[k] = clean_text(r.get(k))
    if r.get("vintage"):
        r["vintage"] = {k: clean_text(v) for k, v in r["vintage"].items()}
    for p in r.get("pieces", []):
        for k in ("n", "why", "mat", "made", "cons"):
            p[k] = clean_text(p.get(k))
        g = []
        for k, v in p.get("g") or []:
            v = clean_text(v)
            if v and not re.fullmatch(r"(?:not published|none|n/?a|unknown)\.?", v, re.I):
                g.append([k, v])
        p["g"] = g
        p["crit"] = [[k, s, clean_text(e)] for k, s, e in (p.get("crit") or [])]


# --- 2. headline pieces the audit found wrong -----------------------------------------------------
HEADLINE = {("trousers", "Max Mara"): "Pleated high-rise", ("handbags_under", "Mansur Gavriel"): "Everyday Soft", ("cashmere_knit", "Burberry"): "Cashmere Sweater",
            ("coats", "Phoebe Philo"): "Classic Coat", ("denim", "Khaite"): "Danielle Jean", ("dresses_evening", "Giambattista Valli"): "gown",
            ("dresses_evening", "Emilia Wickstead"): "evening dress", ("dresses_evening", "Monique Lhuillier"): "Chantilly"}

# --- 2b. fact corrections from the Dec 1 fact-check -----------------------------------------------
FIX = json.load(open(os.path.join(B, "research_v3", "fix_corrections.json"))) if os.path.exists(os.path.join(B, "research_v3", "fix_corrections.json")) else {}


def lin_word(v):
    t = str(v or "").lower()
    if not t or t == "none":
        return None
    if "unlined" in t or t.startswith("no"):
        return "no"
    if re.search(r"leather|calf|lamb|suede|kid|goat", t):
        return "leather"
    if re.search(r"cupro|viscose|acetate|bemberg", t):
        return "cupro or viscose"
    if re.search(r"polyester|polyamide|nylon|synthetic", t):
        return "synthetic"
    if re.search(r"silk|cotton|linen|fabric|textile", t):
        return "fabric"
    return None


def find_piece(r, name):
    key = (name or "")[:18].lower()
    return next((p for p in r.get("pieces", []) if (p.get("n") or "").lower()[:18] == key or key[:12] in (p.get("n") or "").lower()), None)


def apply_fixes(cid, r):
    for x in FIX.get("prices", []):
        if x.get("cat") == cid and x.get("b") == r["b"]:
            p = find_piece(r, x.get("piece"))
            if not p:
                continue
            if x.get("us_url"):
                p["url"] = x["us_url"]
            elif p.get("url") and re.search(r"mytheresa\.com/(?!us/)|net-a-porter\.com/(?!en-us)", p["url"]):
                p["url"] = None  # not sold in the US: no shop button to a foreign store
            if x.get("full_price_usd"):
                p["p"], p["conv"] = round(x["full_price_usd"]), False
    for x in FIX.get("facts", []):
        if x.get("cat") == cid and x.get("b") == r["b"]:
            p = find_piece(r, x.get("piece")) or (r["pieces"][0] if r.get("pieces") else None)
            if not p:
                continue
            f, v = x.get("field"), x.get("value")
            if f == "price" and v:
                p["p"], p["conv"] = round(v), False
                if x.get("source") and "theory.com" in x["source"]:
                    p["url"] = x["source"]
            elif f == "composition" and v:
                p["mat"] = v
                pairs = re.findall(r"(\d{1,3})%\s*([a-z ]+?)(?:,|$)", v.lower())
                g = lambda w: "syn" if re.search(r"elastane|polyester|polyamide|nylon|spandex", w) else "semi" if re.search(r"viscose|cupro|acetate|lyocell|modal", w) else "nat"
                if pairs:
                    p["fib"] = [{"f": w.strip(), "p": float(n), "g": g(w)} for n, w in pairs]
            elif f == "lin":
                p["lin"] = lin_word(v)
            elif f == "made" and v:
                p["made"] = v
    for x in FIX.get("linings", []):
        if x.get("cat") == cid and x.get("b") == r["b"] and r.get("pieces"):
            r["pieces"][0]["lin"] = lin_word(x.get("lin"))


# --- 2c. link check (Dec 1): every shop link must land on a live US product page ----------------------
LINKS = {}
for f in sorted(__import__("glob").glob(os.path.join(B, "research_v3", "links_out_*.json"))):
    try:
        for x in json.load(open(f)).get("items", []):
            LINKS[x.get("url")] = x
    except Exception as e:
        print("skip", f, e)


USES = {}
for f in sorted(__import__("glob").glob(os.path.join(B, "research_v3", "links_in_*.json"))):
    for x in json.load(open(f)):
        USES[x["url"]] = [tuple(u[:3]) for u in x.get("uses", [])]


def fix_link(p, key=None):
    u = p.get("url")
    x = LINKS.get(u)
    if not u or not x:
        return
    uses = USES.get(u) or []
    if x.get("replacement_alt") and key and str(x.get("replacement_alt_for") or "").lower()[:10] in (key[2] or "").lower():
        p["url"] = x["replacement_alt"]
        return
    if x.get("status") != "ok" and len(uses) > 1 and key and uses[0] != key:
        p["url"] = None  # a shared link that was wrong for this piece; its replacement belongs to the first piece
        return
    st = x.get("status")
    if st == "ok":
        return
    rep = x.get("replacement")
    if rep and x.get("replacement_status") in (None, "ok") and not re.search(r"similar|not named|different (?:piece|item|style)|closest", str(x.get("note") or ""), re.I):
        p["url"] = rep
    elif st == "sold_out":
        p["sold_out"] = True
    elif st == "blocked":
        return  # the page exists but blocks automated checks; leave it
    else:
        p["url"] = None  # dead, wrong product, not a product page or a foreign store: no button beats a broken one


# --- 4. evidence label from owner reports ---------------------------------------------------------
sv = json.load(open(os.path.join(B, "scored_v3.json")))
DCOMP = {(c, r["brand"]): r.get("des_comp") for c, rows in sv.items() for r in rows if r.get("des_comp")}
owners = {(c, r["brand"]): sum((p.get("n") or 0) for p in r.get("pieces", [])) for c, rows in sv.items() for r in rows}


def main():
    D = json.load(open(DP))
    for c in D["categories"]:
        cid = c["id"]
        for r in c["rows"]:
            clean_row(r)
            apply_fixes(cid, r)
            for p in r.get("pieces", []):
                fix_link(p, (cid, r["b"], p.get("n")))
            want = HEADLINE.get((cid, r["b"]))
            if want:
                i = next((i for i, p in enumerate(r["pieces"]) if want.lower() in (p.get("n") or "").lower()), None)
                if i:
                    r["pieces"].insert(0, r["pieces"].pop(i))
            # 3. one price per house
            hp = r["pieces"][0].get("p") if r.get("pieces") else None
            if hp:
                r["price"] = hp
            ps = [p["p"] for p in r.get("pieces", []) if p.get("p")]
            if ps:
                r["pmin"], r["pmax"] = min(ps), max(ps)
            # copy that quotes an older price for the headline piece takes the current one
            m = re.search(r"\(\$([\d,]+)\)", r.get("plain") or "")
            if m and r.get("price") and abs(int(m.group(1).replace(",", "")) - r["price"]) / r["price"] > .03:
                nm = (r["pieces"][0].get("n") or "").lower().split("(")[0].split(",")[0][:14]
                if nm and nm[:8] in (r["plain"][:m.start()].lower()):
                    r["plain"] = r["plain"][:m.start()] + f"(${r['price']:,})" + r["plain"][m.end():]
            if r.get("ev") != "reputation" and r.get("q") is not None and r.get("price"):
                # Value (data science review, Dec 1): the house's quality is judged on all its pieces, so it is set against the
                # median price of those pieces, not the headline piece alone; 0.75 points per tenfold price is the median
                # price-to-quality slope across our categories (1.5 was about twice what the data shows).
                vp = sorted(p["p"] for p in r.get("pieces", []) if p.get("p") and p.get("scored", True)) or [r["price"]]
                mp = vp[len(vp) // 2] if len(vp) % 2 else (vp[len(vp) // 2 - 1] + vp[len(vp) // 2]) / 2
                r["value"] = round(r["q"] - VALUE_SLOPE * math.log10(mp / 1000), 2)
                r["vprice"] = round(mp)
            else:
                r["value"] = None
            dc = DCOMP.get((cid, r["b"]))
            if dc and any(v is not None for v in dc.values()):
                r["dc"] = {k: v for k, v in dc.items() if v is not None}
            if r.get("ev") != "reputation":
                n = owners.get((cid, r["b"]), 0)
                r["owners"] = round(n)
                r["ev"] = "documented" if n >= 5 else "some"
        for t in c.get("table") or []:
            for k in ("n", "gsm", "yarn", "fiber", "made", "opac", "wash"):
                t[k] = clean_text(t.get(k))
        names = {r["b"] for r in c["rows"]}
        c["bench"] = [b for b in c.get("bench", []) if b not in names and not any(b.split()[0] in n for n in names)]
    json.dump(D, open(DP, "w"), ensure_ascii=False, separators=(",", ":"))
    ev = {}
    for c in D["categories"]:
        for r in c["rows"]:
            ev[r.get("ev")] = ev.get(r.get("ev"), 0) + 1
    print("post: evidence labels", ev)


if __name__ == "__main__":
    main()
