"""Lazy update (nodes keep their last value with probability lambda) on three-valued median and min hubs.

Exact IIT 4.0 on the multivalued overlay third_party/pyphi_iit4_mv. Run from the repo root:
  python org_frontier/studies/ternary_lazy/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md.
"""
import argparse
import itertools
import json
import os
import sys
import time
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
for p in (ROOT / "third_party", ROOT):
    sys.path.insert(0, str(p))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402

from pyphi_iit4_mv import MultivaluedNetwork, exact_phi, maximal_complex  # noqa: E402
from pyphi_iit4_mv.conditional_independence import decode_state, encode_state  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
EPS = 1e-9
K = 3
N = 4
R = 0.1
LAMBDAS = (0.1, 0.25, 0.5, 0.75)
PLACEMENTS = ("mediator", "party", "all")
RULES = {"median": lambda x: sorted(x)[len(x) // 2], "min": lambda x: min(x)}
LABELS = ("S", "P1", "P2", "P3")
KS = (K,) * N
BASE = {"median": 0.022209, "min": 3.133882}


def build(rule, placement, lam, r=R):
    f = RULES[rule]
    lazy = [placement in ("mediator", "all")] + [placement in ("party", "all")] * (N - 1)
    size = K ** N
    sbs = np.zeros((size, size))
    for i in range(size):
        st = decode_state(i, KS)
        p_s = np.zeros(K)
        for reads in itertools.product(range(K), repeat=N - 1):
            p = 1.0
            for j, seen in zip(range(1, N), reads):
                p *= (1 - r) if st[j] == seen else r / (K - 1)
            p_s[f(reads)] += p
        dists = []
        for j in range(N):
            d = p_s.copy() if j == 0 else np.eye(K)[st[0]]
            if lazy[j]:
                d = (1 - lam) * d + lam * np.eye(K)[st[j]]
            dists.append(d)
        for nxt in itertools.product(range(K), repeat=N):
            p = 1.0
            for j, v in enumerate(nxt):
                p *= dists[j][v]
            if p:
                sbs[i, encode_state(nxt, KS)] += p
    cm = np.zeros((N, N))
    for j in range(1, N):
        cm[j, 0] = 1
        cm[0, j] = 1
    for j in range(N):
        if lazy[j]:
            cm[j, j] = 1
    return MultivaluedNetwork(sbs, list(KS), cm=cm, node_labels=LABELS)


def read(rule, placement, lam):
    net = build(rule, placement, lam)
    sbs = net.sbs()
    per_state = {}
    for j in range(len(sbs)):
        if sbs[:, j].sum() > 0:
            st = decode_state(j, KS)
            per_state["".join(map(str, st))] = exact_phi(net, st)
    whole = max(per_state.values())
    peaks = [s for s, v in per_state.items() if whole > EPS and abs(v - whole) <= 1e-9]
    cores = {}
    for s in peaks:
        mc = maximal_complex(net, tuple(int(c) for c in s))
        idx = mc.node_indices if getattr(mc, "node_indices", None) is not None else ()
        cores[s] = dict(core=[LABELS[i] for i in idx], phi=float(mc.phi))
    full = bool(cores) and all(set(c["core"]) == set(LABELS) for c in cores.values())
    return dict(rule=rule, placement=placement, lam=lam, r=R, n_states=len(per_state), whole_phi=whole,
                full_core=full, peak_states=peaks, peak_cores=cores, per_state=per_state)


def show(x):
    cores = sorted({"{" + ",".join(c["core"]) + "}" for c in x["peak_cores"].values()})
    top = max((c["phi"] for c in x["peak_cores"].values()), default=0.0)
    print(f"{x['rule']:<6} {x['placement']:<8} lam={x['lam']:<5} states={x['n_states']:<3} "
          f"whole={x['whole_phi']:.6f} full={'yes' if x['full_core'] else 'no '} "
          f"core={'|'.join(cores) or '-'} core_phi={top:.6f}", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    t0 = time.time()
    base = {rule: read(rule, "mediator", 0.0) for rule in RULES}
    ok = all(abs(base[r]["whole_phi"] - BASE[r]) < 1e-6 for r in RULES)
    print(f"C1 lambda = 0 controls (median 0.022209, min 3.133882): {'PASS' if ok else 'FAIL'}")
    if not ok:
        raise SystemExit("controls failed")
    if args.quick:
        for c in (("min", "mediator", 0.25), ("median", "party", 0.25)):
            show(read(*c))
        return
    rows = [read(rule, pl, lam) for rule in RULES for pl in PLACEMENTS for lam in LAMBDAS]
    for x in rows:
        show(x)
    g = {(x["rule"], x["placement"], x["lam"]): x["whole_phi"] for x in rows}
    b = {r: base[r]["whole_phi"] for r in RULES}
    mm = [g[("min", "mediator", lam)] for lam in LAMBDAS]
    scores = {
        "H1": 0.3 * b["min"] <= mm[0] <= 0.6 * b["min"] and all(x > y for x, y in zip(mm, mm[1:])),
        "H2": all(abs(g[("median", "mediator", lam)] - 0.022209) <= 1e-4 for lam in (0.1, 0.25)),
        "H3": g[("median", "party", 0.25)] > 0.022209,
        "H4": abs(g[("min", "party", 0.1)] - 3.133882) <= 1e-4,
        "H5": not any(x["full_core"] for x in rows if x["rule"] == "median"),
        "H6": all(g[("min", "all", lam)] < g[("min", "party", lam)] for lam in LAMBDAS),
    }
    for h, ok in scores.items():
        print(f"{h}: {'SUPPORTED' if ok else 'REFUTED'}")
    print(f"elapsed {time.time() - t0:.0f}s")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), eps=EPS, r=R,
            hypotheses={h: "SUPPORTED" if ok else "REFUTED" for h, ok in scores.items()},
            rows=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
