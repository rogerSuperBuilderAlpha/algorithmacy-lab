"""or_best_group_size_n6: does the floor(1/eta) best-size law reach six parties, and does it hold for k = 2 hubs?

python -m org_frontier.studies.or_best_group_size_n6.run --quick          # controls only, seconds (CI)
python -m org_frontier.studies.or_best_group_size_n6.run --jobs 2 --write # full scored run, saves results/
Hypotheses fixed in hypotheses.md (commit 3148fbda) before this file existed.
"""

import argparse
import json
import math
import os
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, labels_for, table_of  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

EPS = 1e-6
P1_ETAS = (0.18, 0.15)
P1_SIZES = (2, 3, 4, 5, 6)
P2_ETAS = (0.18, 0.23, 0.29, 0.40)
P2_SIZES = (2, 3, 4, 5)
C2_REF = {2: 0.959778, 3: 1.180527, 4: 1.290710, 5: 1.322977}
OR_BEST_1439 = {0.18: 5, 0.23: 4, 0.29: 3, 0.40: 2}


def network(k, n, eta):
    tpm = input_tpm(table_of((1,) * n, k), n, eta)
    return tpm, pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))


def state_phi(task):
    k, n, eta, idx = task
    _, net = network(k, n, eta)
    st = tuple((idx >> i) & 1 for i in range(n + 1))
    return task, "".join(map(str, st)), float(new_big_phi.sia(pyphi.Subsystem(net, st)).phi)


def score(cases, jobs):
    """Whole Phi (max over reachable states) for each (k, n, eta) case."""
    tasks = []
    for k, n, eta in cases:
        tpm, _ = network(k, n, eta)
        tasks += [(k, n, eta, idx) for idx in reachable_states(tpm, n + 1)]
    tasks.sort(key=lambda t: -t[1])  # largest networks first
    best = {}
    if jobs > 1:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            results = list(ex.map(state_phi, tasks))
    else:
        results = [state_phi(t) for t in tasks]
    for (k, n, eta, _), st, v in results:
        key = (k, n, eta)
        if key not in best or v > best[key][1]:
            best[key] = (st, v)
    return best


def top_size(phi, k, eta, sizes):
    top = max(sizes, key=lambda n: phi[(k, n, eta)][1])
    margin = min(phi[(k, top, eta)][1] - phi[(k, n, eta)][1] for n in sizes if n != top)
    return top, margin


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--quick", action="store_true", help="controls C1 only (CI)")
    ap.add_argument("--jobs", type=int, default=1, choices=(1, 2))
    a = ap.parse_args()

    c = score([(1, 3, 0.25), (1, 4, 0.25)], 1)
    c1 = all(abs(v - 0.740343) < 5e-7 for _, v in c.values())
    print(f"C1 OR3 = OR4 = 0.740343 at eta = 0.25: {'PASS' if c1 else 'FAIL'} "
          f"({c[(1, 3, 0.25)][1]:.6f}, {c[(1, 4, 0.25)][1]:.6f})", flush=True)
    if not c1:
        raise SystemExit("C1 FAILED")
    if a.quick:
        return

    cases = [(1, n, e) for e in P1_ETAS for n in P1_SIZES] + [(2, n, e) for e in P2_ETAS for n in P2_SIZES]
    phi = score(cases, a.jobs)
    c2 = all(abs(phi[(1, n, 0.18)][1] - ref) < 5e-7 for n, ref in C2_REF.items())
    print(f"C2 OR2..OR5 at eta = 0.18 match #1439: {'PASS' if c2 else 'FAIL'}", flush=True)
    if not c2:
        raise SystemExit("C2 FAILED")
    for k, n, e in cases:
        st, v = phi[(k, n, e)]
        print(f"k={k} n={n} eta={e:.2f} state={st} phi_s={v:.6f}", flush=True)

    p = lambda k, n, e: phi[(k, n, e)][1]  # noqa: E731
    h1 = p(1, 5, 0.18) - p(1, 6, 0.18) > EPS
    t15, m15 = top_size(phi, 1, 0.15, P1_SIZES)
    t18, m18 = top_size(phi, 1, 0.18, P1_SIZES)
    print(f"OR eta=0.18 best_n={t18} margin={m18:.6f}; OR5-OR6={p(1, 5, 0.18) - p(1, 6, 0.18):.6f}")
    print(f"OR eta=0.15 best_n={t15} margin={m15:.6f}; OR6-OR5={p(1, 6, 0.15) - p(1, 5, 0.15):.6f}")
    h1 &= t18 == 5 and m18 > EPS
    h2 = p(1, 6, 0.15) - p(1, 5, 0.15) > EPS and t15 == 6 and m15 > EPS
    h3 = all(p(1, P1_SIZES[i + 1], 0.15) - p(1, P1_SIZES[i], 0.15) > EPS for i in range(len(P1_SIZES) - 1))
    h4, h5_ge, h5_gt, best2 = True, True, False, {}
    for e in P2_ETAS:
        top, margin = top_size(phi, 2, e, P2_SIZES)
        best2[e] = p(2, top, e)
        print(f"k=2 eta={e:.2f} best_n={top} floor(1/eta)={math.floor(1 / e)} "
              f"OR_best={OR_BEST_1439[e]} margin={margin:.6f}")
        h4 &= top == math.floor(1 / e) and margin > EPS
        h5_ge &= top >= OR_BEST_1439[e] and margin > EPS
        h5_gt |= top > OR_BEST_1439[e]
    h5 = h5_ge and h5_gt
    h6 = all(best2[P2_ETAS[i]] > best2[P2_ETAS[i + 1]] + EPS for i in range(len(P2_ETAS) - 1))
    h = {"H1": h1, "H2": h2, "H3": h3, "H4": h4, "H5": h5, "H6": h6}
    for key, v in h.items():
        print(f"{key}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            hypotheses={key: "SUPPORTED" if v else "REFUTED" for key, v in h.items()},
            control={"C1": {f"OR{n} eta=0.25": c[(1, n, 0.25)][1] for n in (3, 4)}, "C2": "PASS"},
            phi={f"k={k} n={n} eta={e!r}": dict(state=phi[(k, n, e)][0], phi=phi[(k, n, e)][1])
                 for k, n, e in cases}), indent=2) + "\n")


if __name__ == "__main__":
    main()
