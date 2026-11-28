"""Which tied state does PyPhi's default pick, and does the default verdict depend on how the parties are numbered?
(see hypotheses.md)

Run from the repo root: python org_frontier/studies/default_tie_rule/run.py [--quick] [--write] [--jobs N]

Family of lockstep_four_parties: P_i' = S, S' = h(P1..P4).
Part A: for every class that binds under some tie choice (676) and every reachable state, compare the cause and effect
state PyPhi's default analysis uses with the first state in its tie list, and check the tie list is in ascending
order of state index (bit i = node i).
Part B: for 48 no-symmetry classes drawn with seed 2814, score all 24 renamings of the parties (24 distinct tables
each) with the tie-aware classifier and compare phi_default, phi_some and phi_every across the 24.
"""
import argparse, itertools, json, os, sys, warnings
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
from pyphi import new_big_phi  # noqa: E402

import run as L4  # noqa: E402  (lockstep_four_parties/run.py)
from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.classifier.classifier import PHI_EPS, cm_from_rules, tpm_from_rules  # noqa: E402
from org_frontier.tie_aware import classify_rules_ties  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
HERE = Path(__file__).parent
SRC = ROOT / "org_frontier" / "studies" / "lockstep_four_parties" / "results" / "results.json"


def idx(state):
    return sum(int(b) << i for i, b in enumerate(state))


def part_a(rep):
    rules = L4.rules_of(L4.to_bits(rep))
    tpm, cm = tpm_from_rules(rules), cm_from_rules(rules)
    n = cm.shape[0]
    net = pyphi.Network(tpm, cm=cm)
    out = []
    for s in reachable_states(tpm, n):
        sub = pyphi.Subsystem(net, tuple((s >> i) & 1 for i in range(n)))
        si = new_big_phi.system_intrinsic_information(sub)
        sia = new_big_phi.sia(sub)
        c_ties = [tuple(t.state) for t in (si.cause.ties or [si.cause])]
        e_ties = [tuple(t.state) for t in (si.effect.ties or [si.effect])]
        cs, es = tuple(sia.system_state.cause.state), tuple(sia.system_state.effect.state)
        out.append(dict(
            n_cause=len(c_ties), n_effect=len(e_ties),
            cause_is_first=cs == c_ties[0], effect_is_first=es == e_ties[0],
            cause_is_min_index=idx(cs) == min(map(idx, c_ties)), effect_is_min_index=idx(es) == min(map(idx, e_ties)),
            cause_in_ties=cs in c_ties, effect_in_ties=es in e_ties,
            cause_ties_ascending=[idx(t) for t in c_ties] == sorted(idx(t) for t in c_ties),
            effect_ties_ascending=[idx(t) for t in e_ties] == sorted(idx(t) for t in e_ties),
        ))
    return dict(rep=rep, states=out)


def part_b(job):
    rep, k = job
    bits = L4.to_bits(rep)
    pb = tuple(bits[m] for m in L4.PERM_MAP[k])
    v = classify_rules_ties(L4.rules_of(pb))
    return dict(rep=rep, perm=k, table=L4.to_int(pb), phi_default=v.phi_default, phi_every=v.phi_every, phi_some=v.phi_some)


def targets():
    rows = json.loads(SRC.read_text())["rows"]
    binders = [r["rep"] for r in rows if r["phi_some"] > PHI_EPS]
    nosym = [r["rep"] for r in rows if r["phi_some"] > PHI_EPS
             and sum(1 for pm in L4.PERM_MAP if tuple(L4.to_bits(r["rep"])[m] for m in pm) == L4.to_bits(r["rep"])) == 1]
    return binders, nosym


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    binders, nosym = targets()
    print(f"part A classes {len(binders)}; no-symmetry classes {len(nosym)}")
    if a.quick:
        return
    rng = np.random.default_rng(2814)
    sample = sorted(int(x) for x in rng.choice(nosym, size=48, replace=False))
    jobs = [(r, k) for r in sample for k in range(24)]
    (HERE / "results").mkdir(exist_ok=True)

    def run_all(fn, items, path, key):
        """Checkpointed parallel map: finished items are appended to path and skipped on a rerun."""
        done = {}
        if path.exists():
            for line in path.read_text().splitlines():
                r = json.loads(line)
                done[key(r)] = r
        todo = [x for x in items if x not in done]
        with Pool(a.jobs) as pool, open(path, "a") as f:
            for r in pool.imap_unordered(fn, todo, chunksize=2):
                done[key(r)] = r
                f.write(json.dumps(r) + "\n")
                f.flush()
        return [done[x] for x in items]

    ra = run_all(part_a, binders, HERE / "results" / "partial_a.jsonl", lambda r: r["rep"])
    rb = run_all(part_b, jobs, HERE / "results" / "partial_b.jsonl", lambda r: (r["rep"], r["perm"]))
    out = dict(pyphi_version=version("pyphi"), phi_eps=PHI_EPS, sample=sample, part_a=ra, part_b=rb)
    if a.write:
        (HERE / "results" / "results.json").write_text(json.dumps(out, separators=(",", ":")) + "\n")
        for n in ("partial_a", "partial_b"):
            (HERE / "results" / (n + ".jsonl")).unlink()
    print("done", len(ra), len(rb))


if __name__ == "__main__":
    main()
