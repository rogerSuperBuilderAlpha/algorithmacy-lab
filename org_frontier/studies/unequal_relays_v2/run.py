"""Two relays with different flip rates, blind test of (1 - min q) x Φ1(max q) on rates not used before.

Run from the repo root: python org_frontier/studies/unequal_relays_v2/run.py [--quick] [--write]
Only the full-group φ is computed (whole Φ = its maximum over reachable states). Hypotheses are in hypotheses.md.
"""
import argparse
import json
import os
import sys
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

from org_frontier.probes.weighted_quorum.probe_weighted_quorum import gate_c1  # noqa: E402
from org_frontier.studies.three_relays.run import phi_at, whole_phi  # noqa: E402

CELLS = (("OR3", 1, 0.0), ("OR3", 1, 0.1), ("MAJ3", 2, 0.1))
PAIRS = ((0.15, 0.4), (0.4, 0.15), (0.02, 0.45), (0.45, 0.02))
ONE_Q = (0.02, 0.15, 0.4, 0.45)
CTL_Q = (0.1, 0.2)
MAJ_BASE = 0.026980609
JOBS = 3
NOISY = {("OR3", 0.0, 0.1): 0.763197, ("OR3", 0.0, 0.2): 0.542458, ("OR3", 0.1, 0.1): 0.556371, ("OR3", 0.1, 0.2): 0.395452,
         ("MAJ3", 0.1, 0.1): 0.024283, ("MAJ3", 0.1, 0.2): 0.021584}  # noisy_relay/results/results.json (6 places)
DELAY2 = {("OR3", 0.0): 1.0, ("OR3", 0.1): 0.729, ("MAJ3", 0.1): 0.026981}  # delay_quorum/results/results.json, d = 2
QUICK = (("OR3", 1, 0.0, (0.15, 0.4), (0, 0, 0, 0, 0, 0)), ("OR3", 1, 0.0, (0.4, 0.15), (0, 0, 0, 0, 0, 0)))


def show(x):
    pos = sum(1 for s in x["states"] if s["full_phi"] > 1e-9)
    print(f"{x['form']:<5} r={x['r']:<4} q={x['qs']} states={x['n_states']:<2} positive={pos:<2} whole={x['whole_phi']:.6f}", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:  # CI: full-group phi in one state of two cases (narrower than the full run)
        for f, qu, r, qs, st in QUICK:
            print(f"{f} r={r} q1={qs[0]} q2={qs[1]} state={''.join(map(str, st))} full-group phi={phi_at(f, qu, r, qs, st):.6f}", flush=True)
        return
    from multiprocessing import Pool
    ctl_jobs = ([(f, qu, r, (q,)) for f, qu, r in CELLS for q in CTL_Q]
                + [("OR3", 1, 0.0, (0.1, 0.1))]
                + [(f, qu, r, (0.0, 0.0)) for f, qu, r in CELLS])
    jobs = (ctl_jobs + [(f, qu, r, (q,)) for f, qu, r in CELLS for q in ONE_Q]
            + [(f, qu, r, p) for f, qu, r in CELLS for p in PAIRS])
    with Pool(JOBS) as pool:
        done = pool.starmap(whole_phi, jobs)
    n = len(ctl_jobs)
    ctl, ones, pairs = done[:n], done[n:n + 12], done[n + 12:]
    for x in done:
        show(x)
    for x in ctl[:6]:
        key = (x["form"], x["r"], x["qs"][0])
        if abs(x["whole_phi"] - NOISY[key]) > 1e-6:
            raise SystemExit(f"C1 control failed (noisy_relay) for {key}: {x['whole_phi']:.9f}")
    if abs(ctl[6]["whole_phi"] - 0.686877) > 1e-6:
        raise SystemExit(f"C2 control failed (two_relays): {ctl[6]['whole_phi']:.9f}")
    for x in ctl[7:]:
        if abs(x["whole_phi"] - DELAY2[(x["form"], x["r"])]) > 1e-6:
            raise SystemExit(f"C3 control failed (delay_quorum d = 2) for {x['form']} r={x['r']}: {x['whole_phi']:.9f}")
    print("CONTROLS C1 (noisy_relay), C2 (two_relays), C3 (delay_quorum d = 2): PASS")
    one = {(x["form"], x["r"], x["qs"][0]): x["whole_phi"] for x in ones}
    two = {(x["form"], x["r"], tuple(x["qs"])): x for x in pairs}
    d = {k: x["whole_phi"] for k, x in two.items()}

    def rule(f, r, q1, q2):
        return (1 - min(q1, q2)) * one[(f, r, max(q1, q2))]

    h1 = all(abs(d[k] - rule(k[0], k[1], *k[2])) <= 1e-6 for k in d)
    h2 = all(abs(d[(f, r, p)] - d[(f, r, p[::-1])]) <= 1e-9 for f, _, r in CELLS for p in ((0.15, 0.4), (0.02, 0.45)))
    h3 = all(abs(d[("MAJ3", 0.1, p)] - (1 - p[0]) * (1 - p[1]) * MAJ_BASE) <= 1e-6 for p in PAIRS)
    h4 = 0.10 <= one[("OR3", 0.0, 0.4)] <= 0.25 and 0.04 <= one[("OR3", 0.0, 0.45)] <= 0.17

    def states_ok(x):
        pos = [s for s in x["states"] if s["full_phi"] > 1e-9]
        if x["r"] == 0.0:
            return (len(pos) == 4 and x["n_states"] == 16 and all(s["state"][0] == 0 and s["state"][1:4] == [0, 0, 0] for s in pos)
                    and max(s["full_phi"] for s in pos) - min(s["full_phi"] for s in pos) <= 1e-9)
        return len(pos) == 16 and x["n_states"] == 16

    h5 = all(states_ok(x) for x in pairs)
    scores = dict(H1=h1, H2=h2, H3=h3, H4=h4, H5=h5)
    for h, ok in scores.items():
        print(f"{h}: {'SUPPORTED' if ok else 'REFUTED'}")
    for k in sorted(d):
        print(f"{k}: whole {d[k]:.6f} | (1-min)*Phi1(max) {rule(k[0], k[1], *k[2]):.6f}")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), hypotheses={h: "SUPPORTED" if ok else "REFUTED" for h, ok in scores.items()},
            controls=ctl, one_relay=ones, two_relays=pairs), indent=1) + "\n")


if __name__ == "__main__":
    main()
