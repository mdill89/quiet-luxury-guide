"""Rank uncertainty (data science review, Dec 1).

Re-runs pipeline_v3 scoring in memory N times with measurement noise and writes, for each ranked house in
site_v3/data.json: rk_lo / rk_hi (80% rank band) and p3 (share of runs in the top 3).
Noise levels are the reviewer's stated assumptions, not yet calibrated: criteria +/-0.4 sd (1-5 scale),
desirability parts +/-1.0 sd (1-10), 20% chance a reputation tier is one step off.
Handbags are skipped: that list is locked on the earlier method.
"""
import copy, json, os, random, sys

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)
import pipeline_v3 as P  # noqa: E402

N = 300
SKIP = {"handbags", "handbags_under", "flats_loafers"}
CATS = [c for c in P.W if c not in SKIP]
ORIG_CRIT, ORIG_CONS, ORIG_DES = P.crit_score, P.consensus, P.des_score
ORDER = ["weak", "middle", "strong", "top"]


def ranks(rows):
    rk = sorted([r for r in rows if r.get("overall") is not None], key=lambda r: -r["overall"])
    return {r["brand"]: i for i, r in enumerate(rk, 1)}


def install_noise(rng):
    cache, shift = {}, {}

    def crit(c, k):
        s = ORIG_CRIT(c, k)
        if s is None:
            return None
        key = (id(c), k)
        if key not in cache:
            cache[key] = rng.gauss(0, .4)
        return min(5.0, max(1.0, s + cache[key]))

    def cons(cat):
        out = {}
        for b, (t, pr) in ORIG_CONS(cat).items():
            if pr is None or t not in ORDER:
                out[b] = (t, pr)
                continue
            key = (cat, b)
            if key not in shift:
                u = rng.random()
                shift[key] = -1 if u < .1 else 1 if u < .2 else 0
            t2 = ORDER[min(3, max(0, ORDER.index(t) + shift[key]))]
            out[b] = (t2, P.TIER_PRIOR[t2])
        return out

    def des(d, cat):
        if d:
            d = dict(d)
            for k in ("resale_score", "demand_score", "insider_score", "fullprice_score", "staying_power", "taste_score"):
                if P.num(d.get(k)) is not None:
                    d[k] = min(10, max(1, P.num(d[k]) + rng.gauss(0, 1.0)))
        return ORIG_DES(d, cat)

    P.crit_score, P.consensus, P.des_score = crit, cons, des


def main():
    rng = random.Random(11)
    acc = {c: {} for c in CATS}
    for _ in range(N):
        install_noise(rng)
        for c in CATS:
            for b, k in ranks(P.score_cat(c)).items():
                acc[c].setdefault(b, []).append(k)
    P.crit_score, P.consensus, P.des_score = ORIG_CRIT, ORIG_CONS, ORIG_DES
    dp = os.path.join(BASE, "site_v3", "data.json")
    D = json.load(open(dp))
    n = 0
    for c in D["categories"]:
        a = acc.get(c["id"])
        for r in c["rows"]:
            for k in ("rk_lo", "rk_hi", "p3"):
                r.pop(k, None)
            if not a or r["b"] not in a:
                continue
            v = sorted(a[r["b"]])
            r["rk_lo"], r["rk_hi"] = v[int(.1 * len(v))], v[int(.9 * len(v)) - 1]
            r["p3"] = round(sum(x <= 3 for x in v) / len(v), 2)
            n += 1
    json.dump(D, open(dp, "w"), ensure_ascii=False, separators=(",", ":"))
    print(f"rank bands: {n} houses, {N} runs")


if __name__ == "__main__":
    main()
