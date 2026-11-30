"""Official runner for hub_cause_three_links.

Run from the repo root: python org_frontier/studies/hub_cause_three_links/run.py [--quick] [--write] [--jobs N]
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
from org_frontier.studies.hub_cause_three_links import laws  # noqa: E402
from org_frontier.studies.threshold_hub_laws.run import threshold_hub  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
HERE = Path(__file__).parent
PRED = json.loads((HERE / "predictions.json").read_text())
BARS = PRED["bars"]
CACHE = Path(os.environ.get("HUB_CAUSE_THREE_CACHE", "/tmp/hub-cause-three-cache"))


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


def cache_key(cell):
    m, k, state, p10, p01, q10, q01 = cell
    return f"m{m}_k{k}_{state}_p{p10}_{p01}_q{q10}_{q01}.json"


def run_one(cell):
    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / cache_key(cell)
    if path.exists():
        return json.loads(path.read_text())
    m, k, state, p10, p01, q10, q01 = cell
    n = m + 1
    sub = build(m, k, p10, p01, q10, q01, state)
    sia = new_big_phi.sia(sub)
    st = sia.system_state
    rec = dict(
        m=m, k=k, state=state, p10=p10, p01=p01, q10=q10, q01=q01,
        known_cause=laws.known_cause_regime(k, m, state),
        system=float(sia.phi),
        D=laws.D(m, k, p10, p01, q10, q01, state),
        D_old=laws.old_D(m, k, p10, p01, q10, q01, state),
    )
    for e in (1, 3):
        rec[f"e{e}_eff"] = value_of_cut(sub, st, hub_out_cut(n, e), "effect")
        rec[f"e{e}_cau"] = value_of_cut(sub, st, hub_out_cut(n, e), "cause")
        rec[f"e{e}_eff_pred"] = laws.predict_effect(m, p10, p01, q10, q01, e, state)
        rec[f"e{e}_cau_pred"] = laws.predict_cause(m, k, p10, p01, q10, q01, e, state)
        rec[f"e{e}_cau_old"] = laws.hub_laws.predict_cause(m, p10, p01, q10, q01, e, state)
    path.write_text(json.dumps(rec))
    return rec


def score(rows):
    sc, miss = {}, {}

    def rec(h, ok, lab):
        sc.setdefault(h, [0, 0])
        sc[h][1] += 1
        if ok:
            sc[h][0] += 1
        else:
            miss.setdefault(h, []).append(lab)

    seen = set()
    for p10, p01, q10, q01 in laws.SETTINGS:
        for m in laws.MS:
            for k in range(1, m + 1):
                for state in ("on", "off"):
                    if not laws.known_cause_regime(k, m, state):
                        continue
                    key = (m, k, state, p10, p01, q10, q01)
                    if key in seen:
                        continue
                    seen.add(key)
                    dnew = laws.D(m, k, p10, p01, q10, q01, state)
                    dold = laws.old_D(m, k, p10, p01, q10, q01, state)
                    rec("C1_D", abs(dnew - dold) <= BARS["c1_D"], f"m={m} k={k} {state} p10={p10} q10={q10}")

    for r in rows:
        lab = (
            f"p10={r['p10']} p01={r['p01']} q10={r['q10']} q01={r['q01']} "
            f"m={r['m']} k={r['k']} {r['state']}"
        )
        rec("C2_e1_eff", abs(r["e1_eff"] - r["e1_eff_pred"]) <= BARS["c2_effect"], lab)
        rec("C2_e3_eff", abs(r["e3_eff"] - r["e3_eff_pred"]) <= BARS["c2_effect"], lab)
        rec("H1_e1_cau", abs(r["e1_cau"] - r["e1_cau_pred"]) <= BARS["h1_e1"], lab)
        rec("H2_e3_cau", abs(r["e3_cau"] - r["e3_cau_pred"]) <= BARS["h2_e3"], lab)
        rec("H3_triple", abs(r["e3_cau"] - 3 * r["e1_cau"]) <= BARS["h3_triple"], lab)
        if r["known_cause"]:
            rec("C3_e1_cau", abs(r["e1_cau"] - r["e1_cau_old"]) <= BARS["c3_cause"], lab)
            rec("C3_e3_cau", abs(r["e3_cau"] - r["e3_cau_old"]) <= BARS["c3_cause"], lab)
    return {h: dict(ok=v[0], of=v[1]) for h, v in sorted(sc.items())}, miss


def fmt(rec):
    return (
        f"p10={rec['p10']} p01={rec['p01']} q10={rec['q10']} q01={rec['q01']} "
        f"m={rec['m']} k={rec['k']} {rec['state']} known={int(rec['known_cause'])} "
        f"sys={rec['system']:.6f} "
        f"e1cau={rec['e1_cau']:.6f} pred={rec['e1_cau_pred']:.6f} "
        f"e3cau={rec['e3_cau']:.6f} pred={rec['e3_cau_pred']:.6f}"
    )


def quick():
    for cell in (
        (4, 4, "on", 0.17, 0.17, 0.11, 0.11),
        (4, 3, "on", 0.17, 0.17, 0.11, 0.11),
        (4, 3, "off", 0.09, 0.22, 0.07, 0.26),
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
