"""Prospective test of the 1/x switch line at n = 2 and n = 1 (see hypotheses.md, committed before this script ran).

Run from the repo root:
  python org_frontier/studies/or2_switch_test/run.py --quick   # CI: OR2 at x = 0.402 and 0.403, quiet and target states, seconds
  python org_frontier/studies/or2_switch_test/run.py --write   # full run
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

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.classifier.classifier import PHI_EPS  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, gate_c1, labels_for  # noqa: E402
from org_frontier.studies.dummy_party_noise.run import noisy_tpm  # noqa: E402

HERE = Path(__file__).parent
HYPOTHESES_COMMIT = "e7894acdf9cc4c8ba3c0fba57d8891e5377c189b"
REL = 1e-9
GRID = {2: [round(0.398 + 0.001 * i, 3) for i in range(11)], 1: [round(0.455 + 0.001 * i, 3) for i in range(13)]}
S3, S4 = 0.358, 0.321  # first grid points found by switch_point_fine


def build(n, x):
    tpm = noisy_tpm((1,) * n, 1, x, 0.0)
    return tpm, pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))


def phi_state(net, n, st):
    return float(new_big_phi.sia(pyphi.Subsystem(net, tuple(st), tuple(range(n + 1)))).phi)


def point(n, x):
    tpm, net = build(n, x)
    out = {}
    for index in reachable_states(tpm, n + 1):
        st = tuple((index >> i) & 1 for i in range(n + 1))
        out["".join(map(str, st))] = phi_state(net, n, st)
    best = max(out, key=lambda s: out[s])
    quiet, target = "0" * (n + 1), "0" + "1" * n
    return dict(n=n, x=x, whole_phi=out[best], strongest=best, quiet_phi=out.get(quiet), target_phi=out.get(target),
                quiet_is_strongest=bool(quiet in out and out[quiet] >= out[best] - REL * abs(out[best])), states=out)


def first_switched(rows, key):
    for r in rows:
        if key(r):
            return r["x"]
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:
        for x in (0.402, 0.403):
            _, net = build(2, x)
            q, t = phi_state(net, 2, (0, 0, 0)), phi_state(net, 2, (0, 1, 1))
            print(f"OR2 x={x} quiet={q:.6f} target={t:.6f}")
        return
    rows = {n: [point(n, x) for x in GRID[n]] for n in (2, 1)}
    sw, sw2, before, at = {}, {}, {}, {}
    noreturn = {}
    for n in (2, 1):
        sw[n] = first_switched(rows[n], lambda r: not r["quiet_is_strongest"])
        sw2[n] = first_switched(rows[n], lambda r: r["target_phi"] > r["quiet_phi"])
        xs = [r["x"] for r in rows[n]]
        noreturn[n] = sw[n] is not None and all((not r["quiet_is_strongest"]) == (r["x"] >= sw[n]) for r in rows[n])
        if sw[n] is not None and xs.index(sw[n]) > 0:
            i = xs.index(sw[n])
            before[n], at[n] = rows[n][i - 1]["quiet_phi"], rows[n][i]["quiet_phi"]
        else:
            before[n] = at[n] = None
    # Scoring. Added after the first run showed that neither n has a switch on the pre-registered grid (the first version of this block
    # printed REFUTED for the items that cannot be tested without a switch; they are now NOT TESTED). The numbers themselves did not change.
    s2 = sw[2]
    last2 = GRID[2][-1]
    lb = round(last2 - S3, 3)  # when there is no switch on the grid, the gap is at least this
    tied1 = all(abs(r["quiet_phi"] - r["target_phi"]) <= REL * abs(r["target_phi"]) for r in rows[1])
    scores = {
        "H1": ("SUPPORTED" if s2 is not None and abs(s2 - 0.403) < 1e-9 else "REFUTED", f"OR2 first switched grid point {s2} (predicted 0.403); no switch up to {last2}" if s2 is None else f"OR2 first switched grid point {s2}"),
        "H2": ("NOT TESTED" if s2 is None else ("SUPPORTED" if before[2] > 0.1 and -0.21 <= at[2] <= -0.16 else "REFUTED"), "no switch on the grid" if s2 is None else f"OR2 quiet phi {before[2]} -> {at[2]}"),
        "H3": (("REFUTED" if lb > 0.048 else "NOT TESTED") if s2 is None else ("SUPPORTED" if 0.040 - 1e-9 <= s2 - S3 <= 0.048 + 1e-9 else "REFUTED"), f"gap s2 - s3 is at least {lb} (no switch up to {last2}); box 0.040 to 0.048" if s2 is None else f"gap {round(s2 - S3, 3)}"),
        "H4": (("SUPPORTED" if lb > round(S3 - S4, 3) else "NOT TESTED") if s2 is None else ("SUPPORTED" if s2 - S3 > round(S3 - S4, 3) else "REFUTED"), f"gap at least {lb} > s3 - s4 = {round(S3 - S4, 3)}" if s2 is None else f"gap {round(s2 - S3, 3)}"),
        "H5": ("NOT TESTED" if sw[2] is None or sw[1] is None else ("SUPPORTED" if all(noreturn.values()) else "REFUTED"), f"no switch on the grid for n = 2 ({sw[2]}) or n = 1 ({sw[1]})"),
        "H6": ("NOT TESTED" if sw[2] is None else ("SUPPORTED" if sw[2] == sw2[2] else "REFUTED"), f"full {sw[2]}; two-state {sw2[2]}"),
        "H7": ("REFUTED" if sw[1] is None or not (0.459 - 1e-9 <= sw[1] <= 0.463 + 1e-9) else "SUPPORTED", f"OR1 first switched grid point {sw[1]} (box 0.459 to 0.463); quiet and target Phi exactly tied at every n = 1 grid point: {tied1}"),
    }
    for n in (2, 1):
        print(f"OR{n} switch={sw[n]}")
        for r in rows[n]:
            print(f"  x={r['x']} quiet={r['quiet_phi']:.9f} target={r['target_phi']:.9f} strongest={r['strongest']} whole={r['whole_phi']:.9f}")
    for k, (ok, c) in scores.items():
        print(k, ok, c)
    if args.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(dict(
            pyphi=version("pyphi"), phi_eps=PHI_EPS, hypotheses_commit=HYPOTHESES_COMMIT,
            scores={k: ok for k, (ok, _) in scores.items()},
            counts={k: c for k, (_, c) in scores.items()}, switch=sw, switch_two_state=sw2,
            quiet_before_switch=before, quiet_at_switch=at, rows={str(n): rows[n] for n in rows}), indent=1) + "\n")


if __name__ == "__main__":
    main()
