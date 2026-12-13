"""tie_robust_threshold: does rule R (cheapest raw phi among normalized ties) agree with PyPhi on threshold hubs?

python -m org_frontier.studies.tie_robust_threshold.run            # print, all four cases
python -m org_frontier.studies.tie_robust_threshold.run --write    # also save results/results.json
python -m org_frontier.studies.tie_robust_threshold.run --quick    # 2-of-3 only (CI)
Hypotheses fixed in hypotheses.md (commit 6e51b062) before this file existed.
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

from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, labels_for, table_of  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

TOL = 1e-9
CASES = ((3, 2, 0.1, 0, 0.026981), (5, 2, 0.2, 0, 0.032322), (5, 3, 0.2, 0, 0.004260), (5, 4, 0.2, 1, 0.032322))


def form(p):
    return " / ".join(line.strip() for line in str(p).splitlines())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--quick", action="store_true", help="2-of-3 only (CI)")
    a = ap.parse_args()
    print(f"SYSTEM_PARTITION_TYPE = {config.SYSTEM_PARTITION_TYPE}  PRECISION = {config.PRECISION}  TOL = {TOL}")
    rows, c1 = [], True
    for n, q, eta, bit, known in CASES:
        if a.quick and n != 3:
            continue
        tpm = input_tpm(table_of((1,) * n, q), n, eta)
        net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
        sub = pyphi.Subsystem(net, (bit,) * (n + 1))
        s = new_big_phi.sia(sub)
        ss = new_big_phi.system_intrinsic_information(sub)
        sc = []
        for part in system_partitions(sub.node_indices, node_labels=sub.node_labels,
                                      partition_scheme=config.SYSTEM_PARTITION_TYPE):
            e = new_big_phi.evaluate_partition(part, sub, ss)
            sc.append((float(e.normalized_phi), float(e.phi), form(part)))
        m = min(x[0] for x in sc)
        near = [x for x in sc if x[0] - m <= TOL]
        phi_r = min(x[1] for x in near)
        heads = [x[2].split(" / ")[0] for x in near]
        single = all(h.startswith("2 parts") and any(len(b) <= 2 and b.startswith("P")
                                                       for b in h.split("{", 1)[1].rstrip("}").split(","))
                     for h in heads)
        ok = abs(float(s.phi) - known) < 5e-7
        c1 &= ok
        r = dict(n=n, quota=q, eta=eta, state=str(bit) * (n + 1), phi=float(s.phi), phi_R=phi_r,
                 diff=float(s.phi) - phi_r, near=len(near), near_cuts=heads, single_party=single,
                 n_partitions=len(sc))
        rows.append(r)
        print(f"{q}-of-{n} eta={eta} state={r['state']}: known={ok} pyphi={r['phi']:.9f} phi_R={phi_r:.9f} "
              f"diff={r['diff']:.2e} near={len(near)} single_party_cuts={single} near_cuts={heads}", flush=True)
    print(f"C1 PyPhi reproduces known values: {'PASS' if c1 else 'FAIL'}")
    if not c1:
        raise SystemExit("C1 FAILED")
    s = {"H1": all(abs(r["diff"]) <= 1e-9 for r in rows),
         "H2": all(r["near"] == r["n"] and r["single_party"] for r in rows)}
    for h, v in s.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write and not a.quick:
        p = Path(__file__).with_name("results")
        p.mkdir(exist_ok=True)
        (p / "results.json").write_text(json.dumps(
            dict(tol=TOL, hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in s.items()}, rows=rows),
            indent=2) + "\n")


if __name__ == "__main__":
    main()
