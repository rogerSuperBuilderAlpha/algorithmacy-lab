"""A 0.05-step grid from r = 0.40 to 1.00 for whether the min triad loses its full core.

Reuses the triad and both noise shapes of org_frontier/studies/ternary_ordinal_noise.
Exact IIT 4.0 on the multivalued overlay third_party/pyphi_iit4_mv. Run from the repo root:
  python org_frontier/studies/min_triad_core_loss/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md.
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

RATES = tuple(round(0.40 + i * 0.05, 2) for i in range(13))
SHAPES = ("uniform", "ordinal")
EPS = 1e-9
CONTROLS = {
    ("uniform", 0.40): (0.610557772719564, True),
    ("ordinal", 0.40): (0.8423460010384651, True),
}
CACHE = Path("/workspace/gaps-notes/stream-f/min_cache")


def flags(rows, shape):
    return [x["full_core"] for x in rows if x["shape"] == shape]


def at_most_one_transition(rows, shape):
    f = flags(rows, shape)
    if all(f) or not any(f):
        return True
    i = f.index(False)
    return all(f[:i]) and not any(f[i:])


def last_full(rows, shape):
    held = [x["r"] for x in rows if x["shape"] == shape and x["full_core"]]
    lost = [x["r"] for x in rows if x["shape"] == shape and not x["full_core"]]
    if not held or not lost:
        return None
    return max(held) if max(held) < min(lost) else None


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    t0 = time.time()
    rates = (0.40, 0.75, 0.95, 1.00) if args.quick else RATES
    try:
        CACHE.mkdir(parents=True, exist_ok=True)
        cache_ok = True
    except OSError:
        cache_ok = False
    rows = []
    for r in rates:
        for shape in SHAPES:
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
    ok = True
    for (shape, r), (whole, full) in CONTROLS.items():
        if r not in rates:
            continue
        x = next(y for y in rows if y["shape"] == shape and abs(y["r"] - r) < 1e-12)
        if abs(x["whole_phi"] - whole) >= 1e-6 or bool(x["full_core"]) != full:
            ok = False
    print(f"C1 r=0.40 controls (0.610558/0.842346): {'PASS' if ok else 'FAIL'}")
    if not ok:
        raise SystemExit("controls failed")
    if args.quick:
        return
    r_u = last_full(rows, "uniform")
    r_o = last_full(rows, "ordinal")
    by = {(x["shape"], x["r"]): x for x in rows}
    scores = {
        "H1": at_most_one_transition(rows, "uniform") and at_most_one_transition(rows, "ordinal"),
        "H2": (not flags(rows, "uniform")[-1]) and (not flags(rows, "ordinal")[-1]),
        "H3": all(x["whole_phi"] > EPS for x in rows),
        "H4": all(
            by[(shape, RATES[i])]["whole_phi"] > by[(shape, RATES[i + 1])]["whole_phi"] + EPS
            for shape in SHAPES
            for i in range(len(RATES) - 1)
        ),
        "H5": all(by[("ordinal", r)]["whole_phi"] > by[("uniform", r)]["whole_phi"] + EPS for r in RATES),
    }
    print(f"r_u={r_u} r_o={r_o}")
    for h, v in scores.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    print(f"elapsed {time.time() - t0:.0f} s")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        slim = [{k: v for k, v in x.items() if k != "per_state"} for x in rows]
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), eps=EPS, rates=list(RATES),
            r_u=r_u, r_o=r_o,
            hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in scores.items()},
            rows=slim), indent=1) + "\n")


if __name__ == "__main__":
    main()
