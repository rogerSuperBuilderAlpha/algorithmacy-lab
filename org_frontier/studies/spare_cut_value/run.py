"""PyPhi against the spare-cut-value predictions in laws.py (hypotheses.md, predictions.json: committed before this ran).

Run from the repo root: python org_frontier/studies/spare_cut_value/run.py [--quick] [--write] [--jobs N]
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

from org_frontier.studies.spare_cut_value import laws  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
HERE = Path(__file__).parent
PRED = json.loads((HERE / "predictions.json").read_text())
BARS = PRED["bars"]


def people_out_cut(n, s, ppl_to_ppl=True):
    c = np.zeros((n, n), dtype=int)
    for j in range(1, s + 1):
        if ppl_to_ppl:
            c[j, :] = 1
            c[j, j] = 0
        else:
            c[j, 0] = 1
    return c


def effect_of_cut(sub, st, mat):
    n = sub.size
    part = GeneralSetPartition(
        tuple(range(n)), mat, set_partition=[(i,) for i in range(n)], node_labels=sub.node_labels
    )
    return float(new_big_phi.integration_value(Direction.EFFECT, sub, part, st).phi)


def state_tuple(m, state):
    return (1,) * (m + 1) if state == "on" else (0,) * (m + 1)


def run_one(cell):
    from org_frontier.studies.system_phi_from_links.run import build

    p, q, m, k, state = cell
    n = m + 1
    net = build(m, k, p, q).network
    sub = pyphi.Subsystem(net, state_tuple(m, state), tuple(range(n)))
    sia = new_big_phi.sia(sub)
    st = sia.system_state
    rec = dict(p=p, q=q, m=m, k=k, state=state, system=float(sia.phi))
    for s in ((1, 2) if m >= 3 else (1,)):
        rec[f"s{s}_full"] = effect_of_cut(sub, st, people_out_cut(n, s, True))
        rec[f"s{s}_hub"] = effect_of_cut(sub, st, people_out_cut(n, s, False))
        rec[f"s{s}_pred"] = laws.effect(m, p, q, s)
    return rec


def score(rows):
    sc, miss = {}, {}

    def rec(h, ok, lab):
        sc.setdefault(h, [0, 0])
        sc[h][1] += 1
        sc[h][0] += int(bool(ok))
        if not ok:
            miss.setdefault(h, []).append(lab)

    # C2 algebraic, once per (m,p,q,s)
    seen = set()
    for r in rows:
        key = (r["m"], r["p"], r["q"])
        if key in seen:
            continue
        seen.add(key)
        for s in ((1, 2) if r["m"] >= 3 else (1,)):
            pred = laws.effect(r["m"], r["p"], r["q"], s)
            law = laws.linklaw_effect(r["m"], r["p"], r["q"], s)
            rec("C2_linklaw", abs(pred - law) <= BARS["cut_tol"], f"m={r['m']} s={s} p={r['p']} q={r['q']} {pred} {law}")

    for r in rows:
        lab = f"p={r['p']} q={r['q']} m={r['m']} k={r['k']} {r['state']}"
        rec("C1_system", abs(r["system"] - laws.system_phi(r["m"], r["p"], r["q"])) <= BARS["phi_tol"], lab + f" sys={r['system']}")
        rec("H1_s1", abs(r["s1_full"] - r["s1_pred"]) <= BARS["cut_tol"], lab + f" s1={r['s1_full']} pred={r['s1_pred']}")
        rec("H3_s1_hub", abs(r["s1_full"] - r["s1_hub"]) <= BARS["cut_tol"], lab + f" full={r['s1_full']} hub={r['s1_hub']}")
        if r["m"] >= 3:
            rec("H2_s2", abs(r["s2_full"] - r["s2_pred"]) <= BARS["cut_tol"], lab + f" s2={r['s2_full']} pred={r['s2_pred']}")
            rec("H3_s2_hub", abs(r["s2_full"] - r["s2_hub"]) <= BARS["cut_tol"], lab + f" full={r['s2_full']} hub={r['s2_hub']}")

    # H4 twins: pair on/off of same (p,q,m)
    by = {}
    for r in rows:
        by.setdefault((r["p"], r["q"], r["m"]), {})[r["state"]] = r
    for key, pair in by.items():
        on, off = pair["on"], pair["off"]
        lab = f"p={key[0]} q={key[1]} m={key[2]}"
        rec("H4_s1_twin", abs(on["s1_full"] - off["s1_full"]) <= BARS["twin_tol"], lab + f" on={on['s1_full']} off={off['s1_full']}")
        if key[2] >= 3:
            rec("H4_s2_twin", abs(on["s2_full"] - off["s2_full"]) <= BARS["twin_tol"], lab + f" on={on['s2_full']} off={off['s2_full']}")
    return {h: dict(ok=v[0], of=v[1]) for h, v in sorted(sc.items())}, miss


def quick():
    for cell in (
        (0.18, 0.16, 4, 4, "on"),
        (0.18, 0.16, 4, 1, "off"),
        (0.18, 0.16, 3, 3, "on"),
    ):
        rec = run_one(cell)
        p, q, m, k, state = cell
        s2 = f" s2={rec['s2_full']:.6f} pred={rec['s2_pred']:.6f}" if m >= 3 else ""
        print(
            f"p={p} q={q} m={m} k={k} {state} "
            f"sys={rec['system']:.6f} law={laws.system_phi(m, p, q):.6f} "
            f"s1={rec['s1_full']:.6f} pred={rec['s1_pred']:.6f}{s2}"
        )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    a = ap.parse_args()
    if a.quick:
        quick()
        return
    cs = laws.cells()
    if a.jobs > 1:
        with ProcessPoolExecutor(max(1, a.jobs)) as ex:
            rows = list(ex.map(run_one, cs))
    else:
        rows = [run_one(c) for c in cs]
    rows.sort(key=lambda r: (r["p"], r["q"], r["m"], r["k"], r["state"]))
    sc, miss = score(rows)
    print(json.dumps(sc))
    if miss:
        print(json.dumps({h: v[:8] for h, v in miss.items()}, indent=1))
    if a.write:
        HERE.joinpath("results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(
            json.dumps(dict(pyphi=version("pyphi"), scores=sc, misses=miss, rows=rows), indent=1)
        )


if __name__ == "__main__":
    main()
