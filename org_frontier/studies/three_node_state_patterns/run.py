"""Per-state patterns of the verdict over renamings, 3-node networks (see hypotheses.md).

Run from the repo root: python org_frontier/studies/three_node_state_patterns/run.py [--quick] [--write] [--jobs N]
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
from org_frontier.tie_aware.numbering import move_state, tie_table  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
HERE = Path(__file__).parent
EPS = 1e-9
PERMS = list(itertools.permutations(range(3)))
N = 1000
SEEDS = dict(A=6101, B=6102)


def nets(seed):
    rng = random.Random(seed)
    return [FB.random_rules(3, rng) for _ in range(N)]


def state_vectors(table):
    """For each state with more than one tied cause state: its pattern over the 6 renamings."""
    out = []
    for st in table:
        if len({t[0] for t in st["ties"]}) < 2:
            continue
        v = []
        for p in PERMS:
            pick = min(st["ties"], key=lambda t: move_state(t[0], p, 3))
            v.append(bool(pick[2] > EPS))
        out.append(dict(state=st["state"], v=v))
    return out


def job(a):
    seed_key, k = a
    rules = nets(SEEDS[seed_key])[k]
    table = tie_table(tpm_from_rules(rules), cm_from_rules(rules))
    rec = dict(seed=seed_key, k=k, effect_ties=False)
    try:
        rec["states"] = state_vectors(table)
        # all states (also untied): verdict is OR over states of the pick's phi
        rec["verdict"] = [any(min(st["ties"], key=lambda t: move_state(t[0], p, 3))[2] > EPS for st in table) for p in PERMS]
        rec["effect_ties"] = any(len({t[1] for t in st["ties"]}) > 1 for st in table)
    except ValueError:
        rec["effect_ties"] = True
    return rec


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    odd = json.loads((HERE.parent / "odd_counts_three_nodes" / "results" / "results.json").read_text())["records"]
    sens_a = [r["k"] for r in odd if not r["effect_ties"] and 0 < sum(x > EPS for x in r["phi"]) < 6]
    jobs = [("A", k) for k in sens_a] + [("B", k) for k in range(N)]
    print(f"A sensitive networks {len(sens_a)}; B networks {N}; jobs {len(jobs)}")
    if a.quick:
        return
    t0 = time.time()
    with Pool(a.jobs) as pool:
        recs = pool.map(job, jobs, chunksize=10)
    if a.write:
        (HERE / "results" / "results.json").write_text(json.dumps(dict(records=recs, seconds=time.time() - t0)))
    print(f"total {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
