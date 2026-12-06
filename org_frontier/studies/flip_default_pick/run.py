"""Does reversing the order of tied states explain the default differences between a count profile and its flip?

Run from the repo root: python org_frontier/studies/flip_default_pick/run.py [--quick] [--write] [--jobs N]
"""
import argparse, json, os, random, sys, time, warnings
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")
warnings.filterwarnings("ignore")

import pyphi  # noqa: E402

from org_frontier.classifier.classifier import cm_from_rules, tpm_from_rules  # noqa: E402
from org_frontier.tie_aware.numbering import tie_table  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
HERE = Path(__file__).parent
STUDIES = HERE.parent
N = 5
SEED = 4001


def flip(p):
    return "".join("1" if c == "0" else "0" for c in p)[::-1]


def rows():
    return {r["profile"]: r for r in json.loads((STUDIES / "five_party_ties" / "results" / "results.json").read_text())["rows"]
            if r["group"] == "symmetric"}


def chosen():
    r = rows()
    diff = sorted(p for p in r if abs(r[p]["phi"] - r[flip(p)]["phi"]) > 1e-6)
    same = sorted(p for p in r if abs(r[p]["phi"] - r[flip(p)]["phi"]) <= 1e-6)
    return diff, random.Random(SEED).sample(same, 8)


def rules_of(profile):
    def s_rule(x):
        return int(profile[sum(x[:N])])
    return [lambda x: x[N]] * N + [s_rule]


def table_job(p):
    rules = rules_of(p)
    t = tie_table(tpm_from_rules(rules), cm_from_rules(rules))
    low = high = 0.0
    eff = False
    for st in t:
        if len({x[1] for x in st["ties"]}) > 1:
            eff = True
        low = max(low, min(st["ties"], key=lambda x: x[0])[2])
        high = max(high, max(st["ties"], key=lambda x: x[0])[2])
    return dict(profile=p, low=low, high=high, effect_ties=eff, tied_states=sum(1 for st in t if len({x[0] for x in st["ties"]}) > 1))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=5)
    a = ap.parse_args()
    diff, ctrl = chosen()
    print(f"differing profiles {len(diff)}; controls {len(ctrl)}")
    if a.quick:
        return
    t0 = time.time()
    with Pool(a.jobs) as pool:
        out = pool.map(table_job, diff + ctrl, chunksize=1)
    res = dict(tables=out, differing=diff, controls=ctrl, seed=SEED, seconds=time.time() - t0)
    if a.write:
        (HERE / "results" / "results.json").write_text(json.dumps(res, indent=1))
    print(f"total {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
