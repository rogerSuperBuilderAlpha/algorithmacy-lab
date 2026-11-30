"""PyPhi against the mixed-cut additivity predictions in laws.py (hypotheses.md, predictions.json: committed before this ran).

Run from the repo root: python org_frontier/studies/mixed_effect_any_quota/run.py [--quick] [--write] [--jobs N]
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
from org_frontier.studies.mixed_effect_any_quota import laws  # noqa: E402
from org_frontier.studies.threshold_hub_laws.run import threshold_hub  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
HERE = Path(__file__).parent
PRED = json.loads((HERE / "predictions.json").read_text())
BARS = PRED["bars"]
CACHE = Path(os.environ.get("MIXED_EFFECT_QUOTA_CACHE", "/tmp/mixed-effect-quota-cache"))


def build(m, k, p10, p01, q10, q01, state):
    n = m + 1
    rules = threshold_hub(m, k)
    t = tpm_from_rules(rules, n=n).copy()
    t[:, 1:] = (1 - q10) * t[:, 1:] + q01 * (1 - t[:, 1:])
    t[:, 0] = (1 - p10) * t[:, 0] + p01 * (1 - t[:, 0])
    net = pyphi.Network(t, cm=cm_from_rules(rules, n=n), node_labels=tuple(f"n{i}" for i in range(n)))
    st = (1,) * n if state == "on" else (0,) * n
    return pyphi.Subsystem(net, st, tuple(range(n)))


def hub_cut(n, e):
    c = np.zeros((n, n), dtype=int)
    for j in range(1, e + 1):
        c[0, j] = 1
    return c


def people_cut(n, s, full=True):
    c = np.zeros((n, n), dtype=int)
    for j in range(1, s + 1):
        if full:
            c[j, :] = 1
            c[j, j] = 0
        else:
            c[j, 0] = 1
    return c


def mixed_cut(n, e, s, full=True):
    return hub_cut(n, e) + people_cut(n, s, full=full)


def value_of_cut(sub, st, mat, side):
    n = sub.size
    part = GeneralSetPartition(
        tuple(range(n)), mat, set_partition=[(i,) for i in range(n)], node_labels=sub.node_labels
    )
    d = Direction.CAUSE if side == "cause" else Direction.EFFECT
    return float(new_big_phi.integration_value(d, sub, part, st).phi)


def cache_path(cell):
    m, k, state, p10, p01, q10, q01 = cell
    return CACHE / f"m{m}_k{k}_{state}_p{p10}_{p01}_q{q10}_{q01}.json"


def run_one(cell):
    path = cache_path(cell)
    if path.exists():
        return json.loads(path.read_text())
    m, k, state, p10, p01, q10, q01 = cell
    n = m + 1
    e, s = laws.E, laws.S
    sub = build(m, k, p10, p01, q10, q01, state)
    sia = new_big_phi.sia(sub)
    st = sia.system_state
    rec = dict(
        m=m, k=k, state=state, p10=p10, p01=p01, q10=q10, q01=q01,
        known=int(laws.known_cause_regime(k, m, state)),
        system=float(sia.phi),
        hub_eff=value_of_cut(sub, st, hub_cut(n, e), "effect"),
        people_eff=value_of_cut(sub, st, people_cut(n, s, True), "effect"),
        mixed_eff=value_of_cut(sub, st, mixed_cut(n, e, s, True), "effect"),
        hub_eff_pred=laws.predict_hub_effect(m, p10, p01, q10, q01, e, state),
        people_eff_pred=laws.predict_people_effect(m, p10, p01, q10, q01, s, state),
        mixed_eff_pred=laws.predict_mixed_effect(m, p10, p01, q10, q01, e, s, state),
    )
    CACHE.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(rec))
    return rec


def score(rows):
    sc, miss = {}, {}

    def rec(h, ok, lab):
        sc.setdefault(h, [0, 0])
        sc[h][1] += 1
        sc[h][0] += int(bool(ok))
        if not ok:
            miss.setdefault(h, []).append(lab)

    for r in rows:
        lab = (
            f"p10={r['p10']} p01={r['p01']} q10={r['q10']} q01={r['q01']} "
            f"m={r['m']} k={r['k']} {r['state']}"
        )
        rec(
            "H1_add",
            abs(r["mixed_eff"] - (r["hub_eff"] + r["people_eff"])) <= BARS["h1_add"],
            lab,
        )
        if r["known"]:
            rec("C1_hub", abs(r["hub_eff"] - r["hub_eff_pred"]) <= BARS["c1_pieces"], lab)
            rec("C1_people", abs(r["people_eff"] - r["people_eff_pred"]) <= BARS["c1_pieces"], lab)
            rec("C2_formula", abs(r["mixed_eff"] - r["mixed_eff_pred"]) <= BARS["c2_formula"], lab)
    return {h: dict(ok=v[0], of=v[1]) for h, v in sorted(sc.items())}, miss


def fmt(rec):
    return (
        f"p10={rec['p10']} p01={rec['p01']} q10={rec['q10']} q01={rec['q01']} "
        f"m={rec['m']} k={rec['k']} {rec['state']} known={int(rec['known'])} "
        f"sys={rec['system']:.6f} "
        f"hub={rec['hub_eff']:.6f} people={rec['people_eff']:.6f} "
        f"mixed={rec['mixed_eff']:.6f} sum={rec['hub_eff']+rec['people_eff']:.6f}"
    )


def quick():
    for cell in (
        (4, 4, "on", 0.18, 0.18, 0.12, 0.12),
        (4, 3, "on", 0.18, 0.18, 0.12, 0.12),
        (4, 3, "off", 0.10, 0.23, 0.09, 0.28),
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
