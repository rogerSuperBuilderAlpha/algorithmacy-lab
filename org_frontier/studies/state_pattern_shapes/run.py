"""Per-state verdict patterns over the 24 renamings, on the symmetric binder classes of lockstep_four_parties (see hypotheses.md).
Chunked: each class's tie table is cached in $SPS_CACHE (default /workspace/gaps-notes/sps_cache); a restart resumes.

Run from the repo root: python org_frontier/studies/state_pattern_shapes/run.py [--quick] [--write] [--jobs N] [--budget SECONDS]
"""
import argparse, itertools, json, os, sys, time, warnings
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "org_frontier" / "studies" / "lockstep_four_parties"))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")
warnings.filterwarnings("ignore")

import pyphi  # noqa: E402

import run as L4  # noqa: E402  (lockstep_four_parties/run.py)
from org_frontier.classifier.classifier import PHI_EPS, cm_from_rules, tpm_from_rules  # noqa: E402
from org_frontier.tie_aware.numbering import tie_table  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
HERE = Path(__file__).parent
STUDIES = HERE.parent
CACHE = Path(os.environ.get("SPS_CACHE", "/workspace/gaps-notes/sps_cache"))


def targets():
    rows = json.loads((STUDIES / "lockstep_four_parties" / "results" / "results.json").read_text())["rows"]
    anat = {c["rep"] for c in json.loads((STUDIES / "numbering_anatomy" / "results" / "results.json").read_text())["classes"]}
    return sorted(r["rep"] for r in rows if r["phi_some"] > PHI_EPS and r["rep"] not in anat)


def job(rep):
    f = CACHE / f"{rep}.json"
    if f.exists():
        return json.loads(f.read_text())
    t0 = time.time()
    rules = L4.rules_of(L4.to_bits(rep))
    table = tie_table(tpm_from_rules(rules), cm_from_rules(rules))
    rec = dict(rep=rep, effect_ties=any(len({t[1] for t in st["ties"]}) > 1 for st in table),
               states=[dict(state=st["state"], ties=st["ties"]) for st in table], seconds=time.time() - t0)
    CACHE.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(rec))
    return rec


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--budget", type=int, default=900)
    a = ap.parse_args()
    reps = targets()
    todo = [r for r in reps if not (CACHE / f"{r}.json").exists()]
    print(f"classes in scope {len(reps)}; cached {len(reps) - len(todo)}; to do {len(todo)}")
    if a.quick:
        return
    t0 = time.time()
    with Pool(a.jobs) as pool:
        for i in range(0, len(todo), 8):
            if time.time() - t0 > a.budget:
                break
            pool.map(job, todo[i:i + 8])
    done = [r for r in reps if (CACHE / f"{r}.json").exists()]
    print(f"cached {len(done)} of {len(reps)} after {time.time() - t0:.0f} s")
    if a.write and len(done) == len(reps):
        recs = [json.loads((CACHE / f"{r}.json").read_text()) for r in reps]
        (HERE / "results" / "results.json").write_text(json.dumps(dict(classes=recs, seconds_sum=sum(r["seconds"] for r in recs))))
        print("results.json written")


if __name__ == "__main__":
    main()
