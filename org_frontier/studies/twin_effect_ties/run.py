"""Do twin nodes create effect-side ties that change Phi? (see hypotheses.md)

Run from the repo root: python org_frontier/studies/twin_effect_ties/run.py [--quick] [--write] [--jobs N]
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
N, LEVELS = 3, (0.1, 0.25, 0.4)
COPY_C = sum(1 << s for s in range(8) if (s >> 2) & 1)   # truth table of "copy node C" over (A,B,C)


def build(c_table, eps):
    tables = [COPY_C, COPY_C, c_table]
    tpm = np.zeros((8, N))
    for s in range(8):
        for j in range(N):
            out = (tables[j] >> s) & 1
            tpm[s, j] = (1 - eps) if out else eps
    cm = np.zeros((N, N), dtype=int)
    for j in range(N):
        for i in range(N):
            if any(((tables[j] >> s) & 1) != ((tables[j] >> (s ^ (1 << i))) & 1) for s in range(8)):
                cm[i, j] = 1
    return tpm, cm


def idx(state):
    return sum(int(b) << i for i, b in enumerate(state))


def mirror(a, b):
    """True if state indices a, b differ only by swapping bit 0 (A) and bit 1 (B)."""
    sw = lambda x: (x & 4) | ((x & 1) << 1) | ((x >> 1) & 1)
    return a != b and sw(a) == b


def one(job):
    t, eps = job
    tpm, cm = build(t, eps)
    net = pyphi.Network(tpm, cm=cm)
    states = []
    for s in reachable_states(tpm, N):
        sub = pyphi.Subsystem(net, tuple((s >> i) & 1 for i in range(N)))
        si = new_big_phi.system_intrinsic_information(sub)
        causes = si.cause.ties or [si.cause]
        effects = si.effect.ties or [si.effect]
        e_idx = [idx(e.state) for e in effects]
        phis = [float(new_big_phi.sia(sub, system_state=SystemStateSpecification(cause=c, effect=e)).phi)
                for c, e in itertools.product(causes, effects)]
        states.append(dict(state=s, n_cause=len(causes), n_effect=len(effects), effect_states=e_idx,
                           mirror=(len(e_idx) == 2 and mirror(*e_idx)), phis=phis))
    return dict(table=t, eps=eps, states=states)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    print(f"twin networks 256; noise levels {list(LEVELS)}")
    if a.quick:
        return
    jobs = [(t, e) for e in LEVELS for t in range(256)]
    path = HERE / "results" / "partial.jsonl"
    path.parent.mkdir(exist_ok=True)
    done = {}
    if path.exists():
        for line in path.read_text().splitlines():
            r = json.loads(line)
            done[(r["table"], r["eps"])] = r
    todo = [j for j in jobs if j not in done]
    with Pool(a.jobs) as pool, open(path, "a") as f:
        for r in pool.imap_unordered(one, todo, chunksize=2):
            done[(r["table"], r["eps"])] = r
            f.write(json.dumps(r) + "\n")
            f.flush()
    out = dict(pyphi_version=version("pyphi"), levels=list(LEVELS), runs=[done[j] for j in jobs])
    if a.write:
        (HERE / "results" / "results.json").write_text(json.dumps(out, separators=(",", ":")) + "\n")
        path.unlink()
    print("done", len(jobs))


if __name__ == "__main__":
    main()
