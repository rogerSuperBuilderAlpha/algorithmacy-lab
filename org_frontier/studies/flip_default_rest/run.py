"""Run the 38 count profiles not covered by flip_default_pick (see hypotheses.md).

Run from the repo root: python org_frontier/studies/flip_default_rest/run.py [--quick] [--write] [--jobs N]
"""
import argparse, json, os, sys, time
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "org_frontier" / "studies" / "flip_default_pick"))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import run as FP  # noqa: E402  (flip_default_pick/run.py)

HERE = Path(__file__).parent
STUDIES = HERE.parent


def remaining():
    done = {t["profile"] for t in json.loads((STUDIES / "flip_default_pick" / "results" / "results.json").read_text())["tables"]}
    return sorted(p for p in FP.rows() if p not in done)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    rest = remaining()
    print(f"remaining profiles {len(rest)}")
    if a.quick:
        return
    t0 = time.time()
    with Pool(a.jobs) as pool:
        out = pool.map(FP.table_job, rest, chunksize=1)
    res = dict(tables=out, profiles=rest, seconds=time.time() - t0)
    if a.write:
        (HERE / "results" / "results.json").write_text(json.dumps(res, indent=1))
    print(f"total {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
