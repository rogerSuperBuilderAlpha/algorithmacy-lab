"""pair_error_jump: what changes in the OR hub's system analysis when P1/P2 errors start to be shared.

python -m org_frontier.studies.pair_error_jump.run            # print (CI)
python -m org_frontier.studies.pair_error_jump.run --write    # also save results/results.json
Hypotheses fixed in hypotheses.md (commit 71fbd9b0) before this file existed.
"""

import argparse
import json
import os
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, labels_for, table_of  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

ETAS = (0.1, 0.2)
RHOS = (0.0, 0.001, 0.25)
REF = {(0.1, 0.0): 1.854569, (0.2, 0.0): 1.041518, (0.1, 0.25): 0.635362, (0.2, 0.25): 0.368871,
       (0.1, 0.001): 0.618258}  # quorum_pair_errors (#1364): run_output.txt and posthoc_output.txt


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


def parts_of(partition_line):
    """'2 parts: {P3,SP1P2}' -> ['P3', 'SP1P2']"""
    inner = partition_line.split("{", 1)[1].rsplit("}", 1)[0]
    return inner.split(",")


def n_ties(s):
    try:
        t = s.ties
        return len(t) if t is not None else 0
    except Exception:  # noqa: BLE001
        return -1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    labels = labels_for(3)
    table = table_of((1, 1, 1), 1)
    rows, best, c1 = [], {}, True
    for eta in ETAS:
        for rho in RHOS:
            tpm = pair_tpm(table, eta, rho)
            net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels)
            case = []
            for idx in reachable_states(tpm, 4):
                st = tuple((idx >> i) & 1 for i in range(4))
                s = new_big_phi.sia(pyphi.Subsystem(net, st))
                part = str(s.partition).splitlines()[0].strip()
                side = "cause" if abs(float(s.phi) - float(s.cause.phi)) <= 1e-9 else \
                    "effect" if abs(float(s.phi) - float(s.effect.phi)) <= 1e-9 else "neither"
                r = dict(eta=eta, rho=rho, state="".join(map(str, st)), phi_s=float(s.phi),
                         cause_phi=float(s.cause.phi), effect_phi=float(s.effect.phi), side=side,
                         partition=part, ties=n_ties(s))
                rows.append(r)
                case.append(r)
                print(f"eta={eta:.1f} rho={rho:g} state={r['state']} phi_s={r['phi_s']:.6f} "
                      f"cause={r['cause_phi']:.6f} effect={r['effect_phi']:.6f} side={side} "
                      f"ties={r['ties']} cut={part}", flush=True)
            top = max(case, key=lambda r: r["phi_s"])
            best[(eta, rho)] = top
            if (eta, rho) in REF:
                c1 &= abs(top["phi_s"] - REF[(eta, rho)]) < 5e-7
    print(f"C1 max phi_s reproduces #1364: {'PASS' if c1 else 'FAIL'}")
    if not c1:
        raise SystemExit("C1 FAILED")
    for (eta, rho), r in best.items():
        print(f"best eta={eta:.1f} rho={rho:g} state={r['state']} phi_s={r['phi_s']:.6f} side={r['side']} "
              f"ties={r['ties']} cut={r['partition']}")
    s = {
        "H1": all(best[(e, 0.001)]["partition"] != best[(e, 0.0)]["partition"] for e in ETAS),
        "H2": all(parts_of(best[(e, r)]["partition"]).count("P3") == 1 and len(parts_of(best[(e, r)]["partition"])) == 2
                  for e in ETAS for r in (0.001, 0.25)),
        "H3": all(best[(e, 0.0)]["ties"] > 1 and best[(e, 0.001)]["ties"] < best[(e, 0.0)]["ties"] for e in ETAS),
        "H4": all(best[(e, 0.0)]["side"] == best[(e, 0.001)]["side"] for e in ETAS),
    }
    for h, v in s.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(
            dict(hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in s.items()}, rows=rows), indent=2) + "\n")


if __name__ == "__main__":
    main()
