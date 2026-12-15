"""tie_tolerance: does the tolerance used to call normalized phi values tied (1e-13 PyPhi, 1e-12, 1e-9) change the tie set,
the chosen phi, or a near-tie count on the exact systems of #1510?  Counts cuts in a tolerance window; does not study how ties are broken.

--quick   : plan counts and one exact 2-voter system (seconds)
--compute : the scan (cached, --jobs 2, optional --budget-min M: tasks not started within M minutes are listed as not reached)
(no flag) : score from the cache
"""
import argparse
import json
import sys
import time
from importlib.metadata import version
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[2]))
CACHE = HERE / "results" / "cache"
TABLES = json.loads((HERE / "src" / "1510_tables.json").read_text())["tables"]
TOL = 1e-9
FIVE_LABELS = ("below_0.8", "below_5e-6")


def plan():
    out = []
    for x in TABLES:
        for g in x["grid"]:
            if x["n"] <= 4 or g["label"] in FIVE_LABELS:
                out.append(dict(name=x["name"], n=x["n"], table=x["table"], label=g["label"], eta=g["eta"]))
    out.sort(key=lambda t: (t["n"], t["name"], t["label"]))
    return out


def scan(task):
    import numpy as np  # noqa: F401
    import pyphi
    from pyphi import new_big_phi
    from pyphi.data_structures.pyphi_float import PyPhiFloat
    from pyphi.partition import system_partitions
    from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import cm_numeric, input_tpm

    n = task["n"]
    tpm = input_tpm(tuple(task["table"]), n, task["eta"])
    net = pyphi.Network(tpm, cm=cm_numeric(tpm))
    sub = pyphi.Subsystem(net, (0,) * (n + 1), nodes=tuple(range(n + 1)))
    sia_phi = float(new_big_phi.sia(sub).phi)
    ss = new_big_phi.system_intrinsic_information(sub)
    cuts = []
    for p in system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme="SET_UNI/BI"):
        s = new_big_phi.evaluate_partition(p, sub, ss)
        cuts.append((float(s.normalized_phi), float(s.phi)))
    bk = None
    for c in cuts:
        k = (PyPhiFloat(c[0]), PyPhiFloat(-c[1]))
        if bk is None or k < bk:
            bk, bc = k, c
    m = min(c[0] for c in cuts)
    tied = [c for c in cuts if PyPhiFloat(c[0]) == PyPhiFloat(m)]
    outside = [c[0] - m for c in cuts if PyPhiFloat(c[0]) != PyPhiFloat(m)]
    window = [c for c in cuts if PyPhiFloat(c[0]) != PyPhiFloat(m) and c[0] - m <= 1e-9]
    phi_tau = lambda tau: max(c[1] for c in cuts if c[0] - m <= tau)
    return dict(name=task["name"], n=n, label=task["label"], eta=task["eta"], sia=sia_phi, key=bc[1], n_cuts=len(cuts), n_tied=len(tied),
                n_tied_1e12=sum(c[0] - m <= 1e-12 for c in cuts), n_tied_1e9=sum(c[0] - m <= 1e-9 for c in cuts),
                window=len(window), first_gap=min(outside) if outside else None, spread=max(c[0] - m for c in tied),
                phi_1e12=phi_tau(1e-12), phi_1e9=phi_tau(1e-9))


def run(task):
    f = CACHE / f"{task['name']}_{task['label']}.json"
    if f.exists():
        return json.loads(f.read_text())
    r = scan(task)
    CACHE.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(r))
    return r


def run_timed(args):
    task, t_end = args
    f = CACHE / f"{task['name']}_{task['label']}.json"
    if not f.exists() and t_end is not None and time.time() > t_end:
        return None
    return run(task)


def quick():
    print(f"pyphi {version('pyphi')}", flush=True)
    pl = plan()
    from collections import Counter
    c = Counter(t["n"] for t in pl)
    print(f"systems planned: {len(pl)} (n=2: {c[2]}, n=3: {c[3]}, n=4: {c[4]}, n=5: {c[5]})", flush=True)
    t = next(x for x in pl if x["name"] == "1of2" and x["label"] == "below_5e-6")
    r = scan(t)
    ok = r["n_cuts"] == 22 and abs(r["sia"] - r["key"]) < TOL and r["window"] == 0 and r["n_tied"] > 1
    print(f"1of2 at eta*-5e-6: 22 cuts, sia = PyPhi-key minimum, more than one tied cut, empty window: {ok}", flush=True)
    assert ok
    print("QUICK OK", flush=True)


def compute(jobs, budget_min):
    t_end = time.time() + 60 * budget_min if budget_min else None
    pl = plan()
    with Pool(min(jobs, 2)) as pool:
        res = pool.map(run_timed, [(t, t_end) for t in pl], chunksize=1)
    print(f"scanned {sum(r is not None for r in res)} of {len(pl)}", flush=True)


def score():
    pl = plan()
    rs, missing = [], 0
    for t in pl:
        f = CACHE / f"{t['name']}_{t['label']}.json"
        if f.exists():
            rs.append(json.loads(f.read_text()))
        else:
            missing += 1
    print(f"pyphi {version('pyphi')}", flush=True)
    print(f"systems scanned: {len(rs)} of {len(pl)} planned ({missing} not reached)", flush=True)
    from collections import Counter
    print("by voters:", dict(sorted(Counter(r["n"] for r in rs).items())), flush=True)
    h1 = [r for r in rs if r["window"] != 0 or not (r["n_tied"] == r["n_tied_1e12"] == r["n_tied_1e9"])]
    print(f"H1 window empty and tie sets at 1e-13, 1e-12, 1e-9 identical: {len(rs) - len(h1)} of {len(rs)}: {'SUPPORTED' if not h1 else 'REFUTED'}", flush=True)
    for r in h1[:20]:
        print(f"  H1 MISS {r['name']} {r['label']}: tied {r['n_tied']} / {r['n_tied_1e12']} / {r['n_tied_1e9']}, window {r['window']}, first gap {r['first_gap']}", flush=True)
    h2 = [r for r in rs if r["spread"] >= 1e-14]
    mx = max(r["spread"] for r in rs)
    print(f"H2 spread inside PyPhi's tie set below 1e-14: {len(rs) - len(h2)} of {len(rs)} (largest spread {mx:.3e}): {'SUPPORTED' if not h2 else 'REFUTED'}", flush=True)
    for r in h2[:20]:
        print(f"  H2 MISS {r['name']} {r['label']}: spread {r['spread']:.3e}, tied {r['n_tied']}", flush=True)
    h3 = [r for r in rs if r["first_gap"] is not None and r["first_gap"] <= 1e-6]
    gaps = [r["first_gap"] for r in rs if r["first_gap"] is not None]
    print(f"H3 first gap above 1e-6: {len(rs) - len(h3)} of {len(rs)} (smallest first gap {min(gaps):.3e}; systems with no cut outside the tie set: {sum(r['first_gap'] is None for r in rs)}): {'SUPPORTED' if not h3 else 'REFUTED'}", flush=True)
    for r in h3[:20]:
        print(f"  H3 MISS {r['name']} {r['label']}: first gap {r['first_gap']:.3e}", flush=True)
    h4 = [r for r in rs if abs(r["phi_1e12"] - r["key"]) >= TOL or abs(r["phi_1e9"] - r["key"]) >= TOL]
    print(f"H4 Phi at tolerance 1e-12 and 1e-9 equals the PyPhi-key Phi: {len(rs) - len(h4)} of {len(rs)}: {'SUPPORTED' if not h4 else 'REFUTED'}", flush=True)
    h5 = [r for r in rs if abs(r["sia"] - r["key"]) >= TOL]
    print(f"H5 sia equals the PyPhi-key minimum: {len(rs) - len(h5)} of {len(rs)}: {'SUPPORTED' if not h5 else 'REFUTED'}", flush=True)
    for r in h5[:20]:
        print(f"  H5 MISS {r['name']} {r['label']}: sia {r['sia']:.9f}, key {r['key']:.9f}", flush=True)
    multi = [r for r in rs if r["n_tied"] > 1]
    print(f"systems with more than one cut tied at PyPhi's tolerance: {len(multi)} of {len(rs)}", flush=True)
    for lab in ("below_0.8", "below_5e-6", "above_5e-6"):
        s = [r for r in rs if r["label"] == lab]
        print(f"  {lab}: {sum(r['n_tied'] > 1 for r in s)} of {len(s)} with a tie set larger than one", flush=True)
    sc = dict(H1=not h1, H2=not h2, H3=not h3, H4=not h4, H5=not h5)
    print("SCORES " + ", ".join(f"{k} {'SUPPORTED' if v else 'REFUTED'}" for k, v in sc.items()), flush=True)
    (HERE / "results" / "results.json").write_text(json.dumps(dict(pyphi=version("pyphi"), hypotheses=sc, not_reached=missing, results=rs), indent=1))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--compute", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    ap.add_argument("--budget-min", type=float, default=None)
    a = ap.parse_args()
    if a.quick:
        quick()
    elif a.compute:
        compute(a.jobs, a.budget_min)
    else:
        score()

