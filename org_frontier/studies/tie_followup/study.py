"""tie_followup: #1500 dummy sets R and F and the five-voter other states of #1495 under PyPhi's tie rule;
which cuts tie on the minimum normalized phi; the true minimum over all cuts next to sia.
--quick: set sizes and two scans; --compute: all 157 systems, 2 workers, cached."""
import argparse
import json
import sys
from importlib.metadata import version
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import connectivity, new_big_phi  # noqa: E402
from pyphi.data_structures.pyphi_float import PyPhiFloat  # noqa: E402
from pyphi.partition import system_partitions  # noqa: E402

from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import cm_numeric, input_tpm  # noqa: E402

TOL = 1e-9
HERE = Path(__file__).parent
SRC = HERE / "src"
CACHE = HERE / "results" / "cache"
RULES_O5 = {"1of5": ((1,) * 5, 1), "2of5": ((1,) * 5, 2), "w21111q2": ((2, 1, 1, 1, 1), 2), "w21111q3": ((2, 1, 1, 1, 1), 3), "w22111q2": ((2, 2, 1, 1, 1), 2)}
STATES_O5 = {"A": (1, 1), "B": (1, 0), "C": (0, 1)}


def table_of(w, q):
    n = len(w)
    return tuple(int(sum(wi * ((x >> i) & 1) for i, wi in enumerate(w)) >= q) for x in range(2 ** n))


def shape(ones, n_nodes):
    rows = sorted(set(i for i, j in ones))
    if sorted(map(tuple, ones)) == sorted((i, 0) for i in range(1, n_nodes)):
        return "voters_to_S"
    if len(rows) == 1 and rows[0] >= 1:
        return "single_voter"
    if len(rows) == 1 and rows[0] == 0:
        return "S_source"
    return "other"


def scan(table, n, eta, state, circuit_off):
    tpm = input_tpm(tuple(table), n, eta)
    nn = n + 1
    net = pyphi.Network(tpm, cm=cm_numeric(tpm))
    sub = pyphi.Subsystem(net, tuple(state), nodes=tuple(range(nn)))
    orig = connectivity.is_strong
    if circuit_off:
        connectivity.is_strong = lambda *a, **k: True
    try:
        sia_phi = float(new_big_phi.sia(sub).phi)
        ss = new_big_phi.system_intrinsic_information(sub)
        cuts = []
        for i, p in enumerate(system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme="SET_UNI/BI")):
            s = new_big_phi.evaluate_partition(p, sub, ss)
            cm = np.asarray(p.cut_matrix(nn))
            ones = [[int(a), int(b)] for a, b in zip(*np.nonzero(cm))]
            cuts.append((i, float(s.normalized_phi), float(s.phi), ones))
    finally:
        connectivity.is_strong = orig
    bp = min(cuts, key=lambda c: (c[1], -c[2]))
    bk, bc = None, None
    for c in cuts:
        k = (PyPhiFloat(c[1]), PyPhiFloat(-c[2]))
        if bk is None or k < bk:
            bk, bc = k, c
    mn = min(c[1] for c in cuts)
    tied = [c for c in cuts if PyPhiFloat(c[1]) == PyPhiFloat(mn)]
    shapes = {}
    for c in tied:
        sh = shape(c[3], nn)
        shapes[sh] = shapes.get(sh, 0) + 1
    phis = [c[2] for c in tied]
    return dict(sia=sia_phi, plain=bp[2], key=bc[2], key_index=bc[0], key_shape=shape(bc[3], nn), key_cut=bc[3], n_cuts=len(cuts),
                n_tied=len(tied), tie_shapes=shapes, tie_phi_min=min(phis), tie_phi_max=max(phis),
                tie_same_phi=bool(PyPhiFloat(min(phis)) == PyPhiFloat(max(phis))), tie_indices=[c[0] for c in tied])


def cached(name, fn):
    f = CACHE / (name + ".json")
    if f.exists():
        return json.loads(f.read_text())
    d = fn()
    CACHE.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(d))
    return d


def run_task(t):
    d = cached(t["id"], lambda: scan(t["table"], t["n"], t["eta"], t["state"], t["off"]))
    return dict(t, **d)


def build_tasks():
    tasks = []
    S = json.loads((SRC / "dummy_fresh_sets.json").read_text())
    for k, etas in (("R", (0.35, 0.40, 0.49)), ("F", (0.45,))):
        for d in S[k]:
            for e in etas:
                tasks.append(dict(kind=k, id=f"{k}_{d['name']}_T_{e}", name=d["name"], side="T", n=d["n"], table=d["table"], eta=e, state=[0] * (d["n"] + 1), off=True))
                tasks.append(dict(kind=k, id=f"{k}_{d['name']}_Rd_{e}", name=d["name"], side="R", n=d["m"], table=d["red"], eta=e, state=[0] * (d["m"] + 1), off=False))
    P = json.loads((SRC / "onset_other_states_results.json").read_text())["points"]
    for p in P:
        if p["n"] == 5 and p["state"] in STATES_O5:
            w, q = RULES_O5[p["rule"]]
            s0, v = STATES_O5[p["state"]]
            tasks.append(dict(kind="O5", id=f"O5_{p['rule']}_{p['state']}_{p['tag']}", name=p["rule"], st=p["state"], tag=p["tag"], n=5,
                              table=list(table_of(w, q)), eta=p["eta"], state=[s0] + [v] * 5, off=False))
    return tasks


def quick():
    from collections import Counter
    print(f"pyphi {version('pyphi')}", flush=True)
    tasks = build_tasks()
    c = Counter(t["kind"] for t in tasks)
    print(f"systems to scan: R {c['R']}, F {c['F']}, O5 {c['O5']}", flush=True)
    for t in [x for x in tasks if x["id"] in ("R_n3_w122q2_T_0.4", "O5_1of5_A_0.25")]:
        r = run_task(t)
        print(f"  {t['id']}: sia {r['sia']:.9f}, all cuts plain {r['plain']:.9f}, all cuts PyPhi key {r['key']:.9f}, tied cuts {r['n_tied']}", flush=True)
    print("QUICK OK", flush=True)


def compute(jobs):
    print(f"pyphi {version('pyphi')}", flush=True)
    tasks = build_tasks()
    with Pool(jobs) as pool:
        res = pool.map(run_task, tasks, chunksize=1)
    issue = lambda r: abs(r["plain"] - r["key"]) >= TOL
    scores = {}
    for k, npairs, hyp in (("R", 33, "H1"), ("F", 8, "H2")):
        S_ = [r for r in res if r["kind"] == k]
        a = sum(not issue(r) for r in S_)
        pairs = {}
        for r in S_:
            pairs.setdefault((r["name"], r["eta"]), {})[r["side"]] = r
        pr = [v for v in pairs.values() if "T" in v and "R" in v]
        b = sum(abs(v["T"]["key"] - min(0.0, v["R"]["key"])) < TOL for v in pr)
        bp = sum(abs(v["T"]["plain"] - min(0.0, v["R"]["plain"])) < TOL for v in pr)
        ok = a == len(S_) and b == len(pr) == npairs
        scores[hyp] = ok
        print(f"{hyp} {k} (dummy tables): {len(S_)} systems, PyPhi key = plain in {a}; pairs {len(pr)}: min_T = min(0, min_R) with PyPhi key in {b}, with plain in {bp}: {'SUPPORTED' if ok else 'REFUTED'}", flush=True)
    O = [r for r in res if r["kind"] == "O5"]
    iss = [r for r in O if issue(r)]
    posO = [r for r in O if r["sia"] > TOL]
    b3 = sum(abs(r["key"] - r["sia"]) < TOL for r in posO)
    h3 = len(iss) <= 0.10 * len(O) and all(r["key"] > 0 for r in iss) and b3 == len(posO)
    scores["H3"] = h3
    print(f"H3 O5 (five-voter other states): {len(O)} systems, tie issue in {len(iss)} (all with PyPhi-key minimum > 0: {all(r['key'] > 0 for r in iss)}); "
          f"sia > 0 in {len(posO)}, PyPhi key = sia in {b3}: {'SUPPORTED' if h3 else 'REFUTED'}", flush=True)
    # H4 positive minimum, tie set > 1
    P = [r for r in res if r["key"] > TOL and r["n_tied"] > 1]
    def h4ok(r):
        return set(r["tie_shapes"]) <= {"single_voter"} or r["tie_same_phi"]
    a4 = sum(h4ok(r) for r in P)
    h4 = a4 == len(P)
    scores["H4"] = h4
    allsingle = sum(set(r["tie_shapes"]) <= {"single_voter"} for r in P)
    samephi = sum(r["tie_same_phi"] for r in P)
    print(f"H4 positive minimum with more than one tied cut: {len(P)} systems; every tied cut is a single-voter cut in {allsingle}; all tied cuts have the same phi in {samephi}; "
          f"either in {a4}: {'SUPPORTED' if h4 else 'REFUTED'}", flush=True)
    for k in ("R", "F", "O5"):
        Pk = [r for r in P if r["kind"] == k]
        print(f"  H4 {k}: {len(Pk)} systems, hold in {sum(h4ok(r) for r in Pk)}", flush=True)
    # H5 negative minimum
    Ng = [r for r in res if r["key"] < -TOL]
    def h5ok(r):
        return r["n_tied"] == 1 and r["key_shape"] == "voters_to_S"
    a5 = sum(h5ok(r) for r in Ng)
    h5 = a5 == len(Ng)
    scores["H5"] = h5
    print(f"H5 negative minimum: {len(Ng)} systems; tie set has exactly one cut and it is voters -> S in {a5}: {'SUPPORTED' if h5 else 'REFUTED'}", flush=True)
    for k in ("R", "F", "O5"):
        Nk = [r for r in Ng if r["kind"] == k]
        print(f"  H5 {k}: {len(Nk)} systems, hold in {sum(h5ok(r) for r in Nk)}", flush=True)
    for r in P:
        if not h4ok(r):
            print(f"  H4 MISS {r['id']}: key {r['key']:.9f}, tied {r['n_tied']}, shapes {r['tie_shapes']}, phi range {r['tie_phi_min']:.9f}..{r['tie_phi_max']:.9f}", flush=True)
    for r in Ng:
        if not h5ok(r):
            print(f"  H5 MISS {r['id']}: key {r['key']:.9f}, tied {r['n_tied']}, winner shape {r['key_shape']}, shapes {r['tie_shapes']}", flush=True)
    for r in res:
        if issue(r):
            print(f"  TIE ISSUE {r['id']}: plain {r['plain']:.9f}, PyPhi key {r['key']:.9f}, sia {r['sia']:.9f}, tied {r['n_tied']}", flush=True)
    Z = [r for r in res if abs(r["key"]) <= TOL]
    print(f"systems with PyPhi-key minimum = 0: {len(Z)}", flush=True)
    for k in ("R", "F", "O5"):
        S_ = [r for r in res if r["kind"] == k]
        print(f"H6 {k}: {len(S_)} systems, true minimum over all cuts (PyPhi key) differs from sia in {sum(abs(r['key'] - r['sia']) >= TOL for r in S_)}", flush=True)
    print("SCORES " + ", ".join(f"{k} {'SUPPORTED' if v else 'REFUTED'}" for k, v in scores.items()), flush=True)
    (HERE / "results" / "results.json").write_text(json.dumps(dict(pyphi=version("pyphi"), hypotheses=scores, results=res), indent=1))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--compute", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    if a.quick:
        quick()
    elif a.compute:
        compute(min(a.jobs, 2))
    else:
        ap.print_help()
