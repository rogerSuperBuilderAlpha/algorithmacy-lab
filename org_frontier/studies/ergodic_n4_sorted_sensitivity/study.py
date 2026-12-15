"""ergodic_n4_sorted_sensitivity: does any stratifier built from the sorted node-sensitivity vector mask Φ's link to fixed points in both samples?

python org_frontier/studies/ergodic_n4_sorted_sensitivity/study.py --quick
Reuses results/seed71_stream.csv, seed89_stream.csv (copied unchanged from #1469/#1470) and seed107_stream.csv (copied
unchanged from #1471); no PyPhi scoring beyond the gate and two spot rows.
Stratifiers, strata rule, call rules and predictions fixed in hypotheses.md (commit fbf7692c) before this file existed.
"""

from __future__ import annotations

import argparse
import collections
import csv
import math
import os
import sys

_REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if _REPO not in sys.path:
    sys.path.insert(0, _REPO)
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
from scipy.stats import chi2, rankdata  # noqa: E402

from org_frontier.classifier.classifier import classify_rules  # noqa: E402
from org_frontier.ergodicity._boolean_ergo import (  # noqa: E402
    find_attractors, next_map, rules_memoryless, rules_sticky,
)

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
S71, S89, S107 = (os.path.join(RES, f"seed{s}_stream.csv") for s in (71, 89, 107))
LABELS = ("W", "S", "C", "D")
BOOT_SEED, N_BOOT, EPS = 11, 2000, 1e-6
MIN_CELL = 30


def rules_of(spec):
    out = []
    for j in range(4):
        o = [i for i in range(4) if i != j]
        out.append(lambda x, o=o, t=spec[j]: (t >> (x[o[0]] | (x[o[1]] << 1) | (x[o[2]] << 2))) & 1)
    return out


def measure(spec):
    rules = rules_of(spec)
    v = classify_rules(rules, labels=LABELS)
    atts = find_attractors(next_map(rules, 4))
    ent = -sum((len(b) / 16) * math.log2(len(b) / 16) for _, b in atts if b)
    return {"spec": "-".join(map(str, spec)), "phi": f"{v.max_phi:.6f}", "n_attractors": len(atts),
            "basin_entropy": f"{ent:.6f}"}


def dynamics(spec):
    """(attractor count, basin entropy, fixed points, cycles)."""
    atts = find_attractors(next_map(rules_of(spec), 4))
    ent = -sum((len(b) / 16) * math.log2(len(b) / 16) for _, b in atts if b)
    cyc = sum(1 for c, _ in atts if len(c) >= 2)
    return len(atts), ent, len(atts) - cyc, cyc


def sens_f9(spec):
    """Integer node sensitivities 8*s_j (sorted descending) and F9 n_negative_mutual_pairs, as in #1461-#1471."""
    s8, edge = [], {}
    for j, t in enumerate(spec):
        f = [(t >> x) & 1 for x in range(8)]
        s8.append(sum(f[x] != f[x ^ (1 << i)] for x in range(8) for i in range(3)))
        o = [i for i in range(4) if i != j]
        for k in range(3):
            d = {f[x | (1 << k)] - f[x] for x in range(8) if not (x >> k) & 1}
            edge[(j, o[k])] = None if d == {0} else 1 if d <= {0, 1} else -1 if d <= {0, -1} else 0
    f9 = 0
    for i in range(4):
        for j in range(i + 1, 4):
            a, b = edge[(i, j)], edge[(j, i)]
            f9 += a is not None and b is not None and a != 0 and b != 0 and a * b == -1
    return sorted(s8, reverse=True), int(f9)


def gate():
    m = classify_rules(rules_memoryless())
    s = classify_rules(rules_sticky())
    ok = (m.structure == "triadic" and abs(m.max_phi - 2) < 1e-6
          and s.structure == "dyadic" and abs(s.max_phi) < 1e-9)
    print(f"gate: memoryless {m.structure} Φ={m.max_phi:.6f}; sticky {s.structure} Φ={s.max_phi:.6f}  "
          f"{'PASS' if ok else 'FAIL'}")
    if not ok:
        raise SystemExit("GATE FAILED")


def load(path):
    with open(path) as fh:
        return list(csv.DictReader(fh))


def pct(xs):
    lo, hi = np.nanpercentile(xs, [2.5, 97.5])
    return float(lo), float(hi)


def pearson(a, b):
    a, b = a - a.mean(), b - b.mean()
    d = math.sqrt(float((a * a).sum() * (b * b).sum()))
    return float((a * b).sum() / d) if d > 0 else 0.0


def rho(a, b):
    return pearson(rankdata(a), rankdata(b))


def codes(*cols):
    m = np.stack(cols, axis=1)
    return np.unique(m, axis=0, return_inverse=True)[1].reshape(-1)


def segments(lab):
    order = np.argsort(lab, kind="stable")
    ls = lab[order]
    return order, np.split(np.arange(len(ls)), np.flatnonzero(np.diff(ls)) + 1)


def pooled(x, y, lab, per=False):
    order, segs = segments(lab)
    xs, ys = x[order], y[order]
    cx, cy, rs, ns = [], [], [], []
    for s in segs:
        rx, ry = rankdata(xs[s]), rankdata(ys[s])
        rx, ry = rx - rx.mean(), ry - ry.mean()
        cx.append(rx)
        cy.append(ry)
        if per:
            d = math.sqrt(float((rx * rx).sum() * (ry * ry).sum()))
            rs.append(float((rx * ry).sum() / d) if d > 0 else float("nan"))
            ns.append(len(s))
    r = pearson(np.concatenate(cx), np.concatenate(cy))
    return (r, rs, ns) if per else r


def cochran(per, ns):
    pairs = [(r, n) for r, n in zip(per, ns) if not math.isnan(r)]
    z = np.arctanh(np.clip([r for r, _ in pairs], -0.999999, 0.999999))
    w = (np.array([n for _, n in pairs]) - 3) / 1.06
    zb = (w * z).sum() / w.sum()
    q = float((w * (z - zb) ** 2).sum())
    return q, float(chi2.sf(q, len(pairs) - 1))


def fmt(v, c):
    return f"{v:+.4f} [{c[0]:+.4f}, {c[1]:+.4f}]"


def run_set(phi, f6, schemes, diffs):
    """schemes: name -> label array on the same forms. Returns obs, ci, descriptive, diff obs, diff ci, diff draws."""
    rng = np.random.default_rng(BOOT_SEED)
    obs = {k: pooled(phi, f6, lab) for k, lab in schemes.items()}
    draws = {k: [] for k in schemes}
    n = len(phi)
    for _ in range(N_BOOT):
        i = rng.integers(0, n, n)
        for k, lab in schemes.items():
            draws[k].append(pooled(phi[i], f6[i], lab[i]))
    ci = {k: pct(v) for k, v in draws.items()}
    dobs = {(a, b): obs[a] - obs[b] for a, b in diffs}
    ddr = {(a, b): np.array(draws[a]) - np.array(draws[b]) for a, b in diffs}
    dci = {k: pct(v) for k, v in ddr.items()}
    desc = {}
    for k, lab in schemes.items():
        _, rs, ns = pooled(phi, f6, lab, per=True)
        defined = [v for v in rs if not math.isnan(v)]
        q, p = cochran(rs, ns) if len(defined) > 1 else (float("nan"), float("nan"))
        desc[k] = dict(strata=len(rs), defined=len(defined), pos=sum(1 for v in defined if v > 0), q=q, p=p)
    return obs, ci, desc, dobs, dci, ddr


# pre-registered stratifiers: functions of the sorted integer sensitivity vector v = (v1 >= v2 >= v3 >= v4)
STRAT = {
    "B1": ("(v1+v2, v3+v4)", lambda v: (v[0] + v[1], v[2] + v[3])),
    "B2": ("v1+v2 (two largest)", lambda v: (v[0] + v[1],)),
    "B3": ("v3+v4 (two smallest)", lambda v: (v[2] + v[3],)),
    "B4": ("(v1, v4) largest and smallest", lambda v: (v[0], v[3])),
    "B5": ("(v2, v3) middle two", lambda v: (v[1], v[2])),
    "B6": ("(v1+v4, v2+v3) outer and inner sums", lambda v: (v[0] + v[3], v[1] + v[2])),
    "B7": ("(v3, nodes with s>1.5)", lambda v: (v[2], sum(x > 12 for x in v))),
    "N1": ("nodes with s>1.0", lambda v: (sum(x > 8 for x in v),)),
    "N2": ("nodes with s>2.0", lambda v: (sum(x > 16 for x in v),)),
    "N3": ("nodes with s>1.5 (ref #1470 A3)", lambda v: (sum(x > 12 for x in v),)),
    "A5": ("v3 third-largest (ref #1470 A5)", lambda v: (v[2],)),
}
NEW = ("B1", "B2", "B3", "B4", "B5", "B6", "B7", "N1", "N2")
ORDER = NEW + ("N3", "A5")


def prep(rows):
    specs = [tuple(map(int, r["spec"].split("-"))) for r in rows]
    dyn = [dynamics(s) for s in specs]
    sf = [sens_f9(s) for s in specs]
    return dict(rows=rows, specs=specs, dyn=dyn, v=[a for a, _ in sf], f9=np.array([b for _, b in sf]),
                phi=np.array([float(r["phi"]) for r in rows]), f6=np.array([d[2] for d in dyn], float),
                f4=np.array([sum(a) for a, _ in sf]))


def analyse(tag, d):
    """All stratifiers on one sample. Returns dict key -> result."""
    joint = codes(d["f4"], d["f9"])
    cj = collections.Counter(joint.tolist())
    idx = np.flatnonzero(np.isin(joint, [k for k, c in cj.items() if c >= MIN_CELL]))
    phi, f6 = d["phi"][idx], d["f6"][idx]
    f4c = codes(d["f4"][idx])
    out = {"_n_common": len(idx), "_cells": sum(1 for c in cj.values() if c >= MIN_CELL)}
    # F4 reference on the whole common set
    o, c, ds, do, dc, dd = run_set(phi, f6, {"UN": np.zeros(len(idx), int), "F4": f4c}, [("F4", "UN")])
    out["F4"] = dict(n=len(idx), levels=len(set(f4c.tolist())), used=len(set(f4c.tolist())), none=o["UN"], f4=o["F4"],
                     dobs=do[("F4", "UN")], dci=dc[("F4", "UN")], ddraw=dd[("F4", "UN")], none_ci=c["UN"], f4_ci=c["F4"],
                     pos=ds["F4"]["pos"], defined=ds["F4"]["defined"], p=ds["F4"]["p"])
    print(f"{tag} common set: {len(idx)} forms in {out['_cells']} (F4,F9) cells with >= {MIN_CELL}")
    print(f"{tag} [F4 ref] strata {out['F4']['used']}; none {fmt(o['UN'], c['UN'])}; F4-alone {fmt(o['F4'], c['F4'])}; "
          f"F4 - none = {fmt(do[('F4', 'UN')], dc[('F4', 'UN')])}; strata positive {ds['F4']['pos']}/{ds['F4']['defined']}; "
          f"Cochran Q p={ds['F4']['p']:.4f}")
    for key in ORDER:
        name, fn = STRAT[key]
        cols = [np.array([fn(d["v"][i])[j] for i in idx]) for j in range(len(fn(d["v"][idx[0]])))]
        xc = codes(*cols)
        cnt = collections.Counter(xc.tolist())
        used = np.isin(xc, [k for k, c_ in cnt.items() if c_ >= MIN_CELL])
        n_levels, n_used = len(cnt), sum(1 for c_ in cnt.values() if c_ >= MIN_CELL)
        sub = {"UN": np.zeros(int(used.sum()), int), "F4": f4c[used], key: xc[used]}
        o, c, ds, do, dc, dd = run_set(phi[used], f6[used], sub, [(key, "UN"), (key, "F4"), ("F4", "UN")])
        gain = do[(key, "UN")] / do[("F4", "UN")] if abs(do[("F4", "UN")]) > 1e-12 else float("nan")
        xu, xf = dc[(key, "UN")], dc[(key, "F4")]
        if xf[0] > 0:
            cl = "EXCEEDS_F4"
        elif xu[0] > 0:
            cl = "REPRODUCES" if xf[0] <= 0 <= xf[1] else ("PARTIAL" if xf[1] < 0 else "EXCEEDS_F4")
        else:
            cl = "NOT_MASKING"
        print(f"{tag} [{key} {name}] strata used {n_used} of {n_levels} levels, covering {int(used.sum())} forms; "
              f"pooled rho(phi,F6)={fmt(o[key], c[key])}; none {o['UN']:+.4f}; F4-alone {o['F4']:+.4f}; "
              f"strata positive {ds[key]['pos']}/{ds[key]['defined']}; Cochran Q p={ds[key]['p']:.4f}")
        print(f"{tag} [{key}] paired {key} - none = {fmt(do[(key, 'UN')], xu)}; {key} - F4-alone = "
              f"{fmt(do[(key, 'F4')], xf)}; F4 - none on same forms = {do[('F4', 'UN')]:+.4f}; gain ratio vs F4 = {gain:.3f}  -> {cl}")
        out[key] = dict(n=int(used.sum()), levels=n_levels, used=n_used, pooled=o[key], pooled_ci=c[key], none=o["UN"],
                        f4=o["F4"], gain_un=do[(key, "UN")], ci_un=xu, gain_f4=do[(key, "F4")], ci_f4=xf, cl=cl,
                        ddraw=dd[(key, "UN")], masks=xu[0] > 0)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true", help="accepted for CI parity; the full analysis always runs")
    ap.parse_args()
    gate()
    s71, s89, s107 = load(S71), load(S89), load(S107)
    tri = lambda rows: [r for r in rows if float(r["phi"]) > EPS]  # noqa: E731
    t71, t89, t107 = tri(s71), tri(s89), tri(s107)
    bad = 0
    for r in (t71[0], t107[0]):
        spec = tuple(map(int, r["spec"].split("-")))
        bad += any(str(v) != r[k] for k, v in measure(spec).items())
    print(f"quick recompute: {2 - bad}/2 rows match (first triadic row of seed 71 and seed 107)")
    if bad:
        raise SystemExit("QUICK MISMATCH")
    old_rows = t71 + t89
    od, fd = prep(old_rows), prep(t107)
    old_specs = {r["spec"] for r in old_rows}
    ov = sum(r["spec"] in old_specs for r in t107)
    ok = (len(t71), len(t89), len(old_rows), len({r["spec"] for r in old_rows})) == (877, 2110, 2987, 2987)
    ok = ok and (len(s107), len(t107), len({r["spec"] for r in t107}), ov) == (1953, 1800, 1800, 0)
    for d in (od, fd):
        ok = ok and all(x[0] == int(r["n_attractors"]) and abs(x[1] - float(r["basin_entropy"])) < 5e-7 and x[0] - x[3] == x[2]
                        for x, r in zip(d["dyn"], d["rows"]))
        ok = ok and all(sum(v) == f for v, f in zip(d["v"], d["f4"]))
    print(f"counts: OLD seed71 {len(t71)} + seed89 {len(t89)} = {len(old_rows)} triadic; FRESH seed107 {len(s107)} scored, "
          f"{len(t107)} triadic; overlap FRESH-OLD {ov}; duplicates none; attractor count and basin entropy recomputed from spec "
          f"equal the CSV, attractor count - cycles = fixed points, sum of node sensitivities = F4 for all: {'PASS' if ok else 'FAIL'}")
    if not ok:
        raise SystemExit("COUNT/RECOMPUTE CHECK FAILED")
    c_old, c_fresh = round(rho(od["phi"], od["f6"]), 4), round(rho(fd["phi"], fd["f6"]), 4)
    print(f"control all-forms rho(phi,F6): OLD {c_old:+.4f} (want +0.0282), FRESH {c_fresh:+.4f} (want +0.0509): "
          f"{'PASS' if (c_old, c_fresh) == (0.0282, 0.0509) else 'FAIL'}")
    ro = analyse("OLD", od)
    rf = analyse("FRESH", fd)
    ctl = [(len(od["phi"]) and ro["_n_common"] == 2629 and round(ro["F4"]["none"], 4) == 0.0406 and round(ro["F4"]["f4"], 4) == 0.0877),
           (ro["A5"]["n"] == 2613 and round(ro["A5"]["pooled"], 4) == 0.0779),
           (ro["N3"]["n"] == 2629 and round(ro["N3"]["pooled"], 4) == 0.0700),
           (rf["_n_common"] == 1566 and round(rf["F4"]["none"], 4) == 0.0701 and round(rf["F4"]["f4"], 4) == 0.0722)]
    print(f"control #1469 on OLD: 2629 forms, none {ro['F4']['none']:+.4f}, F4-alone {ro['F4']['f4']:+.4f}: {'PASS' if ctl[0] else 'FAIL'}")
    print(f"control #1470 on OLD: A5 {ro['A5']['pooled']:+.4f} on {ro['A5']['n']} forms, N3 {ro['N3']['pooled']:+.4f} on "
          f"{ro['N3']['n']} forms: {'PASS' if ctl[1] and ctl[2] else 'FAIL'}")
    print(f"control #1471 on FRESH: {rf['_n_common']} forms, none {rf['F4']['none']:+.4f}, F4-alone {rf['F4']['f4']:+.4f}: "
          f"{'PASS' if ctl[3] else 'FAIL'}")
    if not (c_old == 0.0282 and c_fresh == 0.0509 and all(ctl)):
        raise SystemExit("CONTROL FAILED")
    # --- across samples
    print("cross-sample (X - none, point [95% interval]):")
    dd = {}
    for key in ("F4",) + ORDER:
        a, b = ro[key], rf[key]
        ga, gb = (a["dobs"], b["dobs"]) if key == "F4" else (a["gain_un"], b["gain_un"])
        ca, cb = (a["dci"], b["dci"]) if key == "F4" else (a["ci_un"], b["ci_un"])
        dci = pct(a["ddraw"] - b["ddraw"])
        dd[key] = (ga - gb, dci)
        ma, mb = ca[0] > 0, cb[0] > 0
        verdict = "CONSISTENT" if ma and mb else "OLD_ONLY" if ma else "FRESH_ONLY" if mb else "NEITHER"
        same = "SAME_DIRECTION" if ga > 0 and gb > 0 else "DIFFERENT_DIRECTION"
        a["verdict"] = verdict
        print(f"  [{key}] OLD {fmt(ga, ca)}; FRESH {fmt(gb, cb)}; D = OLD - FRESH = {fmt(ga - gb, dci)}; {verdict}; {same}")
    new = [k for k in NEW]
    mo = lambda k: ro[k]["masks"]  # noqa: E731
    mf = lambda k: rf[k]["masks"]  # noqa: E731
    lower = sum(1 for k in ORDER if rf[k]["gain_un"] < ro[k]["gain_un"])
    hs = {"H1": mo("B1"), "H2": mf("B1"), "H3": mo("B2"), "H4": mo("B3"), "H5": mo("N1"), "H6": mo("N2"),
          "H7": any(mo(k) and mf(k) for k in new), "H8": mf("N3"), "H9": mf("A5"), "H10": lower >= 9,
          "H11": all(r[k]["ci_f4"][0] <= 0 for k in new for r in (ro, rf)),
          "H12": ro["B1"]["ci_f4"][0] <= 0 <= ro["B1"]["ci_f4"][1], "H13": dd["F4"][1][0] > 0}
    print(f"stratifiers (of 11) whose FRESH X - none is below the OLD one: {lower}")
    print("calls OLD: " + "; ".join(f"{k} {ro[k]['cl']}" for k in ORDER))
    print("calls FRESH: " + "; ".join(f"{k} {rf[k]['cl']}" for k in ORDER))
    print("verdicts: " + "; ".join(f"{k} {ro[k]['verdict']}" for k in ("F4",) + ORDER))
    for h, v in hs.items():
        print(f"{h}: {'TRUE' if v else 'FALSE'}")


if __name__ == "__main__":
    main()
