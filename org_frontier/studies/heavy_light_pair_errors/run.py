"""heavy_heavy_light_pair_errors: the (1, 2, 1) hub with shared mistakes between light P1 and heavy P2.

python -m org_frontier.studies.heavy_light_pair_errors.run            # print (CI; about 1 min)
python -m org_frontier.studies.heavy_light_pair_errors.run --write    # also save results/results.json
Hypotheses fixed in hypotheses.md (commit e4b9509d) before this file existed.
"""

import argparse
import json
import os
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402
from pyphi.conf import config  # noqa: E402
from pyphi.partition import system_partitions  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, labels_for, table_of  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

W = (1, 2, 1)
ETAS = (0.1, 0.2)
QUOTAS = (2, 3)
RHOS = (0.0, 0.001, 0.25, 0.5, 0.75, 1.0)
REF = {0.1: 0.017672, 0.2: 0.023836}  # weighted_hub_tie_split (#1374), (2, 1, 1) at quotas 2 and 3
NEAR = 1e-12


def p_obs(x, y, eta, rho):
    """Copied verbatim from quorum_pair_errors/run.py (#1364): P1,P2 share a mixture shock; P3 independent."""
    xp, yp = x & 3, y & 3
    d = (xp ^ yp).bit_count()
    pair = rho * ((eta if yp == xp ^ 3 else 0.0) + ((1 - eta) if yp == xp else 0.0)) \
        + (1 - rho) * eta ** d * (1 - eta) ** (2 - d)
    p3 = eta if ((x >> 2) & 1) != ((y >> 2) & 1) else 1 - eta
    return pair * p3


def pair_tpm(table, eta, rho):
    tpm = np.zeros((16, 4))
    for state in range(16):
        x = state >> 1
        p = sum(out * p_obs(x, y, eta, rho) for y, out in enumerate(table))
        tpm[state, 0] = min(1.0, max(0.0, p))  # clip float round-off (sums of 8 terms can exceed 1 by ~1e-16)
        tpm[state, 1:] = state & 1
    return tpm


def form(p):
    return " / ".join(line.strip() for line in str(p).splitlines())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    labels = labels_for(3)
    rows, c1, c2 = [], True, True
    for eta in ETAS:
        for q in QUOTAS:
            for rho in RHOS:
                tpm = pair_tpm(table_of(W, q), eta, rho)
                net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels)
                best = None
                for idx in reachable_states(tpm, 4):
                    st = tuple((idx >> i) & 1 for i in range(4))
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
                own = [x[1] for x in sc if x[2] == form(s.partition)]
                c2 &= len(own) == 1 and abs(own[0] - float(s.phi)) <= 1e-9
                if rho == 0.0:
                    c1 &= abs(float(s.phi) - REF[eta]) < 5e-7
                r = dict(eta=eta, quota=q, rho=rho, state="".join(map(str, st)), phi_s=float(s.phi),
                         cause_phi=float(s.cause.phi), effect_phi=float(s.effect.phi),
                         near_size=len(near), raw_spread=max(raws) - min(raws), reported=form(s.partition),
                         near=[dict(norm=x[0], raw=x[1], cut=x[2].split(" / ")[0]) for x in near])
                rows.append(r)
                cuts = "; ".join(x[2].split(" / ")[0] for x in near)
                print(f"eta={eta:.1f} quota={q} rho={rho:g} state={r['state']} phi_s={r['phi_s']:.6f} "
                      f"near_ties={len(near)} cause={r['cause_phi']:.6f} effect={r['effect_phi']:.6f} "
                      f"raw_spread={r['raw_spread']:.1e} cuts=[{cuts}]", flush=True)
    print(f"C1 rho=0 reproduces #1374: {'PASS' if c1 else 'FAIL'}")
    print(f"C2 reported partition recomputes to reported phi: {'PASS' if c2 else 'FAIL'}")
    if not (c1 and c2):
        raise SystemExit("CONTROL FAILED")
    by = {(r["eta"], r["quota"], r["rho"]): r for r in rows}
    h = {
        "H1": all(abs(by[(e, q, 0.001)]["phi_s"] - by[(e, q, 0.0)]["phi_s"]) < 1e-3 for e in ETAS for q in QUOTAS),
        "H2": all(r["near_size"] == 1 for r in rows if r["rho"] == 0.001),
        "H3": all(by[(e, q, 1.0)]["phi_s"] > by[(e, q, 0.0)]["phi_s"] for e in ETAS for q in QUOTAS),
        "H4": all(abs(by[(e, 2, rho)]["phi_s"] - by[(e, 3, rho)]["phi_s"]) <= 1e-9 for e in ETAS for rho in RHOS),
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
