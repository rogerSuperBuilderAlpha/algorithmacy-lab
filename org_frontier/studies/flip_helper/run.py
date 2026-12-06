"""Check the value-flip helper against direct PyPhi runs (see hypotheses.md).

Run from the repo root: python org_frontier/studies/flip_helper/run.py [--quick] [--write] [--jobs N]
"""
import argparse, itertools, json, os, sys, time, warnings
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "org_frontier" / "studies" / "flag_beyond_family"))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")
warnings.filterwarnings("ignore")

import pyphi  # noqa: E402

import run as FB  # noqa: E402  (flag_beyond_family/run.py: same networks, same seeds)
from org_frontier.classifier.classifier import cm_from_rules, tpm_from_rules  # noqa: E402
from org_frontier.tie_aware import classify_rules_ties  # noqa: E402
from org_frontier.tie_aware.numbering import (complement_rules, default_phi_under, numbering_flag,  # noqa: E402
                                              relabel_rules, tie_table)

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
HERE = Path(__file__).parent


def nets():
    return [n for n in FB.build() if n["kind"] != "relay"]


def table_job(k):
    rules = nets()[k]["rules"]
    n = len(rules)
    table = tie_table(tpm_from_rules(rules), cm_from_rules(rules))
    perms = list(itertools.permutations(range(n)))
    rec = dict(k=k, kind=nets()[k]["kind"], n=n, effect_ties=False)
    try:
        rec["noflip"] = [default_phi_under(table, p, n) for p in perms]
        rec["flip"] = [default_phi_under(table, p, n, flip=True) for p in perms]
        rec["flag_noflip"] = numbering_flag(table, perms, n)
        rec["flag_with_flips"] = numbering_flag(table, perms, n, with_flips=True)
    except ValueError:
        rec["effect_ties"] = True
    return rec


def direct_job(a):
    k, pi = a
    rules = nets()[k]["rules"]
    perms = list(itertools.permutations(range(len(rules))))
    return dict(k=k, perm=pi, phi_default=classify_rules_ties(complement_rules(relabel_rules(rules, perms[pi]))).phi_default)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    ns = nets()
    kinds = [n["kind"] for n in ns]
    checks = sum(len(list(itertools.permutations(range(len(n["rules"]))))) for n in ns)
    print(f"networks {len(ns)} (forms {kinds.count('form')}, rand3 {kinds.count('rand3')}, rand4 {kinds.count('rand4')}); direct checks {checks}")
    if a.quick:
        return
    t0 = time.time()
    with Pool(a.jobs) as pool:
        tables = pool.map(table_job, range(len(ns)), chunksize=1)
        t_tab = time.time() - t0
        print(f"tables done in {t_tab:.0f} s", flush=True)
        jobs = [(k, pi) for k, n in enumerate(ns) for pi in range(len(list(itertools.permutations(range(len(n["rules"]))))))]
        t1 = time.time()
        directs = pool.map(direct_job, jobs, chunksize=4)
        t_dir = time.time() - t1
    out = dict(tables=tables, directs=directs, t_tables=t_tab, t_direct=t_dir)
    if a.write:
        (HERE / "results" / "results.json").write_text(json.dumps(out))
    print(f"total {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
