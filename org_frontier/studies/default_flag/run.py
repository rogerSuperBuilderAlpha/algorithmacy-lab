"""Validate and apply the numbering flag (see hypotheses.md).

Run from the repo root: python org_frontier/studies/default_flag/run.py [--quick] [--write] [--jobs N]
"""
import argparse, itertools, json, os, sys, time, warnings
from importlib.metadata import version
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "org_frontier" / "studies" / "lockstep_four_parties"))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")
warnings.filterwarnings("ignore")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402

import run as L4  # noqa: E402  (lockstep_four_parties/run.py)
from org_frontier.classifier.classifier import PHI_EPS, cm_from_rules, tpm_from_rules  # noqa: E402
from org_frontier.tie_aware import classify_rules_ties  # noqa: E402
from org_frontier.tie_aware.numbering import default_phi_under, numbering_flag, tie_table  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
HERE = Path(__file__).parent
SRC = ROOT / "org_frontier" / "studies" / "lockstep_four_parties" / "results" / "results.json"
PERMS = list(itertools.permutations(range(4)))
PERMS5 = [tuple(p) + (4,) for p in PERMS]


def rows():
    return json.loads(SRC.read_text())["rows"]


def table_of(rep):
    rules = L4.rules_of(L4.to_bits(rep))
    return dict(rep=rep, table=tie_table(tpm_from_rules(rules), cm_from_rules(rules)))


def direct(job):
    rep, k = job
    bits = L4.to_bits(rep)
    pb = tuple(bits[m] for m in L4.PERM_MAP[k])
    v = classify_rules_ties(L4.rules_of(pb))
    return dict(rep=rep, perm=k, phi_default=v.phi_default)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=5)
    a = ap.parse_args()
    rs = rows()
    binders = [r["rep"] for r in rs if r["phi_some"] > PHI_EPS]
    nosym = {r["rep"] for r in rs if r["phi_some"] > PHI_EPS
             and sum(1 for pm in L4.PERM_MAP if tuple(L4.to_bits(r["rep"])[m] for m in pm) == L4.to_bits(r["rep"])) == 1}
    others = [r for r in binders if r not in nosym]
    print(f"binder classes {len(binders)}; no-symmetry {len(nosym)}; held-out pool {len(others)}")
    if a.quick:
        return
    rng = np.random.default_rng(2816)
    held = sorted(int(x) for x in rng.choice(others, size=12, replace=False))
    (HERE / "results").mkdir(exist_ok=True)

    def run_all(fn, items, path, key):
        done = {}
        if path.exists():
            for line in path.read_text().splitlines():
                r = json.loads(line)
                done[key(r)] = r
        todo = [x for x in items if x not in done]
        with Pool(a.jobs) as pool, open(path, "a") as f:
            for r in pool.imap_unordered(fn, todo, chunksize=1):
                done[key(r)] = r
                f.write(json.dumps(r) + "\n")
                f.flush()
        return [done[x] for x in items]

    t0 = time.time()
    ta = run_all(table_of, binders, HERE / "results" / "partial_a.jsonl", lambda r: r["rep"])
    part_a_seconds = round(time.time() - t0)
    tb = run_all(direct, [(r, k) for r in held for k in range(24)], HERE / "results" / "partial_b.jsonl",
                 lambda r: (r["rep"], r["perm"]))
    out = dict(pyphi_version=version("pyphi"), phi_eps=PHI_EPS, held=held, part_a_seconds=part_a_seconds,
               part_a=ta, part_b=tb)
    if a.write:
        (HERE / "results" / "results.json").write_text(json.dumps(out, separators=(",", ":")) + "\n")
        for n in ("partial_a", "partial_b"):
            (HERE / "results" / (n + ".jsonl")).unlink()
    print("done", len(ta), len(tb), "part A seconds", part_a_seconds)


if __name__ == "__main__":
    main()
