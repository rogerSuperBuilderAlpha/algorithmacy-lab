"""Post hoc (after run.py was scored): was the reported MIP decided by float round-off?

For each case, list the near-tie partitions with their exact float normalized phi (repr),
and say whether the reported partition holds the strict float minimum. Partitions are matched by
their full printed form (run.py matched on the first printed line only, which several partitions
with different cut directions share). Also prints config.PRECISION, the tolerance PyPhiFloat uses
when PyPhi compares phi values, and how many near-ties share the reported raw phi within it.
python -m org_frontier.studies.symmetric_hub_near_ties.posthoc [--quick]   (--quick: 3-party cases only)
"""

import argparse
import os

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402
from pyphi.conf import config  # noqa: E402
from pyphi.partition import system_partitions  # noqa: E402

from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, labels_for, table_of  # noqa: E402
from org_frontier.studies.symmetric_hub_near_ties.run import CASES, NEAR  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
STATES = {1: 0, 0: 1}  # OR max-phi state is all 0; AND (quota = n) is all 1 (run_output.txt)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    a = ap.parse_args()
    for name, n, q, eta, _ in CASES:
        if a.quick and n != 3:
            continue
        tpm = input_tpm(table_of((1,) * n, q), n, eta)
        net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
        st = (0,) * (n + 1) if q == 1 else (1,) * (n + 1)
        sub = pyphi.Subsystem(net, st)
        s = new_big_phi.sia(sub)
        ss = new_big_phi.system_intrinsic_information(sub)
        sc = []
        for part in system_partitions(sub.node_indices, node_labels=sub.node_labels,
                                      partition_scheme=config.SYSTEM_PARTITION_TYPE):
            e = new_big_phi.evaluate_partition(part, sub, ss)
            sc.append((float(e.normalized_phi), float(e.phi), " / ".join(l.strip() for l in str(part).splitlines())))
        mn = min(x[0] for x in sc)
        near = sorted(x for x in sc if x[0] - mn <= NEAR)
        rep = " / ".join(l.strip() for l in str(s.partition).splitlines())
        match = [x for x in sc if x[2] == rep]
        rep_norm = match[0][0]
        tol = 10.0 ** -config.PRECISION
        same_raw = [x for x in near if abs(x[1] - float(s.phi)) <= tol]
        print(f"{name} eta={eta:.1f}: PRECISION={config.PRECISION} full-form matches={len(match)} "
              f"near_ties={len(near)} sharing_reported_raw={len(same_raw)} sia_ties={len(s.ties)}")
        exact = [x for x in sc if x[0] == rep_norm]
        print(f"{name} eta={eta:.1f}: reported={rep} norm={rep_norm!r} float_min={mn!r} "
              f"reported_is_float_min={rep_norm == mn} partitions_sharing_exact_float={len(exact)}")
        kinds = {}
        for x in near:
            k = x[2].split(":")[0]
            kinds.setdefault(k, []).append(x)
        for k, xs in kinds.items():
            print(f"   {k}: {len(xs)} near-ties, raw {min(x[1] for x in xs):.6f}..{max(x[1] for x in xs):.6f}, "
                  f"norm {min(x[0] for x in xs)!r}..{max(x[0] for x in xs)!r}")


if __name__ == "__main__":
    main()
