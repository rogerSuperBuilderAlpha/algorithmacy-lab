"""three_party_weight_sweep: every three-party weighted rule (weights 1-3) at five noise levels.

python -m org_frontier.studies.three_party_weight_sweep.run            # print (CI)
python -m org_frontier.studies.three_party_weight_sweep.run --write    # also save results/results.json
Hypotheses fixed in hypotheses.md (commit e4db77bf) before this file existed.
"""

import argparse
import json
from itertools import product
from pathlib import Path

from org_frontier.studies.three_party_weight_sweep.census import canon, census, line, truth

ETAS = (0.05, 0.1, 0.2, 0.3, 0.4)
NAMES = {((1, 1, 1), 1): "OR", ((1, 1, 1), 2): "majority", ((1, 1, 1), 3): "AND",
         ((2, 1, 1), 2): "P1|P2P3", ((2, 1, 1), 3): "P1&(P2|P3)", ((2, 2, 1), 2): "P1|P2",
         ((2, 2, 1), 4): "P1&P2", ((3, 1, 1), 3): "P1 alone"}
PRIOR = {("OR", 0.1): 1.854569, ("OR", 0.2): 1.041518, ("AND", 0.1): 1.854569, ("AND", 0.2): 1.041518,
         ("majority", 0.1): 0.026981, ("majority", 0.2): 0.036624, ("P1|P2P3", 0.1): 0.017672,
         ("P1|P2P3", 0.2): 0.023836, ("P1&(P2|P3)", 0.1): 0.017672, ("P1&(P2|P3)", 0.2): 0.023836}


def classes():
    seen = {}
    for w in product((1, 2, 3), repeat=3):
        if list(w) != sorted(w, reverse=True):
            continue
        for q in range(1, sum(w) + 1):
            if 0 < sum(truth(w, q)) < 8:
                seen.setdefault(canon(w, q), []).append((w, q))
    return seen


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    cl = classes()
    print(f"pairs={sum(len(v) for v in cl.values())} rules={len(cl)}", flush=True)
    for v in cl.values():
        print(f"   {NAMES[v[0]]}: {len(v)} pairs", flush=True)
    rows, c1, c2 = [], True, True
    for eta in ETAS:
        for v in cl.values():
            w, q = v[0]
            r = census(w, q, eta)
            r["rule"] = NAMES[(w, q)]
            rows.append(r)
            c1 &= r["c1"]
            if (r["rule"], eta) in PRIOR:
                c2 &= abs(r["phi_s"] - PRIOR[(r["rule"], eta)]) < 5e-7
            print(f"{r['rule']:>10} " + line(r), flush=True)
    print(f"C1 reported partition recomputes to reported phi: {'PASS' if c1 else 'FAIL'}")
    print(f"C2 earlier values at eta 0.1 and 0.2: {'PASS' if c2 else 'FAIL'}")
    if not (c1 and c2):
        raise SystemExit("CONTROL FAILED")
    R = {(r["rule"], r["eta"]): r for r in rows}
    p = lambda n, e: R[(n, e)]["phi_s"]  # noqa: E731
    h = {
        "H1": all(abs(R[(n, e)]["ratio"] - 3) <= 1e-6 and R[(n, e)]["near_size"] == 7
                  for n in ("OR", "AND") for e in ETAS),
        "H2": all(abs(R[(n, e)]["ratio"] - 1) <= 1e-6 for n in ("majority", "P1|P2P3", "P1&(P2|P3)") for e in ETAS),
        "H3": all(R[("majority", e)]["near_size"] == 3 for e in ETAS) and all(
            R[(n, e)]["near_size"] == 2 and None not in R[(n, e)]["near_single_parties"] and sorted(R[(n, e)]["near_single_parties"]) == [2, 3]
            for n in ("P1|P2P3", "P1&(P2|P3)") for e in ETAS),
        "H4": all(abs(p(n, e)) <= 1e-9 for n in ("P1|P2", "P1&P2", "P1 alone") for e in ETAS),
        "H5": all(abs(p(x, e) - p(y, e)) <= 1e-9 for x, y in (("OR", "AND"), ("P1|P2P3", "P1&(P2|P3)"),
                                                              ("P1|P2", "P1&P2")) for e in ETAS),
    }
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(
            dict(hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()}, rows=rows), indent=2) + "\n")


if __name__ == "__main__":
    main()
