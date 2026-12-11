"""cut_crossing_trace: trace the two competing cuts of OR3/OR4 all-off across the sign jump.

python -m org_frontier.studies.cut_crossing_trace.run            # print (CI)
python -m org_frontier.studies.cut_crossing_trace.run --write    # also save results/results.json
Hypotheses fixed in hypotheses.md (commit 3838ec21) before this file existed.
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

from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, labels_for, table_of  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

# cut forms copied from or_sign_jump (#1382) results/run_output.txt
CUTS = {
    3: dict(A="4 parts: {S,P1,P2,P3} / [[0 0 0 0] / [1 0 1 1] / [1 1 0 1] / [1 1 1 0]]",
            B="2 parts: {S,P1P2P3} / [[0 0 0 0] / [1 0 0 0] / [1 0 0 0] / [1 0 0 0]]"),
    4: dict(A="5 parts: {S,P1,P2,P3,P4} / [[0 0 0 0 0] / [1 0 1 1 1] / [1 1 0 1 1] / [1 1 1 0 1] / [1 1 1 1 0]]",
            B="2 parts: {S,P1P2P3P4} / [[0 0 0 0 0] / [1 0 0 0 0] / [1 0 0 0 0] / [1 0 0 0 0] / [1 0 0 0 0]]"),
}
ETA_STAR = {3: 0.357989, 4: 0.320830}  # from #1382
GRID = {3: [round(0.30 + 0.005 * i, 3) for i in range(21)], 4: [round(0.28 + 0.005 * i, 3) for i in range(17)]}


def form(p):
    return " / ".join(line.strip() for line in str(p).splitlines())


def trace(n, eta):
    tpm = input_tpm(table_of((1,) * n, 1), n, eta)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    sub = pyphi.Subsystem(net, (0,) * (n + 1))
    ss = new_big_phi.system_intrinsic_information(sub)
    want = {v: k for k, v in CUTS[n].items()}
    got = {}
    for part in system_partitions(sub.node_indices, node_labels=sub.node_labels,
                                  partition_scheme=config.SYSTEM_PARTITION_TYPE):
        f = form(part)
        if f in want:
            e = new_big_phi.evaluate_partition(part, sub, ss)
            got[want[f]] = (float(e.phi), float(e.normalized_phi))
    if set(got) != {"A", "B"}:
        raise SystemExit(f"cut not found for OR{n} at {eta}: {sorted(got)}")
    return got, float(new_big_phi.sia(sub).phi)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    R = {}
    for n in (3, 4):
        for eta in GRID[n]:
            got, s = trace(n, eta)
            R[(n, eta)] = (got, s)
            print(f"OR{n} eta={eta:.3f} sia={s:.6f} A phi={got['A'][0]:.6f} nphi={got['A'][1]:.6f} "
                  f"B phi={got['B'][0]:.6f} nphi={got['B'][1]:.6f}", flush=True)
    c1 = abs(R[(3, 0.34)][1] - 0.345459) < 5e-7 and abs(R[(4, 0.32)][1] - 0.379397) < 5e-7
    print(f"C1 OR3(0.34) = 0.345459 and OR4(0.32) = 0.379397: {'PASS' if c1 else 'FAIL'}")
    if not c1:
        raise SystemExit("C1 FAILED")
    h1 = h2 = h3 = h4 = True
    for n in (3, 4):
        g = GRID[n]
        for c in ("A", "B"):
            h1 &= all(abs(R[(n, g[i + 1])][0][c][0] - R[(n, g[i])][0][c][0]) < 0.02 for i in range(len(g) - 1))
        below = max(e for e in g if e < ETA_STAR[n])
        above = min(e for e in g if e > ETA_STAR[n])
        h2 &= R[(n, below)][0]["B"][1] > 0 and R[(n, above)][0]["B"][1] < 0
        for e in g:
            ref = R[(n, e)][0]["A" if e < ETA_STAR[n] else "B"][0]
            h3 &= abs(R[(n, e)][1] - ref) <= 1e-9
        h4 &= R[(n, g[0])][0]["B"][0] > R[(n, g[0])][0]["A"][0]
    h = {"H1": h1, "H2": h2, "H3": h3, "H4": h4}
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(
            dict(hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
                 rows=[dict(n=n, eta=e, sia=s, A_phi=g["A"][0], A_nphi=g["A"][1], B_phi=g["B"][0], B_nphi=g["B"][1])
                       for (n, e), (g, s) in R.items()]), indent=2) + "\n")


if __name__ == "__main__":
    main()
