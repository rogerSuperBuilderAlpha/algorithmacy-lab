"""Does a change of the strongest state explain where the swap law fails? (see hypotheses.md, fixed before this script)

Run from the repo root:
  python org_frontier/studies/swap_state_switch/run.py --quick   # CI subset, ~10 s
  python org_frontier/studies/swap_state_switch/run.py --write   # full run
"""
import argparse
import json
import os
import sys
from importlib.metadata import version
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.classifier.classifier import PHI_EPS  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, gate_c1, labels_for  # noqa: E402
from org_frontier.studies.dummy_party_noise.run import noisy_tpm  # noqa: E402

HERE = Path(__file__).parent
HYPOTHESES_COMMIT = "3d4c403cef7f77aa93b72c4fa701ffde8832f6bc"
REL = 1e-9
RULES = {"OR3": 3, "OR4": 4, "OR5": 5, "AND3": 3, "AND4": 4}
SCAN = {"OR3": [round(0.25 + 0.025 * i, 3) for i in range(10)], "OR4": [round(0.25 + 0.025 * i, 3) for i in range(10)],
        "OR5": [round(0.25 + 0.025 * i, 3) for i in range(5)]}
ETAS = (0.025, 0.10, 0.20)
EPSS = (0.30, 0.375, 0.425, 0.475)
PRED_XHI = {"OR3": 0.400, "OR4": 0.325, "OR5": 0.275}


def weights_quota(name):
    n = RULES[name]
    return (1,) * n, (1 if name.startswith("OR") else n)


def states_phi(case):
    """Whole-group Φ in every reachable state for one (rule, eta, eps)."""
    name, eta, eps = case
    w, q = weights_quota(name)
    n = len(w)
    tpm = noisy_tpm(w, q, eta, eps)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    out = {}
    for index in reachable_states(tpm, n + 1):
        st = tuple((index >> i) & 1 for i in range(n + 1))
        out["".join(map(str, st))] = float(new_big_phi.sia(pyphi.Subsystem(net, st, tuple(range(n + 1)))).phi)
    quiet = ("0" if name.startswith("OR") else "1") * (n + 1)
    best_state = max(out, key=lambda s: out[s])
    best = out[best_state]
    quiet_is_best = quiet in out and out[quiet] >= best - REL * abs(best)
    return dict(form=name, n=n, eta=eta, eps=eps, whole_phi=best, strongest=best_state, quiet=quiet,
                quiet_phi=out.get(quiet), quiet_is_strongest=quiet_is_best, states={k: v for k, v in sorted(out.items())})


def close(a, b):
    return abs(a - b) <= REL * max(abs(b), 1e-12)


def flip(s):
    return "".join("1" if c == "0" else "0" for c in s)


def build_cases():
    cases = set()
    for name, xs in SCAN.items():
        cases |= {(name, x, 0.0) for x in xs}
    for name in ("OR3", "OR4"):
        cases |= {(name, e, p) for e in ETAS for p in EPSS}
    cases |= {("OR5", 0.10, p) for p in (0.25, 0.30, 0.35)}
    cases |= {(name, 0.10, p) for name in ("AND3", "AND4") for p in EPSS}
    return sorted(cases, key=lambda c: (-RULES[c[0]], c))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:
        cases = [("OR3", 0.35, 0.0), ("OR3", 0.45, 0.0)]
        with Pool(2) as pool:
            rows = pool.map(states_phi, cases, chunksize=1)
        for r in rows:
            print(f"{r['form']} eta={r['eta']} eps={r['eps']} strongest={r['strongest']} whole={r['whole_phi']:.6f}")
        return
    cases = build_cases()
    with Pool(min(len(cases), os.cpu_count() or 1)) as pool:
        rows = pool.map(states_phi, cases, chunksize=1)
    R = {(r["form"], r["eta"], r["eps"]): r for r in rows}
    # H1: switch point per rule, and the "no return" part
    h1, h1b = {}, {}
    for name, xs in SCAN.items():
        flags = [(x, R[(name, x, 0.0)]["quiet_is_strongest"], R[(name, x, 0.0)]["strongest"]) for x in xs]
        non_quiet = [x for x, q, _ in flags if not q]
        xhi = non_quiet[0] if non_quiet else None
        n = RULES[name]
        target = "0" + "1" * n
        ok_b = xhi is not None and all((not q) and s == target for x, q, s in flags if x >= xhi) and \
            all(q for x, q, _ in flags if x < xhi)
        h1[name] = dict(measured_x_hi=xhi, predicted_x_hi=PRED_XHI[name], exact=(xhi is not None and abs(xhi - PRED_XHI[name]) < 1e-9),
                        steps_off=(None if xhi is None else round((xhi - PRED_XHI[name]) / 0.025)))
        h1b[name] = ok_b
    # H2, H3, H4: pairs B and C
    law_rows = []
    for (name, eta, eps), r in sorted(R.items()):
        if name.startswith("AND") or eps == 0.0:
            continue
        n = RULES[name]
        pred = (1 - eta) ** n * R[(name, eps, 0.0)]["whole_phi"] if (name, eps, 0.0) in R else None
        if pred is None:
            continue
        hit = close(r["whole_phi"], pred)
        xhi = h1[name]["measured_x_hi"]
        law_rows.append(dict(form=name, n=n, eta=eta, eps=eps, whole=r["whole_phi"], law=pred, hit=hit,
                             predicted_hit_by_rule=(xhi is None or eps < xhi), strongest=r["strongest"],
                             quiet_is_strongest=r["quiet_is_strongest"], ratio=r["whole_phi"] / pred,
                             at_least_law=r["whole_phi"] >= pred * (1 - REL)))
    h2 = all(x["hit"] == x["predicted_hit_by_rule"] for x in law_rows)
    h3 = all(x["quiet_is_strongest"] for x in law_rows)
    h4 = all(x["at_least_law"] for x in law_rows) and all(x["ratio"] > 4 for x in law_rows if not x["hit"])
    # H5: mirror
    mirror = []
    for name in ("AND3", "AND4"):
        orn = "OR" + name[3:]
        for eps in EPSS:
            a, b = R[(name, 0.10, eps)], R[(orn, 0.10, eps)]
            mirror.append(dict(form=name, eps=eps, and_whole=a["whole_phi"], or_whole=b["whole_phi"],
                               equal=close(a["whole_phi"], b["whole_phi"]), and_state=a["strongest"], or_state=b["strongest"],
                               state_flipped=(a["strongest"] == flip(b["strongest"]))))
    h5 = all(m["equal"] and m["state_flipped"] for m in mirror)
    for name, v in h1.items():
        print(f"H1 {name} x_hi measured {v['measured_x_hi']} predicted {v['predicted_x_hi']} {'exact' if v['exact'] else 'MISS'} "
              f"(steps off {v['steps_off']}); H1b no-return {'ok' if h1b[name] else 'FAILS'}")
    for x in law_rows:
        print(f"law {x['form']} eta={x['eta']} eps={x['eps']} whole={x['whole']:.9f} law={x['law']:.9f} ratio={x['ratio']:.3f} "
              f"{'hit' if x['hit'] else 'miss'} by-rule={'hit' if x['predicted_hit_by_rule'] else 'miss'} strongest={x['strongest']}")
    for m in mirror:
        print(f"mirror {m['form']} eps={m['eps']} and={m['and_whole']:.9f} or={m['or_whole']:.9f} equal={m['equal']} state_flipped={m['state_flipped']}")
    hits = {n: sum(1 for x in law_rows if x['form'] == n and x['hit']) for n in ("OR3", "OR4", "OR5")}
    tot = {n: sum(1 for x in law_rows if x['form'] == n) for n in ("OR3", "OR4", "OR5")}
    print("hits", hits, "of", tot)
    scores = {"H1": all(v["exact"] for v in h1.values()), "H1b": all(h1b.values()), "H2": h2, "H3": h3, "H4": h4, "H5": h5}
    print({k: ("SUPPORTED" if v else "REFUTED") for k, v in scores.items()})
    if args.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(dict(
            pyphi=version("pyphi"), phi_eps=PHI_EPS, rel_tol=REL, hypotheses_commit=HYPOTHESES_COMMIT,
            scores={k: ("SUPPORTED" if v else "REFUTED") for k, v in scores.items()}, h1=h1, h1b=h1b,
            law_rows=law_rows, mirror=mirror, cases=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
