"""ergodic_n4_triadic_pool: pooled within-triadic link and split share (Round 5).

python org_frontier/studies/ergodic_n4_triadic_pool/study.py --quick     # gate + 4 spot rows + controls + all scoring
No new PyPhi scoring: reuses results/seed71_stream.csv and results/seed89_stream.csv (copied unchanged from
#1453 / #1458). Hypotheses fixed in hypotheses.md (commit 4dbd1032) before this file existed.
"""

from __future__ import annotations

import argparse
import csv
import math
import os
import sys

_REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if _REPO not in sys.path:
    sys.path.insert(0, _REPO)
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
from scipy.stats import rankdata  # noqa: E402

from org_frontier.classifier.classifier import classify_rules  # noqa: E402
from org_frontier.ergodicity._boolean_ergo import (  # noqa: E402
    find_attractors, next_map, rules_memoryless, rules_sticky,
)

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
S71, S89 = os.path.join(RES, "seed71_stream.csv"), os.path.join(RES, "seed89_stream.csv")
LABELS = ("W", "S", "C", "D")
PERM_SEED, N_PERM, BOOT_SEED, N_BOOT, EPS = 7, 2000, 11, 2000, 1e-6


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


def _rho_ranks(ra, rb):
    ra, rb = ra - ra.mean(), rb - rb.mean()
    d = math.sqrt((ra * ra).sum() * (rb * rb).sum())
    return float((ra * rb).sum() / d) if d > 0 else 0.0


def rho(a, b):
    return _rho_ranks(rankdata(a), rankdata(b))


def perm(x, y):
    rx, ry = rankdata(x), rankdata(y)
    obs = _rho_ranks(rx, ry)
    rng = np.random.default_rng(PERM_SEED)
    null = np.array([_rho_ranks(rng.permutation(rx), ry) for _ in range(N_PERM)])
    return obs, (1 + int((null >= obs - 1e-12).sum())) / (N_PERM + 1)


def gate():
    m = classify_rules(rules_memoryless())
    s = classify_rules(rules_sticky())
    ok = (m.structure == "triadic" and abs(m.max_phi - 2) < 1e-6
          and s.structure == "dyadic" and abs(s.max_phi) < 1e-9)
    print(f"gate: memoryless {m.structure} Φ={m.max_phi:.6f}; sticky {s.structure} Φ={s.max_phi:.6f}  "
          f"{'PASS' if ok else 'FAIL'}")
    if not ok:
        raise SystemExit("GATE FAILED")


def arrays(rows):
    return (np.array([float(r["phi"]) for r in rows]), np.array([int(r["n_attractors"]) for r in rows]),
            np.array([float(r["basin_entropy"]) for r in rows]))


def load(path):
    with open(path) as fh:
        return list(csv.DictReader(fh))


def pct(xs):
    lo, hi = np.percentile(xs, [2.5, 97.5])
    return float(lo), float(hi)


def stratified_boot(phi, ind, m):
    """#1458's stratified bootstrap of D (same seed and draw order); also returns the share R."""
    rng = np.random.default_rng(BOOT_SEED)
    gi = [np.flatnonzero(ind == 0), np.flatnonzero(ind == 1)]
    ds, rs = [], []
    for _ in range(N_BOOT):
        i = np.concatenate([rng.choice(g, len(g), replace=True) for g in gi])
        ri, rp = rho(ind[i], m[i]), rho(phi[i], m[i])
        ds.append(ri - 0.8 * rp)
        rs.append(ri / rp)
    return pct(ds), pct(rs)


def score_balanced(tag, rows):
    phi, att, ent = arrays(rows)
    ind = (phi > EPS).astype(int)
    print(f"{tag}: forms={len(rows)} triadic={ind.sum()} dyadic={(1 - ind).sum()}")
    out = {}
    for name, m in (("entropy", ent), ("count", att)):
        rp, rind = rho(phi, m), rho(ind, m)
        d = rind - 0.8 * rp
        (dlo, dhi), (slo, shi) = stratified_boot(phi, ind, m)
        print(f"{tag} {name}: rho(phi)={rp:.4f}; rho(indicator)={rind:.4f}; D={d:+.4f} "
              f"[{dlo:+.4f}, {dhi:+.4f}]; share R={rind / rp:.4f} [{slo:.4f}, {shi:.4f}]")
        out[name] = dict(rp=rp, ri=rind, d=d, dlo=dlo, dhi=dhi, r=rind / rp, rlo=slo, rhi=shi)
    return out


def triadic_boot(tag, rows):
    phi, att, ent = arrays(rows)
    n = len(rows)
    rng = np.random.default_rng(BOOT_SEED)
    be, bc = [], []
    for _ in range(N_BOOT):
        i = rng.integers(0, n, n)
        be.append(rho(phi[i], ent[i]))
        bc.append(rho(phi[i], att[i]))
    be, bc = np.array(be), np.array(bc)
    out = {}
    for name, m, b in (("entropy", ent, be), ("count", att, bc)):
        r, p = perm(phi, m)
        lo, hi = pct(b)
        print(f"{tag} {name}: n={n} rho(phi)={r:.4f} p={p:.4f} 95% bootstrap [{lo:+.4f}, {hi:+.4f}] width {hi - lo:.4f}")
        out[name] = dict(r=r, p=p, lo=lo, hi=hi)
    dlo, dhi = pct(bc - be)
    diff = out["count"]["r"] - out["entropy"]["r"]
    print(f"{tag} paired difference count-entropy={diff:+.4f} 95% bootstrap [{dlo:+.4f}, {dhi:+.4f}]")
    out["diff"] = dict(d=diff, lo=dlo, hi=dhi)
    return out


def tri_call(o):
    if o["lo"] >= 0.20:
        return "LADDER_N4"
    if o["lo"] > 0 and o["hi"] < 0.20:
        return "WEAK_LADDER_N4_PINNED"
    return "NO_LADDER_N4" if o["lo"] <= 0 <= o["hi"] else "LADDER_AMBIGUOUS"


def share_call(o):
    return "BAR_CLEARED" if o["rlo"] >= 0.80 else "BAR_FAILED" if o["rhi"] < 0.80 else "BAR_UNRESOLVED"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true", help="accepted for CI parity; the full analysis always runs")
    ap.parse_args()
    gate()
    s71, s89 = load(S71), load(S89)
    tri = lambda rows: [r for r in rows if float(r["phi"]) > EPS]  # noqa: E731
    dya = lambda rows: [r for r in rows if float(r["phi"]) <= EPS]  # noqa: E731
    t71, t89, d71, d89 = tri(s71), tri(s89), dya(s71), dya(s89)
    bad = 0
    for r in (t71[0], d71[0], t89[0], d89[0]):
        spec = tuple(map(int, r["spec"].split("-")))
        bad += any(str(v) != r[k] for k, v in measure(spec).items())
    print(f"quick recompute: {4 - bad}/4 rows match (first triadic and dyadic row of seed 71 and seed 89)")
    if bad:
        raise SystemExit("QUICK MISMATCH")
    pool = t71 + t89
    ok = ((len(t71), len(d71), len(t89), len(d89), len(pool)) == (877, 100, 2110, 200, 2987)
          and len({r["spec"] for r in s71 + s89}) == len(s71) + len(s89))
    print(f"counts: seed71 {len(t71)} triadic / {len(d71)} dyadic; seed89 {len(t89)} / {len(d89)}; "
          f"pooled triadic {len(pool)}; no duplicate specs: {'PASS' if ok else 'FAIL'}")
    if not ok:
        raise SystemExit("COUNT CHECK FAILED")
    fresh = d71[:100] + d89[:200] + t71[:100] + t89[:200]
    assert len(fresh) == 600 and len({r["spec"] for r in fresh}) == 600
    # controls: #1458
    c = score_balanced("control fresh600 (#1458)", fresh)
    got = tuple(round(c[m][k], 4) for m in ("entropy", "count") for k in ("rp", "ri", "d", "dlo", "dhi"))
    ok = got == (0.1987, 0.1751, 0.0162, -0.0151, 0.0499, 0.2643, 0.2357, 0.0242, -0.0065, 0.0545)
    r89 = triadic_boot("control seed89-first-200-triadic (#1458)", t89[:200])
    ok = ok and (round(r89["entropy"]["r"], 4), round(r89["entropy"]["p"], 4), round(r89["count"]["r"], 4),
                 round(r89["count"]["p"], 4)) == (0.1395, 0.0220, 0.1922, 0.0030)
    print(f"control #1458 reproduced: {'PASS' if ok else 'FAIL'}")
    if not ok:
        raise SystemExit("CONTROL FAILED")
    # part (a)
    P = triadic_boot("pooled2987", pool)
    A71 = triadic_boot("seed71-triadic877", t71)
    A89 = triadic_boot("seed89-triadic2110", t89)
    ex = triadic_boot("descriptive pooled-minus-balanced-300", [r for r in pool if r not in t71[:100] and r not in t89[:200]])
    # part (b)
    B = score_balanced("share fresh600", fresh)
    E, C = P["entropy"], P["count"]
    hs = {"H1": 0.10 <= E["r"] <= 0.17 and E["lo"] > 0, "H2": 0.14 <= C["r"] <= 0.22 and C["lo"] > 0,
          "H3": E["hi"] - E["lo"] <= 0.08 and C["hi"] - C["lo"] <= 0.08,
          "H4": E["hi"] < 0.20 and C["hi"] < 0.20,
          "H5": P["diff"]["d"] > 0 and P["diff"]["lo"] > 0,
          "H6": all(x[m]["lo"] > 0 for x in (A71, A89) for m in ("entropy", "count")),
          "H7": 0.80 <= B["entropy"]["r"] <= 0.95, "H8": 0.80 <= B["count"]["r"] <= 0.95,
          "H9": B["entropy"]["rlo"] < 0.80 and B["count"]["rlo"] < 0.80,
          "H10": all(B[m]["rlo"] <= 1.0 <= B[m]["rhi"] for m in ("entropy", "count"))}
    for k, b in hs.items():
        print(f"{k}: {'SUPPORTED' if b else 'REFUTED'}")
    print(f"verdict: within-triadic entropy {tri_call(E)}; count {tri_call(C)}; "
          f"share entropy {share_call(B['entropy'])}; count {share_call(B['count'])}")


if __name__ == "__main__":
    main()
