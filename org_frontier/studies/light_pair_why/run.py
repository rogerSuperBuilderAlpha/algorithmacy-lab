"""light_pair_why: test one explanation for why shared light-pair mistakes raise Phi (#1376).

python -m org_frontier.studies.light_pair_why.run            # print (CI)
python -m org_frontier.studies.light_pair_why.run --write    # also save results/results.json
Hypotheses fixed in hypotheses.md (commit 300d6b38) before this file existed.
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

ETA = 0.2
RHOS = (0.0, 0.25, 0.5, 0.75, 1.0)
HUBS = {"weighted (1,1,2) q2": ((1, 1, 2), 2), "majority (1,1,1) q2": ((1, 1, 1), 2)}
REF = {("weighted (1,1,2) q2", 0.0): 0.023836, ("weighted (1,1,2) q2", 1.0): 0.040534,
       ("majority (1,1,1) q2", 0.0): 0.036624}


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
        tpm[state, 0] = min(1.0, max(0.0, p))
        tpm[state, 1:] = state & 1
    return tpm


def h2(p):
    return 0.0 if p <= 0 or p >= 1 else float(-p * np.log2(p) - (1 - p) * np.log2(1 - p))


def analyse(name, rho):
    w, q = HUBS[name]
    tpm = pair_tpm(table_of(w, q), ETA, rho)
    ent = float(np.mean([h2(tpm[2 * x, 0]) for x in range(8)]))
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(3))
    best = None
    for idx in reachable_states(tpm, 4):
        st = tuple((idx >> i) & 1 for i in range(4))
        sub = pyphi.Subsystem(net, st)
        s = new_big_phi.sia(sub)
        if best is None or float(s.phi) > float(best[1].phi):
            best = (st, s, sub)
    st, s, sub = best
    ss = new_big_phi.system_intrinsic_information(sub)
    r = dict(hub=name, rho=rho, entropy=ent, phi_s=float(s.phi), state="".join(map(str, st)),
             ii_c=float(ss.cause.intrinsic_information), ii_e=float(ss.effect.intrinsic_information),
             mip=str(s.partition).splitlines()[0].strip())
    print(f"{name} rho={rho:g} entropy={ent:.6f} phi_s={r['phi_s']:.6f} state={r['state']} "
          f"ii_c={r['ii_c']:.6f} ii_e={r['ii_e']:.6f} mip={r['mip']}", flush=True)
    return r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    rows = [analyse(name, rho) for name in HUBS for rho in RHOS]
    by = {(r["hub"], r["rho"]): r for r in rows}
    c1 = all(abs(by[k]["phi_s"] - v) < 5e-7 for k, v in REF.items())
    print(f"C1 reproduces #1376/#1361: {'PASS' if c1 else 'FAIL'}")
    if not c1:
        raise SystemExit("C1 FAILED")
    wt, mj = list(HUBS)
    ew = [by[(wt, x)]["entropy"] for x in RHOS]
    h = {
        "H1": all(a > b for a, b in zip(ew, ew[1:])),
        "H2": by[(mj, 1.0)]["entropy"] >= by[(mj, 0.0)]["entropy"] - 1e-9,
        "H3": by[(wt, 1.0)]["ii_e"] > by[(wt, 0.0)]["ii_e"] and by[(mj, 1.0)]["ii_e"] < by[(mj, 0.0)]["ii_e"],
    }
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()}, rows=rows), indent=2) + "\n")


if __name__ == "__main__":
    main()
