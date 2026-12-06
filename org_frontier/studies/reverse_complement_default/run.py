"""Reverse-complement default reading on five-party count profiles (see hypotheses.md).

Run from the repo root: python org_frontier/studies/reverse_complement_default/run.py [--quick] [--write] [--jobs N]
All 62 non-constant count profiles. Hypotheses were fixed before any run of this script.
"""
import argparse, json, os, sys, time, warnings
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")
warnings.filterwarnings("ignore")

import pyphi  # noqa: E402
from org_frontier.classifier.classifier import cm_from_rules, tpm_from_rules  # noqa: E402
from org_frontier.tie_aware.numbering import default_phi_under, tie_table  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
HERE = Path(__file__).parent
STORED = ROOT / "org_frontier" / "studies" / "five_party_ties" / "results" / "results.json"
CACHE = Path(os.environ.get("RCD_CACHE", "/workspace/gaps-notes/rcd_cache"))
N = 6
IDENTITY = list(range(N))
TOL = 1e-6
PROFILES = [format(k, "06b") for k in range(1, 63)]


def from_profile(p):
    return sum(int(p[bin(x).count("1")]) << x for x in range(32))


def rules_of(p):
    m = from_profile(p)
    return [lambda x: x[5]] * 5 + [lambda x, m=m: (m >> sum(x[i] << i for i in range(5))) & 1]


def rc(p):
    return "".join(str(1 - int(p[5 - k])) for k in range(6))


def stored_defaults():
    rows = json.loads(STORED.read_text())["rows"]
    return {r["profile"]: float(r["phi"]) for r in rows if r["group"] == "symmetric"}


def job(p):
    CACHE.mkdir(parents=True, exist_ok=True)
    dest = CACHE / f"{p}.json"
    if dest.exists():
        return json.loads(dest.read_text())
    table = tie_table(tpm_from_rules(rules_of(p)), cm_from_rules(rules_of(p)))
    rec = dict(profile=p, rc=rc(p), effect_ties=False, usual=None, flipped=None)
    try:
        rec["effect_ties"] = any(len({t[1] for t in st["ties"]}) > 1 for st in table)
        if rec["effect_ties"]:
            dest.write_text(json.dumps(rec))
            return rec
        rec["usual"] = default_phi_under(table, IDENTITY, N, flip=False)
        rec["flipped"] = default_phi_under(table, IDENTITY, N, flip=True)
    except ValueError:
        rec["effect_ties"] = True
        rec["usual"] = None
        rec["flipped"] = None
    dest.write_text(json.dumps(rec))
    return rec


def close(a, b):
    return abs(a - b) <= TOL


def score_records(recs, stored):
    n_effect = n = n1 = n2 = n3 = 0
    mismatches = []
    for rec in recs:
        if rec["effect_ties"]:
            n_effect += 1
            continue
        n += 1
        h, r = rec["profile"], rec["rc"]
        usual, flipped = rec["usual"], rec["flipped"]
        stored_h, stored_r = stored[h], stored[r]
        ok1 = close(usual, stored_h)
        ok2 = close(flipped, stored_r)
        ok3 = close(usual, flipped) == close(stored_h, stored_r)
        n1 += int(ok1)
        n2 += int(ok2)
        n3 += int(ok3)
        if not (ok1 and ok2 and ok3):
            mismatches.append(dict(
                profile=h, rc=r, usual=usual, flipped=flipped,
                stored=stored_h, stored_rc=stored_r, h1=ok1, h2=ok2, h3=ok3,
            ))
    return dict(
        profiles=len(recs),
        effect_tie_profiles=n_effect,
        profiles_in_scope=n,
        h1_usual_eq_stored=n1,
        h2_flipped_eq_stored_rc=n2,
        h3_usual_eq_flipped_iff_stored_eq=n3,
        mismatches=mismatches,
    )


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    stored = stored_defaults()
    missing = [p for p in PROFILES if p not in stored or rc(p) not in stored]
    if missing:
        raise SystemExit(f"missing stored defaults: {missing}")
    print(f"profiles {len(PROFILES)}; jobs {a.jobs}")
    if a.quick:
        return
    t0 = time.time()
    with Pool(a.jobs) as pool:
        recs = pool.map(job, PROFILES, chunksize=1)
    seconds = time.time() - t0
    recs = sorted(recs, key=lambda r: r["profile"])
    sc = score_records(recs, stored)
    sc["seconds"] = round(seconds, 2)
    print(json.dumps(sc, indent=2))
    if a.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(
            json.dumps(dict(records=recs, seconds=seconds, profiles=PROFILES, stored=stored))
        )
        (HERE / "results" / "score.json").write_text(json.dumps(sc, indent=2) + "\n")
    print(f"total {seconds:.0f} s")


if __name__ == "__main__":
    main()
