"""Does insensitivity at the unanimous states stop a commit from binding? (see hypotheses.md)

Run from the repo root: python org_frontier/studies/unanimity_insensitive/run.py [--quick] [--write] [--jobs N]

Parties copy S (P_i' = S); S' = h(P1..Pn). A commit is "unanimity-insensitive" if h(all 0) equals h at every input
with a single 1, and h(all 1) equals h at every input with a single 0. --quick re-counts the tables at three and
four parties and the five-party count-only profiles (no Phi). The full run scores a five-party sample with
org_frontier.tie_aware.classify_rules_ties (binds = Phi under the luckiest tie choice > 1e-9).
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

from org_frontier.classifier.classifier import PHI_EPS  # noqa: E402

HERE = Path(__file__).parent
N = 5
INS = list(itertools.product((0, 1), repeat=N))
IDX = {x: i for i, x in enumerate(INS)}


def unanimity_insensitive(h, n):
    """h maps input tuples to 0/1."""
    z = tuple([0] * n)
    o = tuple([1] * n)
    lo = all(h[z] == h[tuple(1 if m == i else 0 for m in range(n))] for i in range(n))
    hi = all(h[o] == h[tuple(0 if m == i else 1 for m in range(n))] for i in range(n))
    return lo and hi


def count_ui(prof):
    """Count-only profile (h by number of ones, length n+1): unanimity-insensitive iff h0=h1 and h(n-1)=h(n)."""
    return prof[0] == prof[1] and prof[-2] == prof[-1]


def table_count(n):
    ins = list(itertools.product((0, 1), repeat=n))
    tot = ui = 0
    for bits in range(1 << (1 << n)) if n <= 3 else []:
        tot += 1
        ui += unanimity_insensitive({x: (bits >> k) & 1 for k, x in enumerate(ins)}, n)
    return tot, ui


def profiles():
    allp = [p for p in itertools.product((0, 1), repeat=N + 1) if len(set(p)) > 1]
    ui = [p for p in allp if count_ui(p)]
    non = [p for p in allp if not count_ui(p)]
    return allp, ui, non


def make_commit(spec):
    kind, val = spec
    if kind == "count":
        prof = tuple(val)
        return lambda x: prof[sum(x[:N])]
    table = tuple(val)
    return lambda x: table[IDX[tuple(x[:N])]]


def rules_of(spec):
    f = make_commit(spec)
    return [(lambda x: x[N])] * N + [f]


def random_ui_table(rng):
    t = [int(b) for b in rng.integers(0, 2, size=1 << N)]
    a, b = int(rng.integers(0, 2)), int(rng.integers(0, 2))
    t[0] = a
    for i in range(N):
        t[IDX[tuple(1 if m == i else 0 for m in range(N))]] = a
        t[IDX[tuple(0 if m == i else 1 for m in range(N))]] = b
    t[len(t) - 1] = b
    return t


def is_const(t):
    return len(set(t)) == 1


def sample():
    rng = np.random.default_rng(2812)
    allp, ui, non = profiles()
    non_idx = sorted(int(i) for i in rng.choice(len(non), size=10, replace=False))
    specs = [("count", p) for p in ui] + [("count", non[i]) for i in non_idx]
    tabs = []
    while len(tabs) < 6:
        t = random_ui_table(rng)
        if not is_const(t) and (t not in tabs):
            h = {x: t[IDX[x]] for x in INS}
            assert unanimity_insensitive(h, N)
            # skip tables that happen to be count-only (they are in the count sample already)
            if all(len({t[IDX[x]] for x in INS if sum(x) == k}) == 1 for k in range(N + 1)):
                continue
            tabs.append(t)
    specs += [("table", t) for t in tabs]
    return specs


def score(spec):
    from org_frontier.tie_aware import classify_rules_ties
    v = classify_rules_ties(rules_of(spec))
    return dict(kind=spec[0], h=list(spec[1]), ui=(count_ui(spec[1]) if spec[0] == "count" else True),
                phi_default=v.phi_default, phi_every=v.phi_every, phi_some=v.phi_some, n_tied_states=v.n_tied_states)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=3)
    a = ap.parse_args()
    t3 = table_count(3)
    allp, ui, non = profiles()
    print(f"three-party tables {t3[0]}, unanimity-insensitive {t3[1]}")
    print(f"five-party non-constant count-only profiles {len(allp)}, unanimity-insensitive {len(ui)}, other {len(non)}")
    if a.quick:
        return
    specs = sample()
    out_path = HERE / "results" / "partial.jsonl"
    done = set()
    rows = []
    if out_path.exists():
        for line in out_path.read_text().splitlines():
            r = json.loads(line)
            rows.append(r)
            done.add((r["kind"], tuple(r["h"])))
    todo = [s for s in specs if (s[0], tuple(s[1])) not in done]
    with Pool(a.jobs) as pool, open(out_path, "a") as f:
        for r in pool.imap_unordered(score, todo):
            rows.append(r)
            f.write(json.dumps(r) + "\n")
            f.flush()
            print(r["kind"], r["h"] if r["kind"] == "count" else "table", r["ui"], round(r["phi_some"], 6), flush=True)
    out = dict(pyphi_version=version("pyphi"), phi_eps=PHI_EPS, rows=rows)
    if a.write:
        (HERE / "results" / "results.json").write_text(json.dumps(out, separators=(",", ":")) + "\n")
        out_path.unlink()
    print("done", len(rows))


if __name__ == "__main__":
    main()
