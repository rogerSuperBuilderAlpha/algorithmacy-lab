"""Post-hoc (written after seeing F1/F2 show no whole-Phi step): which states step at the predicted eps, per state?

Not scored. Run from the repo root: python org_frontier/studies/weighted_step_test/posthoc.py --write
"""
import argparse
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, labels_for  # noqa: E402
from org_frontier.studies.dummy_party_noise.run import noisy_tpm  # noqa: E402
from org_frontier.studies.weighted_step_test.run import CASES, HALF, predicted  # noqa: E402

HERE = Path(__file__).parent


def per_state(w, q, eta, eps):
    n = len(w)
    tpm = noisy_tpm(w, q, eta, eps)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    out = {}
    for index in reachable_states(tpm, n + 1):
        st = tuple((index >> i) & 1 for i in range(n + 1))
        s = new_big_phi.sia(pyphi.Subsystem(net, st, tuple(range(n + 1))))
        p = s.partition
        rows = [i for i, r in enumerate(p.cut_matrix(n + 1)) if any(r)] if hasattr(p, "cut_matrix") else None
        out["".join(map(str, st))] = dict(phi=float(s.phi), num_parts=getattr(p, "num_parts", None), rows=rows)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    res = {}
    for c in ("F1", "F2"):
        w, q, eta, cls, _ = CASES[c]
        ps = predicted(c)
        lo, hi = per_state(w, q, eta, ps - HALF), per_state(w, q, eta, ps + HALF)
        rows = {k: dict(phi_below=lo[k]["phi"], phi_above=hi[k]["phi"], ratio=(hi[k]["phi"] / lo[k]["phi"] if lo[k]["phi"] > 0 else None),
                        mip_below=[lo[k]["num_parts"], lo[k]["rows"]], mip_above=[hi[k]["num_parts"], hi[k]["rows"]]) for k in lo}
        res[c] = dict(predicted=ps, window=[ps - HALF, ps + HALF], states=rows)
        print(c, "predicted", round(ps, 7))
        for k, v in sorted(rows.items(), key=lambda kv: -kv[1]["phi_above"]):
            print("  state S+parties", k, "below %.6f above %.6f" % (v["phi_below"], v["phi_above"]), "ratio", None if v["ratio"] is None else round(v["ratio"], 4), "mip", v["mip_below"], "->", v["mip_above"])
    if args.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "posthoc.json").write_text(json.dumps(res, indent=1) + "\n")


if __name__ == "__main__":
    main()
