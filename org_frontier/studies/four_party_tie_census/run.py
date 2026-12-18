"""four_party_tie_census: near-tie census of every weighted threshold rule on four parties.

python -m org_frontier.studies.four_party_tie_census.run            # full run, 50 cases
python -m org_frontier.studies.four_party_tie_census.run --quick    # eta = 0.1 only (CI); same lines
python -m org_frontier.studies.four_party_tie_census.run --write    # also save results/results.json
Hypotheses fixed in hypotheses.md (commit 8e2ac0d4) before this file existed.
"""

import argparse
import json
from itertools import product
from pathlib import Path

from org_frontier.studies.four_party_tie_census.census import all_off_phi, canon, census, line, swings

N = 4
W_MAX = 6
ETAS = (0.1, 0.2)
OR4, AND4 = canon((1,) * N, 1), canon((1,) * N, N)


def classes():
    seen = {}
    for w in product(range(1, W_MAX + 1), repeat=N):
        if list(w) != sorted(w, reverse=True):
            continue
        for q in range(1, sum(w) + 1):
            if not (0 < sum(_t(w, q)) < 2 ** N):
                continue
            seen.setdefault(canon(w, q), (w, q))
    return seen


def _t(w, q):
    return [int(sum(a * b for a, b in zip(w, x)) >= q) for x in product((0, 1), repeat=len(w))]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    c2 = [all_off_phi((2, 1, 1, 1), q, 0.1) for q in (2, 3)]
    ok2 = abs(c2[0] - 0.024282548) <= 1e-9 and abs(c2[1] - 0.006615406) <= 1e-9
    print(f"C2 all-off (2,1,1,1) q2,q3 eta=0.1: {c2[0]:.9f} {c2[1]:.9f} {'PASS' if ok2 else 'FAIL'}", flush=True)
    cl = classes()
    strict = sum(1 for w, q in cl.values() if min(swings(w, q)) > 0)
    print(f"classes={len(cl)} strict={strict}", flush=True)
    rows, c1 = [], True
    for eta in ETAS[:1] if a.quick else ETAS:
        for key, (w, q) in cl.items():
            r = census(w, q, eta)
            sw = swings(w, q)
            r.update(swings=sw, strict=min(sw) > 0, kind="OR" if key == OR4 else "AND" if key == AND4 else "",
                     mirror=list(canon(w, sum(w) + 1 - q)), key=list(key))
            low = min(sw)
            weakest = sorted(i + 1 for i, s in enumerate(sw) if s == low)
            r["weakest"] = weakest
            r["h3_ok"] = (r["near_size"] == len(weakest) and None not in r["near_single_parties"]
                          and sorted(r["near_single_parties"]) == weakest)
            c1 &= r["c1"]
            rows.append(r)
            print(line(r) + f" swings={sw}", flush=True)
    print(f"C1 reported partition recomputes to reported phi: {'PASS' if c1 else 'FAIL'}", flush=True)
    if not (c1 and ok2):
        raise SystemExit("CONTROL FAILED")
    sym = [r for r in rows if r["kind"]]
    oth = [r for r in rows if r["strict"] and not r["kind"]]
    irr = [r for r in rows if not r["strict"]]
    by = {(tuple(r["key"]), r["eta"]): r["phi_s"] for r in rows}
    mir = [(r, by[(tuple(r["mirror"]), r["eta"])]) for r in rows if r["mirror"] != r["key"]]
    h = {
        "H1": all(abs(r["ratio"] - N) <= 1e-6 and r["near_size"] == 2 ** N - 1 for r in sym),
        "H2": all(abs(r["ratio"] - 1) <= 1e-6 for r in oth),
        "H3": all(r["h3_ok"] for r in oth),
        "H4": all(abs(r["phi_s"]) <= 1e-9 for r in irr),
        "H5": all(abs(r["phi_s"] - m) <= 1e-9 for r, m in mir),
    }
    print(f"counts: OR/AND {len(sym)}, other strict {len(oth)}, irrelevant {len(irr)}, mirror pairs {len(mir)}")
    for r in oth:
        if not r["h3_ok"] or abs(r["ratio"] - 1) > 1e-6:
            print(f"   exception: w={tuple(r['w'])} q{r['q']} eta={r['eta']:.2f} weakest={r['weakest']} "
                  f"near={r['near_size']} ratio={r['ratio']:.6f}")
    for r, m in mir:
        if abs(r["phi_s"] - m) > 1e-9:
            print(f"   mirror miss: w={tuple(r['w'])} q{r['q']} eta={r['eta']:.2f} {r['phi_s']:.9f} vs {m:.9f}")
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(
            dict(quick=a.quick, c2=c2, hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
                 rows=rows), indent=2) + "\n")


if __name__ == "__main__":
    main()
