"""or_state_switch: when does the all-off state stop carrying the max Phi of a symmetric OR hub?

python -m org_frontier.studies.or_state_switch.run            # print (CI)
python -m org_frontier.studies.or_state_switch.run --write    # also save results/results.json
Hypotheses fixed in hypotheses.md (commit 14455f8d) before this file existed.
"""

import argparse
import json
import os
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, labels_for, table_of  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NS = (2, 3, 4)
ETAS = (0.30, 0.32, 0.34, 0.36, 0.38, 0.40, 0.45)


def scan(n, eta):
    tpm = input_tpm(table_of((1,) * n, 1), n, eta)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    per = {}
    for idx in reachable_states(tpm, n + 1):
        st = tuple((idx >> i) & 1 for i in range(n + 1))
        per["".join(map(str, st))] = float(new_big_phi.sia(pyphi.Subsystem(net, st)).phi)
    off = "0" * (n + 1)
    arg = max(per, key=per.get)
    return per.get(off), arg, per[arg]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    R = {}
    for n in NS:
        for eta in ETAS:
            off, arg, mx = scan(n, eta)
            R[(n, eta)] = (off, arg, mx)
            print(f"OR{n} eta={eta:.2f} off={off:.6f} max={mx:.6f} at {arg}", flush=True)
    c1 = abs(R[(3, 0.30)][2] - 0.499504) < 5e-7 and abs(R[(2, 0.36)][2] - 0.291753) < 5e-7
    print(f"C1 OR3(0.30) = 0.499504 and OR2(0.36) = 0.291753: {'PASS' if c1 else 'FAIL'}")
    if not c1:
        raise SystemExit("C1 FAILED")
    h = {
        "H1": all(R[(2, e)][1] == "000" for e in ETAS),
        "H2": R[(3, 0.34)][0] < 0.1 and R[(3, 0.32)][0] > 0.3,
        "H3": all(R[(4, e)][0] < 0.1 for e in ETAS),
        "H4": R[(3, 0.36)][2] < R[(3, 0.40)][2],
    }
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(
            dict(hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
                 rows=[dict(n=n, eta=e, all_off=v[0], argmax=v[1], max=v[2]) for (n, e), v in R.items()]),
            indent=2) + "\n")


if __name__ == "__main__":
    main()
