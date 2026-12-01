"""Petite lens for a reader about 5'0" (152 cm). Never touches quality or rank: it adds row["pt"] with a verdict,
where the piece lands on her, and what to do about it. Reads research_v3/petite_out_*.json, writes into site_v3/data.json.

Body landmarks are proportional estimates from adult women's anthropometry (heights as a share of stature):
back neck (cervicale) .85, shoulder .82, crotch .45, knee .26, widest calf .19, ankle .04, back of knee .24.
Measurements on retail pages are usually for a mid size (IT 40, EU 38), so landings carry about +/- 3 cm.
"""
import glob, json, os, re, sys

H = 152.0
NECK, SHOULDER, CROTCH, KNEE, CALF, ANKLE, POP = (H * k for k in (.85, .82, .45, .26, .19, .04, .24))
BASE = os.path.dirname(os.path.abspath(__file__))


def num(x):
    if isinstance(x, bool) or x is None:
        return None
    if isinstance(x, (int, float)):
        return float(x)
    m = re.search(r"-?\d+(?:\.\d+)?", str(x))
    return float(m.group(0)) if m else None


def nums(x):
    if x is None:
        return []
    if isinstance(x, (int, float)):
        return [float(x)]
    if isinstance(x, list):
        return [v for v in (num(i) for i in x) if v is not None]
    return [float(v) for v in re.findall(r"\d+(?:\.\d+)?", str(x))]


def landing(hem):
    """hem: height of the hem above the floor in cm on a 152 cm woman."""
    if hem is None:
        return None
    if hem > KNEE + 6:
        return "above the knee"
    if hem > KNEE - 5:
        return "at the knee"
    if hem > CALF + 3:
        return "below the knee"
    if hem > CALF - 6:
        return "mid-calf"
    if hem > ANKLE + 4:
        return "low on the calf"
    if hem > -2:
        return "at the ankle"
    return "on the floor"


def garment_hem(it, ref):
    L = num(it.get("length_cm"))
    if L is None or L < 75 or re.search(r"probable error|not believable|do not publish", json.dumps(it).lower()):
        return None
    how = json.dumps(it).lower()
    top = NECK if ("back neck" in how or "nape" in how or "centre back" in how or "center back" in how) else SHOULDER if ref == "shoulder" else NECK
    meas = (str(it.get("length_cm")) + " " + str(it.get("length_measured_on") or "") + " " + str(it.get("length_measured") or "")).lower()
    small = re.search(r"us 0\b|xxs|it 36|uk 6|fr 34|petite|size 0\b", meas)
    return top - L + (0 if small else 3)  # measured on a mid size; her size is a few cm shorter


WORDS = [(r"floor|full[- ]length|column|gown", "on the floor"), (r"maxi|ankle", "at the ankle"), (r"mid[- ]calf|midi|calf", "low on the calf"),
         (r"below (the )?knee", "mid-calf"), (r"knee", "below the knee"), (r"thigh", "at the knee"), (r"hip|cropped|short", "above the knee"),
         (r"\blong\b", "low on the calf")]


def words_landing(it):
    w = str(it.get("length_words") or "").lower()
    w = re.split(r";|, so| on 5'0| on a 152", w)[0]
    for rx, land in WORDS:
        if re.search(rx, w):
            return land
    return None


def verdict_apparel(cat, it):
    notes, v = [], "works"
    alter = (it.get("alteration") or "").lower()
    if cat in ("coats", "dresses_day", "dresses_evening"):
        hem = garment_hem(it, "shoulder" if cat != "coats" else "neck")
        land = landing(hem) or words_landing(it)
        if land is None:
            return None, None, notes
        if cat == "dresses_evening":
            gown = land in ("at the ankle", "on the floor", "low on the calf")
            hard = str(it.get("alteration") or "").lower() in ("hard", "not advised")
            if gown and re.search(r"petite", str(it.get("petite_option") or ""), re.I) and not re.search(r"no petite", str(it.get("petite_option") or ""), re.I):
                notes.append("Order the Petite length, cut for women under about 5'2\".")
            elif gown:
                v = "hard" if hard else "tailor"
                notes.append("This hem is specialist work to shorten (%s)." % str(it.get("hem") or "trim or shaped hem")[:70].rstrip(". ") if hard else "Plan on a hem, measured with the shoes she will wear.")
        else:
            if land in ("on the floor",):
                v = "tailor"
                notes.append("Too long as sold; it needs taking up.")
            elif land == "at the ankle" and cat == "dresses_day":
                notes.append("Ankle length on her: fine as a maxi; for the midi look, have it taken up.")
            elif land == "at the ankle" and cat == "coats":
                v = "tailor"
                notes.append("Hits her ankle, which can swamp a 5'0\" frame; a tailor can shorten most unlined or simply lined hems.")
        if str(it.get("shoulder") or "").lower() == "oversized" and v == "works":
            notes.append("Oversized shoulders read bigger on a small frame; try the smallest size.")
        return v, land, notes
    if cat in ("trousers", "denim"):
        ins = [x / 2.54 if x > 45 else x for x in nums(it.get("inseam_in")) if 20 <= x <= 100]
        if not ins:
            if cat == "trousers":
                notes.append("Inseam not published. Every designer trouser we could measure came at 30 to 34.5 in, so expect to hem 4 in or more for flats.")
            return None, None, notes
        m = min(ins)
        flats = CROTCH / 2.54 - 0.8  # full length with flats, slight break
        rise = num(it.get("rise_in"))
        hemt = str(it.get("hem") or "").lower()
        leg = str(it.get("leg") or "").lower()
        land = f"shortest inseam {m:g} in"
        if "unhem" in hemt or "unfinished" in hemt:
            v = "tailor"
            notes.append("Sold unhemmed so a tailor sets the length: normal for this kind of trouser.")
        elif m <= flats + 0.5:
            v = "works"
            notes.append("Comes short enough to wear with flats.")
        elif m <= flats + 2.5:
            v = "works"
            notes.append("Right length with a heel; take up about %d in for flats." % round(m - flats))
        else:
            v = "tailor"
            notes.append("About %d in too long for flats; a hem is needed%s." % (round(m - flats), "" if "flare" not in leg and "boot" not in leg else ", and shortening a flare narrows the hem, so take it to a denim specialist"))
        if rise and rise >= 11.5:
            notes.append("The %g in rise will sit above her natural waist." % rise)
            if v == "works":
                v = "tailor" if rise >= 12.5 else v
        return v, land, notes
    if cat in ("cashmere_knit", "tees_and_tops"):
        L = num(it.get("length_cm"))
        fit = str(it.get("fit") or "").lower()
        if "oversized" in fit or "large" in fit:
            notes.append("Cut roomy: size down for a 5'0\" frame.")
        if L is None:
            return None, None, notes
        land = f"{L:g} cm long"
        if L >= 66 or (L >= 62 and "oversized" in fit):
            notes.append("Long and roomy on a 5'0\" frame: size down or tuck the front.")
        return "works", land, notes
    return None, None, notes


def verdict_shoe(cat, it):
    notes, v, land = [], "works", None
    if cat == "boots":
        name = (it.get("n") or "").lower()
        sh = num(it.get("shaft_cm"))
        if "over-the-knee" in name or "otk" in name:
            return "works", "over the knee", ["Over-the-knee boots sit higher up her thigh than on the model; stretch backs adapt best."]
        if sh is None:
            if re.search(r"ankle|chelsea|bootie|combat|hiker|sock|lace-up|zipped|craftsman|dealer|biker|gomma|monolith|margaret", name) and not re.search(r"knee|tall|riding|western", name):
                return "works", "at the ankle", notes
            if re.search(r"knee|tall|riding|western", name):
                notes.append("No shaft height published. Knee boots taller than about 34 cm from the arch will catch behind her knee, so measure before keeping them.")
                if it.get("petite_option"):
                    notes.append("A shorter version exists: %s." % str(it["petite_option"]).rstrip("."))
            return None, None, notes
        eff = sh - 1.5  # measured on about EU 38-39; her smaller size runs about 1.5 cm shorter
        # The arch to the knee crease is about 35 cm on a 152 cm woman; a heel lifts boot and leg together.
        if eff > 34:
            v, land = "hard", "hits behind her knee"
            notes.append("A %g cm shaft will catch behind the knee of most 5'0\" women when they sit or bend." % sh)
            if it.get("petite_option"):
                notes.append("A shorter version exists: %s." % str(it["petite_option"]).rstrip("."))
        elif eff > 30:
            land = "just under her knee"
            notes.append("Sits just under her knee; check it when she sits down.")
        else:
            land = "below her knee" if sh >= 22 else "at the ankle"
        return v, land, notes
    return None, None, notes


def verdict_bag(it):
    w = num(it.get("w_cm"))
    if w is None:
        return None, None, []
    land = f"{w:g} cm wide"
    notes = []
    v = "works"
    if w > 45:
        v = "hard"
        notes.append("Oversized on a 5'0\" frame: it will look like luggage.")
    elif w > 38:
        notes.append("A big tote on her: fine for work and travel, too much as an everyday bag.")
    elif w > 33:
        notes.append("A large bag on her: carry it by hand or in the crook of the arm.")
    sm = it.get("smaller_size")
    if sm and (w > 33):
        if isinstance(sm, dict):
            bits = [str(sm.get("name") or "").strip()]
            if sm.get("dims_cm"):
                bits.append("%s cm" % str(sm["dims_cm"]).split("(")[0].strip())
            if num(sm.get("price_usd")):
                bits.append("$%s" % format(int(num(sm["price_usd"])), ","))
            sm = ", ".join(b for b in bits if b)
        if sm:
            notes.append("Consider the smaller size: %s." % str(sm).rstrip(".")[:110])
    return v, land, notes


def smallest_note(cat, it):
    s = it.get("smallest_size")
    if not s:
        return None
    return str(s)


US_MAP = [(r"\bxxs\b|us ?00\b", 0), (r"us ?0\b|it ?36\b|fr ?32\b|uk ?4\b|de ?30\b|\b0 \(xs", 0), (r"\bxs\b", 0), (r"us ?2\b|it ?38\b|fr ?34\b|uk ?6\b|de ?32\b|\bp\b", 2),
          (r"us ?4\b|it ?40\b|fr ?36\b|uk ?8\b|de ?34\b|\bs\b", 4), (r"us ?6\b|it ?42\b|fr ?38\b|uk ?10\b|\bm\b", 6)]


def us_min(txt):
    t = str(txt or "").lower()
    for rx, v in US_MAP:
        if re.search(rx, t):
            return v
    return None


def eu_min(txt):
    t = str(txt or "")
    m = re.search(r"(?:EU|IT|FR)?\s?(3[3-9](?:\.5)?)", t)
    if m:
        return float(m.group(1))
    m = re.search(r"US (\d(?:\.5)?)", t)
    if m:
        return float(m.group(1)) + 30.5  # US women's 5 is about EU 35.5
    m = re.search(r"UK (\d(?:\.5)?)", t)
    if m:
        return float(m.group(1)) + 33
    return None


ROOMY = re.compile(r"oversi[sz]ed|roomy|swamp|boxy|dropped|extended shoulder|mannish|cocoon|generous cut|volume", re.I)


def raw_fields(cat, it, r, p=None):
    """Measurements the app needs to re-run the petite read at any height."""
    o = {}
    L = num(it.get("length_cm"))
    if L and L >= 75 and not re.search(r"probable error|not believable|do not publish", json.dumps(it).lower()):
        how = json.dumps(it).lower()
        lfrom = str(it.get("length_from") or "").lower()
        neck = (cat == "coats" and "shoulder" not in lfrom) or any(k in (lfrom or how) for k in ("back neck", "nape", "centre back", "center back"))
        meas = (str(it.get("length_cm")) + " " + str(it.get("length_measured_on") or "") + " " + str(it.get("length_measured") or "")).lower()
        o.update(L=L, lf=.62 if "waist" in lfrom else .85 if neck else .82, ls=0 if re.search(r"us 0\b|xxs|it 36|uk 6|fr 34|petite|size 0\b", meas) else 3)
    if cat in ("cashmere_knit", "tees_and_tops") and L and 35 <= L <= 90:
        o["kl"] = L
    wl = words_landing(it)
    if wl:
        o["wl"] = wl
    ins = [x / 2.54 if x > 45 else x for x in nums(it.get("inseam_in")) if 20 <= x <= 100]
    if ins:
        o["ins"] = sorted(round(x, 1) for x in ins)
    for k in ("rise_in", "shaft_cm", "heel_mm", "w_cm", "sleeve_cm"):
        v = num(it.get(k))
        if v:
            o[k.split("_")[0]] = v
    if o.get("sleeve") and re.search(r"cent(re|er) back|\bcb\b|back neck|nape", str(it.get("sleeve_from") or ""), re.I):
        o["sf"] = "cb"
    elif o.get("sleeve") and re.search(r"underarm|armpit|under arm", str(it.get("sleeve_from") or "") + str(it.get("note") or ""), re.I):
        o["sf"] = "ua"
    for k in ("hem", "leg", "shoulder", "fit", "alteration", "alter_note", "petite_option"):
        if it.get(k):
            o[k[:4] if k != "alter_note" else "altn"] = str(it[k])[:160]
    sm = it.get("smaller_size")
    if isinstance(sm, dict):
        sm = ", ".join(str(x) for x in (sm.get("name"), sm.get("dims_cm") and str(sm["dims_cm"]).split("(")[0].strip() + " cm") if x)
    if sm:
        o["smaller"] = str(sm)[:110]
    p = p or r["pieces"][0]
    fit_txt = " ".join(str(v) for k, v in (p.get("g") or []) if "fit" in k.lower()) + " " + str(r.get("fit") or "") + " " + str(it.get("fit") or "") + " " + str(it.get("shoulder") or "")
    if cat not in ("heels", "loafers", "ballet_flats", "boots", "handbags", "handbags_under") and ROOMY.search(fit_txt):
        o["roomy"] = ROOMY.search(fit_txt).group(0).lower()
    o["us"] = us_min(it.get("smallest_size"))
    o["eu"] = eu_min(it.get("smallest_size")) if cat in ("heels", "loafers", "ballet_flats", "boots") else None
    return {k: v for k, v in o.items() if v is not None}


def piece_pt(cat, it, r, p):
    return {"raw": raw_fields(cat, it, r, p), "small": None if cat in ("handbags", "handbags_under") else smallest_note(cat, it),
            "conf": it.get("confidence"), "src": (it.get("sources") or [])[:3]}


def same_piece(a, b):
    a, b = (a or "").lower(), (b or "").lower()
    return bool(a and b and (a[:10] == b[:10] or a[:14] in b or b[:14] in a))


def main():
    head, per = {}, {}
    for f in sorted(glob.glob(os.path.join(BASE, "research_v3", "petite_out_*.json"))):
        for it in json.load(open(f)).get("items", []):
            head[(it.get("cat"), it.get("b"))] = it
    for f in sorted(glob.glob(os.path.join(BASE, "research_v3", "pm_out_*.json")), key=lambda f: int(re.findall(r"(\d+)\.json$", f)[0])):
        try:
            items = json.load(open(f)).get("items", [])
        except Exception as e:
            print("skip", f, e)
            continue
        for it in items:
            per[(it.get("cat"), it.get("b"), (it.get("n") or "").lower())] = it
    dp = os.path.join(BASE, "site_v3", "data.json")
    D = json.load(open(dp))
    have = tot = 0
    for c in D["categories"]:
        cat = c["id"]
        for r in c["rows"]:
            r.pop("pt", None)
            for i, p in enumerate(r.get("pieces", [])):
                p.pop("pt", None)
                it = per.get((cat, r["b"], (p.get("n") or "").lower()))
                h = head.get((cat, r["b"]))
                if h and not same_piece(h.get("n"), p.get("n")):
                    h = None  # measured a different piece
                if h and it:
                    it = dict(h, **{k: v for k, v in it.items() if v not in (None, "", [])})
                elif h:
                    it = h
                tot += 1
                if not it:
                    continue
                p["pt"] = piece_pt(cat, it, r, p)
                have += 1
            if r.get("pieces") and r["pieces"][0].get("pt"):
                r["pt"] = r["pieces"][0]["pt"]
                g = " ".join(str(v) for k, v in (r["pieces"][0].get("g") or []) if "fit" in k.lower() or "siz" in k.lower())
                if re.search(r"men'?s siz|uk/au \d+ men'?s|sold in men'?s", g + " " + str(r["pt"].get("small") or ""), re.I) and not re.search(r"women'?s siz", g, re.I):
                    r["mens"] = True
    json.dump(D, open(dp, "w"), ensure_ascii=False, separators=(",", ":"))
    print("petite: pieces with a fit read", have, "of", tot)


if __name__ == "__main__":
    main()
