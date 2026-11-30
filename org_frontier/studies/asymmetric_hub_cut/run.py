"""PyPhi against the hub-to-people cut predictions in laws.py (hypotheses.md, predictions.json: committed before this ran).

Run from the repo root: python org_frontier/studies/asymmetric_hub_cut/run.py [--quick] [--write] [--jobs N]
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
from org_frontier.studies.asymmetric_hub_cut import laws  # noqa: E402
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
        sys_pred=laws.system_phi(m, p10, p01, q10, q01, state),
    )
    for e in ((1, 2) if m >= 3 else (1,)):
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
    for r in rows:
        if not laws.is_symmetric(r["p10"], r["p01"], r["q10"], r["q01"]):
            continue
        key = (r["m"], r["p10"], r["q10"])
        if key in seen:
            continue
        seen.add(key)
        p, q, m = r["p10"], r["q10"], r["m"]
        for e in ((1, 2) if m >= 3 else (1,)):
            new_e = laws.predict_effect_on(m, p, p, q, q, e)
            new_c = laws.predict_cause_on(m, p, p, q, q, e)
            old_e = laws.old_linklaw_effect(m, p, q, e)
            old_c = laws.old_linklaw_cause(m, p, q, e)
            rec("C1_linklaw_effect", abs(new_e - old_e) <= BARS["c1_linklaw"], f"m={m} e={e} p={p} q={q} new={new_e} old={old_e}")
            rec("C1_linklaw_cause", abs(new_c - old_c) <= BARS["c1_linklaw"], f"m={m} e={e} p={p} q={q} new={new_c} old={old_c}")

    for r in rows:
        lab = (
            f"p10={r['p10']} p01={r['p01']} q10={r['q10']} q01={r['q01']} "
            f"m={r['m']} k={r['k']} {r['state']}"
        )
        rec("C2_system_phi", abs(r["system"] - r["sys_pred"]) <= BARS["c2_system_phi"], lab + f" sys={r['system']} pred={r['sys_pred']}")
        if r["state"] == "on":
            rec("H1_e1_eff", abs(r["e1_eff"] - r["e1_eff_pred"]) <= BARS["h1_effect_one"], lab + f" eff={r['e1_eff']} pred={r['e1_eff_pred']}")
            rec("H2_e1_cau", abs(r["e1_cau"] - r["e1_cau_pred"]) <= BARS["h2_cause_one"], lab + f" cau={r['e1_cau']} pred={r['e1_cau_pred']}")
            if r["m"] >= 3:
                rec("H3_e2_eff", abs(r["e2_eff"] - r["e2_eff_pred"]) <= BARS["h3_two"], lab + f" eff={r['e2_eff']} pred={r['e2_eff_pred']}")
                rec("H3_e2_cau", abs(r["e2_cau"] - r["e2_cau_pred"]) <= BARS["h3_two"], lab + f" cau={r['e2_cau']} pred={r['e2_cau_pred']}")
        else:
            rec("H4_e1_eff", abs(r["e1_eff"] - r["e1_eff_pred"]) <= BARS["h4_off_twin"], lab + f" eff={r['e1_eff']} pred={r['e1_eff_pred']}")
            rec("H4_e1_cau", abs(r["e1_cau"] - r["e1_cau_pred"]) <= BARS["h4_off_twin"], lab + f" cau={r['e1_cau']} pred={r['e1_cau_pred']}")
            if r["m"] >= 3:
                rec("H4_e2_eff", abs(r["e2_eff"] - r["e2_eff_pred"]) <= BARS["h4_off_twin"], lab + f" eff={r['e2_eff']} pred={r['e2_eff_pred']}")
                rec("H4_e2_cau", abs(r["e2_cau"] - r["e2_cau_pred"]) <= BARS["h4_off_twin"], lab + f" cau={r['e2_cau']} pred={r['e2_cau_pred']}")
    return {h: dict(ok=v[0], of=v[1]) for h, v in sorted(sc.items())}, miss


def fmt(rec):
    m, k, state = rec["m"], rec["k"], rec["state"]
    e2 = (
        f" e2eff={rec['e2_eff']:.6f} pred={rec['e2_eff_pred']:.6f} e2cau={rec['e2_cau']:.6f} pred={rec['e2_cau_pred']:.6f}"
        if m >= 3
        else ""
    )
    return (
        f"p10={rec['p10']} p01={rec['p01']} q10={rec['q10']} q01={rec['q01']} "
        f"m={m} k={k} {state} "
        f"sys={rec['system']:.6f} law={rec['sys_pred']:.6f} "
        f"e1eff={rec['e1_eff']:.6f} pred={rec['e1_eff_pred']:.6f} "
        f"e1cau={rec['e1_cau']:.6f} pred={rec['e1_cau_pred']:.6f}{e2}"
    )


def quick():
    for cell in (
        (4, 4, "on", 0.16, 0.16, 0.14, 0.14),
        (4, 4, "on", 0.09, 0.21, 0.06, 0.27),
        (4, 1, "off", 0.09, 0.21, 0.06, 0.27),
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
