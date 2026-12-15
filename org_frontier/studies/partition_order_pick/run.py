"""partition_order_pick: does the MIP PyPhi reports depend on the order it walks the partitions?

python -m org_frontier.studies.partition_order_pick.run            # print, all four cases
python -m org_frontier.studies.partition_order_pick.run --write    # also save results/results.json
python -m org_frontier.studies.partition_order_pick.run --quick    # cases A and B only (CI)
Hypotheses fixed in hypotheses.md (first d4166d34, re-committed 925fc3f2) before this file existed.
"""

import argparse
import json
import os
import random
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import new_big_phi, utils  # noqa: E402
from pyphi.conf import config  # noqa: E402
from pyphi.partition import system_partitions  # noqa: E402

from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, labels_for, table_of  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

SEEDS = range(20)
N5, K = 5, 3


def p_obs(x, y, k, eta, rho):
    """Copied verbatim from shared_block_partial/run.py (#1367), via negative_phi_early_stop (#1372)."""
    m = (1 << k) - 1
    xb, yb = x & m, y & m
    d = (xb ^ yb).bit_count()
    shared = eta if yb == xb ^ m else (1 - eta) if yb == xb else 0.0
    p = rho * shared + (1 - rho) * eta ** d * (1 - eta) ** (k - d)
    for i in range(k, N5):
        p *= eta if ((x >> i) & 1) != ((y >> i) & 1) else 1 - eta
    return p


def block_tpm(table, k, eta, rho):
    """Copied verbatim from shared_block_partial/run.py (#1367)."""
    tpm = np.zeros((1 << (N5 + 1), N5 + 1))
    for state in range(1 << (N5 + 1)):
        x = state >> 1
        p = sum(out * p_obs(x, y, k, eta, rho) for y, out in enumerate(table))
        tpm[state, 0] = min(1.0, max(0.0, p))  # clip float round-off
        tpm[state, 1:] = state & 1
    return tpm


CASES = {  # name: (n, tpm builder, known whole Phi)
    "A": (3, lambda: input_tpm(table_of((1, 1, 1), 1), 3, 0.1), 1.854569),
    "B": (3, lambda: input_tpm(table_of((1, 1, 1), 2), 3, 0.1), 0.026981),
    "C": (5, lambda: block_tpm(table_of((1,) * 5, 3), K, 0.2, 1.0), -0.067251),
    "D": (5, lambda: block_tpm(table_of((1,) * 5, 3), K, 0.2, 0.5), -0.001384),
}


def form(p):
    return " / ".join(line.strip() for line in str(p).splitlines())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--quick", action="store_true", help="cases A and B only (CI)")
    a = ap.parse_args()
    print(f"SYSTEM_PARTITION_TYPE = {config.SYSTEM_PARTITION_TYPE}  PRECISION = {config.PRECISION}")
    out, c1 = {}, True
    for name, (n, build, known) in CASES.items():
        if a.quick and n == 5:
            continue
        tpm = build()
        net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
        sub = pyphi.Subsystem(net, (0,) * (n + 1))
        parts = list(system_partitions(sub.node_indices, node_labels=sub.node_labels,
                                       partition_scheme=config.SYSTEM_PARTITION_TYPE))
        ss = new_big_phi.system_intrinsic_information(sub)
        raw = {form(p): float(new_big_phi.evaluate_partition(p, sub, ss).phi) for p in parts}
        nonpos = sorted(v for v in raw.values() if not utils.is_positive(v))
        full_min = min(raw.values())
        s0 = new_big_phi.sia(sub)
        ok = abs(float(s0.phi) - known) < 5e-7
        c1 &= ok
        rows = [dict(order="default", phi=float(s0.phi), reported=form(s0.partition), first_nonpos=None)]
        for seed in SEEDS:
            perm = parts[:]
            random.Random(seed).shuffle(perm)
            first = next((raw[form(p)] for p in perm if not utils.is_positive(raw[form(p)])), None)
            s = new_big_phi.sia(sub, partitions=perm, system_state=ss)
            rows.append(dict(order=f"seed{seed}", phi=float(s.phi), reported=form(s.partition), first_nonpos=first))
        phis = [r["phi"] for r in rows[1:]]
        labels = sorted({r["reported"] for r in rows[1:]})
        counts = {}
        for x in phis:
            counts[f"{x:.6f}"] = counts.get(f"{x:.6f}", 0) + 1
        out[name] = dict(n_partitions=len(parts), n_nonpositive=len(nonpos),
                         nonpositive_values={f"{v:.6f}": nonpos.count(v) for v in sorted(set(nonpos))},
                         full_min=full_min, default_phi=float(s0.phi), default_reported=form(s0.partition),
                         rows=rows, distinct_labels=len(labels), phi_counts=counts)
        print(f"{name}: known={ok} default phi={float(s0.phi):.6f} partitions={len(parts)} "
              f"nonpositive={len(nonpos)} {out[name]['nonpositive_values']} full_min={full_min:.6f} | "
              f"20 orders: phi counts {counts} distinct partitions={len(labels)}", flush=True)
        for r in rows:
            fn = "-" if r["first_nonpos"] is None else format(r["first_nonpos"], ".9f")
            print(f"   {name} {r['order']:>7} phi={r['phi']:.9f} first_nonpos={fn} {r['reported'].split(' / ')[0]}")
    print(f"C1 default order reproduces known values: {'PASS' if c1 else 'FAIL'}")
    if not c1:
        raise SystemExit("C1 FAILED")
    A, B = out["A"], out["B"]
    s = {
        "H1": all(r["reported"] == A["default_reported"] and abs(r["phi"] - A["default_phi"]) <= 1e-12
                  for r in A["rows"][1:]),
        "H2": all(abs(r["phi"] - B["default_phi"]) <= 1e-12 for r in B["rows"][1:]) and B["distinct_labels"] >= 2,
    }
    if not a.quick:
        C, D = out["C"], out["D"]
        s["H3"] = any(abs(r["phi"] - (-0.067251)) > 1e-6 for r in C["rows"][1:])
        s["H4"] = all(r["first_nonpos"] is not None and abs(r["phi"] - r["first_nonpos"]) <= 1e-12
                      and r["phi"] >= X["full_min"] - 1e-12 for X in (C, D) for r in X["rows"][1:])
    for h, v in s.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write and not a.quick:
        p = Path(__file__).with_name("results")
        p.mkdir(exist_ok=True)
        (p / "results.json").write_text(json.dumps(
            dict(hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in s.items()}, cases=out), indent=2) + "\n")


if __name__ == "__main__":
    main()
