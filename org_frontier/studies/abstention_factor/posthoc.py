"""Post-hoc look at abstention results (found AFTER the run; not pre-registered).

Run from the repo root: python org_frontier/studies/abstention_factor/posthoc.py [--write]
Reads results/results.json only; no PyPhi. Counts points with ratio exactly 1 and points equal to 1/(1 + a^n),
and tabulates which state (parties' values) attains the whole-group maximum.
"""
import argparse
import json
from pathlib import Path

HERE = Path(__file__).parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    d = json.load(open(HERE / "results" / "results.json"))
    rows = []
    for r in d["detail"]:
        parties = r["argmax_state"][1:]
        kind = "all yes" if all(parties) else ("all no" if not any(parties) else "mixed")
        rows.append(dict(form=r["form"], a=r["a"], ratio=r["ratio"], argmax_parties=kind,
                         is_one=abs(r["ratio"] - 1) <= 1e-9,
                         is_factor_prime=abs(r["ratio"] - r["factor_prime"]) <= 1e-9))
    n_one = sum(r["is_one"] for r in rows)
    n_fp = sum(r["is_factor_prime"] for r in rows)
    n_allyes_one = sum(r["is_one"] for r in rows if r["argmax_parties"] == "all yes")
    n_allyes = sum(r["argmax_parties"] == "all yes" for r in rows)
    n_allno_fp = sum(r["is_factor_prime"] for r in rows if r["argmax_parties"] == "all no")
    n_allno = sum(r["argmax_parties"] == "all no" for r in rows)
    print(f"points {len(rows)}: ratio = 1 at {n_one}; ratio = 1/(1+a^n) at {n_fp}")
    print(f"max at parties all yes: {n_allyes}, of which ratio = 1: {n_allyes_one}")
    print(f"max at parties all no: {n_allno}, of which ratio = 1/(1+a^n): {n_allno_fp}")
    for r in rows:
        if not r["is_one"]:
            print(f"  not 1: {r['form']} a={r['a']} ratio={r['ratio']:.6f} max at {r['argmax_parties']}")
    if args.write:
        (HERE / "results" / "posthoc.json").write_text(json.dumps(dict(
            n=len(rows), n_ratio_one=n_one, n_factor_prime=n_fp, n_allyes=n_allyes, n_allyes_ratio_one=n_allyes_one,
            n_allno=n_allno, n_allno_factor_prime=n_allno_fp, rows=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
