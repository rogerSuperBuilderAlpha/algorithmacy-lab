"""A hub against its own parts: PyPhi's phi of every subsystem of the four- and five-party hubs against the in-context laws (hypotheses.md, predictions.json: committed before this ran).

Run from the repo root: python org_frontier/studies/whole_vs_parts/run.py [--quick] [--write] [--jobs N]
"""
import argparse
import itertools
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from org_frontier.studies.system_phi_closed_form import laws as closed  # noqa: E402
from org_frontier.studies.system_phi_from_links.run import build  # noqa: E402
from org_frontier.studies.triad_in_context.laws import law  # noqa: E402
from org_frontier.studies.whole_vs_parts import laws as wl  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
HERE = Path(__file__).parent
PRED = json.loads((HERE / "predictions.json").read_text())
BARS = PRED["bars"]


def subsets(n):
    return [s for k in range(2, n + 1) for s in itertools.combinations(range(n), k)]


def klass(idx):
    """r for a hub-containing subsystem (node 0 is the hub), 0 for people-only."""
    return len(idx) - 1 if 0 in idx else 0


def run_network(m, p, q):
    sub = build(m, m, p, q)
    net = sub.network
    out = {}
    for idx in subsets(m + 1):
        out[",".join(map(str, idx))] = float(new_big_phi.sia(pyphi.Subsystem(net, (1,) * (m + 1), idx)).phi)
    return out


def run_cell(cell):
    p, q = cell
    return dict(p=p, q=q, net3=run_network(3, p, q), net4=run_network(4, p, q))


def score(rows):
    sc, miss = {}, {}

    def rec(h, ok, lab):
        sc.setdefault(h, [0, 0])
        sc[h][1] += 1
        sc[h][0] += int(bool(ok))
        if not ok:
            miss.setdefault(h, []).append(lab)

    for r in rows:
        lab = f"p={r['p']} q={r['q']}"
        pr = PRED["cells"][f"{r['p']!r},{r['q']!r}"]
        for m, key in ((3, "net3"), (4, "net4")):
            obs = r[key]
            for s, v in obs.items():
                idx = tuple(int(x) for x in s.split(","))
                if klass(idx) == 0:
                    rec("C1_people_only_zero", abs(v) <= BARS["zero_tol"], lab + f" m={m} nodes={s} phi={v}")
            ref = closed.predict(m, r["p"], r["q"])["phi"]
            whole = obs[",".join(map(str, range(m + 1)))]
            rec(f"C2_whole_m{m}", abs(whole - ref) <= BARS["whole_tol"], lab + f" obs={whole:.9f} pred={ref:.9f}")
            for s, v in obs.items():
                idx = tuple(int(x) for x in s.split(","))
                c = klass(idx)
                if c:
                    exp = pr[str(m)]["phi"][str(c)]
                    rec(f"H1_parts_m{m}", abs(v - exp) <= BARS["phi_tol"], lab + f" nodes={s} obs={v:.9f} pred={exp:.9f}")
            best_next = max(v for s, v in obs.items() if klass(tuple(int(x) for x in s.split(","))) == m - 1)
            rec("H2_tetrad_vs_triad" if m == 3 else "H3_pentad_vs_tetrad", (whole > best_next) == pr[str(m)]["whole_above_next"], lab + f" whole={whole:.6f} best_next={best_next:.6f}")
            best = max(((v, klass(tuple(int(x) for x in s.split(",")))) for s, v in obs.items()), key=lambda t: t[0])
            rec(f"H4_main_complex_m{m}", str(best[1]) == pr[str(m)]["main_complex_class"], lab + f" obs={best[1]} pred={pr[str(m)]['main_complex_class']}")
    return {h: dict(ok=v[0], of=v[1]) for h, v in sc.items()}, miss


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    a = ap.parse_args()
    cells = wl.cells()
    if a.quick:
        for c in ((0.09, 0.1), (0.34, 0.04)):
            r = run_cell(c)
            pr = PRED["cells"][f"{c[0]!r},{c[1]!r}"]
            w3, w4 = r["net3"]["0,1,2,3"], r["net4"]["0,1,2,3,4"]
            t3, t4 = max(v for s, v in r["net3"].items() if klass(tuple(int(x) for x in s.split(","))) == 2), max(v for s, v in r["net4"].items() if klass(tuple(int(x) for x in s.split(","))) == 3)
            print(f"p={c[0]} q={c[1]} tetrad={w3:.6f} best_triad={t3:.6f} tetrad_above={w3 > t3} law_tetrad_above={pr['3']['whole_above_next']} "
                  f"pentad={w4:.6f} best_tetrad={t4:.6f} pentad_above={w4 > t4} law_pentad_above={pr['4']['whole_above_next']}")
        return
    if a.jobs > 1:
        with ProcessPoolExecutor(a.jobs) as ex:
            rows = list(ex.map(run_cell, cells))
    else:
        rows = [run_cell(c) for c in cells]
    sc, miss = score(rows)
    print(json.dumps(sc))
    if miss:
        print(json.dumps({h: v[:6] for h, v in miss.items()}, indent=1))
    if a.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(dict(pyphi=version("pyphi"), scores=sc, misses=miss, rows=rows), indent=1))


if __name__ == "__main__":
    main()
