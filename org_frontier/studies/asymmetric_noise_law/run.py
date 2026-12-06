"""PyPhi against the asymmetric-noise closed form in laws.py (hypotheses.md, predictions.json: committed before this ran).

Run from the repo root: python org_frontier/studies/asymmetric_noise_law/run.py [--quick] [--write] [--jobs N]
"""
import argparse
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from org_frontier.classifier.classifier import cm_from_rules, tpm_from_rules  # noqa: E402
from org_frontier.studies.asymmetric_noise_law import laws  # noqa: E402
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


def family_of(cut, m):
    """Named family of a cut matrix string of length (m+1)^2, or None."""
    if not cut:
        return None
    n = m + 1
    hub_to_ppl = sum(int(cut[j]) for j in range(1, n))  # row 0, cols 1..m
    ppl_to_hub = sum(int(cut[i * n]) for i in range(1, n))  # rows 1..m, col 0
    if hub_to_ppl == m and ppl_to_hub == 0:
        return "hub->people"
    if ppl_to_hub == m and hub_to_ppl == 0:
        return "people->hub"
    return f"other(h={hub_to_ppl},p={ppl_to_hub})"


def run_one(cell):
    m, k, state, p10, p01, q10, q01 = cell
    sub = build(m, k, p10, p01, q10, q01, state)
    sia = new_big_phi.sia(sub)
    part = getattr(sia, "partition", None)
    cut = None
    if part is not None and hasattr(part, "cut_matrix"):
        cut = "".join(str(int(v)) for v in part.cut_matrix(m + 1).ravel())
    cau = getattr(getattr(sia, "cause", None), "phi", None)
    eff = getattr(getattr(sia, "effect", None), "phi", None)
    return dict(
        m=m, k=k, state=state, p10=p10, p01=p01, q10=q10, q01=q01,
        phi=float(sia.phi),
        cause=None if cau is None else float(cau),
        effect=None if eff is None else float(eff),
        cut=cut,
        family=family_of(cut, m),
    )


def pred_for(r):
    m, k, state = r["m"], r["k"], r["state"]
    p10, p01, q10, q01 = r["p10"], r["p01"], r["q10"], r["q01"]
    if k == m and state == "on":
        return laws.predict_km_on(m, p10, p01, q10, q01)
    if k == 1 and state == "off":
        return laws.predict_k1_off(m, p10, p01, q10, q01)
    return None


def score(rows):
    sc, miss = {}, {}

    def rec(h, ok, lab):
        sc.setdefault(h, [0, 0])
        sc[h][1] += 1
        sc[h][0] += int(bool(ok))
        if not ok:
            miss.setdefault(h, []).append(lab)

    for r in rows:
        lab = f"m={r['m']} k={r['k']} {r['state']} p10={r['p10']} p01={r['p01']} q10={r['q10']} q01={r['q01']}"
        pr = pred_for(r)
        sym = laws.is_symmetric(r["p10"], r["p01"], r["q10"], r["q01"])
        if pr is not None and r["k"] == r["m"] and r["state"] == "on" and sym:
            old = laws.old_symmetric(r["m"], r["p10"], r["q10"])
            rec("C1_old_law", abs(r["phi"] - old) <= 1e-6, lab + f" phi={r['phi']:.9f} old={old:.9f}")
            rec("C2_new_equals_old", abs(pr["phi"] - old) <= 1e-6 and abs(r["phi"] - pr["phi"]) <= 1e-6,
                lab + f" new={pr['phi']:.9f} old={old:.9f} phi={r['phi']:.9f}")
        if pr is not None and r["k"] == r["m"] and r["state"] == "on":
            rec("H1_phi", abs(r["phi"] - pr["phi"]) <= BARS["phi_tol"], lab + f" phi={r['phi']:.9f} pred={pr['phi']:.9f}")
            rec("H1_family", r["family"] == pr["family"], lab + f" fam={r['family']} pred={pr['family']} cut={r['cut']}")
        if pr is not None and r["k"] == 1 and r["state"] == "off":
            rec("H2_phi", abs(r["phi"] - pr["phi"]) <= BARS["phi_tol"], lab + f" phi={r['phi']:.9f} pred={pr['phi']:.9f}")
            rec("H2_family", r["family"] == pr["family"], lab + f" fam={r['family']} pred={pr['family']} cut={r['cut']}")
        if pr is not None:
            L = min(pr["hub_family"], pr["people_family"]) / (pr["P"] * min(1.0, 1.0 / pr["D"]))
            rec("H3_binding",
                r["cause"] is not None and r["effect"] is not None
                and abs(r["cause"] - (pr["P"] / pr["D"]) * L) <= 1e-6
                and abs(r["effect"] - pr["P"] * L) <= 1e-6
                and ((pr["binding"] == "cause" and r["cause"] <= r["effect"] + 1e-12)
                     or (pr["binding"] == "effect" and r["effect"] <= r["cause"] + 1e-12)),
                lab + f" bind={pr['binding']} D={pr['D']:.6f} cause={r['cause']} effect={r['effect']} cpred={(pr['P']/pr['D'])*L:.9f} epred={pr['P']*L:.9f}")
        if pr is None:
            rec("H4_zero", abs(r["phi"]) <= BARS["zero_tol"], lab + f" phi={r['phi']}")
    return {h: dict(ok=v[0], of=v[1]) for h, v in sorted(sc.items())}, miss


def quick():
    for cell in (
        (3, 3, "on", 0.11, 0.11, 0.13, 0.13),
        (3, 3, "on", 0.07, 0.24, 0.08, 0.25),
        (3, 2, "on", 0.07, 0.24, 0.08, 0.25),
    ):
        rec = run_one(cell)
        m, k, state, p10, p01, q10, q01 = cell
        if k == m and state == "on":
            pr = laws.predict_km_on(m, p10, p01, q10, q01)
        elif k == 1 and state == "off":
            pr = laws.predict_k1_off(m, p10, p01, q10, q01)
        else:
            pr = dict(phi=0.0, family="zero")
        print(
            f"p10={p10} p01={p01} q10={q10} q01={q01} m={m} k={k} {state} "
            f"phi={rec['phi']:.6f} law={pr['phi']:.6f} fam={rec['family']}"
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
