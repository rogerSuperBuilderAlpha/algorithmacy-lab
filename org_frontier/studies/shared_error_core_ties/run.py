"""shared_error_core_ties: list every subset's phi at rho = 1 to see whether lopsided cores are ties.

python -m org_frontier.studies.shared_error_core_ties.run            # print (CI)
python -m org_frontier.studies.shared_error_core_ties.run --write    # also save results.json
Hypotheses fixed in hypotheses.md (commit dacf5ca0) before this file existed.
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
from org_frontier.classifier.classifier import PHI_EPS  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import (  # noqa: E402
    cm_numeric, gate_c1, labels_for, table_of,
)

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

ETAS = (0.1, 0.2)


def correlated_tpm(table, n, eta, rho):
    """Copied verbatim from quorum_correlated_errors/run.py (#1361)."""
    tpm = np.zeros((2 ** (n + 1), n + 1))
    full = (1 << n) - 1
    for state in range(len(tpm)):
        actual = state >> 1
        p = 0.0
        for observed, output in enumerate(table):
            d = (actual ^ observed).bit_count()
            indep = eta ** d * (1 - eta) ** (n - d)
            shared = (eta if observed == actual ^ full else 0.0) + ((1 - eta) if observed == actual else 0.0)
            p += output * (rho * shared + (1 - rho) * indep)
        tpm[state, 0] = p
        tpm[state, 1:] = state & 1
    return tpm


def p_obs(x, y, eta, rho):
    """Copied verbatim from quorum_pair_errors/run.py (#1364)."""
    xp, yp = x & 3, y & 3
    d = (xp ^ yp).bit_count()
    pair = rho * ((eta if yp == xp ^ 3 else 0.0) + ((1 - eta) if yp == xp else 0.0)) \
        + (1 - rho) * eta ** d * (1 - eta) ** (2 - d)
    p3 = eta if ((x >> 2) & 1) != ((y >> 2) & 1) else 1 - eta
    return pair * p3


def pair_tpm(table, eta, rho):
    """Copied verbatim from quorum_pair_errors/run.py (#1364)."""
    tpm = np.zeros((16, 4))
    for state in range(16):
        x = state >> 1
        p = sum(out * p_obs(x, y, eta, rho) for y, out in enumerate(table))
        tpm[state, 0] = min(1.0, max(0.0, p))  # clip float round-off (sums of 8 terms can exceed 1 by ~1e-16)
        tpm[state, 1:] = state & 1
    return tpm


CASES = (  # name, weights, quota, builder, mirror partners, reported core phi by eta
    ("weighted-2", (1, 1, 2, 2), 2, "shared", (("S", "P3"), ("S", "P4")), {0.1: 1.8, 0.2: 1.6}),
    ("weighted-5", (1, 1, 2, 2), 5, "shared", (("S", "P3"), ("S", "P4")), {0.1: 1.8, 0.2: 1.6}),
    ("OR", (1, 1, 1), 1, "pair", (("S", "P1"), ("S", "P2")), {0.1: 1.62, 0.2: 1.28}),
    ("AND", (1, 1, 1), 3, "pair", (("S", "P1"), ("S", "P2")), {0.1: 1.62, 0.2: 1.28}),
)


def subset_phis(tpm, labels):
    """Best phi of every subset over reachable states (all_complexes = SIA of every subsystem)."""
    n_nodes = len(labels)
    cm = cm_numeric(tpm)
    net = pyphi.Network(tpm, cm=cm, node_labels=labels)
    best = {}
    for idx in reachable_states(tpm, n_nodes):
        st = tuple((idx >> i) & 1 for i in range(n_nodes))
        for s in new_big_phi.all_complexes(net, st):
            key = tuple(labels[i] for i in s.node_indices)
            best[key] = max(best.get(key, 0.0), float(s.phi))
    return best


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 FAILED")
    print("C1 instrument gate: PASS")
    rows, c2_ok = [], True
    for name, w, q, builder, partners, reported in CASES:
        n = len(w)
        labels = labels_for(n)
        table = table_of(w, q)
        for eta in ETAS:
            tpm = correlated_tpm(table, n, eta, 1.0) if builder == "shared" else pair_tpm(table, eta, 1.0)
            best = subset_phis(tpm, labels)
            top = max(best.values())
            ties = sorted(k for k, p in best.items() if p > PHI_EPS and abs(p - top) <= PHI_EPS)
            ok = abs(top - reported[eta]) < 5e-7
            c2_ok &= ok
            heavy = best.get(("S", "P3", "P4"))
            rows.append(dict(form=name, eta=eta, top_phi=top, ties=[list(t) for t in ties],
                             partners=[list(p) for p in partners], s_p3_p4=heavy,
                             phis={"+".join(k): v for k, v in sorted(best.items())}))
            extra = f" S+P3+P4={heavy:.6f}" if heavy is not None else ""
            print(f"{name:<11} eta={eta:.1f} top={top:.6f} C2={'PASS' if ok else 'FAIL'} "
                  f"ties={['+'.join(t) for t in ties]}{extra}", flush=True)
    print(f"C2 top phi matches #1361/#1364: {'PASS' if c2_ok else 'FAIL'}")
    if not c2_ok:
        raise SystemExit("C2 FAILED")
    s = {
        "H1": all(all(list(p) in r["ties"] for p in r["partners"]) for r in rows),
        "H2": all(sorted(r["ties"]) == sorted(r["partners"]) for r in rows),
        "H3": all(r["s_p3_p4"] is None or r["s_p3_p4"] < r["top_phi"] - PHI_EPS
                  for r in rows if r["form"].startswith("weighted")),
    }
    for h, v in s.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        Path(__file__).with_name("results.json").write_text(json.dumps(
            dict(etas=ETAS, phi_eps=PHI_EPS, hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in s.items()},
                 rows=rows), indent=2) + "\n")


if __name__ == "__main__":
    main()
