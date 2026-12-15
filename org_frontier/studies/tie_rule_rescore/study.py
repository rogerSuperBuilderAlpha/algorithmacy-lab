"""tie_rule_rescore: re-score minimum-over-cuts results of the onset studies with PyPhi's own comparison
(normalized phi within 1e-13 = tie, larger phi preferred) and report the true minimum over all cuts next to sia.
--quick: S0 (stored #1510 file) and a few scans; --compute: all sets, 2 workers, cached."""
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

RULES_1495 = {
    "1of2": ((1, 1), 1), "1of3": ((1, 1, 1), 1), "1of4": ((1,) * 4, 1), "2of4": ((1,) * 4, 2), "w211q2": ((2, 1, 1), 2),
    "w2111q2": ((2, 1, 1, 1), 2), "w3211q2": ((3, 2, 1, 1), 2), "w3211q3": ((3, 2, 1, 1), 3),
}
STATES_1495 = {"A": (1, 1), "B": (1, 0), "C": (0, 1)}


def table_of(w, q):
    n = len(w)
    return tuple(int(sum(wi * ((x >> i) & 1) for i, wi in enumerate(w)) >= q) for x in range(2 ** n))


def noisy_tpm(table, n, eta, eps):
    tpm = input_tpm(tuple(table), n, eta)
    for k in range(tpm.shape[0]):
        tpm[k, 1:] = (1 - eps) if (k & 1) else eps
    return tpm


def scan(tpm, state, circuit_off):
    n_nodes = tpm.shape[1]
    net = pyphi.Network(tpm, cm=cm_numeric(tpm))
    sub = pyphi.Subsystem(net, tuple(state), nodes=tuple(range(n_nodes)))
    orig = connectivity.is_strong
    if circuit_off:
        connectivity.is_strong = lambda *a, **k: True
    try:
        so = new_big_phi.sia(sub)
        sia_phi = float(so.phi)
        ss = new_big_phi.system_intrinsic_information(sub)
        cuts = []
        for i, p in enumerate(system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme="SET_UNI/BI")):
            s = new_big_phi.evaluate_partition(p, sub, ss)
            cuts.append((i, float(s.normalized_phi), float(s.phi)))
    finally:
        connectivity.is_strong = orig
    # plain float rule
    bp = min(cuts, key=lambda c: (c[1], -c[2]))
    # PyPhi's rule: PyPhiFloat comparisons, ties on normalized phi -> larger phi, first in list order
    bk, bc = None, None
    for c in cuts:
        k = (PyPhiFloat(c[1]), PyPhiFloat(-c[2]))
        if bk is None or k < bk:
            bk, bc = k, c
    mn = min(c[1] for c in cuts)
    tied = [c for c in cuts if PyPhiFloat(c[1]) == PyPhiFloat(mn)]
    return dict(sia=sia_phi, plain=bp[2], key=bc[2], key_index=bc[0], plain_index=bp[0], n_cuts=len(cuts), n_tied_normalized=len(tied),
                min_phi_among_normalized_ties=min(c[2] for c in tied), max_phi_among_normalized_ties=max(c[2] for c in tied))


def cached(name, fn):
    f = CACHE / (name + ".json")
    if f.exists():
        return json.loads(f.read_text())
    d = fn()
    CACHE.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(d))
    return d


def run_task(t):
    kind = t["kind"]
    if kind == "D":
        tpm = input_tpm(tuple(t["table"]), t["n"], t["eta"])
        st = tuple(int(c) for c in t["state"])
        off = t["side"] == "T"
    elif kind == "O":
        tpm = input_tpm(tuple(t["table"]), t["n"], t["eta"])
        st = tuple(int(c) for c in t["state"])
        off = False
    else:
        tpm = noisy_tpm(t["table"], t["n"], t["eta"], t["eps"])
        st = (t["s0"],) + tuple(int(c) for c in t["x"])
        off = False
    d = cached(t["id"], lambda: scan(tpm, st, off))
    return dict(t, **d)


def build_tasks():
    tasks = []
    S = json.loads((SRC / "dummy_fresh_sets.json").read_text())["E"]
    states = lambda n: [(s,) + (p,) * n for p in (0, 1) for s in (0, 1)]
    fmt = lambda st: "".join(map(str, st))
    for d in S:
        for st in states(d["n"]):
            tasks.append(dict(kind="D", id=f"D_{d['name']}_T_{fmt(st)}", name=d["name"], side="T", n=d["n"], table=d["table"], eta=0.45, state=fmt(st)))
            rs = (st[0],) + st[1:][: d["m"]]
            tasks.append(dict(kind="D", id=f"D_{d['name']}_R_{fmt(st)}", name=d["name"], side="R", n=d["m"], table=d["red"], eta=0.45, state=fmt(st), red_state=fmt(rs)))
    # fix reduced state: the reduced table has m voters, state = (S, voters equal)
    for t in tasks:
        if t["kind"] == "D" and t["side"] == "R":
            t["state"] = t["red_state"]
    P = json.loads((SRC / "onset_other_states_results.json").read_text())["points"]
    for p in P:
        if p["do_sia"] and p["state"] in STATES_1495 and p["rule"] in RULES_1495:
            w, q = RULES_1495[p["rule"]]
            s0, v = STATES_1495[p["state"]]
            tasks.append(dict(kind="O", id=f"O_{p['rule']}_{p['state']}_{p['tag']}", name=p["rule"], st=p["state"], tag=p["tag"], n=p["n"], table=list(table_of(w, q)),
                              eta=p["eta"], state=str(s0) + str(v) * p["n"], stored_sia=p["phi"]))
    N = json.loads((SRC / "noisy_voter_states_results.json").read_text())["cut"]
    for k, c in enumerate(N):
        w, q = RULES_1495[c["rule"]]
        tasks.append(dict(kind="N", id=f"N_{k}_{c['rule']}_{c['s0']}{c['x']}_{c['eps']}_{c['eta']}", name=c["rule"], grp=c["grp"], n=c["n"], table=list(table_of(w, q)),
                          eta=c["eta"], eps=c["eps"], s0=c["s0"], x=c["x"], stored_true=c["phi_true"], stored_sia=c["sia_phi"]))
    return tasks


def s0_check():
    K = json.loads((SRC / "onset_all_cuts_pyphi_key.json").read_text())
    a = sum(abs(o["reported"] - o["pyphi_all_cuts_phi"]) < TOL for o in K)
    diff = [o for o in K if abs(o["plain_true"] - o["pyphi_all_cuts_phi"]) >= TOL]
    b = len(diff) == 7 and all(o["tier"] == "below" and o["name"].startswith("1of") and o["name"][3:].isdigit() for o in diff)
    below = [o for o in K if o["tier"] == "below"]
    above = [o for o in K if o["tier"] != "below"]
    tb, ta = sum(o["n_tied_normalized"] > 1 for o in below), sum(o["n_tied_normalized"] > 1 for o in above)
    ok = a == len(K) == 198 and b and tb == 38 and ta == 0
    print(f"H1 S0 (#1510 stored): PyPhi-key all-cuts minimum = sia in {a} of {len(K)}; plain differs from PyPhi-key in {len(diff)}, all below onset and 1-of-n: {b}; "
          f"ties on minimum normalized phi: below {tb} of {len(below)}, above {ta} of {len(above)}: {'SUPPORTED' if ok else 'REFUTED'}", flush=True)
    return ok


def quick():
    print(f"pyphi {version('pyphi')}", flush=True)
    tasks = build_tasks()
    from collections import Counter
    c = Counter(t["kind"] for t in tasks)
    print(f"systems to scan: D {c['D']}, O {c['O']}, N {c['N']}", flush=True)
    s0_check()
    pick = [t for t in tasks if t["id"] in ("D_rt3_bc_d2_T_00000", "O_1of2_A_0.25")] + [t for t in tasks if t["kind"] == "N"][:1]
    for t in pick:
        r = run_task(t)
        print(f"  {t['id']}: sia {r['sia']:.9f}, all cuts plain {r['plain']:.9f}, all cuts PyPhi key {r['key']:.9f}", flush=True)
    print("QUICK OK", flush=True)


def compute(jobs):
    print(f"pyphi {version('pyphi')}", flush=True)
    h1 = s0_check()
    tasks = build_tasks()
    with Pool(jobs) as pool:
        res = pool.map(run_task, tasks, chunksize=2)
    D = [r for r in res if r["kind"] == "D"]
    O = [r for r in res if r["kind"] == "O"]
    N = [r for r in res if r["kind"] == "N"]
    issue = lambda r: abs(r["plain"] - r["key"]) >= TOL
    # H2
    a2 = sum(not issue(r) for r in D)
    pairs = {}
    for r in D:
        pairs.setdefault((r["name"], r["id"].split("_")[-1]), {})[r["side"]] = r
    pr = [v for v in pairs.values() if "T" in v and "R" in v]
    rel_key = sum(abs(v["T"]["key"] - min(0.0, v["R"]["key"])) < TOL for v in pr)
    rel_plain = sum(abs(v["T"]["plain"] - min(0.0, v["R"]["plain"])) < TOL for v in pr)
    pos = [r for r in D if r["sia"] > TOL]
    b2 = sum(abs(r["key"] - r["sia"]) < TOL for r in pos)
    h2 = a2 == len(D) and rel_key == len(pr) and b2 == len(pos)
    print(f"H2 D (dummy tables): {len(D)} systems, PyPhi key = plain in {a2}; pairs {len(pr)}: min_T = min(0, min_R) with PyPhi key in {rel_key}, with plain in {rel_plain}; "
          f"sia > 0 in {len(pos)}, PyPhi key = sia in {b2}: {'SUPPORTED' if h2 else 'REFUTED'}", flush=True)
    # H3
    posO = [r for r in O if r["sia"] > TOL]
    a3 = sum(abs(r["key"] - r["sia"]) < TOL for r in posO)
    iss = [r for r in O if issue(r)]
    b3 = len(iss) <= 0.10 * len(O) and all(r["key"] > 0 for r in iss)
    stored = sum(abs(r["sia"] - r["stored_sia"]) < TOL for r in O)
    h3 = a3 == len(posO) and b3
    print(f"H3 O (other states #1495): {len(O)} points, stored sia reproduced in {stored}; sia > 0 in {len(posO)}, PyPhi key = sia in {a3}; tie issue in {len(iss)} "
          f"(all with PyPhi-key minimum > 0: {all(r['key'] > 0 for r in iss)}): {'SUPPORTED' if h3 else 'REFUTED'}", flush=True)
    # H4
    a4 = sum(abs(r["key"] - r["stored_true"]) < TOL for r in N)
    i4 = sum(issue(r) for r in N)
    h4 = a4 == len(N)
    print(f"H4 N (noisy-voter states #1506): {len(N)} points, PyPhi key = stored phi_true in {a4}; tie issue (plain != PyPhi key) in {i4}: {'SUPPORTED' if h4 else 'REFUTED'}", flush=True)
    # H5 reporting
    for nm, S_ in (("D", D), ("O", O), ("N", N)):
        d = sum(abs(r["key"] - r["sia"]) >= TOL for r in S_)
        print(f"H5 {nm}: {len(S_)} systems, true minimum over all cuts (PyPhi key) differs from sia in {d}", flush=True)
    for r in D + O + N:
        if issue(r):
            print(f"  TIE ISSUE {r['id']}: plain {r['plain']:.9f}, PyPhi key {r['key']:.9f}, sia {r['sia']:.9f}, tied cuts {r['n_tied_normalized']}", flush=True)
    scores = dict(H1=h1, H2=h2, H3=h3, H4=h4)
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
