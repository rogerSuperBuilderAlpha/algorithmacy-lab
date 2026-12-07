"""quorum_shared_block: five-party quorum hubs where the first k readings share every error.

python -m org_frontier.studies.quorum_shared_block.run                # full grid, print (~25 min)
python -m org_frontier.studies.quorum_shared_block.run --quick        # CI: 3-of-5 rows + C2 only (added after the scored run)
python -m org_frontier.studies.quorum_shared_block.run --write        # also save results/results.json
Hypotheses fixed in hypotheses.md (commit 29e26145) before this file existed.
"""

import argparse
import json
import os
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.classifier.classifier import PHI_EPS, classify  # noqa: E402
from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import (  # noqa: E402
    cm_numeric, gate_c1, labels_for, table_of,
)

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

N = 5
ETA = 0.2
QUOTAS = (1, 2, 3, 4, 5)
BLOCKS = (0, 2, 3, 4, 5)
FIVE_SIX_3OF5 = 0.004260  # five_six_node_quorum_ties (main), 3of5, independent noise, e = 0.2


def p_obs(x, y, k, eta=ETA):
    """P(observed y | actual x): bits 0..k-1 share one flip coin; the rest flip independently."""
    m = (1 << k) - 1
    if k == 0:
        p = 1.0
    else:
        xb, yb = x & m, y & m
        p = eta if yb == xb ^ m else (1 - eta) if yb == xb else 0.0
    for i in range(k, N):
        p *= eta if ((x >> i) & 1) != ((y >> i) & 1) else 1 - eta
    return p


def block_tpm(table, k, eta=ETA):
    tpm = np.zeros((1 << (N + 1), N + 1))
    for state in range(1 << (N + 1)):
        x = state >> 1
        p = sum(out * p_obs(x, y, k, eta) for y, out in enumerate(table))
        tpm[state, 0] = min(1.0, max(0.0, p))  # clip float round-off
        tpm[state, 1:] = state & 1
    return tpm


def output_slip_equivalent(table, k, eta=ETA):
    dev = max(abs(sum(table[y] * p_obs(x, y, k, eta) for y in range(1 << N))
                  - (eta + (1 - 2 * eta) * table[x])) for x in range(1 << N))
    return dev < 1e-12


def read(tpm, labels):
    cm = cm_numeric(tpm)
    v = classify(tpm, cm, labels=labels)
    net = pyphi.Network(tpm, cm=cm, node_labels=labels)
    cores = []
    for idx in reachable_states(tpm, N + 1):
        st = tuple((idx >> i) & 1 for i in range(N + 1))
        mc = new_big_phi.maximal_complex(net, st)
        if not isinstance(mc, new_big_phi.NullPhiStructure):
            cores.append((tuple(labels[i] for i in mc.node_indices), float(mc.phi)))
    top = max((p for _, p in cores), default=0.0)
    win = sorted({c for c, p in cores if p > PHI_EPS and abs(p - top) <= PHI_EPS})
    return float(v.max_phi), top, win


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--quick", action="store_true", help="CI subset: q = 3 only, no hypothesis scoring")
    a = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 FAILED")
    print("C1 instrument gate: PASS")
    labels = labels_for(N)
    full = sorted(labels)
    rows = []
    for q in ((3,) if a.quick else QUOTAS):
        table = table_of((1,) * N, q)
        for k in BLOCKS:
            tpm = block_tpm(table, k)
            if k == 0:
                assert np.allclose(tpm, input_tpm(table, N, ETA), atol=1e-12, rtol=0), "C2 TPM"
            eq = output_slip_equivalent(table, k)
            whole, top, win = read(tpm, labels)
            rows.append(dict(q=q, k=k, output_slip=eq, whole_phi=whole, max_core_phi=top,
                             cores=[list(c) for c in win]))
            print(f"q={q} k={k} output_slip={'EQ' if eq else 'no'} whole={whole:.6f} "
                  f"core_phi={top:.6f} cores={['+'.join(c) for c in win]}", flush=True)
    g = {(r["q"], r["k"]): r for r in rows}
    c2 = abs(g[(3, 0)]["whole_phi"] - FIVE_SIX_3OF5) < 5e-7
    print(f"C2 k=0 3of5 reproduces five_six_node_quorum_ties: {'PASS' if c2 else 'FAIL'}")
    if not c2:
        raise SystemExit("C2 FAILED")
    if a.quick:
        return
    eqs = sorted((q, k) for (q, k), r in g.items() if r["output_slip"])
    print(f"output-slip cases: {eqs}")
    pos = lambda q, k: g[(q, k)]["whole_phi"] > PHI_EPS  # noqa: E731
    s = {"H1": not pos(3, 4) and not pos(3, 5),
         "H2": all(pos(3, k) for k in (0, 2, 3))}
    s["H3"] = s["H1"] and s["H2"]
    s["H4"] = all(pos(q, k) for q in (1, 2, 4, 5) for k in BLOCKS)
    s["H5"] = all(abs(g[(q, k)]["whole_phi"] - g[(6 - q, k)]["whole_phi"]) <= 1e-6
                  for q in QUOTAS for k in BLOCKS)
    s["H6"] = not any(sorted(c) == full for k in BLOCKS for c in g[(3, k)]["cores"])
    for h, ok in s.items():
        print(f"{h}: {'SUPPORTED' if ok else 'REFUTED'}")
    if a.write:
        (Path(__file__).with_name("results") / "results.json").write_text(json.dumps(
            dict(n=N, eta=ETA, quotas=QUOTAS, blocks=BLOCKS, phi_eps=PHI_EPS,
                 hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in s.items()}, rows=rows),
            indent=2) + "\n")


if __name__ == "__main__":
    main()
