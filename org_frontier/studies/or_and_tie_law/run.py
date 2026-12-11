"""or_and_tie_law: does the OR/AND near-tie ladder of #1371 hold at 4 parties and at 5 parties, eta = 0.1?

python -m org_frontier.studies.or_and_tie_law.run            # print, all cases (a few minutes)
python -m org_frontier.studies.or_and_tie_law.run --write    # also save results/results.json
python -m org_frontier.studies.or_and_tie_law.run --quick    # control + 4-party cases only (CI)
Hypotheses fixed in hypotheses.md (commit 0415c852) before this file existed.
"""

import argparse
import json
import os
from math import comb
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

CONTROL = ("OR3", 3, 1, 0.1)  # symmetric_hub_near_ties (#1371): 1.854569, 7 near-ties, ratio 3
CASES = (("OR4", 4, 1, 0.1), ("AND4", 4, 4, 0.1), ("OR4", 4, 1, 0.2), ("AND4", 4, 4, 0.2), ("OR5", 5, 1, 0.1))
NEAR = 1e-12
REL = 1e-6


def form(p):
    return " / ".join(line.strip() for line in str(p).splitlines())


def census(name, n, q, eta):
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
    ss = new_big_phi.system_intrinsic_information(sub)
    sc = []
    for part in system_partitions(sub.node_indices, node_labels=sub.node_labels,
                                  partition_scheme=config.SYSTEM_PARTITION_TYPE):
        e = new_big_phi.evaluate_partition(part, sub, ss)
        sc.append((float(e.normalized_phi), float(e.phi), form(part)))
    mn = min(x[0] for x in sc)
    near = [x for x in sc if x[0] - mn <= NEAR]
    lo = min(x[1] for x in near)
    rungs = {}
    ladder_ok = True
    for x in near:
        m = round(x[1] / lo)
        ladder_ok &= abs(x[1] - m * lo) <= REL * x[1]
        rungs[m] = rungs.get(m, 0) + 1
    ladder_ok &= rungs == {m: comb(n, m) for m in range(1, n + 1)}
    own = [x[1] for x in sc if x[2] == form(s.partition)]
    r = dict(case=name, n=n, quota=q, eta=eta, state="".join(map(str, st)), phi_s=float(s.phi),
             n_partitions=len(sc), near_size=len(near), raw_min=lo, factor=float(s.phi) / lo,
             rungs={str(k): v for k, v in sorted(rungs.items())}, ladder=ladder_ok,
             c1=len(own) == 1 and abs(own[0] - float(s.phi)) <= 1e-9, reported=form(s.partition))
    print(f"{name} eta={eta:.1f} state={r['state']} partitions={len(sc)} phi_s={r['phi_s']:.6f} "
          f"near_ties={len(near)} raw_min={lo:.6f} factor={r['factor']:.6f} "
          f"rungs={r['rungs']} ladder={'yes' if ladder_ok else 'no'}", flush=True)
    return r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--quick", action="store_true", help="control + 4-party cases only (CI)")
    a = ap.parse_args()
    ctl = census(*CONTROL)
    c2 = abs(ctl["phi_s"] - 1.854569) < 5e-7 and ctl["near_size"] == 7 and abs(ctl["factor"] - 3) <= REL * 3
    rows = [census(*c) for c in CASES if not (a.quick and c[1] != 4)]
    c1 = ctl["c1"] and all(r["c1"] for r in rows)
    print(f"C1 reported partition recomputes to reported phi: {'PASS' if c1 else 'FAIL'}")
    print(f"C2 OR3 eta=0.1 reproduces #1371: {'PASS' if c2 else 'FAIL'}")
    if not (c1 and c2):
        raise SystemExit("CONTROL FAILED")
    by = {(r["case"], r["eta"]): r["phi_s"] for r in rows}
    h = {
        "H1": all(r["near_size"] == 2 ** r["n"] - 1 for r in rows),
        "H2": all(abs(r["factor"] - r["n"]) <= REL * r["n"] for r in rows),
        "H3": all(r["ladder"] for r in rows),
        "H4": all(abs(by[("OR4", e)] - by[("AND4", e)]) <= 1e-9 for e in (0.1, 0.2)),
    }
    if a.quick:
        print("(quick: 4-party cases only; hypotheses are scored on the full run)")
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write and not a.quick:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(
            dict(near=NEAR, control=ctl, hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
                 rows=rows), indent=2) + "\n")


if __name__ == "__main__":
    main()
