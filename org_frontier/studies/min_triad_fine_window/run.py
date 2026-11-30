"""A 0.01-step grid of the two edges where the min triad loses its full core and gets it back.

Reuses the triad and both noise shapes of org_frontier/studies/ternary_ordinal_noise.
Exact IIT 4.0 on the multivalued overlay third_party/pyphi_iit4_mv. Run from the repo root:
  python org_frontier/studies/min_triad_fine_window/run.py [--quick] [--write]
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

LOSS = tuple(round(0.70 + i * 0.01, 2) for i in range(6))
BACK = tuple(round(0.95 + i * 0.01, 2) for i in range(6))
RATES = LOSS + BACK
SHAPES = ("uniform", "ordinal")
EPS = 1e-9
CONTROLS = {
    ("uniform", 0.70): (0.0172453853333925, True),
    ("uniform", 0.75): (0.047791406655650355, False),
    ("uniform", 0.95): (0.2305715660739174, False),
    ("uniform", 1.00): (0.2924812503605781, True),
    ("ordinal", 0.70): (0.401207189671547, True),
    ("ordinal", 0.75): (0.610557772719564, True),
    ("ordinal", 0.95): (0.28858249028922534, True),
    ("ordinal", 1.00): (0.2719275595385311, True),
}
CACHE = Path("/workspace/gaps-notes/stream-f/min_fine_cache")


def last_full(rows, shape, rates):
    held = [x["r"] for x in rows if x["shape"] == shape and x["r"] in rates and x["full_core"]]
    lost = [x["r"] for x in rows if x["shape"] == shape and x["r"] in rates and not x["full_core"]]
    if not held or not lost:
        return None
    return max(held) if max(held) < min(lost) else None


def first_full(rows, shape, rates):
    held = [x["r"] for x in rows if x["shape"] == shape and x["r"] in rates and x["full_core"]]
    lost = [x["r"] for x in rows if x["shape"] == shape and x["r"] in rates and not x["full_core"]]
    if not held or not lost:
        return None
    return min(held) if max(lost) < min(held) else None


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    t0 = time.time()
    rates = (0.70, 0.72, 0.73, 0.75, 0.95, 0.99, 1.00) if args.quick else RATES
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
    print(f"C1 r=0.70/0.75/0.95/1.00 controls: {'PASS' if ok else 'FAIL'}")
    if not ok:
        raise SystemExit("controls failed")
    if args.quick:
        return
    r_loss = last_full(rows, "uniform", LOSS)
    r_back = first_full(rows, "uniform", BACK)
    scores = {
        "H1": r_loss is not None and 0.70 - 1e-12 <= r_loss < 0.75,
        "H2": r_back is not None and 0.95 + 1e-12 < r_back <= 1.00 + 1e-12,
        "H3": all(x["full_core"] for x in rows if x["shape"] == "ordinal"),
        "H4": all(x["whole_phi"] > EPS for x in rows),
    }
    print(f"r_loss={r_loss} r_back={r_back}")
    for h, v in scores.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    print(f"elapsed {time.time() - t0:.0f} s")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        slim = [{k: v for k, v in x.items() if k != "per_state"} for x in rows]
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), eps=EPS, rates=list(RATES),
            r_loss=r_loss, r_back=r_back,
            hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in scores.items()},
            rows=slim), indent=1) + "\n")


if __name__ == "__main__":
    main()
