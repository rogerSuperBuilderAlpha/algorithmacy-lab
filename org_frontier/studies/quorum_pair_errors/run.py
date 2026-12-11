"""quorum_pair_errors: only P1 and P2 share reading errors; P3 is read independently.

python -m org_frontier.studies.quorum_pair_errors.run           # print only (CI)
python -m org_frontier.studies.quorum_pair_errors.run --write   # also save results.json
Hypotheses fixed in hypotheses.md (commit b46eda16) before this file existed.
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

FORMS = (("OR", (1, 1, 1), 1), ("majority", (1, 1, 1), 2), ("AND", (1, 1, 1), 3))
ETAS = (0.1, 0.2)
RHOS = (0.0, 0.25, 0.5, 0.75, 1.0)


def p_obs(x, y, eta, rho):
    """P(observed y | actual x): bits 0,1 (P1,P2) share a mixture shock; bit 2 (P3) independent."""
    xp, yp = x & 3, y & 3
    d = (xp ^ yp).bit_count()
    pair = rho * ((eta if yp == xp ^ 3 else 0.0) + ((1 - eta) if yp == xp else 0.0)) \
        + (1 - rho) * eta ** d * (1 - eta) ** (2 - d)
    p3 = eta if ((x >> 2) & 1) != ((y >> 2) & 1) else 1 - eta
    return pair * p3


def pair_tpm(table, eta, rho):
    tpm = np.zeros((16, 4))
    for state in range(16):
        x = state >> 1
        p = sum(out * p_obs(x, y, eta, rho) for y, out in enumerate(table))
        tpm[state, 0] = min(1.0, max(0.0, p))  # clip float round-off (sums of 8 terms can exceed 1 by ~1e-16)
        tpm[state, 1:] = state & 1
    return tpm


def read(tpm, labels):
    cm = cm_numeric(tpm)
    v = classify(tpm, cm, labels=labels)
    net = pyphi.Network(tpm, cm=cm, node_labels=labels)
    cores = []
    for idx in reachable_states(tpm, 4):
        st = tuple((idx >> i) & 1 for i in range(4))
        mc = new_big_phi.maximal_complex(net, st)
        if not isinstance(mc, new_big_phi.NullPhiStructure):
            cores.append((tuple(labels[i] for i in mc.node_indices), float(mc.phi)))
    top = max((p for _, p in cores), default=0.0)
    win = sorted({c for c, p in cores if p > PHI_EPS and abs(p - top) <= PHI_EPS})
    return float(v.max_phi), top, win


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 FAILED")
    print("C1 instrument gate: PASS")
    rows = []
    for name, w, q in FORMS:
        labels = labels_for(3)
        table = table_of(w, q)
        for eta in ETAS:
            for rho in RHOS:
                tpm = pair_tpm(table, eta, rho)
                if rho == 0.0:
                    assert np.allclose(tpm, input_tpm(table, 3, eta), atol=1e-12, rtol=0), "C2 TPM"
                whole, top, win = read(tpm, labels)
                rows.append(dict(form=name, eta=eta, rho=rho, whole_phi=whole, max_core_phi=top,
                                 cores=[list(c) for c in win]))
                print(f"{name:<9} eta={eta:.1f} rho={rho:.2f} whole={whole:.6f} core_phi={top:.6f} "
                      f"cores={['+'.join(c) for c in win]}", flush=True)
    g = {(r["form"], r["eta"], r["rho"]): r for r in rows}
    c2 = abs(g[("majority", 0.1, 0.0)]["whole_phi"] - 0.026981) < 5e-7
    print(f"C2 rho=0 reproduces Probe 464: {'PASS' if c2 else 'FAIL'}")
    if not c2:
        raise SystemExit("C2 FAILED")
    full = sorted(["S", "P1", "P2", "P3"])
    cells = [(e, r) for e in ETAS for r in RHOS]
    s = {
        "H1": all(g[("majority", e, r)]["whole_phi"] > PHI_EPS for e, r in cells),
        "H2": all(g[("majority", e, 1.0)]["whole_phi"] < g[("majority", e, 0.0)]["whole_phi"] for e in ETAS),
        "H3": all(g[(f, e, r)]["cores"] and all(sorted(c) == full for c in g[(f, e, r)]["cores"])
                  for f in ("OR", "AND") for e, r in cells),
        "H4": all(abs(g[("OR", e, r)]["whole_phi"] - g[("AND", e, r)]["whole_phi"]) <= 1e-6 for e, r in cells),
        "H5": not any(sorted(c) == full for e, r in cells for c in g[("majority", e, r)]["cores"]),
        "H6": all(g[("majority", e, 1.0)]["cores"] and all("P3" in c for c in g[("majority", e, 1.0)]["cores"])
                  for e in ETAS),
    }
    for k, ok in s.items():
        print(f"{k}: {'SUPPORTED' if ok else 'REFUTED'}")
    if a.write:
        Path(__file__).with_name("results.json").write_text(json.dumps(
            dict(etas=ETAS, rhos=RHOS, phi_eps=PHI_EPS,
                 hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in s.items()}, rows=rows),
            indent=2) + "\n")


if __name__ == "__main__":
    main()
