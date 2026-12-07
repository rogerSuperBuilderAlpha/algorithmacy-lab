"""symmetric_hub_near_ties: score every partition of the symmetric OR/AND baseline hubs.

python -m org_frontier.studies.symmetric_hub_near_ties.run            # print (CI)
python -m org_frontier.studies.symmetric_hub_near_ties.run --write    # also save results/results.json
python -m org_frontier.studies.symmetric_hub_near_ties.run --quick    # three-party cases only (CI; added after scoring)
Hypotheses fixed in hypotheses.md (commit a4477de8) before this file existed.
"""

import argparse
import json
import os
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402
from pyphi.conf import config  # noqa: E402
from pyphi.partition import system_partitions  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, labels_for, table_of  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

CASES = (  # name, n parties, quota, eta, known whole Phi
    ("OR3", 3, 1, 0.1, 1.854569), ("OR3", 3, 1, 0.2, 1.041518),
    ("AND3", 3, 3, 0.1, 1.854569), ("AND3", 3, 3, 0.2, 1.041518),
    ("OR5", 5, 1, 0.2, 1.110953), ("AND5", 5, 5, 0.2, 1.110953),
)
NEAR = 1e-12


def first_line(p):
    return str(p).splitlines()[0].strip()


def full_form(p):
    """Whole printed partition, including cut directions. The first attempt matched on first_line only,
    which several partitions share, and C1 failed; see results/run_output_first_attempt.txt."""
    return " / ".join(line.strip() for line in str(p).splitlines())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--quick", action="store_true",
                    help="three-party cases only, for CI (added after the scored run)")
    a = ap.parse_args()
    print(f"SYSTEM_PARTITION_TYPE = {config.SYSTEM_PARTITION_TYPE}")
    rows, c1 = [], True
    for name, n, q, eta, known in CASES:
        if a.quick and n != 3:
            continue
        labels = labels_for(n)
        tpm = input_tpm(table_of((1,) * n, q), n, eta)
        net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels)
        best = None
        for idx in reachable_states(tpm, n + 1):
            st = tuple((idx >> i) & 1 for i in range(n + 1))
            sub = pyphi.Subsystem(net, st)
            s = new_big_phi.sia(sub)
            if best is None or float(s.phi) > float(best[1].phi):
                best = (st, s, sub)
        st, s, sub = best
        system_state = new_big_phi.system_intrinsic_information(sub)
        scored = []
        for part in system_partitions(sub.node_indices, node_labels=sub.node_labels,
                                      partition_scheme=config.SYSTEM_PARTITION_TYPE):
            e = new_big_phi.evaluate_partition(part, sub, system_state)
            scored.append((float(e.normalized_phi), float(e.phi), full_form(part)))
        mn = min(x[0] for x in scored)
        near = [x for x in scored if x[0] - mn <= NEAR]
        reported = full_form(s.partition)
        rep_raw = [x[1] for x in scored if x[2] == reported]
        ok = abs(float(s.phi) - known) < 5e-7 and bool(rep_raw) and abs(rep_raw[0] - float(s.phi)) <= 1e-9
        c1 &= ok
        print(f"   C1 {name} eta={eta:.1f}: known={abs(float(s.phi) - known) < 5e-7} "
              f"matches={len(rep_raw)} own_raw={rep_raw[0] if rep_raw else None!r}")
        raws = sorted(x[1] for x in near)
        r = dict(case=name, n=n, eta=eta, state="".join(map(str, st)), n_partitions=len(scored),
                 phi_s=float(s.phi), normalized=float(s.normalized_phi), reported=reported,
                 sia_ties=len(s.ties) if s.ties is not None else 0, near_size=len(near),
                 near_raw_min=raws[0], near_raw_max=raws[-1], norm_spread=max(x[0] for x in near) - mn,
                 near=[dict(norm=x[0], raw=x[1], cut=x[2]) for x in sorted(near)])
        rows.append(r)
        print(f"{name} eta={eta:.1f} state={r['state']} partitions={len(scored)} phi_s={r['phi_s']:.6f} "
              f"reported={reported} sia_ties={r['sia_ties']} near_ties={len(near)} "
              f"raw_min={raws[0]:.6f} raw_max={raws[-1]:.6f} ratio={raws[-1] / raws[0]:.6f} "
              f"norm_spread={r['norm_spread']:.2e}", flush=True)
    print(f"C1 reported phi matches known values and its own partition: {'PASS' if c1 else 'FAIL'}")
    if not c1:
        raise SystemExit("C1 FAILED")
    s = {
        "H1": all(r["near_size"] > 1 for r in rows),
        "H2": all(abs(r["phi_s"] - r["near_raw_max"]) <= 1e-9 for r in rows),
        "H3": all(abs(r["near_raw_max"] / r["near_raw_min"] - r["n"]) <= 1e-6 for r in rows),
        "H4": any(r["sia_ties"] < r["near_size"] for r in rows),
    }
    for h, v in s.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write and not a.quick:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(
            dict(near=NEAR, hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in s.items()}, rows=rows),
            indent=2) + "\n")


if __name__ == "__main__":
    main()
