"""PyPhi against the spare-person-cut predictions in laws.py (hypotheses.md, predictions.json: committed before this ran).

Run from the repo root: python org_frontier/studies/spare_person_cut/run.py [--quick] [--write] [--jobs N]
Partial results go to results/partial.jsonl so a long run can be resumed with --resume.
"""
import argparse
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from importlib.metadata import version
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402
from pyphi.direction import Direction  # noqa: E402
from pyphi.models.cuts import GeneralSetPartition  # noqa: E402

from org_frontier.studies.spare_person_cut import laws  # noqa: E402
from org_frontier.studies.system_phi_from_links.run import build  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
HERE = Path(__file__).parent
PRED = json.loads((HERE / "predictions.json").read_text())
BARS = PRED["bars"]


def people_out_cut(n, s):
    c = np.zeros((n, n), dtype=int)
    for j in range(1, s + 1):
        c[j, :] = 1
        c[j, j] = 0
    return c


def effect_of_cut(sub, st, mat):
    n = sub.size
    part = GeneralSetPartition(tuple(range(n)), mat, set_partition=[(i,) for i in range(n)], node_labels=sub.node_labels)
    return float(new_big_phi.integration_value(Direction.EFFECT, sub, part, st).phi)


def state_tuple(m, state):
    return (1,) * (m + 1) if state == "on" else (0,) * (m + 1)


def run_one(p, q, m, k, state):
    n = m + 1
    net = build(m, k, p, q).network
    sub = pyphi.Subsystem(net, state_tuple(m, state), tuple(range(n)))
    sia = new_big_phi.sia(sub)
    st = sia.system_state
    rec = dict(
        p=p, q=q, m=m, k=k, state=state,
        system=float(sia.phi),
        one_eff=effect_of_cut(sub, st, people_out_cut(n, 1)),
    )
    if m >= 3:
        rec["two_eff"] = effect_of_cut(sub, st, people_out_cut(n, 2))
    return rec


def run_cell(cell):
    p, q = cell
    return [run_one(p, q, m, k, state) for m in laws.MS for k in range(1, m + 1) for state in laws.STATES]


def score(rows):
    sc, miss = {}, {}

    def rec(h, ok, lab):
        sc.setdefault(h, [0, 0])
        sc[h][1] += 1
        sc[h][0] += int(bool(ok))
        if not ok:
            miss.setdefault(h, []).append(lab)

    for r in rows:
        m, k, state, p, q = r["m"], r["k"], r["state"], r["p"], r["q"]
        lab = f"m={m} k={k} {state} p={p} q={q}"
        sys_pred = laws.system_phi(m, k, state, p, q)
        twin = (state == "on" and k == m) or (state == "off" and k == 1)
        if twin:
            rec("C1_k_eq_m_on_system" if state == "on" else "C2_k1_off_system",
                abs(r["system"] - sys_pred) <= 1e-6, lab + f" sys={r['system']:.9f} pred={sys_pred:.9f}")
        one_free = laws.free(m, k, state, 1)
        if one_free:
            rec("H1_one_free_zero", abs(r["one_eff"]) <= BARS["zero_tol"], lab + f" one_eff={r['one_eff']}")
        else:
            rec("H1_one_not_free_positive", r["one_eff"] > BARS["positive_cut_min"], lab + f" one_eff={r['one_eff']}")
        if "two_eff" in r:
            two_free = laws.free(m, k, state, 2)
            if two_free:
                rec("H2_two_free_zero", abs(r["two_eff"]) <= BARS["zero_tol"], lab + f" two_eff={r['two_eff']}")
            else:
                rec("H2_two_not_free_positive", r["two_eff"] > BARS["positive_cut_min"], lab + f" two_eff={r['two_eff']}")
        if one_free:
            rec("H3_system_zero_when_free", abs(r["system"]) <= BARS["zero_tol"], lab + f" sys={r['system']}")
        else:
            rec("H3_system_closed_form_when_not_free", abs(r["system"] - sys_pred) <= 1e-6, lab + f" sys={r['system']:.9f} pred={sys_pred:.9f}")
    return {h: dict(ok=v[0], of=v[1]) for h, v in sorted(sc.items())}, miss


def quick():
    for p, q, m, k, state in ((0.17, 0.14, 4, 2, "on"), (0.17, 0.14, 4, 4, "on")):
        rec = run_one(p, q, m, k, state)
        pred = laws.system_phi(m, k, state, p, q)
        print(
            f"p={p} q={q} m={m} k={k} {state} sys={rec['system']:.6f} law={pred:.6f} "
            f"one_eff={rec['one_eff']:.6f} two_eff={rec['two_eff']:.6f}"
        )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--resume", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    a = ap.parse_args()
    if a.quick:
        quick()
        return
    HERE.joinpath("results").mkdir(exist_ok=True)
    partial = HERE / "results" / "partial.jsonl"
    rows = []
    if a.resume and partial.exists():
        chunks = [json.loads(line) for line in partial.read_text().splitlines() if line.strip()]
        for chunk in chunks:
            rows.extend(chunk)
        done = {(chunk[0]["p"], chunk[0]["q"]) for chunk in chunks}
    else:
        done = set()
    todo = [c for c in laws.cells() if c not in done]
    with ProcessPoolExecutor(max(1, a.jobs)) as ex:
        for chunk in ex.map(run_cell, todo):
            rows.extend(chunk)
            with open(partial, "a") as f:
                f.write(json.dumps(chunk) + "\n")
            p, q = chunk[0]["p"], chunk[0]["q"]
            print(f"finished p={p} q={q} n={len(chunk)}", flush=True)
    rows.sort(key=lambda r: (r["p"], r["q"], r["m"], r["k"], r["state"]))
    sc, miss = score(rows)
    print(json.dumps(sc))
    if miss:
        print(json.dumps({h: v[:8] for h, v in miss.items()}, indent=1))
    if a.write:
        (HERE / "results" / "results.json").write_text(
            json.dumps(dict(pyphi=version("pyphi"), scores=sc, misses=miss, rows=rows), indent=1)
        )
        partial.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
