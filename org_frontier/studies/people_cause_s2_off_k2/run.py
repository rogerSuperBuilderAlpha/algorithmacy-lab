"""PyPhi against the quota-2 all-off two-person people-cause predictions in laws.py (hypotheses.md, predictions.json: committed before this ran).

Run from the repo root: python org_frontier/studies/people_cause_s2_off_k2/run.py [--quick] [--write] [--jobs N]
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
from org_frontier.studies.people_cause_s2_off_k2 import laws  # noqa: E402
from org_frontier.studies.threshold_hub_laws.run import threshold_hub  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
HERE = Path(__file__).parent
PRED = json.loads((HERE / "predictions.json").read_text())
BARS = PRED["bars"]
CACHE = Path(os.environ.get("PEOPLE_CAUSE_S2_OFF_K2_CACHE", "/tmp/people-cause-s2-off-k2-cache"))


def build(m, k, p10, p01, q10, q01):
    n = m + 1
    rules = threshold_hub(m, k)
    t = tpm_from_rules(rules, n=n).copy()
    t[:, 1:] = (1 - q10) * t[:, 1:] + q01 * (1 - t[:, 1:])
    t[:, 0] = (1 - p10) * t[:, 0] + p01 * (1 - t[:, 0])
    net = pyphi.Network(t, cm=cm_from_rules(rules, n=n), node_labels=tuple(f"n{i}" for i in range(n)))
    st = (0,) * n
    return pyphi.Subsystem(net, st, tuple(range(n)))


def people_cut(n, s):
    c = np.zeros((n, n), dtype=int)
    for j in range(1, s + 1):
        c[j, :] = 1
        c[j, j] = 0
    return c


def value_of_cut(sub, st, mat):
    n = sub.size
    part = GeneralSetPartition(
        tuple(range(n)), mat, set_partition=[(i,) for i in range(n)], node_labels=sub.node_labels
    )
    return float(new_big_phi.integration_value(Direction.CAUSE, sub, part, st).phi)


def cache_path(cell):
    m, k, p10, p01, q10, q01 = cell
    return CACHE / f"m{m}_k{k}_off_p{p10}_{p01}_q{q10}_{q01}.json"


def run_one(cell):
    path = cache_path(cell)
    if path.exists():
        return json.loads(path.read_text())
    m, k, p10, p01, q10, q01 = cell
    n = m + 1
    s = laws.S
    sub = build(m, k, p10, p01, q10, q01)
    sia = new_big_phi.sia(sub)
    st = sia.system_state
    rec = dict(
        m=m, k=k, state="off", p10=p10, p01=p01, q10=q10, q01=q01,
        system=float(sia.phi),
        people_cau=value_of_cut(sub, st, people_cut(n, s)),
        people_cau_pred=laws.predict(m, k, p10, p01, q10, q01, s),
        people_cau_old=laws.predict_old(m, k, p10, p01, q10, q01, s),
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

    for p10, p01, q10, q01 in laws.SETTINGS:
        for m in laws.MS:
            lab = f"p10={p10} p01={p01} q10={q10} q01={q01} m={m} k=2 off formula"
            rec(
                "C1_formula",
                abs(laws.predict_s1_flip(m, p10, p01, q10, q01) - laws.predict_s1(m, p10, p01, q10, q01))
                <= BARS["c1_formula"],
                lab,
            )
    for r in rows:
        lab = (
            f"p10={r['p10']} p01={r['p01']} q10={r['q10']} q01={r['q01']} "
            f"m={r['m']} k={r['k']} off"
        )
        rec("H1_match", abs(r["people_cau"] - r["people_cau_pred"]) <= BARS["h1_match"], lab)
        rec("H2_old_miss", abs(r["people_cau"] - r["people_cau_old"]) > BARS["h2_old_miss"], lab)
    return {h: dict(ok=v[0], of=v[1]) for h, v in sorted(sc.items())}, miss


def fmt(rec):
    return (
        f"p10={rec['p10']} p01={rec['p01']} q10={rec['q10']} q01={rec['q01']} "
        f"m={rec['m']} k={rec['k']} off "
        f"sys={rec['system']:.6f} cau={rec['people_cau']:.6f} "
        f"pred={rec['people_cau_pred']:.6f} old={rec['people_cau_old']:.6f}"
    )


def quick():
    for cell in (
        (4, 2, 0.13, 0.13, 0.10, 0.10),
        (5, 2, 0.13, 0.13, 0.10, 0.10),
        (4, 2, 0.10, 0.26, 0.07, 0.29),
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
    rows.sort(key=lambda r: (r["p10"], r["p01"], r["q10"], r["q01"], r["m"], r["k"]))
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
