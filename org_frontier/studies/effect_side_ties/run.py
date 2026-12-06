"""Where do effect-side ties occur? (see hypotheses.md)

Run from the repo root: python org_frontier/studies/effect_side_ties/run.py [--quick] [--write] [--jobs N]

200 random 3-node networks (seed 2815), each node a random Boolean rule of all three nodes, made noisy with flip
probability e in {0, 0.1, 0.25}. For every reachable state: number of tied cause states, tied effect states, and the
Phi of every (cause, effect) tie choice.
"""
import argparse, itertools, json, os, sys, warnings
from importlib.metadata import version
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")
warnings.filterwarnings("ignore")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402
from pyphi.new_big_phi import SystemStateSpecification  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
HERE = Path(__file__).parent
N, SEED, NETS, LEVELS = 3, 2815, 200, (0.0, 0.1, 0.25)


def networks():
    rng = np.random.default_rng(SEED)
    return [[int(x) for x in rng.integers(0, 256, size=N)] for _ in range(NETS)]


def build(tables, eps):
    """State-by-node TPM (little-endian state index) and connectivity of the noisy network."""
    S = 2 ** N
    tpm = np.zeros((S, N))
    for s in range(S):
        for j in range(N):
            out = (tables[j] >> s) & 1
            tpm[s, j] = (1 - eps) if out else eps
    cm = np.zeros((N, N), dtype=int)
    for j in range(N):
        for i in range(N):
            for s in range(S):
                if ((tables[j] >> s) & 1) != ((tables[j] >> (s ^ (1 << i))) & 1):
                    cm[i, j] = 1
    return tpm, cm


def idx(state):
    return sum(int(b) << i for i, b in enumerate(state))


def one(job):
    k, eps = job
    tpm, cm = build(networks()[k], eps)
    net = pyphi.Network(tpm, cm=cm)
    states = []
    for s in reachable_states(tpm, N):
        sub = pyphi.Subsystem(net, tuple((s >> i) & 1 for i in range(N)))
        si = new_big_phi.system_intrinsic_information(sub)
        causes = si.cause.ties or [si.cause]
        effects = si.effect.ties or [si.effect]
        phis = [float(new_big_phi.sia(sub, system_state=SystemStateSpecification(cause=c, effect=e)).phi)
                for c, e in itertools.product(causes, effects)]
        states.append(dict(state=s, n_cause=len(causes), n_effect=len(effects), phis=phis,
                           phi_default=float(new_big_phi.sia(sub).phi)))
    return dict(net=k, eps=eps, states=states)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    print(f"networks {NETS}; noise levels {list(LEVELS)}; nodes {N}")
    if a.quick:
        return
    jobs = [(k, e) for e in LEVELS for k in range(NETS)]
    path = HERE / "results" / "partial.jsonl"
    path.parent.mkdir(exist_ok=True)
    done = {}
    if path.exists():
        for line in path.read_text().splitlines():
            r = json.loads(line)
            done[(r["net"], r["eps"])] = r
    todo = [j for j in jobs if j not in done]
    with Pool(a.jobs) as pool, open(path, "a") as f:
        for r in pool.imap_unordered(one, todo, chunksize=2):
            done[(r["net"], r["eps"])] = r
            f.write(json.dumps(r) + "\n")
            f.flush()
    out = dict(pyphi_version=version("pyphi"), seed=SEED, levels=list(LEVELS), tables=networks(), runs=[done[j] for j in jobs])
    if a.write:
        (HERE / "results" / "results.json").write_text(json.dumps(out, separators=(",", ":")) + "\n")
        path.unlink()
    print("done", len(jobs))


if __name__ == "__main__":
    main()
