"""Do ties between states related by a renaming of the parties ever matter? (see hypotheses.md)

Run from the repo root: python org_frontier/studies/tie_symmetry_orbits/run.py [--quick] [--write] [--jobs N]

Same family as lockstep_four_parties: P_i' = S, S' = h(P1..P4). For each commit that binds under some tie choice
(one per renaming class), every reachable state and every (cause state, effect state) tie choice is scored with
PyPhi's SIA, and the choices are grouped into orbits under the renamings that leave h unchanged.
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
from pyphi.models.subsystem import SystemStateSpecification  # noqa: E402

import run as L4  # noqa: E402  (lockstep_four_parties/run.py)
from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.classifier.classifier import PHI_EPS, cm_from_rules, tpm_from_rules  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
HERE = Path(__file__).parent
SRC = ROOT / "org_frontier" / "studies" / "lockstep_four_parties" / "results" / "results.json"


def stabilizer_perms(bits):
    """Renamings p of the four parties with h(x o p) = h(x) for all x (identity included)."""
    return [p for p, pm in zip(L4.PERMS, L4.PERM_MAP) if tuple(bits[m] for m in pm) == tuple(bits)]


def act(p, state):
    """Apply renaming p to a five-node state (party coordinates permuted, S fixed)."""
    return tuple(state[p[m]] for m in range(4)) + (state[4],)


def orbits_of(pairs, group):
    """Partition a list of (cause_state, effect_state) pairs into orbits under the group."""
    seen, out = set(), []
    for pr in pairs:
        if pr in seen:
            continue
        orb = {(act(p, pr[0]), act(p, pr[1])) for p in group}
        orb &= set(pairs)
        seen |= orb
        out.append(sorted(orb))
    return out


def score(rep):
    bits = L4.to_bits(rep)
    group = stabilizer_perms(bits)
    rules = L4.rules_of(bits)
    tpm, cm = tpm_from_rules(rules), cm_from_rules(rules)
    n = cm.shape[0]
    net = pyphi.Network(tpm, cm=cm)
    states = []
    for s in reachable_states(tpm, n):
        sub = pyphi.Subsystem(net, tuple((s >> i) & 1 for i in range(n)))
        si = new_big_phi.system_intrinsic_information(sub)
        causes = si.cause.ties or [si.cause]
        effects = si.effect.ties or [si.effect]
        pairs = [(tuple(c.state), tuple(e.state)) for c, e in itertools.product(causes, effects)]
        phi = {}
        for c, e in itertools.product(causes, effects):
            phi[(tuple(c.state), tuple(e.state))] = float(
                new_big_phi.sia(sub, system_state=SystemStateSpecification(cause=c, effect=e)).phi)
        orbs = orbits_of(pairs, group)
        viol = 0
        for orb in orbs:
            vals = [phi[x] for x in orb]
            viol += sum(abs(v - vals[0]) > 1e-9 for v in vals)
        states.append(dict(state=s, n_pairs=len(pairs), n_orbits=len(orbs), n_violations=viol,
                           orbit_sizes=sorted(len(o) for o in orbs),
                           phis=sorted(round(v, 9) for v in phi.values()),
                           orbit_phis=[sorted({round(phi[x], 9) for x in o}) for o in orbs]))
    return dict(rep=rep, group_order=len(group), states=states)


def targets():
    rows = json.loads(SRC.read_text())["rows"]
    return [(r["rep"], r["phi_every"] > PHI_EPS) for r in rows if r["phi_some"] > PHI_EPS]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=5)
    a = ap.parse_args()
    t = targets()
    ev = sum(1 for _, e in t if e)
    print(f"classes binding under some tie choice {len(t)}; under every tie choice {ev}; some-not-every {len(t) - ev}")
    if a.quick:
        return
    with Pool(a.jobs) as pool:
        res = pool.map(score, [r for r, _ in t], chunksize=4)
    out = dict(pyphi_version=version("pyphi"), phi_eps=PHI_EPS,
               rows=[dict(r, binds_every=e) for r, (_, e) in zip(res, t)])
    if a.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(out, separators=(",", ":")) + "\n")
    print("done", len(res))


if __name__ == "__main__":
    main()
