"""Tie-aware recount of the random n=4 and n=5 panels (see hypotheses.md, fixed before computation).

Run from the repo root: python org_frontier/studies/tie_aware_panels/run.py [--quick] [--write] [--jobs N]
"""
import argparse
import csv
import json
import os
import sys
import warnings
from importlib.metadata import version
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")
warnings.filterwarnings("ignore")

import numpy as np  # noqa: E402

from org_frontier.classifier.classifier import PHI_EPS  # noqa: E402
from org_frontier.tie_aware import classify_rules_ties  # noqa: E402
from org_frontier.studies.holistic_residual_n4_unconstrained import analyze_unconstrained_n4 as P4  # noqa: E402
from org_frontier.studies.holistic_residual_n5_unconstrained import analyze_unconstrained_n5 as P5  # noqa: E402
from org_frontier.studies.four_party_ties import run as FOUR  # noqa: E402

HERE = Path(__file__).parent
PANELS = {
    4: dict(mod=P4, n=P4.N, seed=P4.SEED, csv=P4.PANEL, published_triadic=297),
    5: dict(mod=P5, n=P5.N, seed=P5.SEED, csv=P5.PANEL, published_triadic=85),
}


def forms(n_nodes, limit=None):
    cfg = PANELS[n_nodes]
    rng = np.random.default_rng(cfg["seed"])
    out = []
    for k in range(cfg["n"] if limit is None else limit):
        rules, _ = cfg["mod"].sample_unconstrained_k2(rng)
        out.append((n_nodes, k, rules))
    return out


JOBS = []  # forms hold closures, which do not pickle; workers inherit this list by fork and get an index


def read_form(j):
    n_nodes, k, rules = JOBS[j]
    v = classify_rules_ties(rules)
    return dict(n_nodes=n_nodes, idx=k, phi_default=v.phi_default, phi_every=v.phi_every,
                phi_some=v.phi_some, n_states=v.n_states, n_tied_states=v.n_tied_states,
                max_choices=v.max_choices)


def read_four_hub(m):
    rules = FOUR.rules_of(m)
    v = classify_rules_ties(rules)
    return dict(m=m, phi_default=v.phi_default, phi_every=v.phi_every, phi_some=v.phi_some)


def published(n_nodes):
    with open(PANELS[n_nodes]["csv"]) as fh:
        return {int(r["idx"]): float(r["max_phi"]) for r in csv.DictReader(fh)}


def summarize(rows):
    pub = published(rows[0]["n_nodes"])
    n = len(rows)
    d = sum(r["phi_default"] > PHI_EPS for r in rows)
    s = sum(r["phi_some"] > PHI_EPS for r in rows)
    e = sum(r["phi_every"] > PHI_EPS for r in rows)
    dep = sum((r["phi_some"] > PHI_EPS) != (r["phi_every"] > PHI_EPS) for r in rows)
    order_bad = [r["idx"] for r in rows if not (r["phi_every"] <= r["phi_default"] + PHI_EPS
                                                and r["phi_default"] <= r["phi_some"] + PHI_EPS)]
    pub_bad = [r["idx"] for r in rows if abs(r["phi_default"] - pub[r["idx"]]) > 1e-6]
    value_move = sum(r["phi_every"] > PHI_EPS and r["phi_some"] - r["phi_every"] > 1e-6 for r in rows)
    return dict(n=n, default=d, some=s, every=e, tie_dependent=dep,
                tie_dependent_share_of_some=(dep / s if s else 0.0),
                forms_with_tied_states=sum(r["n_tied_states"] > 0 for r in rows),
                order_violations=order_bad, published_mismatches=pub_bad,
                every_binders_whose_value_moves=value_move,
                value_move_share_of_every=(value_move / e if e else 0.0),
                max_phi_some=max(r["phi_some"] for r in rows))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=4)
    args = ap.parse_args()
    ctrl_m = [FOUR.from_profile(f"{k:05b}") for k in range(1, 31)]
    if args.quick:
        ctrl_m = [FOUR.AND4]
    jobs4 = forms(4, 40 if args.quick else None)
    jobs5 = [] if args.quick else forms(5)
    JOBS.extend(jobs5 + jobs4)
    with Pool(args.jobs) as pool:
        ctrl = pool.map(read_four_hub, ctrl_m, chunksize=1)
        rows = pool.map(read_form, range(len(JOBS)), chunksize=1)
    and4 = next(r for r in ctrl if r["m"] == FOUR.AND4)
    print(f"AND4 hub: default {and4['phi_default']:.6f} every {and4['phi_every']:.6f} some {and4['phi_some']:.6f}")
    r4 = [r for r in rows if r["n_nodes"] == 4]
    r5 = [r for r in rows if r["n_nodes"] == 5]
    s4 = summarize(r4)
    print(f"n=4 first {s4['n']} forms: default {s4['default']} some {s4['some']} every {s4['every']} "
          f"tie-dependent {s4['tie_dependent']} published mismatches {len(s4['published_mismatches'])}")
    if args.quick:
        return
    s5 = summarize(r5)
    print(f"n=5 {s5['n']} forms: default {s5['default']} some {s5['some']} every {s5['every']} "
          f"tie-dependent {s5['tie_dependent']} published mismatches {len(s5['published_mismatches'])}")
    four_pub = {r["m"]: r for r in json.load(open(FOUR.__file__.replace("run.py", "results/results.json")))["rows"]}
    ctrl_bad = [r["m"] for r in ctrl if any(abs(r[a] - four_pub[r["m"]][b]) > 1e-6 for a, b in
                (("phi_default", "phi"), ("phi_every", "phi_tie_min"), ("phi_some", "phi_tie_max")))]
    h = {}
    h["H1"] = (not s4["published_mismatches"] and not s5["published_mismatches"] and s4["default"] == 297
               and s5["default"] == 85 and not ctrl_bad)
    h["H2"] = 297 <= s4["some"] <= 330 and s4["every"] >= 270
    h["H3"] = 85 <= s5["some"] <= 120 and s5["every"] >= 70
    h["H4"] = s5["tie_dependent_share_of_some"] > s4["tie_dependent_share_of_some"]
    h["H5"] = not s4["order_violations"] and not s5["order_violations"]
    h["H6"] = s4["value_move_share_of_every"] < 0.10 and s5["value_move_share_of_every"] < 0.10
    print(f"control four-party hub mismatches vs four_party_ties: {len(ctrl_bad)} of {len(ctrl)}")
    print(f"tie-dependent share of 'some': n=4 {s4['tie_dependent_share_of_some']:.4f}, "
          f"n=5 {s5['tie_dependent_share_of_some']:.4f}")
    print(f"value-move share among 'every' binders: n=4 {s4['value_move_share_of_every']:.4f}, "
          f"n=5 {s5['value_move_share_of_every']:.4f}")
    for k, ok in h.items():
        print(f"{k}: {'SUPPORTED' if ok else 'REFUTED'}")
    if args.write:
        out = HERE / "results"
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS, hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
            n4=s4, n5=s5, four_party_control_mismatches=ctrl_bad, rows=rows, control_rows=ctrl), indent=1) + "\n")


if __name__ == "__main__":
    main()
