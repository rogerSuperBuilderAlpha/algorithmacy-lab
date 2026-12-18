"""onset_closed_form (FS-40): the input-noise onset as a switch of the specified effect state.

For a hub with n voters, table t, input noise eta, state 0...0:
  p1(eta) = sum_x t(x) eta^|x| (1-eta)^(n-|x|),  f = sum_x t(x) / 2^n
  ii(1) = p1 [log2(p1/f) + n],  ii(0) = (1-p1) [log2((1-p1)/(1-f)) + n]
  onset eta* = first eta where ii(1) > ii(0); just above it Phi = p1 log2(p1/f).
--quick: formula-only checks (H1, H3 on published values, H4) plus one exact PyPhi term check.
--compute: H2 term checks, H3 for the two (3,2,1,1) tables, H5 bisections of the two new rules (cached).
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
BISECT_WIDTH = 1e-5
HERE = Path(__file__).parent
CACHE = HERE / "results" / "cache"  # not committed; lets an interrupted run resume


def table_of(w, q):
    n = len(w)
    return tuple(int(sum(wi * ((x >> i) & 1) for i, wi in enumerate(w)) >= q) for x in range(2 ** n))


def p1(t, n, e):
    return sum(t[x] * e ** bin(x).count("1") * (1 - e) ** (n - bin(x).count("1")) for x in range(2 ** n))


def frac(t, n):
    return sum(t) / 2 ** n


def ii(p, u, n):
    return p * (math.log2(p / u) + n) if p > 0 else 0.0


def gap(t, n, e, c=None):
    """ii(state 10...0) - ii(state 0...0) with constant c (pre-registered c = n; Amendment 1: c = 1)."""
    a, f = p1(t, n, e), frac(t, n)
    c = n if c is None else c
    return ii(a, f, c) - ii(1 - a, 1 - f, c)


def root(t, n, c=None):
    """First eta in (0, 0.5) with gap > 0: scan at 1e-4, then bisect to 1e-13. None if no crossing."""
    gap_ = lambda t_, n_, e_: gap(t_, n_, e_, c)
    prev = 1e-6
    if gap_(t, n, prev) > 0:
        return 0.0
    k = 1
    while prev < 0.5 - 1e-4:
        cur = min(1e-6 + k * 1e-4, 0.5 - 1e-9)
        if gap_(t, n, cur) > 0:
            lo, hi = prev, cur
            while hi - lo > 1e-13:
                m = (lo + hi) / 2
                lo, hi = (lo, m) if gap_(t, n, m) > 0 else (m, hi)
            return hi
        prev, k = cur, k + 1
    return None


def phi_formula(t, n, e):
    a = p1(t, n, e)
    return a * math.log2(a / frac(t, n))


# name: (weights, quota, published bracket (lo, hi], published upper-end Phi or None, source)
OLD = {
    "1of2": ((1, 1), 1, (0.409053, 0.409062), -0.133212191, "#1460/#1472"),
    "1of3": ((1, 1, 1), 1, (0.357988, 0.357998), -0.184418323, "#1460/#1472"),
    "1of4": ((1,) * 4, 1, (0.320830, 0.320840), -0.198395727, "#1460/#1472"),
    "2of4": ((1,) * 4, 2, (0.451807, 0.451816), -0.102733691, "#1460/#1472"),
    "w211q2": ((2, 1, 1), 2, (0.459922, 0.459932), -0.070257802, "#1460/#1472"),
    "w2111q2": ((2, 1, 1, 1), 2, (0.426709, 0.426719), -0.133210258, "#1460/#1472"),
    "w3211q2": ((3, 2, 1, 1), 2, (0.395244, 0.395254), None, "#1460"),
    "w3211q3": ((3, 2, 1, 1), 3, (0.442090, 0.442100), None, "#1460"),
    "1of5": ((1,) * 5, 1, (0.291641, 0.291650), -0.19520716, "#1472"),
    "2of5": ((1,) * 5, 2, (0.416768, 0.416777), -0.160975473, "#1472"),
    "w21111q2": ((2, 1, 1, 1, 1), 2, (0.398633, 0.398643), -0.173408949, "#1472"),
    "w21111q3": ((2, 1, 1, 1, 1), 3, (0.469248, 0.469258), -0.070242468, "#1472"),
}
# exact (unrounded) brackets from #1472 results.json, used for the containment test where available
EXACT = {
    "1of2": (0.4090527343749999, 0.40906249999999994), "1of3": (0.35798828125000004, 0.35799804687500003),
    "1of4": (0.3208300781250001, 0.3208398437500001), "2of4": (0.4518066406250001, 0.4518164062500001),
    "w211q2": (0.45992187500000004, 0.459931640625), "w2111q2": (0.42670898437500004, 0.42671875000000004),
    "1of5": (0.291640625, 0.291650390625), "2of5": (0.416767578125, 0.41677734375),
    "w21111q2": (0.39863281250000004, 0.39864257812500004), "w21111q3": (0.469248046875, 0.4692578125),
}
SELF_DUAL = {"2of3": ((1, 1, 1), 2), "w2111q3": ((2, 1, 1, 1), 3), "3of5": ((1,) * 5, 3),
             "w31111q4": ((3, 1, 1, 1, 1), 4), "w22111q4": ((2, 2, 1, 1, 1), 4)}
NEW = {"w31111q2": ((3, 1, 1, 1, 1), 2), "w22111q2": ((2, 2, 1, 1, 1), 2)}
TERM = {"1of4": ((1,) * 4, 1), "w2111q2": ((2, 1, 1, 1), 2), "2of5": ((1,) * 5, 2)}
TERM_ETA = (0.25, 0.35, 0.45)


def cm_numeric(tpm):
    nn = tpm.shape[1]
    cm = np.zeros((nn, nn), dtype=int)
    for j in range(nn):
        for i in range(nn):
            if any(abs(tpm[s, j] - tpm[s ^ (1 << i), j]) > 1e-12 for s in range(2 ** nn)):
                cm[i, j] = 1
    return cm


def spec_prob(ria):
    st = ria.specified_state
    st = tuple(getattr(st, "state", st))
    if len(st) and isinstance(st[0], (tuple, list, np.ndarray)):
        st = tuple(st[0])
    rep, prep = np.asarray(ria.repertoire), np.asarray(ria.partitioned_repertoire)
    if rep.size == 1 and prep.size == 1:
        return float(rep.ravel()[0]), float(prep.ravel()[0]), [int(v) for v in st]
    return float(rep.reshape([2] * len(st))[st]), float(prep.reshape([2] * len(st))[st]), [int(v) for v in st]


def phi_at(name, n, t, e):
    """Whole-system sia at state 0...0, cached on disk by (table, eta)."""
    f = CACHE / f"{name}_{e!r}.json"
    if f.exists():
        return json.loads(f.read_text())
    tpm = input_tpm(t, n, e)
    r = new_big_phi.sia(pyphi.Subsystem(pyphi.Network(tpm, cm=cm_numeric(tpm)), (0,) * (n + 1), nodes=tuple(range(n + 1))))
    pu, pc, st = spec_prob(r.effect)
    d = dict(phi=float(r.phi), effect_phi=float(r.effect.phi), cause_phi=float(r.cause.phi),
             eff_state=st, p_uncut=pu, p_cut=pc, selectivity=float(r.effect.selectivity),
             partition=str(r.partition).replace("\n", " "))
    CACHE.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(d))
    return d


def term_check(name, w, q, e):
    n, t = len(w), table_of(w, q)
    d = phi_at(name, n, t, e)
    a, f = p1(t, n, e), frac(t, n)
    pred_state = [1] + [0] * n if gap(t, n, e) > 0 else [0] * (n + 1)
    pred_state1 = [1] + [0] * n if gap(t, n, e, 1) > 0 else [0] * (n + 1)
    ok = d["eff_state"] == pred_state
    ok1 = d["eff_state"] == pred_state1
    neg = d["phi"] < -TOL
    num = True
    if neg:
        num = abs(d["p_uncut"] - a) < 1e-9 and abs(d["p_cut"] - f) < 1e-9 and abs(d["selectivity"] - a) < 1e-9 \
            and abs(d["phi"] - phi_formula(t, n, e)) < 1e-9
        ok = ok and num
    return dict(form=name, eta=e, pyphi_state="".join(map(str, d["eff_state"])), pred_state="".join(map(str, pred_state)),
                phi=d["phi"], negative=neg, p_uncut=d["p_uncut"], p1=a, p_cut=d["p_cut"], f=f,
                ii1=ii(a, f, n), ii0=ii(1 - a, 1 - f, n), ok=bool(ok),
                pred_state_amended="".join(map(str, pred_state1)), ii1_amended=ii(a, f, 1), ii0_amended=ii(1 - a, 1 - f, 1),
                ok_amended=bool(ok1 and num))


def bisect_new(task):
    name, w, q, lo, hi = task
    n, t = len(w), table_of(w, q)
    dlo, dhi = phi_at(name, n, t, lo), phi_at(name, n, t, hi)
    if not (dlo["phi"] >= -TOL and dhi["phi"] < -TOL):
        return dict(form=name, lo=lo, hi=hi, bracket_ok=False, lo_phi=dlo["phi"], hi_phi=dhi["phi"])
    while hi - lo > BISECT_WIDTH:
        m = (lo + hi) / 2
        if phi_at(name, n, t, m)["phi"] < -TOL:
            hi = m
        else:
            lo = m
    dlo, dhi = phi_at(name, n, t, lo), phi_at(name, n, t, hi)
    return dict(form=name, lo=lo, hi=hi, bracket_ok=True, lo_phi=dlo["phi"], hi_phi=dhi["phi"],
                hi_partition=dhi["partition"], hi_effect_phi=dhi["effect_phi"], hi_cause_phi=dhi["cause_phi"])


def formula_part():
    rows, h1, h3 = [], True, True
    for name, (w, q, br, hphi, src) in OLD.items():
        n, t = len(w), table_of(w, q)
        r = root(t, n)
        lo, hi = EXACT.get(name, br)
        inside = r is not None and lo < r <= hi
        h1 &= inside
        row = dict(form=name, n=n, f=frac(t, n), eta_star=r, lo=lo, hi=hi, inside=inside, source=src,
                   p1_at_root=p1(t, n, r), phi_at_hi_formula=phi_formula(t, n, hi), phi_at_hi_published=hphi)
        if hphi is not None:
            row["h3_ok"] = abs(round(row["phi_at_hi_formula"], 9) - hphi) <= 1e-6
            h3 &= row["h3_ok"]
        rows.append(row)
        print(f"  {name:9s} n={n} f={row['f']:.6f}  eta*={r:.9f}  bracket ({lo:.6f}, {hi:.6f}]  "
              f"{'INSIDE' if inside else 'OUTSIDE'}  Phi(hi) formula {row['phi_at_hi_formula']:.9f} published {hphi}", flush=True)
    sd = {}
    for name, (w, q) in SELF_DUAL.items():
        n, t = len(w), table_of(w, q)
        sd[name] = dict(f=frac(t, n), root=root(t, n))
    h4 = all(v["root"] is None and v["f"] == 0.5 for v in sd.values())
    print(f"  self-dual: {sd}", flush=True)
    new = {}
    for name, (w, q) in NEW.items():
        n, t = len(w), table_of(w, q)
        new[name] = dict(f=frac(t, n), eta_star=root(t, n))
    print(f"  new-rule predictions: {new}", flush=True)
    return rows, h1, h3, sd, h4, new


def amended_part():
    """Amendment 1: constant 1. A1 = corrected roots inside all 12 brackets."""
    rows, a1 = [], True
    for name, (w, q, br, _, _) in OLD.items():
        n, t = len(w), table_of(w, q)
        r = root(t, n, 1)
        lo, hi = EXACT.get(name, br)
        inside = r is not None and lo < r <= hi
        a1 &= inside
        rows.append(dict(form=name, n=n, f=frac(t, n), eta_star=r, lo=lo, hi=hi, inside=inside, p1_at_root=p1(t, n, r)))
        print(f"  A1 {name:9s} eta*={r:.9f}  bracket ({lo:.9f}, {hi:.9f}]  {'INSIDE' if inside else 'OUTSIDE'}  p1*={p1(t, n, r):.6f}", flush=True)
    new = {nm: root(table_of(w, q), len(w), 1) for nm, (w, q) in NEW.items()}
    print(f"A1 (corrected roots inside all 12 brackets): {'PASS' if a1 else 'FAIL'}; A3 predictions {new}", flush=True)
    return rows, a1, new


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--compute", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    t0 = time.time()
    print(f"pyphi {version('pyphi')}", flush=True)
    rows, h1, h3, sd, h4, new = formula_part()
    print(f"H1 (formula root inside all 12 brackets): {'SUPPORTED' if h1 else 'REFUTED'}", flush=True)
    print(f"H4 (no root for the 5 self-dual tables): {'SUPPORTED' if h4 else 'REFUTED'}", flush=True)
    arows, a1, anew = amended_part()
    qc = term_check("1of2", (1, 1), 1, 0.45)
    print(f"quick PyPhi term check 1of2 eta=0.45: {qc}", flush=True)
    if a.quick:
        # reproduces the scored outcome: pre-registered H1 refuted, H4 supported, corrected A1 passes, PyPhi term check
        if not ((not h1) and h4 and a1 and qc["ok"] and qc["ok_amended"]):
            raise SystemExit("QUICK CHECK FAILED")
        print("QUICK OK")
        return
    if not a.compute:
        return
    with Pool(min(a.jobs, 2)) as pool:
        terms = pool.starmap(term_check, [(nm, w, q, e) for nm, (w, q) in TERM.items() for e in TERM_ETA])
        for r in terms:
            print(f"  term {r}", flush=True)
        h2 = all(r["ok"] for r in terms)
        # H3 for the two (3,2,1,1) tables: exact PyPhi at the published upper end
        h3x = pool.starmap(term_check, [(nm, OLD[nm][0], OLD[nm][1], OLD[nm][2][1]) for nm in ("w3211q2", "w3211q3")])
        for r in h3x:
            r["formula"] = phi_formula(table_of(OLD[r["form"]][0], OLD[r["form"]][1]), 4, r["eta"])
            r["h3_ok"] = abs(r["phi"] - r["formula"]) <= 1e-6 and r["negative"]
            print(f"  H3 fresh {r['form']} eta={r['eta']}: PyPhi {r['phi']:.9f} formula {r['formula']:.9f}", flush=True)
            h3 &= r["h3_ok"]
        # H5: coarse PyPhi bracket on the 0.01 grid around the prediction, then bisection
        tasks = []
        for nm, (w, q) in NEW.items():
            es = new[nm]["eta_star"]
            tasks.append((nm, w, q, math.floor(es * 100) / 100, math.ceil(es * 100) / 100))
        bis = pool.map(bisect_new, tasks, chunksize=1)
        atasks = []
        for nm, (w, q) in NEW.items():
            es = anew[nm]
            atasks.append((nm, w, q, math.floor(es * 100) / 100, math.ceil(es * 100) / 100))
        abis = pool.map(bisect_new, atasks, chunksize=1)
    a2 = all(r["ok_amended"] for r in terms) and qc["ok_amended"]
    a3 = True
    for b in abis:
        b["eta_star"] = anew[b["form"]]
        b["inside"] = b["bracket_ok"] and b["lo"] < b["eta_star"] <= b["hi"]
        a3 &= b["inside"]
        print(f"  A3 {b}", flush=True)
    print(f"AMENDED A1 {'PASS' if a1 else 'FAIL'}, A2 {'PASS' if a2 else 'FAIL'}, A3 {'SUPPORTED' if a3 else 'REFUTED'}", flush=True)
    h5 = True
    for b in bis:
        b["eta_star"] = new[b["form"]]["eta_star"]
        b["inside"] = b["bracket_ok"] and b["lo"] < b["eta_star"] <= b["hi"]
        h5 &= b["inside"]
        print(f"  H5 {b}", flush=True)
    hyp = dict(H1=h1, H2=h2, H3=h3, H4=h4, H5=h5)
    print("SCORES " + ", ".join(f"{k} {'SUPPORTED' if v else 'REFUTED'}" for k, v in hyp.items()), flush=True)
    out = dict(pyphi=version("pyphi"), hypotheses={k: ("SUPPORTED" if v else "REFUTED") for k, v in hyp.items()},
               brackets=rows, self_dual=sd, new_predictions=new, term_checks=terms, h3_fresh=h3x, new_bisections=bis,
               quick_check=qc, amended=dict(A1=a1, A2=a2, A3=a3, brackets=arows, predictions=anew, bisections=abis), seconds=round(time.time() - t0, 1))
    (HERE / "results").mkdir(exist_ok=True)
    (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
