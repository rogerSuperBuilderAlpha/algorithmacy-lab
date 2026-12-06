"""PyPhi against the uneven-rate cut-value predictions in laws.py (hypotheses.md, predictions.json: committed before this ran).

Run from the repo root: python org_frontier/studies/asymmetric_cut_value/run.py [--quick] [--write] [--jobs N]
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
from org_frontier.studies.asymmetric_cut_value import laws  # noqa: E402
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
    for s in ((1, 2) if m >= 3 else (1,)):
        rec[f"s{s}_full"] = effect_of_cut(sub, st, people_out_cut(n, s, True))
        rec[f"s{s}_hub"] = effect_of_cut(sub, st, people_out_cut(n, s, False))
        rec[f"s{s}_pred"] = laws.predict(m, p10, p01, q10, q01, s, state)
    return rec


def score(rows):
    sc, miss = {}, {}

    def rec(h, ok, lab):
        sc.setdefault(h, [0, 0])
        sc[h][1] += 1
        sc[h][0] += int(bool(ok))
        if not ok:
            miss.setdefault(h, []).append(lab)

    # C1 algebraic, once per even-rate (m, p, q, s)
    seen = set()
    for r in rows:
        if not laws.is_symmetric(r["p10"], r["p01"], r["q10"], r["q01"]):
            continue
        key = (r["m"], r["p10"], r["q10"])
        if key in seen:
            continue
        seen.add(key)
        p, q, m = r["p10"], r["q10"], r["m"]
        for s in ((1, 2) if m >= 3 else (1,)):
            new = laws.predict_on(m, p, p, q, q, s)
            old = laws.old_symmetric(m, p, q, s)
            rec(
                "C1_symmetric_reduction",
                abs(new - old) <= BARS["c1_symmetric_reduction"],
                f"m={m} s={s} p={p} q={q} new={new} old={old}",
            )

    for r in rows:
        lab = (
            f"p10={r['p10']} p01={r['p01']} q10={r['q10']} q01={r['q01']} "
            f"m={r['m']} k={r['k']} {r['state']}"
        )
        rec(
            "C2_system_phi",
            abs(r["system"] - r["sys_pred"]) <= BARS["c2_system_phi"],
            lab + f" sys={r['system']} pred={r['sys_pred']}",
        )
        rec(
            "H3_s1_hub",
            abs(r["s1_full"] - r["s1_hub"]) <= BARS["h3_people_cells"],
            lab + f" full={r['s1_full']} hub={r['s1_hub']}",
        )
        if r["m"] >= 3:
            rec(
                "H3_s2_hub",
                abs(r["s2_full"] - r["s2_hub"]) <= BARS["h3_people_cells"],
                lab + f" full={r['s2_full']} hub={r['s2_hub']}",
            )
        if r["state"] == "on":
            rec(
                "H1_s1",
                abs(r["s1_full"] - r["s1_pred"]) <= BARS["h1_one_person"],
                lab + f" s1={r['s1_full']} pred={r['s1_pred']}",
            )
            if r["m"] >= 3:
                rec(
                    "H2_s2",
                    abs(r["s2_full"] - r["s2_pred"]) <= BARS["h2_two_person"],
                    lab + f" s2={r['s2_full']} pred={r['s2_pred']}",
                )
        else:
            rec(
                "H4_s1",
                abs(r["s1_full"] - r["s1_pred"]) <= BARS["h4_off_twin"],
                lab + f" s1={r['s1_full']} pred={r['s1_pred']}",
            )
            if r["m"] >= 3:
                rec(
                    "H4_s2",
                    abs(r["s2_full"] - r["s2_pred"]) <= BARS["h4_off_twin"],
                    lab + f" s2={r['s2_full']} pred={r['s2_pred']}",
                )
    return {h: dict(ok=v[0], of=v[1]) for h, v in sorted(sc.items())}, miss


def fmt(rec):
    m, k, state = rec["m"], rec["k"], rec["state"]
    s2 = f" s2={rec['s2_full']:.6f} pred={rec['s2_pred']:.6f}" if m >= 3 else ""
    return (
        f"p10={rec['p10']} p01={rec['p01']} q10={rec['q10']} q01={rec['q01']} "
        f"m={m} k={k} {state} "
        f"sys={rec['system']:.6f} law={rec['sys_pred']:.6f} "
        f"s1={rec['s1_full']:.6f} pred={rec['s1_pred']:.6f}{s2}"
    )


def quick():
    for cell in (
        (4, 4, "on", 0.10, 0.10, 0.15, 0.15),
        (4, 4, "on", 0.06, 0.29, 0.07, 0.31),
        (4, 1, "off", 0.06, 0.29, 0.07, 0.31),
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
