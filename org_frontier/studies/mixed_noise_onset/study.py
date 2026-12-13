"""mixed_noise_onset: does hub output noise p move the input-noise onset eta*?

Model: input_tpm(t, n, eta) (voters copy S exactly; S reads voters through input noise eta), then S's column flipped with probability p.
Prediction (hypotheses.md): onset = first eta where ii(1) > ii(0), with
  p1 = sum_x t(x) eta^|x| (1-eta)^(n-|x|),  P1 = p1 (1-p) + (1-p1) p,  f = sum t / 2^n,  F = f (1-p) + (1-f) p,
  ii(1) = P1 [log2(P1/F) + 1],  ii(0) = (1-P1) [log2((1-P1)/(1-F)) + 1];  just above it Phi = P1 log2(P1/F).
--quick: formula vs the pre-registered table, tpm identity, and exact PyPhi brackets for two cells.
--compute --jobs 2: all 24 cells (6 rules x p in {0, 0.01, 0.05, 0.10}), scores H1-H8, writes results/results.json.
"""
import argparse
import json
import math
import sys
import time
from importlib.metadata import version
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402

TOL = 1e-9
WIDTH = 1e-5
HERE = Path(__file__).parent
CACHE = HERE / "results" / "cache"  # not committed
RULES = {"1of2": ((1, 1), 1), "1of3": ((1, 1, 1), 1), "1of4": ((1,) * 4, 1), "2of4": ((1,) * 4, 2),
         "w211q2": ((2, 1, 1), 2), "w2111q2": ((2, 1, 1, 1), 2)}
ONE_OF_N = ("1of2", "1of3", "1of4")
PS = (0.0, 0.01, 0.05, 0.10)
# pre-registered table (hypotheses.md), 9 decimals
PRE = {
    "1of2": (0.409062235, 0.408939049, 0.408487207, 0.408004795),
    "1of3": (0.357989281, 0.357295475, 0.354957954, 0.352756530),
    "1of4": (0.320830270, 0.318883315, 0.313170004, 0.308627374),
    "2of4": (0.451808471, 0.451775997, 0.451654807, 0.451521757),
    "w211q2": (0.459929629, 0.459918562, 0.459876832, 0.459830235),
    "w2111q2": (0.426717458, 0.426617089, 0.426248906, 0.425855753),
}
QUICK = (("1of2", 0.10), ("1of3", 0.05))


def table_of(w, q):
    n = len(w)
    return tuple(int(sum(wi * ((x >> i) & 1) for i, wi in enumerate(w)) >= q) for x in range(2 ** n))


def p1_of(t, n, e):
    return sum(t[x] * e ** bin(x).count("1") * (1 - e) ** (n - bin(x).count("1")) for x in range(2 ** n))


def PF(t, n, e, p):
    a, f = p1_of(t, n, e), sum(t) / 2 ** n
    return a * (1 - p) + (1 - a) * p, f * (1 - p) + (1 - f) * p


def ii(a, u):
    return a * (math.log2(a / u) + 1) if a > 0 else 0.0


def gap(t, n, e, p):
    big_p, big_f = PF(t, n, e, p)
    return ii(big_p, big_f) - ii(1 - big_p, 1 - big_f)


def root(t, n, p):
    """First eta in (0, 0.5) with gap > 0: scan at 1e-4, then bisect to 1e-13."""
    prev = 1e-6
    if gap(t, n, prev, p) > 0:
        return 0.0
    k = 1
    while prev < 0.5 - 1e-4:
        cur = min(1e-6 + k * 1e-4, 0.5 - 1e-9)
        if gap(t, n, cur, p) > 0:
            lo, hi = prev, cur
            while hi - lo > 1e-13:
                m = (lo + hi) / 2
                lo, hi = (lo, m) if gap(t, n, m, p) > 0 else (m, hi)
            return hi
        prev, k = cur, k + 1
    return None


def phi_formula(t, n, e, p):
    big_p, big_f = PF(t, n, e, p)
    return big_p * math.log2(big_p / big_f)


def tpm_of(name, e, p):
    w, q = RULES[name]
    t, n = table_of(w, q), len(w)
    tpm = input_tpm(t, n, e)
    tpm[:, 0] = (1 - p) * tpm[:, 0] + p * (1 - tpm[:, 0])
    return tpm


def cm_numeric(tpm):
    nn = tpm.shape[1]
    cm = np.zeros((nn, nn), dtype=int)
    for j in range(nn):
        for i in range(nn):
            if any(abs(tpm[s, j] - tpm[s ^ (1 << i), j]) > 1e-12 for s in range(2 ** nn)):
                cm[i, j] = 1
    return cm


def spec_state(ria):
    st = ria.specified_state
    st = tuple(getattr(st, "state", st))
    if len(st) and isinstance(st[0], (tuple, list, np.ndarray)):
        st = tuple(st[0])
    return "".join(str(int(v)) for v in st)


def phi_at(name, p, e):
    f = CACHE / f"{name}_{p!r}_{e!r}.json"
    if f.exists():
        return json.loads(f.read_text())
    n = len(RULES[name][0])
    tpm = tpm_of(name, e, p)
    r = new_big_phi.sia(pyphi.Subsystem(pyphi.Network(tpm, cm=cm_numeric(tpm)), (0,) * (n + 1), nodes=tuple(range(n + 1))))
    d = dict(rule=name, p=p, eta=e, phi=float(r.phi), cause_phi=float(r.cause.phi), effect_phi=float(r.effect.phi),
             eff_state=spec_state(r.effect), partition=str(r.partition).replace("\n", " "))
    CACHE.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(d))
    return d


def neg(d):
    return d["phi"] < -TOL


def bracket(task):
    name, p = task
    w, q = RULES[name]
    t, n = table_of(w, q), len(w)
    pred = root(t, n, p)
    lo, hi = pred - 0.0123, pred + 0.0077
    widen = 0
    while True:
        dl, dh = phi_at(name, p, lo), phi_at(name, p, hi)
        if (not neg(dl)) and neg(dh):
            break
        widen += 1
        if widen > 5:
            return dict(rule=name, p=p, pred=pred, ok=False, widen=widen)
        lo, hi = max(lo - 0.01, 1e-4), min(hi + 0.01, 0.4999)
    while hi - lo > WIDTH:
        m = (lo + hi) / 2
        if neg(phi_at(name, p, m)):
            hi = m
        else:
            lo = m
    dh, dl = phi_at(name, p, hi), phi_at(name, p, lo)
    big_p, big_f = PF(t, n, hi, p)
    return dict(rule=name, p=p, pred=pred, ok=True, widen=widen, lo=lo, hi=hi, mid=(lo + hi) / 2, inside=bool(lo < pred <= hi),
                hi_phi=dh["phi"], hi_effect_phi=dh["effect_phi"], hi_cause_phi=dh["cause_phi"], hi_state=dh["eff_state"],
                hi_partition=dh["partition"], lo_phi=dl["phi"], P1=big_p, F=big_f, hi_formula=phi_formula(t, n, hi, p))


def formula_part():
    ok = True
    for name, (w, q) in RULES.items():
        t, n = table_of(w, q), len(w)
        got = tuple(root(t, n, p) for p in PS)
        match = all(g is not None and abs(round(g, 9) - r) < 1e-12 for g, r in zip(got, PRE[name]))
        ok &= match
        print(f"  {name:8s} formula eta*(p) for p = 0, 0.01, 0.05, 0.10: " + ", ".join(f"{g:.9f}" for g in got)
              + f"  shifts " + ", ".join(f"{g - got[0]:+.3e}" for g in got[1:]) + f"  matches pre-registered table: {'yes' if match else 'NO'}", flush=True)
    ident = all(np.allclose(tpm_of(nm, 0.2, 0.0), input_tpm(table_of(*RULES[nm]), len(RULES[nm][0]), 0.2), atol=0) for nm in RULES)
    print(f"formula table equals hypotheses.md for all 24 cells: {'PASS' if ok else 'FAIL'}; p = 0 tpm equals input_tpm for all 6 rules: "
          f"{'PASS' if ident else 'FAIL'}", flush=True)
    return ok and ident


def show(b):
    if not b["ok"]:
        return f"{b['rule']} p={b['p']}: NO BRACKET after widening"
    return (f"{b['rule']:8s} p={b['p']:<5} predicted {b['pred']:.9f}  bracket ({b['lo']:.9f}, {b['hi']:.9f}]  "
            f"{'INSIDE' if b['inside'] else 'OUTSIDE'}  widen {b['widen']}  Phi(lo) {b['lo_phi']:+.9f}  Phi(hi) {b['hi_phi']:+.9f}  "
            f"formula Phi(hi) {b['hi_formula']:+.9f}  effect {b['hi_effect_phi']:+.9f} cause {b['hi_cause_phi']:+.9f} state {b['hi_state']}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--compute", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    t0 = time.time()
    print(f"pyphi {version('pyphi')}", flush=True)
    fok = formula_part()
    if a.quick:
        res = [bracket((nm, p)) for nm, p in QUICK + (("1of2", 0.0),)]
        for b in res:
            print("  quick " + show(b), flush=True)
        if not (fok and all(b["ok"] and b["inside"] for b in res)):
            raise SystemExit("QUICK CHECK FAILED")
        print("QUICK OK")
        return
    if not a.compute:
        return
    tasks = [(nm, p) for nm in RULES for p in PS]
    with Pool(min(a.jobs, 2)) as pool:
        res = pool.map(bracket, tasks, chunksize=1)
    by = {(b["rule"], b["p"]): b for b in res}
    for b in res:
        print("  " + show(b), flush=True)
    pos = [b for b in res if b["p"] > 0]
    ctl = [b for b in res if b["p"] == 0]
    h2 = all(b["ok"] and b["inside"] for b in ctl)
    h1 = all(b["ok"] and b["inside"] for b in pos)
    h3 = True
    for nm in RULES:
        for p in PS[1:]:
            b, b0 = by[(nm, p)], by[(nm, 0.0)]
            h3 &= b["ok"] and b0["ok"] and ((b["hi"] <= b0["lo"]) if nm in ONE_OF_N else (b["mid"] < b0["mid"]))
    h4 = all(all(by[(nm, PS[i])]["mid"] > by[(nm, PS[i + 1])]["mid"] for i in range(3)) for nm in RULES)
    sh = lambda nm, p: abs(by[(nm, p)]["mid"] - by[(nm, 0.0)]["mid"])  # noqa: E731
    h5 = all(sh("1of2", p) < sh("1of3", p) < sh("1of4", p) for p in PS[1:])
    h7 = all(sh(nm, 0.10) > 1e-3 for nm in ONE_OF_N) and all(sh(nm, 0.10) < 1e-3 for nm in RULES if nm not in ONE_OF_N)
    h6 = all(b["hi_phi"] < -TOL and abs(b["hi_phi"] - b["hi_effect_phi"]) < TOL and b["hi_state"] == "1" + "0" * len(RULES[b["rule"]][0])
             and abs(b["hi_phi"] - b["hi_formula"]) < 1e-6 for b in pos)
    h8 = all(b["hi_cause_phi"] > TOL for b in pos)
    print("measured shift (bracket midpoint minus p = 0 midpoint) vs predicted:", flush=True)
    for nm in RULES:
        print(f"  {nm:8s} " + "; ".join(f"p={p}: {by[(nm, p)]['mid'] - by[(nm, 0.0)]['mid']:+.3e} (pred {PRE[nm][PS.index(p)] - PRE[nm][0]:+.3e})"
                                      for p in PS[1:]), flush=True)
    cuts = sorted({b["hi_partition"] for b in pos})
    print(f"distinct cuts at the 18 upper ends: {len(cuts)}", flush=True)
    for c in cuts:
        print("   cut " + c, flush=True)
    hyp = dict(H1=h1, H2=h2, H3=h3, H4=h4, H5=h5, H6=h6, H7=h7, H8=h8)
    print("SCORES " + ", ".join(f"{k} {'SUPPORTED' if v else 'REFUTED'}" for k, v in hyp.items()), flush=True)
    out = dict(pyphi=version("pyphi"), hypotheses={k: ("SUPPORTED" if v else "REFUTED") for k, v in hyp.items()},
               formula_ok=fok, cells=res, seconds=round(time.time() - t0, 1))
    (HERE / "results").mkdir(exist_ok=True)
    (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
