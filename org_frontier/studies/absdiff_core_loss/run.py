"""Where the |W − C| triad loses its full core, on a grid from r = 0.2 to 0.4.

Reuses the triad and both noise shapes of org_frontier/studies/ternary_ordinal_noise.
Exact IIT 4.0 on the multivalued overlay third_party/pyphi_iit4_mv. Run from the repo root:
  python org_frontier/studies/absdiff_core_loss/run.py [--quick] [--write]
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

RATES = (0.20, 0.22, 0.24, 0.26, 0.28, 0.30, 0.32, 0.34, 0.36, 0.38, 0.40)
SHAPES = ("uniform", "ordinal")
EPS = 1e-9
CONTROLS = {
    ("uniform", 0.20): (0.5032419030262137, True),
    ("uniform", 0.40): (0.16959938131098998, False),
    ("ordinal", 0.20): (0.6800000000000003, True),
    ("ordinal", 0.40): (0.2758676526833655, False),
}
CACHE = Path("/workspace/gaps-notes/stream-f/absdiff_cache")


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
    rates = (0.20, 0.22, 0.40) if args.quick else RATES
    try:
        CACHE.mkdir(parents=True, exist_ok=True)
        cache_ok = True
    except OSError:
        cache_ok = False  # CI has no /workspace; compute without the lab-box cache
    rows = []
    for r in rates:
        for shape in SHAPES:
            cache_path = CACHE / f"triad_absdiff_r{r:.2f}_{shape}.json" if cache_ok else None
            if cache_path is not None and cache_path.exists():
                x = json.loads(cache_path.read_text())
            else:
                x = read("triad", "absdiff", 3, r, shape)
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
    print(f"C1 r=0.20/0.40 controls (0.503242/0.169599, 0.680000/0.275868): {'PASS' if ok else 'FAIL'}")
    if not ok:
        raise SystemExit("controls failed")
    if args.quick:
        return
    r_u = last_full(rows, "uniform")
    r_o = last_full(rows, "ordinal")
    by = {(x["shape"], x["r"]): x for x in rows}
    scores = {
        "H1": r_u is not None,
        "H2": r_o is not None,
        "H3": (r_u is not None and r_o is not None and r_o >= r_u),
        "H4": all(x["whole_phi"] > EPS for x in rows),
        "H5": all(
            by[(shape, RATES[i])]["whole_phi"] > by[(shape, RATES[i + 1])]["whole_phi"] + EPS
            for shape in SHAPES
            for i in range(len(RATES) - 1)
        ),
        "H6": all(by[("ordinal", r)]["whole_phi"] > by[("uniform", r)]["whole_phi"] + EPS for r in RATES),
    }
    print(f"r_u={r_u} r_o={r_o}")
    for h, v in scores.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    print(f"elapsed {time.time() - t0:.0f} s")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), eps=EPS, rates=list(RATES),
            r_u=r_u, r_o=r_o,
            hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in scores.items()},
            rows=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
