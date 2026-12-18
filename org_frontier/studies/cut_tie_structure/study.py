"""cut_tie_structure: why cuts tie just below the input-noise onset, and which tied cut PyPhi returns.

python -m org_frontier.studies.cut_tie_structure.study --jobs 2 --write   # full run
python -m org_frontier.studies.cut_tie_structure.study --quick            # CI check
Hypotheses fixed in hypotheses.md (commit 4311c0ef) before any code of this study. predict.py and cuts.py make no PyPhi call;
PyPhi is used for its list order, its sia result (cut, phi, tie count, specified states) and nothing else.
"""

import argparse
import json
import math
import os
from itertools import permutations
from multiprocessing import Pool
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402
from pyphi.conf import config  # noqa: E402
from pyphi.partition import system_partitions  # noqa: E402

from org_frontier.probes.weighted_quorum.probe_weighted_quorum import table_of  # noqa: E402
from org_frontier.studies.cut_tie_structure.census import network  # noqa: E402
from org_frontier.studies.cut_tie_structure.cuts import Num, enumerate_cuts, ordered_cuts  # noqa: E402
from org_frontier.studies.cut_tie_structure.predict import group_cut, predict, voters_of  # noqa: E402

RULES = {
    "1of2": ((1, 1), 1), "1of3": ((1, 1, 1), 1), "1of4": ((1,) * 4, 1), "2of4": ((1,) * 4, 2),
    "w211q2": ((2, 1, 1), 2), "w2111q2": ((2, 1, 1, 1), 2), "w3211q2": ((3, 2, 1, 1), 2), "w3211q3": ((3, 2, 1, 1), 3),
    "1of5": ((1,) * 5, 1), "2of5": ((1,) * 5, 2), "w21111q2": ((2, 1, 1, 1, 1), 2), "w21111q3": ((2, 1, 1, 1, 1), 3),
    "w22111q2": ((2, 2, 1, 1, 1), 2),
}
SIZES = [3, 7, 15, 4, 2, 3, 2, 1, 31, 5, 4, 4, 3]  # H2, in RULES order
HOLD = {"w3111q3": ((3, 1, 1, 1), 3), "w2211q3": ((2, 2, 1, 1), 3), "w22111q3": ((2, 2, 1, 1, 1), 3),
        "w32111q3": ((3, 2, 1, 1, 1), 3), "w32111q4": ((3, 2, 1, 1, 1), 4), "w4211q4": ((4, 2, 1, 1), 4)}
ALL = {**RULES, **HOLD}
TOL = 1e-12
_C = {}


def cuts(N):
    if N not in _C:
        _C[N] = enumerate_cuts(N)
    return _C[N]


def eta_star(w, q):
    n, t = len(w), table_of(w, q)
    f = sum(t) / 2 ** n

    def p1(e):
        return sum(t[x] * e ** bin(x).count("1") * (1 - e) ** (n - bin(x).count("1")) for x in range(2 ** n))

    def gap(e):
        a = p1(e)
        ii = lambda p, u: p * (math.log2(p / u) + 1) if p > 0 else 0.0
        return ii(a, f) - ii(1 - a, 1 - f)
    prev, k = 1e-6, 1
    while prev < 0.5 - 1e-4:
        cur = min(1e-6 + k * 1e-4, 0.5 - 1e-9)
        if gap(cur) > 0:
            lo, hi = prev, cur
            while hi - lo > 1e-13:
                m = (lo + hi) / 2
                lo, hi = (lo, m) if gap(m) > 0 else (m, hi)
            return hi
        prev, k = cur, k + 1
    return None


def points(names):
    pts = []
    for nm in names:
        w, q = ALL[nm]
        es = eta_star(w, q)
        pts.append((nm, "onset-1e-6", es - 1e-6) if es is not None else (nm, "no-onset", None))
        pts += [(nm, "0.15", 0.15), (nm, "0.25", 0.25)]
    return [p for p in pts if p[2] is not None]


def orbit_invariant(w, masks):
    n = len(w)
    S = set(masks)
    for perm in permutations(range(n)):
        if all(w[perm[i]] == w[i] for i in range(n)):
            for m in S:
                m2 = sum(1 << perm[i] for i in range(n) if (m >> i) & 1)
                if m2 not in S:
                    return False
    return True


def point(args):
    nm, tag, e = args
    w, q = ALL[nm]
    n = len(w)
    N = n + 1
    z = (0,) * N
    pred = predict(w, q, e)
    hub = Num(w, q, e)
    d = hub.whole(z, cuts(N))
    _, net = network(w, q, e)
    sub = pyphi.Subsystem(net, z)
    ss = new_big_phi.system_intrinsic_information(sub)
    s = new_big_phi.sia(sub)
    pm = tuple(tuple(int(v) for v in r) for r in np.array(s.partition.cut_matrix(N), dtype=int))
    order = {cm: i for i, cm in enumerate(ordered_cuts(N))}
    tied_derived = set(d["tied_cuts"])
    tied_pred = set(pred["cuts"])
    first = min(pred["cuts"], key=lambda cm: order[cm])
    # H4
    h4a = all(sum(sum(r) for r in cm) == len(voters_of(m, n)) * n
              and sum(cm[i][j] for i in range(1, N) for j in range(1, N)) == len(voters_of(m, n)) * (n - 1)
              for m, cm in zip(pred["masks"], pred["cuts"]))
    rowsd = {r[2]: r[0] for r in d["rows"]}
    h4b, h4b_n = True, 0
    for m in pred["masks"]:
        k = len(voters_of(m, n))
        if k >= 2:
            h4b_n += 1
            gc = group_cut(m, n)
            ratio = rowsd[gc] / d["norm_phi"]
            h4b &= abs(ratio - n / (N - k)) <= 1e-9
    spec_ok = tuple(ss.effect.state) == z and tuple(ss.cause.state) == z
    return dict(rule=nm, tag=tag, eta=e, n=n, spec_ok=spec_ok, pred_size=len(pred["masks"]), derived_size=len(tied_derived),
                pyphi_ties=len(s.ties), h1=tied_pred == tied_derived, orbit=orbit_invariant(w, pred["masks"]),
                h4a=h4a, h4b=h4b, h4b_n=h4b_n, pyphi_cut_in_pred=pm in tied_pred, pick_is_first=pm == first,
                pyphi_pick_rank=sorted(order[cm] for cm in tied_pred).index(order[pm]) if pm in tied_pred else None,
                phi_err=abs(d["phi"] - float(s.phi)), phi=float(s.phi), pred_masks=pred["masks"])


def pyphi_order(N):
    _, net = network((1,) * (N - 1), 1, 0.1)
    sub = pyphi.Subsystem(net, (0,) * N)
    return [tuple(tuple(int(v) for v in r) for r in np.array(p.cut_matrix(N), dtype=int))
            for p in system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme=config.SYSTEM_PARTITION_TYPE)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    jobs = max(1, min(a.jobs, 2))
    Ns = (3, 4, 5) if a.quick else (3, 4, 5, 6)
    h5 = True
    print("list order:", flush=True)
    for N in Ns:
        same = ordered_cuts(N) == pyphi_order(N)
        h5 &= same
        print(f"  N={N}: derived ordered list equals PyPhi's as a sequence ({len(ordered_cuts(N))} cuts): {same}", flush=True)
    names = ["1of2", "w211q2", "2of4", "w2111q2", "w3111q3"] if a.quick else list(ALL)
    pts = points(names)
    if a.quick:
        pts = [p for p in pts if p[1] != "0.15"]
    with Pool(jobs) as pool:
        rows = pool.map(point, pts, chunksize=1)
    for r in rows:
        print(f"  {r['rule']:9s} {r['tag']:10s} eta={r['eta']:.9f} predicted ties {r['pred_size']} (derived list {r['derived_size']}, PyPhi {r['pyphi_ties']}) "
              f"masks {r['pred_masks']} same set: {r['h1']} PyPhi cut among predicted: {r['pyphi_cut_in_pred']} "
              f"first in list order: {r['pick_is_first']} (rank {r['pyphi_pick_rank']}) specified 0..0: {r['spec_ok']}", flush=True)
    c1 = all(r["phi_err"] <= TOL for r in rows)
    print(f"C1 derived Phi equals PyPhi at all {len(rows)} points: {'PASS' if c1 else 'FAIL'}", flush=True)
    if not c1:
        raise SystemExit("CONTROL FAILED")
    h0 = all(r["spec_ok"] for r in rows)
    h1 = all(r["h1"] for r in rows)
    on = [r for r in rows if r["tag"] == "onset-1e-6" and r["rule"] in RULES]
    sizes = [next(r["pred_size"] for r in on if r["rule"] == nm) for nm in RULES if any(r["rule"] == nm for r in on)]
    h2 = (sizes == SIZES) if not a.quick else all(next(r for r in on if r["rule"] == nm)["pred_size"] == SIZES[list(RULES).index(nm)] for nm in names if nm in RULES)
    h3 = all(r["orbit"] for r in rows)
    h4 = all(r["h4a"] and r["h4b"] for r in rows)
    h6 = all(r["pyphi_ties"] == r["pred_size"] for r in on)
    h7 = all(r["pick_is_first"] for r in rows)
    h7b = all(r["pick_is_first"] for r in rows if r["pyphi_ties"] == r["pred_size"])
    print(f"H0 specified cause/effect states are 0..0 at all points: {h0}", flush=True)
    print(f"H1 predicted tie set equals the derived list's tied set at all points: {h1}", flush=True)
    print(f"H2 tie sizes at the onset: {sizes}: {h2}", flush=True)
    print(f"H3 tie sets are invariant under permutations of equal-weight voters: {h3}", flush=True)
    print(f"H4 tied cuts have |M|(n-1) voter-voter connections; group cuts exceed them by n/(N-|M|): {h4}", flush=True)
    print(f"H5 ordered list equals PyPhi's: {h5}", flush=True)
    print(f"H6 PyPhi tie count equals the predicted size at the onset ({sum(r['pyphi_ties'] == r['pred_size'] for r in on)} of {len(on)} rules): {h6}", flush=True)
    print(f"H7 PyPhi returns the first predicted-tied cut in list order ({sum(r['pick_is_first'] for r in rows)} of {len(rows)} points): {h7}", flush=True)
    print(f"H7b same, restricted to points where PyPhi's tie count equals the prediction ({sum(r['pick_is_first'] for r in rows if r['pyphi_ties'] == r['pred_size'])} of "
          f"{sum(r['pyphi_ties'] == r['pred_size'] for r in rows)}): {h7b}", flush=True)
    if a.quick:
        if not (h0 and h1 and h2 and h3 and h4 and h5):
            raise SystemExit("CHECK FAILED")
        print("QUICK PASS")
        return
    h = dict(H0=h0, H1=h1, H2=h2, H3=h3, H4=h4, H5=h5, H6=h6, H7=h7)
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
                                                           H7b=h7b, points=rows), indent=2, default=str) + "\n")


if __name__ == "__main__":
    main()
