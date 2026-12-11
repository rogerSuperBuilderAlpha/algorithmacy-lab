"""quorum_correlated_errors: common-shock input errors on the Probe 464 quorum hubs.

Run from the repo root:
    python -m org_frontier.studies.quorum_correlated_errors.run          # print only
    python -m org_frontier.studies.quorum_correlated_errors.run --write  # also save results.json
Hypotheses, grid and controls were fixed in hypotheses.md before this file existed.
"""

import argparse
import json
import os
from importlib.metadata import version
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.classifier.classifier import PHI_EPS, classify  # noqa: E402
from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import FORMS, input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import (  # noqa: E402
    cm_numeric, gate_c1, labels_for, table_of,
)

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

ETAS = (0.1, 0.2)
RHOS = (0.0, 0.25, 0.5, 0.75, 1.0)


def correlated_tpm(table, n, eta, rho):
    """Mixture: with prob rho one shared flip of all observed bits, else independent flips."""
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


def commit_tpm(table, n, eps):
    tpm = np.zeros((2 ** (n + 1), n + 1))
    for state in range(len(tpm)):
        out = table[state >> 1]
        tpm[state, 0] = (1 - eps) if out else eps
        tpm[state, 1:] = state & 1
    return tpm


def read(tpm, n, labels):
    cm = cm_numeric(tpm)
    v = classify(tpm, cm, labels=labels)
    net = pyphi.Network(tpm, cm=cm, node_labels=labels)
    cores = []
    for index in reachable_states(tpm, n + 1):
        state = tuple((index >> i) & 1 for i in range(n + 1))
        mc = new_big_phi.maximal_complex(net, state)
        if isinstance(mc, new_big_phi.NullPhiStructure):
            cores.append(((), 0.0))
        else:
            cores.append((tuple(labels[i] for i in mc.node_indices), float(mc.phi)))
    top = max((phi for _, phi in cores), default=0.0)
    winners = sorted({c for c, phi in cores if phi > PHI_EPS and abs(phi - top) <= PHI_EPS})
    return float(v.max_phi), top, winners


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 FAILED")
    print("C1 instrument gate: PASS")
    rows = []
    for name, weights, quota in FORMS:
        n = len(weights)
        labels = labels_for(n)
        table = table_of(weights, quota)
        for eta in ETAS:
            for rho in RHOS:
                tpm = correlated_tpm(table, n, eta, rho)
                if rho == 0.0:
                    assert np.allclose(tpm, input_tpm(table, n, eta), atol=1e-12, rtol=0), "C2 TPM"
                if rho == 1.0 and name == "majority":
                    assert np.allclose(tpm, commit_tpm(table, n, eta), atol=1e-12, rtol=0), "C3 TPM"
                whole, top, winners = read(tpm, n, labels)
                rows.append(dict(form=name, eta=eta, rho=rho, whole_phi=whole,
                                 max_core_phi=top, cores=[list(c) for c in winners]))
                print(f"{name:<11} eta={eta:.1f} rho={rho:.2f} whole={whole:.6f} "
                      f"core_phi={top:.6f} cores={['+'.join(c) for c in winners]}", flush=True)
    get = {(r["form"], r["eta"], r["rho"]): r for r in rows}
    c2 = (abs(get[("majority", 0.1, 0.0)]["whole_phi"] - 0.026981) < 5e-7
          and all(abs(get[(f, 0.1, 0.0)]["whole_phi"] - 1.854569) < 5e-7 for f in ("OR", "AND")))
    print(f"C2 rho=0 reproduces Probe 464: {'PASS' if c2 else 'FAIL'}")
    print("C3 rho=1 majority equals commit noise: PASS")
    if not c2:
        raise SystemExit("C2 FAILED")
    full = ["S", "P1", "P2", "P3"]
    maj = {e: [get[("majority", e, r)]["whole_phi"] for r in RHOS] for e in ETAS}
    s = {}
    s["H1"] = all(maj[e][-1] <= PHI_EPS for e in ETAS)
    s["H2"] = all(p > PHI_EPS for e in ETAS for p in maj[e][:-1])
    s["H3"] = all(all(a > b for a, b in zip(maj[e], maj[e][1:])) for e in ETAS)
    s["H4"] = all(get[(f, e, r)]["cores"] and all(sorted(c) == sorted(full) for c in get[(f, e, r)]["cores"])
                  for f in ("OR", "AND") for e in ETAS for r in RHOS)
    s["H5"] = all(abs(get[("OR", e, r)]["whole_phi"] - get[("AND", e, r)]["whole_phi"]) <= 1e-6
                  for e in ETAS for r in RHOS)
    s["H6"] = not any(sorted(c) == sorted(full) for e in ETAS for r in RHOS
                      for c in get[("majority", e, r)]["cores"])
    s["H7"] = all(get[(f, e, r)]["cores"] and all(sorted(c) == ["P3", "P4", "S"] for c in get[(f, e, r)]["cores"])
                  for f in ("weighted-2", "weighted-5") for e in ETAS for r in RHOS)
    for k, ok in s.items():
        print(f"{k}: {'SUPPORTED' if ok else 'REFUTED'}")
    if args.write:
        out = dict(pyphi_version=version("pyphi"), phi_eps=PHI_EPS, etas=ETAS, rhos=RHOS,
                   hypotheses={k: "SUPPORTED" if ok else "REFUTED" for k, ok in s.items()}, rows=rows)
        Path(__file__).with_name("results.json").write_text(json.dumps(out, indent=2) + "\n")


if __name__ == "__main__":
    main()
