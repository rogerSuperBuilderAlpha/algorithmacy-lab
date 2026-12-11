"""and_mirror_flip: does the AND hub's all-on state mirror the OR hub's all-off state, flip included?

python -m org_frontier.studies.and_mirror_flip.run            # print (CI)
python -m org_frontier.studies.and_mirror_flip.run --write    # also save results/results.json
Hypotheses fixed in hypotheses.md (commit 21ef3f2f) before this file existed.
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

ETAS1 = (0.30, 0.34, 0.36, 0.40)
ETAS3 = (0.30, 0.32, 0.34, 0.36, 0.38, 0.40, 0.45)
OR3_MAX = (0.499504, 0.418452, 0.345459, 0.026429, 0.025231, 0.023283, 0.014689)  # #1381 max column
STAR = {3: 0.357989281, 4: 0.320830270}  # #1386


def net_of(n, quota, eta):
    tpm = input_tpm(table_of((1,) * n, quota), n, eta)
    return tpm, pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))


def phi_at(n, quota, eta, state):
    return float(new_big_phi.sia(pyphi.Subsystem(net_of(n, quota, eta)[1], state)).phi)


def whole(n, quota, eta):
    tpm, net = net_of(n, quota, eta)
    best = None
    for idx in reachable_states(tpm, n + 1):
        st = tuple((idx >> i) & 1 for i in range(n + 1))
        v = float(new_big_phi.sia(pyphi.Subsystem(net, st)).phi)
        best = v if best is None else max(best, v)
    return best


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    c1 = abs(phi_at(3, 1, 0.34, (0,) * 4) - 0.345459) < 5e-7
    print(f"C1 OR3 all-off at 0.34 = 0.345459: {'PASS' if c1 else 'FAIL'}")
    if not c1:
        raise SystemExit("C1 FAILED")
    rows1, h1 = [], True
    for n in (2, 3, 4):
        for eta in ETAS1:
            o = phi_at(n, 1, eta, (0,) * (n + 1))
            d = phi_at(n, n, eta, (1,) * (n + 1))
            rows1.append(dict(n=n, eta=eta, or_all_off=o, and_all_on=d))
            h1 &= abs(o - d) <= 1e-6
            print(f"n={n} eta={eta:.2f} OR all-off={o:.6f} AND all-on={d:.6f}", flush=True)
    rows2, h2 = [], True
    for n, s in STAR.items():
        st = []
        for e in (s - 1e-5, s + 1e-5):
            ss = new_big_phi.system_intrinsic_information(pyphi.Subsystem(net_of(n, n, e)[1], (1,) * (n + 1)))
            st.append("".join(map(str, ss.effect.state)))
        rows2.append(dict(n=n, below=st[0], above=st[1]))
        h2 &= st[0] == "1" * (n + 1) and st[1] == "0" + "1" * n
        print(f"AND{n} effect state from all-on: below eta*={st[0]} above={st[1]}", flush=True)
    rows3, h3 = [], True
    for eta, ref in zip(ETAS3, OR3_MAX):
        w = whole(3, 3, eta)
        rows3.append(dict(eta=eta, and3_whole=w, or3_whole_ref=ref))
        h3 &= abs(w - ref) <= 1e-6
        print(f"AND3 whole eta={eta:.2f} phi={w:.6f} (OR3 #1381 {ref:.6f})", flush=True)
    h = {"H1": h1, "H2": h2, "H3": h3}
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(
            dict(hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
                 mirror=rows1, effect_switch=rows2, whole=rows3), indent=2) + "\n")


if __name__ == "__main__":
    main()
