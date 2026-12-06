"""PyPhi against the mixed-cut predictions in laws.py (hypotheses.md, predictions.json: committed before this ran).

Run from the repo root: python org_frontier/studies/asymmetric_both_families_cut/run.py [--quick] [--write] [--jobs N]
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
from org_frontier.studies.asymmetric_both_families_cut import laws  # noqa: E402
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


def key(e, s):
    return f"e{e}s{s}"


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
    for e, s in laws.pairs_for(m):
        k0 = key(e, s)
        rec[f"{k0}_eff"] = value_of_cut(sub, st, mixed_cut(n, e, s, True), "effect")
        rec[f"{k0}_cau"] = value_of_cut(sub, st, mixed_cut(n, e, s, True), "cause")
        rec[f"{k0}_eff_hub"] = value_of_cut(sub, st, mixed_cut(n, e, s, False), "effect")
        rec[f"{k0}_cau_hub"] = value_of_cut(sub, st, mixed_cut(n, e, s, False), "cause")
        rec[f"{k0}_eff_pred"] = laws.predict_effect(m, p10, p01, q10, q01, e, s, state)
        rec[f"{k0}_cau_pred"] = laws.predict_cause(m, p10, p01, q10, q01, e, s, state)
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
        for e, s in laws.pairs_for(m):
            new_e = laws.predict_effect(m, p, p, q, q, e, s, "on")
            new_c = laws.predict_cause(m, p, p, q, q, e, s, "on")
            old_e = laws.old_linklaw(m, p, q, e, s, "effect")
            old_c = laws.old_linklaw(m, p, q, e, s, "cause")
            rec("C1_linklaw_effect", abs(new_e - old_e) <= BARS["c1_linklaw"], f"m={m} e={e} s={s} p={p} q={q} new={new_e} old={old_e}")
            rec("C1_linklaw_cause", abs(new_c - old_c) <= BARS["c1_linklaw"], f"m={m} e={e} s={s} p={p} q={q} new={new_c} old={old_c}")

    for r in rows:
        lab = (
            f"p10={r['p10']} p01={r['p01']} q10={r['q10']} q01={r['q01']} "
            f"m={r['m']} k={r['k']} {r['state']}"
        )
        rec("C2_system_phi", abs(r["system"] - r["sys_pred"]) <= BARS["c2_system_phi"], lab + f" sys={r['system']} pred={r['sys_pred']}")
        for e, s in laws.pairs_for(r["m"]):
            k0 = key(e, s)
            bar_e = BARS["h1_effect"] if (e, s) == (1, 1) else BARS["h3_other_pairs"]
            bar_c = BARS["h2_cause"] if (e, s) == (1, 1) else BARS["h3_other_pairs"]
            if r["state"] == "off":
                bar_e = bar_c = BARS["h4_off_twin"]
                h_e, h_c = (f"H4_{k0}_eff", f"H4_{k0}_cau")
            elif (e, s) == (1, 1):
                h_e, h_c = ("H1_e1s1_eff", "H2_e1s1_cau")
            else:
                h_e, h_c = (f"H3_{k0}_eff", f"H3_{k0}_cau")
            rec(h_e, abs(r[f"{k0}_eff"] - r[f"{k0}_eff_pred"]) <= bar_e, lab + f" eff={r[f'{k0}_eff']} pred={r[f'{k0}_eff_pred']}")
            rec(h_c, abs(r[f"{k0}_cau"] - r[f"{k0}_cau_pred"]) <= bar_c, lab + f" cau={r[f'{k0}_cau']} pred={r[f'{k0}_cau_pred']}")
            rec(
                "H5_hub_only_eff",
                abs(r[f"{k0}_eff"] - r[f"{k0}_eff_hub"]) <= BARS["h5_hub_only"],
                lab + f" {k0} full={r[f'{k0}_eff']} hub={r[f'{k0}_eff_hub']}",
            )
            rec(
                "H5_hub_only_cau",
                abs(r[f"{k0}_cau"] - r[f"{k0}_cau_hub"]) <= BARS["h5_hub_only"],
                lab + f" {k0} full={r[f'{k0}_cau']} hub={r[f'{k0}_cau_hub']}",
            )
    return {h: dict(ok=v[0], of=v[1]) for h, v in sorted(sc.items())}, miss


def fmt(rec):
    m, k, state = rec["m"], rec["k"], rec["state"]
    extra = ""
    if m >= 3:
        extra = (
            f" e2s1eff={rec['e2s1_eff']:.6f} pred={rec['e2s1_eff_pred']:.6f}"
            f" e1s2eff={rec['e1s2_eff']:.6f} pred={rec['e1s2_eff_pred']:.6f}"
        )
    return (
        f"p10={rec['p10']} p01={rec['p01']} q10={rec['q10']} q01={rec['q01']} "
        f"m={m} k={k} {state} "
        f"sys={rec['system']:.6f} law={rec['sys_pred']:.6f} "
        f"e1s1eff={rec['e1s1_eff']:.6f} pred={rec['e1s1_eff_pred']:.6f} "
        f"e1s1cau={rec['e1s1_cau']:.6f} pred={rec['e1s1_cau_pred']:.6f}{extra}"
    )


def quick():
    for cell in (
        (4, 4, "on", 0.12, 0.12, 0.17, 0.17),
        (4, 4, "on", 0.07, 0.25, 0.08, 0.29),
        (4, 1, "off", 0.07, 0.25, 0.08, 0.29),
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
