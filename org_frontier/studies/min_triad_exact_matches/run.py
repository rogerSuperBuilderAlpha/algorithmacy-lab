"""Recompute four min-triad cells to test whether two published equal scores are exact identities.

Reuses the triad and both noise shapes of org_frontier/studies/ternary_ordinal_noise.
Exact IIT 4.0 on the multivalued overlay third_party/pyphi_iit4_mv. Run from the repo root:
  python org_frontier/studies/min_triad_exact_matches/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md. --quick is the whole study (the four cells).
"""
import argparse
import json
import os
import sys
import time
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
for p in (ROOT / "third_party", ROOT):
    sys.path.insert(0, str(p))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

from org_frontier.studies.ternary_ordinal_noise.run import read, show  # noqa: E402

CELLS = (
    ("uniform", 0.40),
    ("ordinal", 0.75),
    ("uniform", 0.50),
    ("uniform", 1.00),
)
EPS_CTRL = 1e-6
EPS_ID = 1e-12
CONTROLS = {
    ("uniform", 0.40): (0.610558, True),
    ("ordinal", 0.75): (0.610558, True),
    ("uniform", 0.50): (0.292481, True),
    ("uniform", 1.00): (0.292481, True),
}
CACHE = Path("/workspace/gaps-notes/stream-f/exact_matches_cache")


def core_set(x):
    return frozenset(frozenset(c["core"]) for c in x["peak_cores"].values())


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    t0 = time.time()
    try:
        CACHE.mkdir(parents=True, exist_ok=True)
        cache_ok = True
    except OSError:
        cache_ok = False
    rows = []
    for shape, r in CELLS:
        cache_path = CACHE / f"triad_min_r{r:.2f}_{shape}.json" if cache_ok else None
        if cache_path is not None and cache_path.exists():
            x = json.loads(cache_path.read_text())
        else:
            x = read("triad", "min", 3, r, shape)
            if cache_path is not None:
                cache_path.write_text(json.dumps(x, indent=1) + "\n")
        rows.append(x)
        show(x)
        sys.stdout.flush()
    by = {(x["shape"], round(x["r"], 2)): x for x in rows}
    ok = True
    for (shape, r), (whole, full) in CONTROLS.items():
        x = by[(shape, r)]
        if abs(x["whole_phi"] - whole) >= EPS_CTRL or bool(x["full_core"]) != full:
            ok = False
    print(f"C1 four published cells (0.610558/0.292481): {'PASS' if ok else 'FAIL'}")
    if not ok:
        raise SystemExit("controls failed")
    u40, o75 = by[("uniform", 0.40)], by[("ordinal", 0.75)]
    u50, u100 = by[("uniform", 0.50)], by[("uniform", 1.00)]
    scores = {
        "H1": abs(u40["whole_phi"] - o75["whole_phi"]) < EPS_ID,
        "H2": abs(u50["whole_phi"] - u100["whole_phi"]) < EPS_ID,
        "H3": bool(u40["full_core"]) and bool(o75["full_core"]) and bool(u50["full_core"]) and bool(u100["full_core"]),
        "H4": core_set(u40) == core_set(o75) and core_set(u50) == core_set(u100),
    }
    print(f"diff_H1={abs(u40['whole_phi'] - o75['whole_phi']):.3e}")
    print(f"diff_H2={abs(u50['whole_phi'] - u100['whole_phi']):.3e}")
    for h, v in scores.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    print(f"elapsed {time.time() - t0:.0f} s")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        slim = [{k: v for k, v in x.items() if k != "per_state"} for x in rows]
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"),
            eps_ctrl=EPS_CTRL,
            eps_id=EPS_ID,
            cells=[{"shape": s, "r": r} for s, r in CELLS],
            diff_H1=abs(u40["whole_phi"] - o75["whole_phi"]),
            diff_H2=abs(u50["whole_phi"] - u100["whole_phi"]),
            hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in scores.items()},
            rows=slim,
        ), indent=1) + "\n")


if __name__ == "__main__":
    main()
