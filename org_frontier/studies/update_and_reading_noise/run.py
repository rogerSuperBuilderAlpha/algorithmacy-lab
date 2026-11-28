"""Noise in the learner's update (g) and in the parties' reading (e) together (quota pair (2,1), r = 0.1).

Run from the repo root: python org_frontier/studies/update_and_reading_noise/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md. If a control fails the run stops without scoring.
"""
import argparse
import json
import sys
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, gate_c1  # noqa: E402
from org_frontier.studies.noisy_readers import run as base  # noqa: E402

PAIR, R, NN = (2, 1), 0.1, 5
GS, ES = (0.0, 0.1, 0.2), (0.0, 0.1, 0.3, 0.5)
WANT = {("or", 0.1, 0.0): 0.0200383, ("or", 0.0, 0.1): 0.0227622, ("and", 0.0, 0.1): 0.0104311}


def tpm_for(variant, g, e):
    tpm = base.learner_tpm(*PAIR, R, variant, e)
    tpm[:, 4] = tpm[:, 4] * (1 - g) + (1 - tpm[:, 4]) * g
    return tpm


def whole_phi(job):
    variant, g, e = job
    tpm = tpm_for(variant, g, e)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=base.LABELS)
    best = 0.0
    for index in reachable_states(tpm, NN):
        state = tuple((index >> i) & 1 for i in range(NN))
        best = max(best, float(new_big_phi.sia(pyphi.Subsystem(net, state, range(NN))).phi))
    return best


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    ctl = {k: whole_phi(k) for k in WANT}
    for k, w in WANT.items():
        print(f"control {k}: {ctl[k]:.7f} vs {w}: {'PASS' if abs(ctl[k] - w) <= 1e-6 else 'FAIL'}", flush=True)
    failed = [list(k) for k, w in WANT.items() if abs(ctl[k] - w) > 1e-6]
    out = Path(__file__).with_name("results")
    if failed:
        if args.write:
            out.mkdir(exist_ok=True)
            (out / "results.json").write_text(json.dumps(dict(
                pyphi_version=version("pyphi"), stopped="control failed", control={str(k): v for k, v in ctl.items()},
                failed=failed), indent=1) + "\n")
        raise SystemExit(f"STOP: control failed {failed}; nothing scored (as pre-registered)")
    if args.quick:  # CI: the three controls only (narrower than the full run)
        print(" ".join(f"{k[0]}-g{k[1]}-e{k[2]} {v:.7f}" for k, v in ctl.items()))
        return
    from multiprocessing import Pool
    jobs = [(v, g, e) for v in ("and", "or") for g in GS for e in ES]
    with Pool(3) as pool:
        vals = pool.map(whole_phi, jobs)
    w = dict(zip(jobs, vals))
    for k, x in w.items():
        print(f"{k[0]:<3} g={k[1]:<4} e={k[2]:<4} whole={x:.9f}", flush=True)
    rel = lambda a, b: abs(a - b) <= 0.01 * abs(b)  # noqa: E731
    scores = {
        "H1": all(w[("and", g, 0.1)] > 1e-9 for g in (0.1, 0.2)),
        "H2": all(w[("and", g, 0.3)] > w[("and", g, 0.1)] + 1e-9 for g in (0.1, 0.2)),
        "H3": w[("or", 0.0, 0.1)] > w[("or", 0.1, 0.1)] + 1e-9 and w[("or", 0.1, 0.1)] > w[("or", 0.2, 0.1)] + 1e-9,
        "H4": w[("or", 0.1, 0.1)] < min(w[("or", 0.1, 0.0)], w[("or", 0.0, 0.1)]) - 1e-9,
        "H5": all(rel(w[("or", g, e)] * w[("or", 0.0, 0.0)], w[("or", g, 0.0)] * w[("or", 0.0, e)])
                  for g in (0.1, 0.2) for e in (0.1, 0.3)),
        "H6": w[("or", 0.1, 0.5)] < w[("or", 0.1, 0.3)] - 1e-6,
    }
    for h, ok in scores.items():
        print(f"{h}: {'SUPPORTED' if ok else 'REFUTED'}")
    if args.write:
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), control={str(k): v for k, v in ctl.items()},
            hypotheses={h: "SUPPORTED" if ok else "REFUTED" for h, ok in scores.items()},
            whole_phi=[dict(variant=k[0], g=k[1], e=k[2], whole_phi=x) for k, x in w.items()]), indent=1) + "\n")


if __name__ == "__main__":
    main()
