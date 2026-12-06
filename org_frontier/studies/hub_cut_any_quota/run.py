"""PyPhi against the any-quota hub-cut predictions in laws.py (hypotheses.md, predictions.json: committed before this ran).

Run from the repo root: python org_frontier/studies/hub_cut_any_quota/run.py [--quick] [--write] [--jobs N]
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

from org_frontier.classifier.classifier import cm_from_rules, tpm_from_rules  # noqa: E402
from org_frontier.studies.hub_cut_any_quota import laws  # noqa: E402
from org_frontier.studies.threshold_hub_laws.run import threshold_hub  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
HERE = Path(__file__).parent
PRED = json.loads((HERE / "predictions.json").read_text())
BARS = PRED["bars"]


def build(m, k, p10, p01, q10, q01, state):
    n = m + 1
    rules = threshold_hub(m, k)
    t = tpm_from_rules(rules, n=n).copy()
    t[:, 1:] = (1 - q10) * t[:, 1:] + q01 * (1 - t[:, 1:])
    t[:, 0] = (1 - p10) * t[:, 0] + p01 * (1 - t[:, 0])
    net = pyphi.Network(t, cm=cm_from_rules(rules, n=n), node_labels=tuple(f"n{i}" for i in range(n)))
    st = (1,) * n if state == "on" else (0,) * n
    return pyphi.Subsystem(net, st, tuple(range(n)))


def hub_out_cut(n, e):
    c = np.zeros((n, n), dtype=int)
    for j in range(1, e + 1):
        c[0, j] = 1
    return c


def value_of_cut(sub, st, mat, side):
    n = sub.size
    part = GeneralSetPartition(
        tuple(range(n)), mat, set_partition=[(i,) for i in range(n)], node_labels=sub.node_labels
    )
    d = Direction.CAUSE if side == "cause" else Direction.EFFECT
    return float(new_big_phi.integration_value(d, sub, part, st).phi)


def run_one(cell):
    m, k, state, p10, p01, q10, q01 = cell
    n = m + 1
    sub = build(m, k, p10, p01, q10, q01, state)
    sia = new_big_phi.sia(sub)
    st = sia.system_state
    rec = dict(
        m=m, k=k, state=state, p10=p10, p01=p01, q10=q10, q01=q01,
        system=float(sia.phi),
        known_cause=laws.known_cause_regime(k, m, state),
    )
    for e in (1, 2):
        rec[f"e{e}_eff"] = value_of_cut(sub, st, hub_out_cut(n, e), "effect")
        rec[f"e{e}_cau"] = value_of_cut(sub, st, hub_out_cut(n, e), "cause")
        rec[f"e{e}_eff_pred"] = laws.predict_effect(m, p10, p01, q10, q01, e, state)
        rec[f"e{e}_cau_pred"] = laws.predict_cause(m, p10, p01, q10, q01, e, state)
    return rec


def score(rows):
    sc, miss = {}, {}

    def rec(h, ok, lab):
        sc.setdefault(h, [0, 0])
        sc[h][1] += 1
        sc[h][0] += int(bool(ok))
        if not ok:
            miss.setdefault(h, []).append(lab)

    seen = set()
    for p10, p01, q10, q01 in laws.SETTINGS:
        if not laws.is_symmetric(p10, p01, q10, q01):
            continue
        keym = (p10, q10)
        if keym in seen:
            continue
        seen.add(keym)
        for m in laws.MS:
            for e in (1, 2):
                on = laws.predict_effect(m, p10, p01, q10, q01, e, "on")
                off = laws.predict_effect(m, p10, p01, q10, q01, e, "off")
                old = laws.old_linklaw_effect(m, p10, q10, e)
                rec("C1_on_linklaw", abs(on - old) <= BARS["c1_linklaw"], f"m={m} e={e} p={p10} q={q10}")
                rec("C1_off_equals_on", abs(off - on) <= BARS["c1_linklaw"], f"m={m} e={e} p={p10} q={q10}")

    for r in rows:
        lab = (
            f"p10={r['p10']} p01={r['p01']} q10={r['q10']} q01={r['q01']} "
            f"m={r['m']} k={r['k']} {r['state']}"
        )
        if r["known_cause"]:
            rec("C2_e1_cau", abs(r["e1_cau"] - r["e1_cau_pred"]) <= BARS["c2_cause"], lab)
            rec("C2_e2_cau", abs(r["e2_cau"] - r["e2_cau_pred"]) <= BARS["c2_cause"], lab)
        if r["state"] == "on":
            rec("H1_e1_eff", abs(r["e1_eff"] - r["e1_eff_pred"]) <= BARS["h1_on_effect"], lab)
            rec("H1_e2_eff", abs(r["e2_eff"] - r["e2_eff_pred"]) <= BARS["h1_on_effect"], lab)
        else:
            rec("H2_e1_eff", abs(r["e1_eff"] - r["e1_eff_pred"]) <= BARS["h2_off_effect"], lab)
            rec("H2_e2_eff", abs(r["e2_eff"] - r["e2_eff_pred"]) <= BARS["h2_off_effect"], lab)
        rec("H3_double", abs(r["e2_eff"] - 2 * r["e1_eff"]) <= BARS["h3_double"], lab)
    return {h: dict(ok=v[0], of=v[1]) for h, v in sorted(sc.items())}, miss


def fmt(rec):
    return (
        f"p10={rec['p10']} p01={rec['p01']} q10={rec['q10']} q01={rec['q01']} "
        f"m={rec['m']} k={rec['k']} {rec['state']} "
        f"sys={rec['system']:.6f} "
        f"e1eff={rec['e1_eff']:.6f} pred={rec['e1_eff_pred']:.6f} "
        f"e2eff={rec['e2_eff']:.6f} pred={rec['e2_eff_pred']:.6f}"
    )


def quick():
    for cell in (
        (4, 4, "on", 0.13, 0.13, 0.16, 0.16),
        (4, 3, "on", 0.13, 0.13, 0.16, 0.16),
        (4, 3, "off", 0.05, 0.23, 0.09, 0.31),
    ):
        print(fmt(run_one(cell)))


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
    rows.sort(key=lambda r: (r["p10"], r["p01"], r["q10"], r["q01"], r["m"], r["k"], r["state"]))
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
