"""Are the four-party commits with no renaming symmetry that bind only tie artefacts? (see hypotheses.md)

Run from the repo root: python org_frontier/studies/lockstep_tie_choices/run.py [--quick] [--write] [--jobs N]

Same family as lockstep_four_parties: P_i' = S, S' = h(P1..P4). For each commit (one per renaming class) and every
reachable state, every (cause state, effect state) tie choice is scored with PyPhi's SIA.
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
from pyphi.models.subsystem import SystemStateSpecification  # noqa: E402

import run as L4  # noqa: E402  (lockstep_four_parties/run.py)
from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.classifier.classifier import PHI_EPS, cm_from_rules, tpm_from_rules  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
HERE = Path(__file__).parent
SRC = ROOT / "org_frontier" / "studies" / "lockstep_four_parties" / "results" / "results.json"


def stabilizer(bits):
    return sum(1 for pm in L4.PERM_MAP if tuple(bits[m] for m in pm) == tuple(bits))


def choices(rep):
    """Per reachable state: lists of Phi over all tie choices, plus PyPhi's default Phi."""
    rules = L4.rules_of(L4.to_bits(rep))
    tpm, cm = tpm_from_rules(rules), cm_from_rules(rules)
    n = cm.shape[0]
    net = pyphi.Network(tpm, cm=cm)
    out = []
    for s in reachable_states(tpm, n):
        sub = pyphi.Subsystem(net, tuple((s >> i) & 1 for i in range(n)))
        dflt = float(new_big_phi.sia(sub).phi)
        si = new_big_phi.system_intrinsic_information(sub)
        causes = si.cause.ties or [si.cause]
        effects = si.effect.ties or [si.effect]
        phis = [float(new_big_phi.sia(sub, system_state=SystemStateSpecification(cause=c, effect=e)).phi)
                for c, e in itertools.product(causes, effects)]
        out.append(dict(state=s, default=dflt, n_cause=len(causes), n_effect=len(effects), phis=phis))
    return out


def summarize(states):
    best = max(states, key=lambda st: (max(st["phis"]), -len(st["phis"])))
    pairs = [p for st in states for p in st["phis"]]
    bind = lambda p: p > PHI_EPS
    return dict(
        n_states=len(states), n_tied_states=sum(len(st["phis"]) > 1 for st in states),
        phi_some=max(pairs), phi_every=max(min(st["phis"]) for st in states),
        phi_default=max(st["default"] for st in states),
        best_choices=len(best["phis"]), best_binding=sum(bind(p) for p in best["phis"]),
        best_share=sum(bind(p) for p in best["phis"]) / len(best["phis"]),
        best_n_cause=best["n_cause"], best_n_effect=best["n_effect"],
        all_pairs=len(pairs), all_binding=sum(bind(p) for p in pairs), all_share=sum(bind(p) for p in pairs) / len(pairs),
        distinct_binding_values=len({round(p, 6) for p in pairs if bind(p)}),
        states_binding_somewhere=sum(any(bind(p) for p in st["phis"]) for st in states),
    )


def score(rep):
    return dict(rep=rep, **summarize(choices(rep)))


def groups():
    rows = json.loads(SRC.read_text())["rows"]
    nosym = [r["rep"] for r in rows if r["phi_some"] > PHI_EPS and stabilizer(L4.to_bits(r["rep"])) == 1]
    order2 = [r["rep"] for r in rows if r["phi_some"] > PHI_EPS and r["phi_every"] <= PHI_EPS
              and stabilizer(L4.to_bits(r["rep"])) == 2]
    return sorted(nosym), sorted(order2)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=6)
    a = ap.parse_args()
    nosym, order2 = groups()
    print(f"no-symmetry binder classes {len(nosym)}; order-2 tie-dependent binder classes {len(order2)}")
    if a.quick:
        return
    rng = np.random.default_rng(2811)
    ctrl = sorted(int(x) for x in rng.choice(order2, size=60, replace=False))
    with Pool(a.jobs) as pool:
        r1 = pool.map(score, nosym, chunksize=2)
        r2 = pool.map(score, ctrl, chunksize=2)
    out = dict(pyphi_version=version("pyphi"), phi_eps=PHI_EPS, nosym=r1, order2_sample=r2)
    if a.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(out, separators=(",", ":")) + "\n")
    print("done", len(r1), len(r2))


if __name__ == "__main__":
    main()
