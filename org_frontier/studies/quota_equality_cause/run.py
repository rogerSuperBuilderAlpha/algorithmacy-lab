"""Why quota (3,2) gives the same Φ as (3,1): does the cut PyPhi picks cut the connection L -> S?

Run from the repo root: python org_frontier/studies/quota_equality_cause/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md.
"""
import argparse
import json
import os
import sys
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import config, new_big_phi  # noqa: E402
from pyphi.new_big_phi import evaluate_partition, system_partitions  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, gate_c1  # noqa: E402
from org_frontier.studies.noisy_readers.run import LABELS, NN, learner_tpm  # noqa: E402

pyphi.config.PROGRESS_BARS = False
STORED = json.loads((ROOT / "org_frontier/studies/other_quota_pairs/results/results.json").read_text())["rows"]
PAIRS = {"A": ((3, 1), (3, 2)), "B": ((1, 2), (1, 3))}
VARIANTS = ("and", "or")
ES = (0.0, 0.1, 0.5, 0.9)
LS = (4, 0)  # cut matrix entry [L][S]
QUICK = ((((3, 1), (3, 2)), "or", 0.1, (1, 0, 0, 0, 0)),)


def sub_for(pair, variant, e, state):
    tpm = learner_tpm(pair[0], pair[1], 0.1, variant, e)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=LABELS)
    return tpm, pyphi.Subsystem(net, state, range(NN))


def stored_best(pair, variant, e):
    x = next(r for r in STORED if (r["qc"], r["qt"]) == pair and r["variant"] == variant and r["e"] == e)
    s = max(x["states"], key=lambda s: s["full_phi"])
    return tuple(s["state"]), s["full_phi"]


def analyse(pair, variant, e, state):
    tpm, sub = sub_for(pair, variant, e, state)
    if sum(1 << i for i, b in enumerate(state)) not in set(reachable_states(tpm, NN)):
        return None
    sia = new_big_phi.sia(sub)
    sysst = new_big_phi.system_intrinsic_information(sub)
    parts = {}
    for part in system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme=config.SYSTEM_PARTITION_TYPE):
        cm = np.array(part.cut_matrix(NN)) > 0
        parts["".join(map(str, cm.astype(int).ravel()))] = (float(evaluate_partition(part, sub, sysst).phi), bool(cm[LS]))
    cm = np.array(sia.partition.cut_matrix(NN)) > 0
    return dict(phi=float(sia.phi), cut="".join(map(str, cm.astype(int).ravel())), cuts_LS=bool(cm[LS]), parts=parts)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:  # CI: sia in one state of one cell for both quotas (narrower than the full run)
        for pairs, v, e, st in QUICK:
            for p in pairs:
                a = analyse(p, v, e, st)
                print(f"({p[0]},{p[1]}) r=0.1 {v} e={e} state={''.join(map(str, st))} full-group phi={a['phi']:.6f} cuts L->S={a['cuts_LS']}", flush=True)
        return
    cells = []
    for g, (p1, p2) in PAIRS.items():
        for v in VARIANTS:
            for e in ES:
                st, ph = stored_best(p1, v, e)
                if ph <= 1e-9:
                    cells.append(dict(group=g, variant=v, e=e, positive=False))
                    print(g, v, e, "no positive state: skipped", flush=True)
                    continue
                a1, a2 = analyse(p1, v, e, st), analyse(p2, v, e, st)
                cell = dict(group=g, variant=v, e=e, state=list(st), stored_phi=ph, positive=True)
                if a1 is None or a2 is None:
                    cell["skipped"] = "state unreachable for one quota"
                    cells.append(cell)
                    print(g, v, e, "state unreachable for one quota: skipped", flush=True)
                    continue
                if abs(a1["phi"] - ph) > 1e-9:
                    raise SystemExit(f"CONTROL failed: {g} {v} e={e}: sia {a1['phi']:.9f} vs stored {ph:.9f}")
                common = set(a1["parts"]) & set(a2["parts"])
                nol = [k for k in common if not a1["parts"][k][1]]
                withl = [k for k in common if a1["parts"][k][1]]
                cell.update(phi_q1=a1["phi"], phi_q2=a2["phi"], cut_q1_LS=a1["cuts_LS"], cut_q2_LS=a2["cuts_LS"],
                            same_cut=a1["cut"] == a2["cut"], n_partitions=len(common),
                            noLS_all_equal=all(abs(a1["parts"][k][0] - a2["parts"][k][0]) <= 1e-12 for k in nol),
                            noLS_n=len(nol), withLS_n=len(withl),
                            withLS_any_differs=any(abs(a1["parts"][k][0] - a2["parts"][k][0]) > 1e-12 for k in withl))
                cells.append(cell)
                print({k: v for k, v in cell.items() if k != "state"}, flush=True)
    print("CONTROL (sia reproduces stored full-group phi in every analysed cell): PASS")
    cp = [c for c in cells if c["positive"] and "skipped" not in c]
    A = [c for c in cp if c["group"] == "A"]
    B = [c for c in cp if c["group"] == "B"]
    h1 = bool(A) and all(not c["cut_q1_LS"] and not c["cut_q2_LS"] and c["same_cut"] for c in A)
    h2 = bool(A) and all(c["noLS_all_equal"] for c in A)
    h3 = bool(A) and all(c["withLS_any_differs"] for c in A)
    eqB = [c for c in B if abs(c["phi_q1"] - c["phi_q2"]) <= 1e-9]
    neB = [c for c in B if abs(c["phi_q1"] - c["phi_q2"]) > 1e-9]
    h4 = (bool(eqB) and all(not c["cut_q1_LS"] and not c["cut_q2_LS"] for c in eqB)
          and bool(neB) and all(c["cut_q1_LS"] or c["cut_q2_LS"] for c in neB))
    h5 = bool(cp) and all(c["noLS_all_equal"] for c in cp)
    scores = dict(H1=h1, H2=h2, H3=h3, H4=h4, H5=h5)
    for h, ok in scores.items():
        print(f"{h}: {'SUPPORTED' if ok else 'REFUTED'}")
    print("analysed cells:", len(cp), "A:", len(A), "B:", len(B), "B equal:", len(eqB), "B differ:", len(neB))
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), hypotheses={h: "SUPPORTED" if ok else "REFUTED" for h, ok in scores.items()},
            cells=cells), indent=1) + "\n")


if __name__ == "__main__":
    main()
