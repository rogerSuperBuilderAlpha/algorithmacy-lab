"""weighted_hub_tie_split: near-tie census for the (2, 1, 1) weighted hub at quotas 1-4.

python -m org_frontier.studies.weighted_hub_tie_split.run            # print (CI; about 1 min)
python -m org_frontier.studies.weighted_hub_tie_split.run --write    # also save results/results.json
Hypotheses fixed in hypotheses.md (commit 95ba34bc) before this file existed.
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

W = (2, 1, 1)
ETAS = (0.1, 0.2)
QUOTAS = (1, 2, 3, 4)
SYM = {0.1: 1.854569, 0.2: 1.041518}  # symmetric OR/AND, symmetric_hub_near_ties (#1371)
NEAR = 1e-12


def form(p):
    return " / ".join(line.strip() for line in str(p).splitlines())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    n = len(W)
    labels = labels_for(n)
    rows, c1, c2 = [], True, True
    for eta in ETAS:
        for q in QUOTAS:
            tpm = input_tpm(table_of(W, q), n, eta)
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
            near = sorted(x for x in sc if x[0] - mn <= NEAR)
            raws = [x[1] for x in near]
            ratio = max(raws) / min(raws) if min(raws) > 0 else float("nan")
            rep = form(s.partition)
            own = [x[1] for x in sc if x[2] == rep]
            c1 &= len(own) == 1 and abs(own[0] - float(s.phi)) <= 1e-9
            if q in (1, 4):
                c2 &= abs(float(s.phi) - SYM[eta]) < 5e-7 and abs(ratio - 3) <= 1e-6
            r = dict(eta=eta, quota=q, state="".join(map(str, st)), phi_s=float(s.phi), n_partitions=len(sc),
                     near_size=len(near), ratio=ratio, raw_min=min(raws), sia_ties=len(s.ties), reported=rep,
                     near=[dict(norm=x[0], raw=x[1], cut=x[2]) for x in near])
            rows.append(r)
            print(f"eta={eta:.1f} quota={q} state={r['state']} phi_s={r['phi_s']:.6f} near_ties={len(near)} "
                  f"ratio={ratio:.6f} raw_min={r['raw_min']:.6f} sia_ties={r['sia_ties']}", flush=True)
            for x in near:
                print(f"   near-tie raw={x[1]:.6f} cut={x[2]}", flush=True)
    print(f"C1 reported partition recomputes to reported phi: {'PASS' if c1 else 'FAIL'}")
    print(f"C2 quotas 1 and 4 reproduce symmetric OR/AND with ratio 3: {'PASS' if c2 else 'FAIL'}")
    if not (c1 and c2):
        raise SystemExit("CONTROL FAILED")
    mid = [r for r in rows if r["quota"] in (2, 3)]
    by = {(r["eta"], r["quota"]): r["phi_s"] for r in rows}
    h = {
        "H1": all(abs(r["ratio"] - 1) <= 1e-6 for r in mid),
        "H2": all(r["near_size"] == 2 for r in mid),
        "H3": all(abs(by[(e, 2)] - by[(e, 3)]) <= 1e-9 for e in ETAS),
    }
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(
            dict(near=NEAR, hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()}, rows=rows),
            indent=2) + "\n")


if __name__ == "__main__":
    main()
