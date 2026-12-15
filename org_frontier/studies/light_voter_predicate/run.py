"""light_voter_predicate: does the light-voter predicate say exactly where the naive weighted ratio law fails on 5 parties?

python -m org_frontier.studies.light_voter_predicate.run                 # all 48 rules, both noise levels (about 40 min)
python -m org_frontier.studies.light_voter_predicate.run --eta 0.1       # one noise level
python -m org_frontier.studies.light_voter_predicate.run --quick         # C1 (PyPhi, seconds) + recheck of the committed scored results, no other PyPhi (CI check)
The scored run's output is results/eta0.1.log and results/eta0.2.log; results/summarize.py collects them
into results/results.json. Predicate, census and hypotheses fixed in hypotheses.md (commit 2a2988c6)
before this file existed.
"""

import argparse
import json
import os
import re
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, labels_for, table_of  # noqa: E402
from org_frontier.studies.light_voter_predicate.census import rules  # noqa: E402
from org_frontier.studies.light_voter_predicate.naive import predicted  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

EXCLUDED = {((1, 1, 1, 1, 1), 1), ((1, 1, 1, 1, 1), 5)}


def run_one(w, q, eta):
    n = len(w)
    tpm = input_tpm(table_of(w, q), n, eta)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    s = new_big_phi.sia(pyphi.Subsystem(net, (0,) * (n + 1)))
    return float(s.phi), " / ".join(x.strip() for x in str(s.partition).splitlines())


def cut_parts(cut):
    """'3 parts: {SP1P2P3,P4,P5}' -> [{'S','P1','P2','P3'}, {'P4'}, {'P5'}]."""
    m = re.search(r"\{([^}]*)\}", cut)
    if not m:
        return None
    return [set(re.findall(r"S|P\d+", p)) for p in m.group(1).split(",")]


def h3_cut_ok(cut, n, lights):
    parts = cut_parts(cut)
    if parts is None:
        return False
    L = {f"P{i + 1}" for i in lights}
    core = {"S"} | {f"P{i + 1}" for i in range(n)} - L
    want = [core] + [{x} for x in sorted(L)]
    return sorted(map(sorted, parts)) == sorted(map(sorted, want))


def quick_check(census):
    """No PyPhi: recompute the naive value of every scored row, and summarize the committed scored results."""
    res = json.loads((Path(__file__).with_name("results") / "results.json").read_text())
    rows = res["rows"]
    bad = sum(abs(predicted(tuple(r["w"]), r["q"], r["eta"]) - r["naive"]) > 1e-9 for r in rows)
    print(f"{len(rows)} scored rows, naive values recomputed: {bad} differ")
    flags = {(w, q): f for w, q, f, _ in census}
    print(f"flag assignments agree with scored rows: {all(flags[(tuple(r['w']), r['q'])] == r['flagged'] for r in rows)}")
    for eta in (0.1, 0.2):
        r_ = [x for x in rows if x["eta"] == eta]
        f = [x for x in r_ if x["flagged"]]
        o = [x for x in r_ if not x["flagged"]]
        print(f"eta={eta}: flagged above naive {sum(x['gap'] > 1e-6 for x in f)}/{len(f)}; "
              f"flagged with light-voter cut {sum(x['light_cut'] for x in f)}/{len(f)}; "
              f"other match {sum(x['match'] for x in o)}/{len(o)}")
    print("verdicts per eta: " + json.dumps(res["verdicts_per_eta"], sort_keys=True))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--eta", type=float, action="append")
    ap.add_argument("--quick", action="store_true")
    a = ap.parse_args()
    etas = a.eta or [0.1, 0.2]
    phi, _ = run_one((2, 1, 1), 3, 0.1)
    c1 = abs(phi - 0.016637715) < 1e-8
    print(f"C1 (2,1,1) q3 at 0.1 Phi = {phi:.9f}: {'PASS' if c1 else 'FAIL'}", flush=True)
    if not c1:
        raise SystemExit("C1 FAILED")
    census = [r for r in rules(5) if (r[0], r[1]) not in EXCLUDED]
    print(f"{len(census)} rules, {sum(1 for r in census if r[2])} flagged", flush=True)
    if a.quick:
        quick_check(census)
        return
    rows, h1, h2, h3 = [], True, True, True
    for eta in etas:
        for w, q, flagged, lights in census:
            phi, cut = run_one(w, q, eta)
            p = predicted(w, q, eta)
            gap = phi - p
            match = abs(gap) <= 1e-9
            cut_ok = h3_cut_ok(cut, 5, lights)
            if flagged:
                h1 &= gap > 1e-6
                h3 &= cut_ok
            else:
                h2 &= match
            rows.append(dict(eta=eta, w=w, q=q, flagged=flagged, lights=[f"P{i + 1}" for i in lights],
                             phi=phi, naive=p, gap=gap, match=match, cut=cut, light_cut=cut_ok))
            print(f"eta={eta} ({','.join(map(str, w))}) q{q} {'FLAGGED' if flagged else 'other'} Phi={phi:.9f} "
                  f"naive={p:.9f} gap={gap:+.3e} {'match' if match else 'NO MATCH'}"
                  f"{' light-cut' if cut_ok else ''}", flush=True)
            print(f"   cut: {cut}", flush=True)
    h = {"H1": h1, "H2": h2, "H3": h3}
    for k_, v in h.items():
        print(f"{k_}: {'SUPPORTED' if v else 'REFUTED'}")


if __name__ == "__main__":
    main()
