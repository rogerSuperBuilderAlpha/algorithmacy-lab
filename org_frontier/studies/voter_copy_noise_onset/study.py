"""voter_copy_noise_onset: how does voter-copy noise q move the input-noise onset eta*?

Model: org_frontier.studies.dummy_party_noise.run.noisy_tpm(w, quota, eta, q): input_tpm(t, n, eta), then every voter column flipped with probability q.
Prediction (hypotheses.md): onset = first eta where ii(1) > ii(0), with
  p1 = sum_x t(x) eta^|x| (1-eta)^(n-|x|), f = sum t / 2^n, c(q, n) = log2(2 / (1 + (q/(1-q))^n)),
  ii(1) = p1 [log2(p1/f) + c],  ii(0) = (1-p1) [log2((1-p1)/(1-f)) + c];  just above it Phi = (1-q)^n p1 log2(p1/f).
--quick: formula vs the pre-registered table, tpm identity, window alignment check, exact PyPhi brackets for three cells.
--compute --jobs 2: all 36 cells (6 rules x q in {0, 0.01, 0.05, 0.10, 0.20, 0.30}), scores H1-H8, writes results/results.json.
"""
import argparse
import json
import math
import os
import sys
from importlib.metadata import version
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.studies.dummy_party_noise.run import noisy_tpm  # noqa: E402

TOL = 1e-9
WIDTH = 1e-5
HERE = Path(__file__).parent
CACHE = HERE / "results" / "cache"  # not committed
RULES = {"1of2": ((1, 1), 1), "1of3": ((1, 1, 1), 1), "1of4": ((1,) * 4, 1), "2of4": ((1,) * 4, 2),
         "w211q2": ((2, 1, 1), 2), "w2111q2": ((2, 1, 1, 1), 2)}
RNAMES = tuple(RULES)
QS = (0.0, 0.01, 0.05, 0.10, 0.20, 0.30)
# pre-registered table (hypotheses.md), 9 decimals, columns in QS order
PRE = {
    "1of2": (0.409062235, 0.409069510, 0.409259831, 0.409944031, 0.413558424, 0.422535285),
    "1of3": (0.357989281, 0.357989380, 0.358003289, 0.358121110, 0.359495038, 0.365673603),
    "1of4": (0.320830270, 0.320830271, 0.320831063, 0.320846019, 0.321234248, 0.324343810),
    "2of4": (0.451808471, 0.451808471, 0.451808774, 0.451814480, 0.451962535, 0.453143571),
    "w211q2": (0.459929629, 0.459929664, 0.459934537, 0.459975815, 0.460456452, 0.462601447),
    "w2111q2": (0.426717458, 0.426717458, 0.426717903, 0.426726313, 0.426944507, 0.428685806),
}
QUICK = (("1of2", 0.20), ("1of3", 0.05), ("w211q2", 0.30), ("1of2", 0.0))
RESOLV = 2e-5  # predicted shift (or consecutive-q difference) that counts as resolvable


def table_of(w, quota):
    n = len(w)
    return tuple(int(sum(wi * ((x >> i) & 1) for i, wi in enumerate(w)) >= quota) for x in range(2 ** n))


def p1_of(t, n, e):
    return sum(t[x] * e ** bin(x).count("1") * (1 - e) ** (n - bin(x).count("1")) for x in range(2 ** n))


def cq(q, n):
    return math.log2(2 / (1 + (q / (1 - q)) ** n))


def ii(a, u, c):
    return a * (math.log2(a / u) + c) if a > 0 else 0.0


def gap(t, n, e, q):
    a, f, c = p1_of(t, n, e), sum(t) / 2 ** n, cq(q, n)
    return ii(a, f, c) - ii(1 - a, 1 - f, c)


def root(t, n, q):
    """First eta in (0, 0.5) with gap > 0: scan at 1e-4, then bisect to 1e-13."""
    prev = 1e-6
    if gap(t, n, prev, q) > 0:
        return 0.0
    k = 1
    while prev < 0.5 - 1e-4:
        cur = min(1e-6 + k * 1e-4, 0.5 - 1e-9)
        if gap(t, n, cur, q) > 0:
            lo, hi = prev, cur
            while hi - lo > 1e-13:
                m = (lo + hi) / 2
                lo, hi = (lo, m) if gap(t, n, m, q) > 0 else (m, hi)
            return hi
        prev, k = cur, k + 1
    return None


def phi_formula(t, n, e, q):
    a, f = p1_of(t, n, e), sum(t) / 2 ** n
    return (1 - q) ** n * a * math.log2(a / f)


def window(name, q, pred):
    """Pre-registered asymmetric window whose offsets vary by cell (hypotheses.md, Protocol)."""
    u = (7 * RNAMES.index(name) + 3 * QS.index(q)) % 11
    return pred - (0.0103 + 0.00137 * u), pred + (0.0069 + 0.00113 * u)


def grid_distance(lo, hi, pred, depth=12):
    step = (hi - lo) / 2 ** depth
    k = (pred - lo) / step
    return abs(k - round(k)) * step


def tpm_of(name, e, q):
    w, quota = RULES[name]
    return noisy_tpm(w, quota, e, q)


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


def phi_at(name, q, e):
    f = CACHE / f"{name}_{q!r}_{e!r}.json"
    if f.exists():
        return json.loads(f.read_text())
    n = len(RULES[name][0])
    tpm = tpm_of(name, e, q)
    r = new_big_phi.sia(pyphi.Subsystem(pyphi.Network(tpm, cm=cm_numeric(tpm)), (0,) * (n + 1), nodes=tuple(range(n + 1))))
    d = dict(rule=name, q=q, eta=e, phi=float(r.phi), cause_phi=float(r.cause.phi), effect_phi=float(r.effect.phi),
             eff_state=spec_state(r.effect), partition=str(r.partition).replace("\n", " "))
    CACHE.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(d))
    return d


def neg(d):
    return d["phi"] < -TOL


def bracket(task):
    name, q = task
    w, quota = RULES[name]
    t, n = table_of(w, quota), len(w)
    pred = root(t, n, q)
    lo, hi = window(name, q, pred)
    widen = 0
    while True:
        dl, dh = phi_at(name, q, lo), phi_at(name, q, hi)
        if (not neg(dl)) and neg(dh):
            break
        widen += 1
        if widen > 5:
            return dict(rule=name, q=q, pred=pred, ok=False, widen=widen)
        lo, hi = max(lo - 0.01, 1e-4), min(hi + 0.01, 0.4999)
    lo0, hi0 = lo, hi
    while hi - lo > WIDTH:
        m = (lo + hi) / 2
        if neg(phi_at(name, q, m)):
            hi = m
        else:
            lo = m
    dh, dl = phi_at(name, q, hi), phi_at(name, q, lo)
    return dict(rule=name, q=q, pred=pred, ok=True, widen=widen, lo=lo, hi=hi, mid=(lo + hi) / 2, inside=bool(lo < pred <= hi),
                hi_phi=dh["phi"], hi_effect_phi=dh["effect_phi"], hi_cause_phi=dh["cause_phi"], hi_state=dh["eff_state"],
                hi_partition=dh["partition"], lo_state=dl["eff_state"], lo_phi=dl["phi"], p1=p1_of(t, n, hi),
                hi_formula=phi_formula(t, n, hi, q), start_window=[lo0, hi0])


def formula_part():
    ok, align_min = True, 1.0
    for name, (w, quota) in RULES.items():
        t, n = table_of(w, quota), len(w)
        got = tuple(root(t, n, q) for q in QS)
        match = all(g is not None and abs(round(g, 9) - r) < 1e-12 for g, r in zip(got, PRE[name]))
        ok &= match
        for q, g in zip(QS, got):
            align_min = min(align_min, grid_distance(*window(name, q, g), g))
        print(f"  {name:8s} formula eta*(q), q = 0, 0.01, 0.05, 0.10, 0.20, 0.30: " + ", ".join(f"{g:.9f}" for g in got)
              + f"  matches pre-registered table: {'yes' if match else 'NO'}", flush=True)
    ident = all(np.array_equal(tpm_of(nm, 0.2, 0.0), input_tpm(table_of(*RULES[nm]), len(RULES[nm][0]), 0.2)) for nm in RULES)
    aligned = align_min >= 1e-7
    nres = sum(PRE[nm][i] - PRE[nm][0] >= RESOLV for nm in RULES for i in range(1, 6))
    npairs = sum(PRE[nm][i + 1] - PRE[nm][i] >= RESOLV for nm in RULES for i in range(5))
    print(f"formula table equals hypotheses.md for all 36 cells: {'PASS' if ok else 'FAIL'}; q = 0 tpm equals input_tpm for all 6 rules: "
          f"{'PASS' if ident else 'FAIL'}; prediction at least 1e-7 from every depth-12 bisection grid point of its window: "
          f"{'PASS' if aligned else 'FAIL'}; resolvable cells {nres} (pre-registered 16), resolvable consecutive pairs {npairs} (pre-registered 16)", flush=True)
    return ok and ident and aligned and nres == 16 and npairs == 16


def show(b):
    if not b["ok"]:
        return f"{b['rule']} q={b['q']}: NO BRACKET after widening"
    return (f"{b['rule']:8s} q={b['q']:<5} predicted {b['pred']:.9f}  bracket ({b['lo']:.9f}, {b['hi']:.9f}]  "
            f"{'INSIDE' if b['inside'] else 'OUTSIDE'}  widen {b['widen']}  Phi(lo) {b['lo_phi']:+.9f}  Phi(hi) {b['hi_phi']:+.9f}  "
            f"formula Phi(hi) {b['hi_formula']:+.9f}  effect {b['hi_effect_phi']:+.9f} cause {b['hi_cause_phi']:+.9f} state {b['lo_state']}->{b['hi_state']}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--compute", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    print(f"pyphi {version('pyphi')}", flush=True)
    fok = formula_part()
    if a.quick:
        res = [bracket(c) for c in QUICK]
        for b in res:
            print("  quick " + show(b), flush=True)
        if not (fok and all(b["ok"] and b["inside"] for b in res)):
            raise SystemExit("QUICK CHECK FAILED")
        print("QUICK OK")
        return
    if not a.compute:
        return
    tasks = [(nm, q) for nm in RULES for q in QS]
    with Pool(min(a.jobs, 2)) as pool:
        res = pool.map(bracket, tasks, chunksize=1)
    by = {(b["rule"], b["q"]): b for b in res}
    for b in res:
        print("  " + show(b), flush=True)
    pos = [b for b in res if b["q"] > 0]
    ctl = [b for b in res if b["q"] == 0]
    allok = all(b["ok"] for b in res)
    h2 = allok and all(b["inside"] for b in ctl)
    h1 = allok and all(b["inside"] for b in pos)
    res_cells = [(nm, q) for nm in RULES for i, q in enumerate(QS) if i > 0 and PRE[nm][i] - PRE[nm][0] >= RESOLV]
    h3 = allok and all(by[(nm, q)]["lo"] >= by[(nm, 0.0)]["hi"] for nm, q in res_cells)
    pairs = [(nm, QS[i], QS[i + 1]) for nm in RULES for i in range(5) if PRE[nm][i + 1] - PRE[nm][i] >= RESOLV]
    h4 = allok and all(by[(nm, b)]["lo"] >= by[(nm, a_)]["hi"] for nm, a_, b in pairs)
    h5 = allok and all(b["hi_state"] == "1" + "0" * len(RULES[b["rule"]][0]) and b["lo_state"] == "0" * (len(RULES[b["rule"]][0]) + 1) for b in res)
    h6 = allok and all(b["hi_phi"] < -TOL and abs(b["hi_phi"] - b["hi_effect_phi"]) < TOL and abs(b["hi_phi"] - b["hi_formula"]) < 1e-6 for b in res)
    h7 = allok and all(b["hi_partition"] == by[(b["rule"], 0.0)]["hi_partition"] for b in pos)
    h8 = allok and all(b["hi_cause_phi"] > TOL for b in pos)
    print(f"resolvable cells {len(res_cells)}, resolvable consecutive pairs {len(pairs)}", flush=True)
    print("measured bracket midpoint minus q = 0 midpoint vs predicted shift:", flush=True)
    for nm in RULES:
        print(f"  {nm:8s} " + "; ".join(f"q={q}: {by[(nm, q)]['mid'] - by[(nm, 0.0)]['mid']:+.3e} (pred {PRE[nm][QS.index(q)] - PRE[nm][0]:+.3e})"
                                      for q in QS[1:]), flush=True)
    for nm in RULES:
        print(f"  {nm:8s} cut at q = 0: {by[(nm, 0.0)]['hi_partition']}", flush=True)
    bad7 = [(b["rule"], b["q"]) for b in pos if b["hi_partition"] != by[(b["rule"], 0.0)]["hi_partition"]]
    print(f"cells whose cut differs from q = 0: {len(bad7)} {bad7}", flush=True)
    hyp = dict(H1=h1, H2=h2, H3=h3, H4=h4, H5=h5, H6=h6, H7=h7, H8=h8)
    print("SCORES " + ", ".join(f"{k} {'SUPPORTED' if v else 'REFUTED'}" for k, v in hyp.items()), flush=True)
    out = dict(pyphi=version("pyphi"), hypotheses={k: ("SUPPORTED" if v else "REFUTED") for k, v in hyp.items()},
               formula_ok=fok, cells=res)
    (HERE / "results").mkdir(exist_ok=True)
    (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
