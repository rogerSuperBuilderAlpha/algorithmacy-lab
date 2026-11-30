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


CACHE = Path(os.environ.get("RR_CACHE", "/workspace/gaps-notes/rr_cache"))


def cached(p):
    f = CACHE / f"{p}.json"
    return json.loads(f.read_text()) if f.exists() else None


def cache_job(p):
    r = table_job(p)
    CACHE.mkdir(parents=True, exist_ok=True)
    (CACHE / f"{p}.json").write_text(json.dumps(r))
    return r


def order(three, six):
    """Three-party first (fast), then six-party interleaving R-fail and R-pass."""
    f = [p for p in six if not common.rule_r_binds(p)]
    b = [p for p in six if common.rule_r_binds(p)]
    return three + [x for pair in zip(f, b) for x in pair]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true", help="write results/results.json once every profile is cached")
    ap.add_argument("--jobs", type=int, default=6)
    ap.add_argument("--budget", type=int, default=1000, help="seconds: stop dispatching new tables after this; finished tables are cached "
                    "in $RR_CACHE (default /workspace/gaps-notes/rr_cache) and a restart resumes")
    a = ap.parse_args()
    three, six = common.profiles(3), common.sample_six()
    todo_all = order(three, six)
    todo = [p for p in todo_all if cached(p) is None]
    print(f"three-party profiles {len(three)}; six-party sample {len(six)} "
          f"(R-fail {sum(not common.rule_r_binds(p) for p in six)}, R-pass {sum(common.rule_r_binds(p) for p in six)}); cached {len(todo_all) - len(todo)}, to do {len(todo)}")
    if a.quick:
        return
    t0 = time.time()
    if todo:
        with Pool(a.jobs) as pool:
            pending = []
            queue = list(todo)
            while queue or pending:
                pending = [r for r in pending if not r.ready()]
                while queue and len(pending) < a.jobs and time.time() - t0 < a.budget:
                    pending.append(pool.apply_async(cache_job, (queue.pop(0),)))
                if time.time() - t0 >= a.budget:
                    queue = []
                time.sleep(2)
    done = [cached(p) for p in todo_all]
    print(f"cached {sum(d is not None for d in done)} of {len(todo_all)} after {time.time() - t0:.0f} s")
    if a.write and all(d is not None for d in done):
        secs = sum(d["seconds"] for d in done)
        res = dict(tables=done, seed=common.SEED, seconds=secs, note="seconds = sum of per-table seconds across chunks (wall time differs)")
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(res, indent=1))
        print("results.json written")


if __name__ == "__main__":
    main()
