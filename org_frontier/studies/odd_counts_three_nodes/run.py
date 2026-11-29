"""Test the pair/top reading of odd binding counts at 3 nodes (see hypotheses.md). Chunked: finished networks are cached in $OC_CACHE
(default /workspace/gaps-notes/oc_cache) and a restart resumes.

Run from the repo root: python org_frontier/studies/odd_counts_three_nodes/run.py [--quick] [--write] [--jobs N] [--budget SECONDS]
"""
import argparse, itertools, json, os, random, sys, time, warnings
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "org_frontier" / "studies" / "flag_beyond_family"))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")
warnings.filterwarnings("ignore")

import pyphi  # noqa: E402

import run as FB  # noqa: E402  (flag_beyond_family/run.py: random_rules)
from org_frontier.classifier.classifier import cm_from_rules, tpm_from_rules  # noqa: E402
from org_frontier.tie_aware.numbering import default_phi_under, tie_table  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
HERE = Path(__file__).parent
CACHE = Path(os.environ.get("OC_CACHE", "/workspace/gaps-notes/oc_cache"))
N, SEED = 1000, 6101
PERMS = list(itertools.permutations(range(3)))


def nets():
    rng = random.Random(SEED)
    return [FB.random_rules(3, rng) for _ in range(N)]


def job(k):
    f = CACHE / f"{k}.json"
    if f.exists():
        return json.loads(f.read_text())
    t0 = time.time()
    rules = nets()[k]
    table = tie_table(tpm_from_rules(rules), cm_from_rules(rules))
    rec = dict(k=k, effect_ties=False)
    try:
        rec["phi"] = [default_phi_under(table, p, 3) for p in PERMS]
    except ValueError:
        rec["effect_ties"] = True
    rec["seconds"] = time.time() - t0
    CACHE.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(rec))
    return rec


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    ap.add_argument("--budget", type=int, default=900)
    a = ap.parse_args()
    todo = [k for k in range(N) if not (CACHE / f"{k}.json").exists()]
    print(f"networks {N}; cached {N - len(todo)}; to do {len(todo)}")
    if a.quick:
        return
    t0 = time.time()
    with Pool(a.jobs) as pool:
        for i in range(0, len(todo), 20):
            if time.time() - t0 > a.budget:
                break
            pool.map(job, todo[i:i + 20])
    done = [k for k in range(N) if (CACHE / f"{k}.json").exists()]
    print(f"cached {len(done)} of {N} after {time.time() - t0:.0f} s")
    if a.write and len(done) == N:
        recs = [json.loads((CACHE / f"{k}.json").read_text()) for k in range(N)]
        (HERE / "results" / "results.json").write_text(json.dumps(dict(records=recs, seed=SEED, seconds_sum=sum(r["seconds"] for r in recs))))
        print("results.json written")


if __name__ == "__main__":
    main()
