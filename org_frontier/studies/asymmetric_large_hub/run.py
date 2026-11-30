"""PyPhi against the m=6 named-cut predictions in laws.py (hypotheses.md, predictions.json: committed before this ran).

Run from the repo root: python org_frontier/studies/asymmetric_large_hub/run.py [--quick] [--write] [--jobs N]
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
from org_frontier.studies.asymmetric_large_hub import laws  # noqa: E402
from org_frontier.studies.threshold_hub_laws.run import threshold_hub  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
HERE = Path(__file__).parent
PRED = json.loads((HERE / "predictions.json").read_text())
BARS = PRED["bars"]
CACHE = Path(os.environ.get("LARGE_HUB_CACHE", "/tmp/asymmetric-large-hub-cache"))


def build(m, k, p10, p01, q10, q01, state):
    n = m + 1
    rules = threshold_hub(m, k)
    t = tpm_from_rules(rules, n=n).copy()
    t[:, 1:] = (1 - q10) * t[:, 1:] + q01 * (1 - t[:, 1:])
    t[:, 0] = (1 - p10) * t[:, 0] + p01 * (1 - t[:, 0])
    net = pyphi.Network(t, cm=cm_from_rules(rules, n=n), node_labels=tuple(f"n{i}" for i in range(n)))
    st = (1,) * n if state == "on" else (0,) * n
    return pyphi.Subsystem(net, st, tuple(range(n)))


def people_out_cut(n, s, full=True):
    c = np.zeros((n, n), dtype=int)
    for j in range(1, s + 1):
        if full:
            c[j, :] = 1
            c[j, j] = 0
        else:
            c[j, 0] = 1
    return c


def hub_out_cut(n, e):
    c = np.zeros((n, n), dtype=int)
    for j in range(1, e + 1):
        c[0, j] = 1
    return c


def mixed_cut(n, e, s, full=True):
    c = np.zeros((n, n), dtype=int)
    for j in range(1, e + 1):
        c[0, j] = 1
    for j in range(1, s + 1):
        if full:
            c[j, :] = 1
            c[j, j] = 0
        else:
            c[j, 0] = 1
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
        system=float(sia.phi),
        sys_pred=laws.system_phi(m, p10, p01, q10, q01, state),
    )
    for s in (1, 2):
        rec[f"s{s}_eff"] = value_of_cut(sub, st, people_out_cut(n, s, True), "effect")
        rec[f"s{s}_cau"] = value_of_cut(sub, st, people_out_cut(n, s, True), "cause")
        rec[f"s{s}_eff_hub"] = value_of_cut(sub, st, people_out_cut(n, s, False), "effect")
        rec[f"s{s}_cau_hub"] = value_of_cut(sub, st, people_out_cut(n, s, False), "cause")
        rec[f"s{s}_eff_pred"] = laws.people_effect(m, p10, p01, q10, q01, s, state)
        rec[f"s{s}_cau_pred"] = laws.people_cause(m, p10, p01, q10, q01, s, state)
    for e in (1, 2):
        rec[f"e{e}_eff"] = value_of_cut(sub, st, hub_out_cut(n, e), "effect")
        rec[f"e{e}_cau"] = value_of_cut(sub, st, hub_out_cut(n, e), "cause")
        rec[f"e{e}_eff_pred"] = laws.hub_effect(m, p10, p01, q10, q01, e, state)
        rec[f"e{e}_cau_pred"] = laws.hub_cause(m, p10, p01, q10, q01, e, state)
    rec["e1s1_eff"] = value_of_cut(sub, st, mixed_cut(n, 1, 1, True), "effect")
    rec["e1s1_cau"] = value_of_cut(sub, st, mixed_cut(n, 1, 1, True), "cause")
    rec["e1s1_eff_hub"] = value_of_cut(sub, st, mixed_cut(n, 1, 1, False), "effect")
    rec["e1s1_cau_hub"] = value_of_cut(sub, st, mixed_cut(n, 1, 1, False), "cause")
    rec["e1s1_eff_pred"] = laws.mixed_effect(m, p10, p01, q10, q01, 1, 1, state)
    rec["e1s1_cau_pred"] = laws.mixed_cause(m, p10, p01, q10, q01, 1, 1, state)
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

    seen = set()
    for r in rows:
        if not laws.is_symmetric(r["p10"], r["p01"], r["q10"], r["q01"]):
            continue
        keym = (r["m"], r["p10"], r["q10"])
        if keym in seen:
            continue
        seen.add(keym)
        p, q, m = r["p10"], r["q10"], r["m"]
        rec("C1_system", abs(laws.system_phi(m, p, p, q, q, "on") - laws.system_phi(m, p, p, q, q, "off")) <= BARS["c1_linklaw"], f"m={m} p={p} q={q}")
        for s in (1, 2):
            rec(
                "C1_people_effect",
                abs(laws.people_effect(m, p, p, q, q, s, "on") - laws.old_linklaw(m, p, q, 0, s, "effect")) <= BARS["c1_linklaw"],
                f"m={m} s={s} p={p} q={q}",
            )
            rec(
                "C1_people_cause",
                abs(laws.people_cause(m, p, p, q, q, s, "on") - laws.old_linklaw(m, p, q, 0, s, "cause")) <= BARS["c1_linklaw"],
                f"m={m} s={s} p={p} q={q}",
            )
        for e in (1, 2):
            rec(
                "C1_hub_effect",
                abs(laws.hub_effect(m, p, p, q, q, e, "on") - laws.old_linklaw(m, p, q, e, 0, "effect")) <= BARS["c1_linklaw"],
                f"m={m} e={e} p={p} q={q}",
            )
            rec(
                "C1_hub_cause",
                abs(laws.hub_cause(m, p, p, q, q, e, "on") - laws.old_linklaw(m, p, q, e, 0, "cause")) <= BARS["c1_linklaw"],
                f"m={m} e={e} p={p} q={q}",
            )
        rec(
            "C1_mixed_effect",
            abs(laws.mixed_effect(m, p, p, q, q, 1, 1, "on") - laws.old_linklaw(m, p, q, 1, 1, "effect")) <= BARS["c1_linklaw"],
            f"m={m} p={p} q={q}",
        )
        rec(
            "C1_mixed_cause",
            abs(laws.mixed_cause(m, p, p, q, q, 1, 1, "on") - laws.old_linklaw(m, p, q, 1, 1, "cause")) <= BARS["c1_linklaw"],
            f"m={m} p={p} q={q}",
        )

    for r in rows:
        lab = (
            f"p10={r['p10']} p01={r['p01']} q10={r['q10']} q01={r['q01']} "
            f"m={r['m']} k={r['k']} {r['state']}"
        )
        rec("C2_system_phi", abs(r["system"] - r["sys_pred"]) <= BARS["c2_system_phi"], lab + f" sys={r['system']} pred={r['sys_pred']}")
        for s in (1, 2):
            rec(f"H1_s{s}_eff", abs(r[f"s{s}_eff"] - r[f"s{s}_eff_pred"]) <= BARS["h1_people"], lab)
            rec(f"H1_s{s}_cau", abs(r[f"s{s}_cau"] - r[f"s{s}_cau_pred"]) <= BARS["h1_people"], lab)
        for e in (1, 2):
            rec(f"H2_e{e}_eff", abs(r[f"e{e}_eff"] - r[f"e{e}_eff_pred"]) <= BARS["h2_hub"], lab)
            rec(f"H2_e{e}_cau", abs(r[f"e{e}_cau"] - r[f"e{e}_cau_pred"]) <= BARS["h2_hub"], lab)
        rec("H2_double_eff", abs(r["e2_eff"] - 2 * r["e1_eff"]) <= BARS["h2_double"], lab)
        rec("H2_double_cau", abs(r["e2_cau"] - 2 * r["e1_cau"]) <= BARS["h2_double"], lab)
        rec("H3_e1s1_eff", abs(r["e1s1_eff"] - r["e1s1_eff_pred"]) <= BARS["h3_mixed"], lab)
        rec("H3_e1s1_cau", abs(r["e1s1_cau"] - r["e1s1_cau_pred"]) <= BARS["h3_mixed"], lab)
        for name in ("s1", "s2", "e1s1"):
            rec("H4_people_cells_eff", r[f"{name}_eff"] - r[f"{name}_eff_hub"] == BARS["h4_people_cells"], lab + f" {name}")
            rec("H4_people_cells_cau", r[f"{name}_cau"] - r[f"{name}_cau_hub"] == BARS["h4_people_cells"], lab + f" {name}")
    return {h: dict(ok=v[0], of=v[1]) for h, v in sorted(sc.items())}, miss


def fmt(rec):
    return (
        f"p10={rec['p10']} p01={rec['p01']} q10={rec['q10']} q01={rec['q01']} "
        f"m={rec['m']} k={rec['k']} {rec['state']} "
        f"sys={rec['system']:.6f} law={rec['sys_pred']:.6f} "
        f"s1eff={rec['s1_eff']:.6f} pred={rec['s1_eff_pred']:.6f} "
        f"e1eff={rec['e1_eff']:.6f} pred={rec['e1_eff_pred']:.6f} "
        f"e1s1eff={rec['e1s1_eff']:.6f} pred={rec['e1s1_eff_pred']:.6f}"
    )


def quick():
    print(fmt(run_one((6, 6, "on", 0.11, 0.11, 0.15, 0.15))))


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
