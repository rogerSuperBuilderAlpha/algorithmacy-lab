"""POST HOC (not pre-registered): an effect tie that depends on the state.
Node A is a fair coin whenever C = 1 and a noisy copy of C (flip 0.1) when C = 0; node B is a noisy copy of C (flip 0.1);
node C follows each of the 256 Boolean rules of (A, B, C) with flip 0.1. Counts effect-tied states and Phi spread across
tie choices. Run from the repo root: python org_frontier/studies/twin_effect_ties/posthoc_conditional.py
"""
import itertools, json, os, sys, warnings
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")
warnings.filterwarnings("ignore")
import importlib.util
import pyphi
from pyphi import new_big_phi
from pyphi.new_big_phi import SystemStateSpecification

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location("te_run", HERE / "run.py")
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)
pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False


def main():
    eps, tied, spread, nets, states_n, max_spread = 0.1, 0, 0, set(), 0, 0.0
    for t in range(256):
        tpm, cm = R.build(t, eps)
        for s in range(8):
            if (s >> 2) & 1:
                tpm[s, 0] = 0.5
        net = pyphi.Network(tpm, cm=cm)
        for s in R.reachable_states(tpm, R.N):
            states_n += 1
            sub = pyphi.Subsystem(net, tuple((s >> i) & 1 for i in range(R.N)))
            si = new_big_phi.system_intrinsic_information(sub)
            causes = si.cause.ties or [si.cause]
            effects = si.effect.ties or [si.effect]
            if len(effects) > 1:
                phis = [float(new_big_phi.sia(sub, system_state=SystemStateSpecification(cause=c, effect=e)).phi)
                        for c, e in itertools.product(causes, effects)]
                tied += 1
                nets.add(t)
                d = max(phis) - min(phis)
                spread += d > 1e-9
                max_spread = max(max_spread, d)
    out = dict(states=states_n, effect_tied_states=tied, networks_with_effect_tie=len(nets),
               effect_tied_with_phi_spread=spread, max_phi_spread=round(max_spread, 6))
    (HERE / "results" / "posthoc_conditional.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
