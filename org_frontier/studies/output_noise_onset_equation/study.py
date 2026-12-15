"""output_noise_onset_equation: is there an output-noise analogue of #1476's input-noise onset equation?

Model H (hub output noise p): input_tpm(t, n, 0), then S's column flipped with probability p (as noisy_hub_tpm).
Model V (voter-copy noise q): dummy_party_noise.run.noisy_tpm(w, quota, 0, q).
Derivation (hypotheses.md): from 0...0, P1 = p (H) or 0 (V) and F = p + f(1 - 2p) (H), so
  ii(1) = P1 [log2(P1/F) + 1] < P1 <= 1/2 <= 1 - P1 < ii(0) for 0 < p < 1/2: the effect state never switches; no root.
--quick: formula scan + bound check, controls, 4 PyPhi grid cells (seconds).
--compute --jobs 2: all 400 grid cells (cached), bisection of any sign change, results/results.json.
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
from org_frontier.studies.dummy_party_noise.run import noisy_tpm as voter_noise_tpm  # noqa: E402

TOL = 1e-9
BISECT_WIDTH = 1e-5
HERE = Path(__file__).parent
CACHE = HERE / "results" / "cache"  # not committed
RULES = {"1of2": ((1, 1), 1), "1of3": ((1, 1, 1), 1), "1of4": ((1,) * 4, 1), "2of4": ((1,) * 4, 2),
         "w211q2": ((2, 1, 1), 2), "w2111q2": ((2, 1, 1, 1), 2), "w3211q2": ((3, 2, 1, 1), 2), "w3211q3": ((3, 2, 1, 1), 3)}
GRID = tuple(round(0.01 + 0.02 * k, 2) for k in range(25))
QUICK = (("H", "1of4", 0.49), ("H", "2of4", 0.25), ("V", "1of2", 0.49), ("V", "w211q2", 0.25))


def table_of(w, q):
    n = len(w)
    return tuple(int(sum(wi * ((x >> i) & 1) for i, wi in enumerate(w)) >= q) for x in range(2 ** n))


def frac(t, n):
    return sum(t) / 2 ** n


def ii(p, u):
    return p * (math.log2(p / u) + 1) if p > 0 else 0.0


def gap_h(t, n, p):
    """ii(10...0) - ii(0...0) for Model H: P1 = p, F = p + f(1 - 2p)."""
    f = frac(t, n)
    big = p + f * (1 - 2 * p)
    return ii(p, big) - ii(1 - p, 1 - big)


def tpm_of(model, w, q, x):
    n, t = len(w), table_of(w, q)
    if model == "H":
        tpm = input_tpm(t, n, 0.0)
        tpm[:, 0] = (1 - x) * tpm[:, 0] + x * (1 - tpm[:, 0])
        return tpm
    if model == "V":
        return voter_noise_tpm(w, q, 0.0, x)
    return input_tpm(t, n, x)  # "I": input noise (control)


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


def phi_at(model, name, x):
    w, q = RULES[name]
    f = CACHE / f"{model}_{name}_{x!r}.json"
    if f.exists():
        return json.loads(f.read_text())
    tpm = tpm_of(model, w, q, x)
    n = len(w)
    r = new_big_phi.sia(pyphi.Subsystem(pyphi.Network(tpm, cm=cm_numeric(tpm)), (0,) * (n + 1), nodes=tuple(range(n + 1))))
    d = dict(model=model, form=name, x=x, phi=float(r.phi), cause_phi=float(r.cause.phi), effect_phi=float(r.effect.phi),
             eff_state=spec_state(r.effect), cause_state=spec_state(r.cause), partition=str(r.partition).replace("\n", " "))
    CACHE.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(d))
    return d


def _cell(a):
    return phi_at(*a)


def formula_part():
    ok_root, ok_bound = True, True
    for name, (w, q) in RULES.items():
        n, t = len(w), table_of(w, q)
        f = frac(t, n)
        g = [gap_h(t, n, k / 1000) for k in range(1, 500)]
        ok_root &= all(v < 0 for v in g)
        for k in range(1, 500):
            p = k / 1000
            big = p + f * (1 - 2 * p)
            ok_bound &= ii(p, big) < p < 1 - p < ii(1 - p, 1 - big) if p < 0.5 else True
        print(f"  {name:8s} n={n} f={f:.6f}  max g(p) on 1e-3 grid = {max(g):.6f}  (root: none)", flush=True)
    print(f"formula: no root of g in (0, 0.5) for all 8 rules: {'PASS' if ok_root else 'FAIL'}; "
          f"bound ii(1) < p < 1-p < ii(0) at all 3992 points: {'PASS' if ok_bound else 'FAIL'}", flush=True)
    return ok_root and ok_bound


def controls():
    lo = phi_at("I", "1of2", 0.4090527343749999)["phi"]
    hi = phi_at("I", "1of2", 0.40906249999999994)["phi"]
    c1 = lo >= -TOL and hi < -TOL
    c2 = True
    for name, (w, q) in RULES.items():
        base = input_tpm(table_of(w, q), len(w), 0.0)
        c2 &= np.allclose(tpm_of("H", w, q, 0.0), base, atol=0) and np.allclose(tpm_of("V", w, q, 0.0), base, atol=0)
    print(f"control #1476 1of2 input-noise bracket: Phi {lo:.9f} at 0.4090527343749999, {hi:.9f} at 0.40906249999999994: "
          f"{'PASS' if c1 else 'FAIL'}", flush=True)
    print(f"control Model H at p=0 and Model V at q=0 equal the noiseless input_tpm for all 8 rules: {'PASS' if c2 else 'FAIL'}", flush=True)
    return c1 and c2


def show(d):
    return (f"{d['model']} {d['form']:8s} x={d['x']:<5} Phi={d['phi']:+.9f} cause={d['cause_phi']:+.9f} "
            f"effect={d['effect_phi']:+.9f} effect_state={d['eff_state']} cut={d['partition']}")


def bisect(model, name, lo, hi):
    while hi - lo > BISECT_WIDTH:
        m = (lo + hi) / 2
        if phi_at(model, name, m)["phi"] < -TOL:
            hi = m
        else:
            lo = m
    return lo, hi, phi_at(model, name, lo), phi_at(model, name, hi)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--compute", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    t0 = time.time()
    print(f"pyphi {version('pyphi')}", flush=True)
    fok = formula_part()
    cok = controls()
    for m, nm, x in QUICK:
        print("  quick " + show(phi_at(m, nm, x)), flush=True)
    if a.quick:
        if not (fok and cok):
            raise SystemExit("QUICK CHECK FAILED")
        print("QUICK OK")
        return
    if not a.compute:
        return
    cells = [(m, nm, x) for m in ("H", "V") for nm in RULES for x in GRID]
    with Pool(min(a.jobs, 2)) as pool:
        rows = pool.map(_cell, cells, chunksize=4)
    by = {(r["model"], r["form"], r["x"]): r for r in rows}
    bis = []
    for m in ("H", "V"):
        for nm in RULES:
            prev = 0.0
            for x in GRID:
                if by[(m, nm, x)]["phi"] < -TOL:
                    lo, hi, dl, dh = bisect(m, nm, prev, x)
                    bis.append(dict(model=m, form=nm, lo=lo, hi=hi, lo_d=dl, hi_d=dh))
                    break
                prev = x
    for m in ("H", "V"):
        for nm in RULES:
            vals = [by[(m, nm, x)] for x in GRID]
            mn = min(vals, key=lambda d: d["phi"])
            print(f"{m} {nm:8s}: Phi(0...0) min {mn['phi']:+.9f} at x={mn['x']}, max {max(d['phi'] for d in vals):+.9f}; "
                  f"effect states {sorted({d['eff_state'] for d in vals})}; negative points {sum(d['phi'] < -TOL for d in vals)}/25", flush=True)
    for b in bis:
        print(f"  bisection {b['model']} {b['form']}: ({b['lo']:.9f}, {b['hi']:.9f}]  " + show(b["hi_d"]), flush=True)
    hrows = [r for r in rows if r["model"] == "H"]
    vrows = [r for r in rows if r["model"] == "V"]
    h1 = all(r["eff_state"] == "0" * len(r["eff_state"]) for r in hrows)
    h2 = all(r["phi"] >= -TOL for r in hrows)
    h3 = all(r["phi"] >= -TOL for r in vrows)
    h4 = all(r["phi"] > TOL for r in hrows if r["form"] in ("1of2", "1of3", "1of4"))
    negs = [r for r in rows if r["phi"] < -TOL]
    h5 = None if (h2 and h3) else all(abs(r["cause_phi"] - r["phi"]) < TOL and r["cause_phi"] < -TOL for r in negs)
    hyp = dict(H1=h1, H2=h2, H3=h3, H4=h4)
    print("SCORES " + ", ".join(f"{k} {'SUPPORTED' if v else 'REFUTED'}" for k, v in hyp.items())
          + f", H5 {'NOT SCORED' if h5 is None else ('SUPPORTED' if h5 else 'REFUTED')}", flush=True)
    out = dict(pyphi=version("pyphi"), grid=list(GRID), hypotheses={k: ("SUPPORTED" if v else "REFUTED") for k, v in hyp.items()},
               H5=None if h5 is None else ("SUPPORTED" if h5 else "REFUTED"), formula_ok=fok, controls_ok=cok,
               rows=rows, bisections=bis, seconds=round(time.time() - t0, 1))
    (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
