"""Hubs that need only k of m people: PyPhi against the twin-symmetry and zero rules in laws.py (hypotheses.md, predictions.json: committed before this ran).

Run from the repo root: python org_frontier/studies/threshold_below_m/run.py [--quick] [--write] [--jobs N]
Partial results go to results/partial.jsonl (one line per finished cell) so a long run can be resumed with --resume.
"""
import argparse
import itertools
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from org_frontier.studies.system_phi_closed_form import laws as closed  # noqa: E402
from org_frontier.studies.system_phi_from_links.run import build  # noqa: E402
from org_frontier.studies.threshold_below_m import laws as tl  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
HERE = Path(__file__).parent
PRED = json.loads((HERE / "predictions.json").read_text())
BARS = PRED["bars"]


def subsets(n):
    return [s for k in range(2, n + 1) for s in itertools.combinations(range(n), k)]


def state_tuple(m, state):
    return (1,) * (m + 1) if state == "on" else (0,) * (m + 1)


def phi_of(net, m, state, idx):
    return float(new_big_phi.sia(pyphi.Subsystem(net, state_tuple(m, state), idx)).phi)


def run_cell(cell):
    p, q = cell
    whole, parts = {}, {}
    for m in tl.MS_WHOLE:
        for k in range(1, m + 1):
            net = build(m, k, p, q).network
            for s in tl.STATES:
                whole[f"{m},{k},{s}"] = phi_of(net, m, s, tuple(range(m + 1)))
                if m in tl.MS_PARTS:
                    parts[f"{m},{k},{s}"] = {",".join(map(str, idx)): phi_of(net, m, s, idx) for idx in subsets(m + 1)}
    return dict(p=p, q=q, whole=whole, parts=parts)


def score(rows):
    sc, miss = {}, {}

    def rec(h, ok, lab):
        sc.setdefault(h, [0, 0])
        sc[h][1] += 1
        sc[h][0] += int(bool(ok))
        if not ok:
            miss.setdefault(h, []).append(lab)

    for r in rows:
        p, q = r["p"], r["q"]
        lab = f"p={p} q={q}"
        for key, w in r["whole"].items():
            m, k, s = key.split(",")
            m, k = int(m), int(k)
            ref = closed.predict(m, p, q)["phi"]
            if tl.positive(m, k, s):
                h = "C1_whole_k_eq_m_on" if s == "on" else "H1_twin_whole_k1_off"
                rec(h + f"_m{m}", abs(w - ref) <= BARS["whole_tol"], lab + f" {key} obs={w:.9f} pred={ref:.9f}")
            elif 1 < k < m:
                rec("H2_intermediate_whole", abs(w) <= BARS["zero_tol"], lab + f" {key} phi={w}")
            else:
                rec("H3_extreme_wrong_state_whole", abs(w) <= BARS["zero_tol"], lab + f" {key} phi={w}")
        for key, d in r["parts"].items():
            m, k, s = key.split(",")
            m, k = int(m), int(k)
            for nodes, v in d.items():
                idx = tuple(int(x) for x in nodes.split(","))
                exp = tl.predicted_phi(m, k, s, idx, p, q)
                if tl.positive(m, k, s) and s == "on":
                    h = "C2_people_only_zero_k_eq_m_on" if 0 not in idx else "C3_parts_law_k_eq_m_on"
                elif tl.positive(m, k, s):
                    h = "H4_twin_parts"
                else:
                    h = "H5_zero_rule_parts"
                rec(h, abs(v - exp) <= BARS["phi_tol"], lab + f" {key} nodes={nodes} obs={v:.9f} pred={exp:.9f}")
    return {h: dict(ok=v[0], of=v[1]) for h, v in sorted(sc.items())}, miss


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--resume", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    a = ap.parse_args()
    if a.quick:
        for c in ((0.14, 0.09), (0.38, 0.26)):
            p, q = c
            net = {k: build(4, k, p, q).network for k in range(1, 5)}
            on = [phi_of(net[k], 4, "on", tuple(range(5))) for k in range(1, 5)]
            off = [phi_of(net[k], 4, "off", tuple(range(5))) for k in range(1, 5)]
            print(f"p={p} q={q} m=4 on(k=1..4)={[round(x, 6) + 0.0 for x in on]} off(k=1..4)={[round(x, 6) + 0.0 for x in off]} law={closed.predict(4, p, q)['phi']:.6f}")
        return
    HERE.joinpath("results").mkdir(exist_ok=True)
    partial = HERE / "results" / "partial.jsonl"
    rows = []
    if a.resume and partial.exists():
        rows = [json.loads(x) for x in partial.read_text().splitlines() if x.strip()]
    done = {(r["p"], r["q"]) for r in rows}
    todo = [c for c in tl.cells() if c not in done]
    with ProcessPoolExecutor(max(1, a.jobs)) as ex:
        for r in ex.map(run_cell, todo):
            rows.append(r)
            with open(partial, "a") as f:
                f.write(json.dumps(r) + "\n")
    rows.sort(key=lambda r: (r["p"], r["q"]))
    sc, miss = score(rows)
    print(json.dumps(sc))
    if miss:
        print(json.dumps({h: v[:6] for h, v in miss.items()}, indent=1))
    if a.write:
        (HERE / "results" / "results.json").write_text(json.dumps(dict(pyphi=version("pyphi"), scores=sc, misses=miss, rows=rows), indent=1))
        partial.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
