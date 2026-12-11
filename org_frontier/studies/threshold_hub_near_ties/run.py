"""threshold_hub_near_ties: near-tie census for symmetric intermediate-threshold hubs and their cores.

python -m org_frontier.studies.threshold_hub_near_ties.run            # print, all 5 cases
python -m org_frontier.studies.threshold_hub_near_ties.run --write    # also save results/results.json
python -m org_frontier.studies.threshold_hub_near_ties.run --quick    # three-party cases only (CI)
Hypotheses fixed in hypotheses.md (commit f0ebb139) before this file existed.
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

CASES = ((3, 2, 0.1, 0.026981), (3, 2, 0.2, 0.036624),  # quorum_pair_errors (#1364), rho = 0
         (5, 2, 0.2, 0.032322), (5, 3, 0.2, 0.004260), (5, 4, 0.2, 0.032322))  # quorum_shared_block (#1366), k = 0
NEAR = 1e-12


def form(p):
    return " / ".join(line.strip() for line in str(p).splitlines())


def census(sub, s):
    ss = new_big_phi.system_intrinsic_information(sub)
    sc = []
    for part in system_partitions(sub.node_indices, node_labels=sub.node_labels,
                                  partition_scheme=config.SYSTEM_PARTITION_TYPE):
        e = new_big_phi.evaluate_partition(part, sub, ss)
        sc.append((float(e.normalized_phi), float(e.phi), form(part)))
    mn = min(x[0] for x in sc)
    near = [x for x in sc if x[0] - mn <= NEAR]
    raws = [x[1] for x in near]
    rep = form(s.partition)
    own = [x[1] for x in sc if x[2] == rep]
    return dict(n_partitions=len(sc), near_size=len(near), raw_min=min(raws), raw_max=max(raws),
                ratio=max(raws) / min(raws) if min(raws) > 0 else float("nan"), reported=rep,
                own_raw=own[0] if len(own) == 1 else None, own_matches=len(own),
                near=[dict(norm=x[0], raw=x[1], cut=x[2]) for x in sorted(near)])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--quick", action="store_true", help="three-party cases only (CI)")
    a = ap.parse_args()
    rows, c1 = [], True
    for n, q, eta, known in CASES:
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
        whole = census(sub, s)
        mc = new_big_phi.maximal_complex(net, st)
        csub = pyphi.Subsystem(net, st, nodes=mc.node_indices)
        cs = new_big_phi.sia(csub)
        core = census(csub, cs)
        core_nodes = "+".join(labels[i] for i in mc.node_indices)
        ok = abs(float(s.phi) - known) < 5e-7 and whole["own_raw"] is not None \
            and abs(whole["own_raw"] - float(s.phi)) <= 1e-9
        c1 &= ok
        r = dict(n=n, q=q, eta=eta, state="".join(map(str, st)), phi_s=float(s.phi), whole=whole,
                 core_nodes=core_nodes, core_phi=float(cs.phi), core=core)
        rows.append(r)
        print(f"n={n} q={q} eta={eta:.1f} state={r['state']} whole_phi={r['phi_s']:.6f} "
              f"partitions={whole['n_partitions']} near_ties={whole['near_size']} ratio={whole['ratio']:.6f} "
              f"sia_ties={len(s.ties)} | core={core_nodes} core_phi={r['core_phi']:.6f} "
              f"core_partitions={core['n_partitions']} core_near_ties={core['near_size']} "
              f"core_ratio={core['ratio']:.6f} core_raw_min={core['raw_min']:.6f}", flush=True)
        print(f"   whole reported: {whole['reported']}\n   core reported: {core['reported']}", flush=True)
    print(f"C1 whole phi matches #1364/#1366 and its own partition: {'PASS' if c1 else 'FAIL'}")
    if not c1:
        raise SystemExit("C1 FAILED")
    h = {
        "H1": all(abs(r["whole"]["ratio"] - 1) <= 1e-6 for r in rows),
        "H2": any(r["core"]["ratio"] > 1 + 1e-6 for r in rows),
        "H3": all(r["whole"]["near_size"] == r["n"] for r in rows),
    }
    if a.quick:
        print("(quick: three-party cases only; hypotheses are scored on the full run)")
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write and not a.quick:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(
            dict(near=NEAR, hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()}, rows=rows),
            indent=2) + "\n")


if __name__ == "__main__":
    main()
