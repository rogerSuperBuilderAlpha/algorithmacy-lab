"""Does rule R (a party pivotal at all-0 or at all-1) predict binding for count profiles at 3 and 6 parties? See hypotheses.md.

Run from the repo root: python org_frontier/studies/rule_r_beyond_five/run.py [--quick] [--write] [--jobs N]
"""
import argparse, json, os, sys, time, warnings
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).parent))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")
warnings.filterwarnings("ignore")

import pyphi  # noqa: E402

import common  # noqa: E402
from org_frontier.classifier.classifier import cm_from_rules, tpm_from_rules  # noqa: E402
from org_frontier.tie_aware.numbering import tie_table  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
HERE = Path(__file__).parent


def rules_of(p):
    n = len(p) - 1
    return [lambda x: x[n]] * n + [lambda x: int(p[sum(x[:n])])]


def table_job(p):
    t0 = time.time()
    t = tie_table(tpm_from_rules(rules_of(p)), cm_from_rules(rules_of(p)))
    phis_low = max(min(st["ties"], key=lambda x: x[0])[2] for st in t)
    return dict(profile=p, n=len(p) - 1, phi_default=phis_low, phi_tie_max=max(x[2] for st in t for x in st["ties"]),
                effect_ties=any(len({x[1] for x in st["ties"]}) > 1 for st in t),
                tied_states=sum(1 for st in t if len({x[0] for x in st["ties"]}) > 1), seconds=time.time() - t0)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=6)
    a = ap.parse_args()
    three, six = common.profiles(3), common.sample_six()
    print(f"three-party profiles {len(three)}; six-party sample {len(six)} "
          f"(R-fail {sum(not common.rule_r_binds(p) for p in six)}, R-pass {sum(common.rule_r_binds(p) for p in six)})")
    if a.quick:
        return
    t0 = time.time()
    with Pool(a.jobs) as pool:
        out = pool.map(table_job, six + three, chunksize=1)
    res = dict(tables=out, seed=common.SEED, seconds=time.time() - t0)
    if a.write:
        (HERE / "results" / "results.json").write_text(json.dumps(res, indent=1))
    print(f"total {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
