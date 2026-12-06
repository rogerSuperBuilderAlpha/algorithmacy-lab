"""POST HOC (not pre-registered): does one fair-coin node (p = 0.5, independent of everything) create effect-side ties?
Same 200 random rule tables as run.py (seed 2815); node 0 is replaced by a fair coin, nodes 1 and 2 keep their rules
(noise 0 and noise 0.1 variants). Run from the repo root: python org_frontier/studies/effect_side_ties/posthoc_coin.py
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
spec = importlib.util.spec_from_file_location("es_run", HERE / "run.py")
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)
pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False


def one(k, eps):
    tpm, cm = R.build(R.networks()[k], eps)
    tpm[:, 0] = 0.5          # fair coin
    cm[:, 0] = 0             # node 0 depends on nothing
    net = pyphi.Network(tpm, cm=cm)
    rows = []
    for s in R.reachable_states(tpm, R.N):
        sub = pyphi.Subsystem(net, tuple((s >> i) & 1 for i in range(R.N)))
        si = new_big_phi.system_intrinsic_information(sub)
        causes = si.cause.ties or [si.cause]
        effects = si.effect.ties or [si.effect]
        phis = [float(new_big_phi.sia(sub, system_state=SystemStateSpecification(cause=c, effect=e)).phi)
                for c, e in itertools.product(causes, effects)]
        rows.append(dict(n_cause=len(causes), n_effect=len(effects), phis=phis))
    return rows


def main():
    out = {}
    for eps in (0.0, 0.1):
        states = [(k, s) for k in range(R.NETS) for s in one(k, eps)]
        eff = [s for _, s in states if s["n_effect"] > 1]
        out[str(eps)] = dict(
            states=len(states), effect_tied_states=len(eff),
            networks_with_effect_tie=len({k for k, s in states if s["n_effect"] > 1}),
            effect_tied_with_phi_spread=sum(1 for s in eff if max(s["phis"]) - min(s["phis"]) > 1e-9),
            max_effect_ties=max(s["n_effect"] for _, s in states))
    (HERE / "results" / "posthoc_coin.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
