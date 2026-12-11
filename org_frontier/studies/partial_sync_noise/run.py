"""Partial synchrony with mediator noise on quorum hubs (S-last schedules only).

Run from the repo root: python org_frontier/studies/partial_sync_noise/run.py [--quick] [--write]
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

from org_frontier.classifier.classifier import PHI_EPS  # noqa: E402
from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import (  # noqa: E402
    gate_c1, rules_for, table_of,
)
from org_frontier.studies.partial_sync_quorum.run import (  # noqa: E402
    LABELS, NN, SCHEDULES, block_tpm, name,
)
from org_frontier.studies.update_order_quorum.run import phi_read  # noqa: E402

pyphi.config.PROGRESS_BARS = False
N = 3
FORMS = (("OR3", 1), ("MAJ3", 2), ("AND3", 3))
RATES = (0.05, 0.1, 0.2)
SYNC = "SP1P2P3"
S_LAST = tuple(s for s in SCHEDULES if 0 in s[-1])
QUICK = (("MAJ3", 2, "SP1P2P3", 0.1), ("OR3", 1, "P1|P2|SP3", 0.1), ("MAJ3", 2, "P1P2P3|S", 0.1))


def noisy_block_tpm(table, schedule, r):
    """Blocks in order; S (in the last block) reads the current party bits with independent error r."""
    rules = rules_for(table, N)
    tpm = np.zeros((2 ** NN, NN))
    for s in range(2 ** NN):
        x = [(s >> i) & 1 for i in range(NN)]
        for block in schedule:
            if 0 in block:
                assert block is schedule[-1]
                actual = sum(x[i + 1] << i for i in range(N))
                p1 = 0.0
                for obs, out in enumerate(table):
                    d = (actual ^ obs).bit_count()
                    p1 += out * r ** d * (1 - r) ** (N - d)
                new = {j: int(rules[j](tuple(x))) for j in block if j != 0}
                new[0] = p1
            else:
                new = {j: int(rules[j](tuple(x))) for j in block}
            for j, v in new.items():
                x[j] = v
        tpm[s] = x
    return tpm


def read(form, quota, sched_name, r):
    schedule = next(s for s in S_LAST if name(s) == sched_name)
    table = table_of((1, 1, 1), quota)
    tpm = noisy_block_tpm(table, schedule, r)
    if r == 0:
        assert np.allclose(tpm, block_tpm(rules_for(table, N), schedule), atol=1e-12, rtol=0)
    if len(schedule) == 1:
        assert np.allclose(tpm, input_tpm(table, N, r), atol=1e-12, rtol=0)
    return dict(form=form, schedule=sched_name, n_blocks=len(schedule), r=r,
                **phi_read(tpm, LABELS))


def show(x):
    ties = ",".join(x["top_ties"]) if len(x["top_ties"]) <= 6 else f"{len(x['top_ties'])} subsets"
    print(f"{x['form']:<5} sched={x['schedule']:<14} r={x['r']:<5} states={x['n_states']:<2} "
          f"whole={x['whole_phi']:.6f} top={x['top']:.6f} full_in_top={'Y' if x['full_in_top'] else 'N'} "
          f"ties={ties or '-'}", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    print(f"C2 S-last schedules: {len(S_LAST)} of {len(SCHEDULES)}; r=0 equals partial_sync_quorum "
          "TPMs and the one-block schedule equals input_tpm: PASS")
    cases = QUICK if args.quick else [(f, q, name(s), r) for f, q in FORMS for s in S_LAST
                                      for r in (0.0,) + RATES]
    rows = []
    for c in cases:
        rows.append(read(*c))
        show(rows[-1])
    if args.quick:
        return
    g = {(x["form"], x["schedule"], x["r"]): x for x in rows}
    non_sync = [name(s) for s in S_LAST if name(s) != SYNC]
    ties_of = lambda x: sorted(x["top_ties"])  # noqa: E731
    h3_cases = [n for n in non_sync if all(ties_of(g[(f, n, 0.0)]) == ["S"] for f in ("OR3",))]
    scores = {
        "H1": all(g[(f, n, r)]["whole_phi"] <= PHI_EPS for f, _ in FORMS for n in non_sync for r in RATES),
        "H2": all(g[(f, SYNC, r)]["whole_phi"] > PHI_EPS for f, _ in FORMS for r in RATES),
        "H3": all(g[(f, n, 0.2)]["top"] < g[(f, n, 0.05)]["top"] < 1.0 - 1e-9
                  for f, _ in FORMS for n in non_sync if ties_of(g[(f, n, 0.0)]) == ["S"]),
        "H4": all(ties_of(g[("MAJ3", n, r)]) == ties_of(g[("MAJ3", n, 0.0)])
                  for n in non_sync for r in RATES),
        "H5": all(g[("OR3", n, 0.1)]["top"] < 2.0 - 1e-9
                  for n in non_sync if g[("OR3", n, 0.0)]["top"] > 2.0 - 1e-9
                  and len(ties_of(g[("OR3", n, 0.0)])) == 1 and ties_of(g[("OR3", n, 0.0)])[0].startswith("SP")),
    }
    for h, ok in scores.items():
        print(f"{h}: {'SUPPORTED' if ok else 'REFUTED'}")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS, rates=list(RATES),
            n_s_last=len(S_LAST),
            hypotheses={h: "SUPPORTED" if ok else "REFUTED" for h, ok in scores.items()},
            rows=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
