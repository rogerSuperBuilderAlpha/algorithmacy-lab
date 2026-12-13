"""dummy_min_cut (FS-53): with PyPhi's connectivity short circuit off, the minimum over cuts of a dummy-voter table is
min(0, Phi of the dummy-deleted table), attained (when negative) by the cut from all voters to S.
--quick: checks the stored predictions against the equation, and one exact PyPhi system.
--compute: H1-H5, 2 workers, every PyPhi value cached; the 5-voter set F is time-capped.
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
from pyphi import connectivity, new_big_phi  # noqa: E402

from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402

TOL = 1e-9
HERE = Path(__file__).parent
CACHE = HERE / "results" / "cache"  # not committed; lets an interrupted run resume
ETAS_E = (0.30, 0.40, 0.45, 0.49)
ETAS_R = (0.35, 0.40, 0.49)
F_MINUTES = 12.0


def p1(t, n, e):
    return sum(t[x] * e ** bin(x).count("1") * (1 - e) ** (n - bin(x).count("1")) for x in range(2 ** n))


def ii(p, u):
    return p * (math.log2(p / u) + 1) if p > 0 else 0.0


def gap(t, n, e):
    a, f = p1(t, n, e), sum(t) / 2 ** n
    return ii(a, f) - ii(1 - a, 1 - f)


def root(t, n):
    prev, k = 1e-6, 1
    while prev < 0.5 - 1e-4:
        cur = min(1e-6 + k * 1e-4, 0.5 - 1e-9)
        if gap(t, n, cur) > 0:
            lo, hi = prev, cur
            while hi - lo > 1e-13:
                m = (lo + hi) / 2
                lo, hi = (lo, m) if gap(t, n, m) > 0 else (m, hi)
            return hi
        prev, k = cur, k + 1
    return None


def predict(red, m, e):
    """Predicted Phi of a dummy table = min(0, formula of the reduced table)."""
    r = root(tuple(red), m)
    a, f = p1(tuple(red), m, e), sum(red) / 2 ** m
    if r is not None and e > r and a < f:
        return a * math.log2(a / f)
    return 0.0


def cm_numeric(tpm):
    nn = tpm.shape[1]
    cm = np.zeros((nn, nn), dtype=int)
    for j in range(nn):
        for i in range(nn):
            if any(abs(tpm[s, j] - tpm[s ^ (1 << i), j]) > 1e-12 for s in range(2 ** nn)):
                cm[i, j] = 1
    return cm


def net_for(t, n, e):
    tpm = input_tpm(t, n, e)
    return pyphi.Network(tpm, cm=cm_numeric(tpm)), cm_numeric(tpm)


def states(n):
    return [(s,) + (p,) * n for p in (0, 1) for s in (0, 1)]


def fmt(st):
    return "".join(map(str, st))


def record(table, n, e, st, circuit_off):
    net, cm = net_for(tuple(table), n, e)
    sub = pyphi.Subsystem(net, st, nodes=tuple(range(n + 1)))
    orig = connectivity.is_strong
    if circuit_off:
        connectivity.is_strong = lambda *a, **k: True
    try:
        r = new_big_phi.sia(sub)
    finally:
        connectivity.is_strong = orig
    d = dict(phi=float(r.phi), sia_class=type(r).__name__, reasons=[str(x) for x in getattr(r, "reasons", None) or []])
    if r.effect is not None and r.cause is not None:
        cmat = np.asarray(r.partition.cut_matrix(n + 1))
        d.update(cause_phi=float(r.cause.phi), effect_phi=float(r.effect.phi), normalized_phi=float(r.normalized_phi),
                 cut_ones=[[int(i), int(j)] for i, j in zip(*np.nonzero(cmat))], severed_existing=int((cmat * cm).sum()),
                 ties=len(getattr(r, "ties", []) or []), partition=str(r.partition).replace("\n", " "))
    return d


def cached(key, fn):
    f = CACHE / (key + ".json")
    if f.exists():
        return json.loads(f.read_text())
    d = fn()
    CACHE.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(d))
    return d


def task_full(task):
    d, e, st, deadline = task
    if deadline is not None and time.time() > deadline:
        return dict(name=d["name"], eta=e, skipped=True)
    n = d["n"]
    rec = cached(f"full_{d['name']}_{e}_{fmt(st)}", lambda: record(d["table"], n, e, st, True))
    return dict(name=d["name"], eta=e, state=fmt(st), set=d["set"], **rec)


def task_reduced(task):
    d, e, st = task
    m = d["m"]
    rec = cached(f"red_{d['name']}_{e}_{fmt(st)}", lambda: record(d["red"], m, e, st, False))
    return dict(name=d["name"], eta=e, state=fmt(st), **rec)


def load():
    data = json.loads((HERE / "fresh_sets.json").read_text())
    for k, v in data.items():
        for d in v:
            d["set"] = k
    return data["E"], data["F"], data["R"]


def check_predictions(E, F, R):
    worst = 0.0
    for s, etas in ((E, ETAS_E), (F, (0.45,)), (R, ETAS_R)):
        for d in s:
            for e in etas:
                worst = max(worst, abs(predict(d["red"], d["m"], e) - d["pred"][str(e)]))
    return worst


def quick():
    E, F, R = load()
    print(f"sets: E {len(E)}, F {len(F)}, R {len(R)}", flush=True)
    worst = check_predictions(E, F, R)
    neg = sum(1 for s, etas in ((E, ETAS_E), (F, (0.45,)), (R, ETAS_R)) for d in s for e in etas if d["pred"][str(e)] < 0)
    print(f"stored predictions reproduce from the equation (max difference {worst:.1e}); {neg} predicted-negative cells", flush=True)
    d = next(x for x in R if x["name"] == "n3_w122q2")
    rec = record(d["table"], d["n"], 0.45, (0,) * (d["n"] + 1), True)
    ones = sorted(map(tuple, rec["cut_ones"]))
    print(f"n3_w122q2 at eta 0.45, short circuit off: Phi = {rec['phi']:.9f}, cause phi {rec['cause_phi']:.9f}, cut ones {ones}, normalized phi = Phi/3: {abs(rec['normalized_phi'] - rec['phi'] / 3) < 1e-12}", flush=True)
    ok = worst < 1e-12 and abs(rec["phi"] + 0.073026422) < 1e-8 and ones == [(1, 0), (2, 0), (3, 0)] and rec["cause_phi"] > 0
    if not ok:
        raise SystemExit("QUICK CHECK FAILED")
    print("QUICK OK")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--compute", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    print(f"pyphi {version('pyphi')}", flush=True)
    if a.quick:
        quick()
        return
    if not a.compute:
        return
    E, F, R = load()
    z = lambda n: (0,) * (n + 1)
    tasks = [(d, e, z(d["n"]), None) for d in E for e in ETAS_E] + [(d, e, z(d["n"]), None) for d in R for e in ETAS_R]
    deadline = None
    res = []
    with Pool(min(a.jobs, 2)) as pool:
        res += pool.map(task_full, tasks, chunksize=2)
        t4 = [(d, 0.45, st, None) for d in E for st in states(d["n"]) if fmt(st) != fmt(z(d["n"]))]
        res4 = pool.map(task_full, t4, chunksize=2)
        red4 = pool.map(task_reduced, [(d, 0.45, st) for d in E for st in states(d["m"])], chunksize=2)
        deadline = time.time() + 60 * F_MINUTES
        resF = list(pool.imap(task_full, [(d, 0.45, z(5), deadline) for d in F], chunksize=1))
    allres = res + resF
    done = [r for r in allres if not r.get("skipped")]
    pred = {}
    for s_, etas in ((E, ETAS_E), (F, (0.45,)), (R, ETAS_R)):
        for d in s_:
            for e in etas:
                pred[(d["name"], e)] = d["pred"][str(e)]
    nvox = {d["name"]: d["n"] for d in E + F + R}
    # H1
    diffs = [abs(r["phi"] - pred[(r["name"], r["eta"])]) for r in done]
    h1 = all(x < TOL for x in diffs)
    print(f"H1: {len(done)} evaluations, max |Phi - predicted| {max(diffs):.3g}: {'SUPPORTED' if h1 else 'REFUTED'}", flush=True)
    # H2
    negs = [r for r in done if pred[(r["name"], r["eta"])] < 0]
    def h2ok(r):
        n = nvox[r["name"]]
        return ("cut_ones" in r and sorted(map(tuple, r["cut_ones"])) == [(i, 0) for i in range(1, n + 1)] and abs(r["normalized_phi"] - r["phi"] / n) < 1e-12
                and abs(r["effect_phi"] - r["phi"]) < TOL and r["cause_phi"] > 0)
    h2 = all(h2ok(r) for r in negs)
    print(f"H2: {len(negs)} predicted-negative evaluations, attaining cut = all voters -> S in {sum(h2ok(r) for r in negs)}: {'SUPPORTED' if h2 else 'REFUTED'}", flush=True)
    # H3
    zeros = [r for r in done if pred[(r["name"], r["eta"])] == 0]
    def h3ok(r):
        return abs(r["phi"]) < TOL and r.get("severed_existing", 0) == 0
    h3 = all(h3ok(r) for r in zeros)
    print(f"H3: {len(zeros)} predicted-zero evaluations, Phi = 0 with no existing connection severed in {sum(h3ok(r) for r in zeros)}: {'SUPPORTED' if h3 else 'REFUTED'}", flush=True)
    # H4
    redmap = {(r["name"], r["state"]): r["phi"] for r in red4}
    fullmap = {(r["name"], r["state"]): r["phi"] for r in res4}
    zmap = {(r["name"], r["state"]): r["phi"] for r in res if r["eta"] == 0.45}
    fullmap.update(zmap)
    h4d = []
    for d in E:
        for st in states(d["n"]):
            red_st = (st[0],) + (st[1],) * d["m"]
            h4d.append(abs(fullmap[(d["name"], fmt(st))] - min(0.0, redmap[(d["name"], fmt(red_st))])))
    h4 = all(x < TOL for x in h4d)
    print(f"H4: {len(h4d)} (table, state) pairs at eta 0.45, max |Phi(T) - min(0, Phi(R))| {max(h4d):.3g}: {'SUPPORTED' if h4 else 'REFUTED'}", flush=True)
    # H5
    pn = sum(1 for r in done if pred[(r["name"], r["eta"])] < 0)
    mn = sum(1 for r in done if r["phi"] < -TOL)
    wrong = [(r["name"], r["eta"]) for r in done if (pred[(r["name"], r["eta"])] < 0) != (r["phi"] < -TOL)]
    h5 = not wrong
    print(f"H5: predicted-negative cells {pn}, measured-negative {mn}, sign mismatches {len(wrong)}: {'SUPPORTED' if h5 else 'REFUTED'}", flush=True)
    print(f"set F: {sum(1 for r in resF if not r.get('skipped'))} of {len(F)} run", flush=True)
    for r in done:
        if abs(r["phi"] - pred[(r["name"], r["eta"])]) >= TOL:
            print(f"  MISS {r['name']} eta {r['eta']}: Phi {r['phi']:.9f}, predicted {pred[(r['name'], r['eta'])]:.9f}", flush=True)
    hyp = dict(H1=h1, H2=h2, H3=h3, H4=h4, H5=h5)
    print("SCORES " + ", ".join(f"{k} {'SUPPORTED' if v else 'REFUTED'}" for k, v in hyp.items()), flush=True)
    (HERE / "results").mkdir(exist_ok=True)
    (HERE / "results" / "results.json").write_text(json.dumps(dict(pyphi=version("pyphi"), hypotheses={k: ("SUPPORTED" if v else "REFUTED") for k, v in hyp.items()},
                                                                    full=allres, full_other_states=res4, reduced_states=red4), indent=1))


if __name__ == "__main__":
    main()
