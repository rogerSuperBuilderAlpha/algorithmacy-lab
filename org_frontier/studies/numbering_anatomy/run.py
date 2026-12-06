"""Does one numbering predict all 24? (see hypotheses.md)

Run from the repo root: python org_frontier/studies/numbering_anatomy/run.py [--quick] [--write] [--jobs N]

Part 1 (this file, the only PyPhi run): for each of the 128 no-symmetry binder classes of lockstep_four_parties, at the
canonical numbering, record for every reachable state the tied cause states (PyPhi's tie-list order) and the Phi of each
tie choice, plus PyPhi's default Phi per state. Part 2 (posthoc.py) predicts the other 23 numberings from this.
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

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402
from pyphi.new_big_phi import SystemStateSpecification  # noqa: E402

import run as L4  # noqa: E402  (lockstep_four_parties/run.py)
from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.classifier.classifier import PHI_EPS, cm_from_rules, tpm_from_rules  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
HERE = Path(__file__).parent
SRC = ROOT / "org_frontier" / "studies" / "lockstep_four_parties" / "results" / "results.json"


def idx(state):
    return sum(int(b) << i for i, b in enumerate(state))


def targets():
    rows = json.loads(SRC.read_text())["rows"]
    return [r["rep"] for r in rows if r["phi_some"] > PHI_EPS
            and sum(1 for pm in L4.PERM_MAP if tuple(L4.to_bits(r["rep"])[m] for m in pm) == L4.to_bits(r["rep"])) == 1]


def one_class(rep):
    rules = L4.rules_of(L4.to_bits(rep))
    tpm, cm = tpm_from_rules(rules), cm_from_rules(rules)
    n = cm.shape[0]
    net = pyphi.Network(tpm, cm=cm)
    out, calls = [], 0
    for s in reachable_states(tpm, n):
        sub = pyphi.Subsystem(net, tuple((s >> i) & 1 for i in range(n)))
        si = new_big_phi.system_intrinsic_information(sub)
        causes = si.cause.ties or [si.cause]
        effects = si.effect.ties or [si.effect]
        dflt = float(new_big_phi.sia(sub).phi)
        calls += 1
        ties = []
        for c, e in itertools.product(causes, effects):
            phi = float(new_big_phi.sia(sub, system_state=SystemStateSpecification(cause=c, effect=e)).phi)
            calls += 1
            ties.append([idx(c.state), idx(e.state), phi])
        out.append(dict(state=s, n_effect_ties=len(effects), phi_default=dflt, ties=ties))
    return dict(rep=rep, states=out, sia_calls=calls)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    reps = targets()
    print(f"no-symmetry classes {len(reps)}")
    if a.quick:
        return
    path = HERE / "results" / "partial.jsonl"
    path.parent.mkdir(exist_ok=True)
    done = {}
    if path.exists():
        for line in path.read_text().splitlines():
            r = json.loads(line)
            done[r["rep"]] = r
    todo = [r for r in reps if r not in done]
    with Pool(a.jobs) as pool, open(path, "a") as f:
        for r in pool.imap_unordered(one_class, todo, chunksize=1):
            done[r["rep"]] = r
            f.write(json.dumps(r) + "\n")
            f.flush()
    out = dict(pyphi_version=version("pyphi"), phi_eps=PHI_EPS, classes=[done[r] for r in reps])
    if a.write:
        (HERE / "results" / "results.json").write_text(json.dumps(out, separators=(",", ":")) + "\n")
        path.unlink()
    print("done", len(reps))


if __name__ == "__main__":
    main()
