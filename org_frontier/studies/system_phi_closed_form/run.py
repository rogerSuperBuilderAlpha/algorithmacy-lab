"""PyPhi's full system analysis of an all-yes threshold hub against the closed form in laws.py.

Run from the repo root: python org_frontier/studies/system_phi_closed_form/run.py [--quick] [--write] [--jobs N]
Hypotheses and predictions: hypotheses.md, predictions.json (the first commit on the study branch), before this ran.
"""
import argparse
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

from org_frontier.studies.system_phi_closed_form.laws import cells  # noqa: E402
from org_frontier.studies.system_phi_from_links.laws import cut_matrices  # noqa: E402
from org_frontier.studies.system_phi_from_links.run import bits, build, enumerate_cuts  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
PRED = json.loads((Path(__file__).parent / "predictions.json").read_text())


def run_cell(cell):
    m, k, p, q = cell
    n = m + 1
    sub = build(m, k, p, q)
    sia = new_big_phi.sia(sub)
    part = getattr(sia, "partition", None)
    reported = bits(part.cut_matrix(n)) if part is not None and hasattr(part, "cut_matrix") else None
    cph = getattr(getattr(sia, "cause", None), "phi", None)
    eph = getattr(getattr(sia, "effect", None), "phi", None)
    return dict(m=m, k=k, p=p, q=q, phi=float(sia.phi), normalized_phi=float(sia.normalized_phi), cause=None if cph is None else float(cph),
                effect=None if eph is None else float(eph), reported=reported)


def family(b, m):
    n = m + 1
    e = sum(1 for j in range(1, n) if b[j] == "1")
    s = sum(1 for j in range(1, n) if b[j * n] == "1")
    return e, s, sum(int(c) for c in b)


def score(rows, counts):
    sc, miss = {}, {}

    def rec(h, ok, lab):
        sc.setdefault(h, [0, 0])
        sc[h][1] += 1
        if ok:
            sc[h][0] += 1
        else:
            miss.setdefault(h, []).append(lab)

    fam = {}
    for r in rows:
        m, k, p, q = r["m"], r["k"], r["p"], r["q"]
        pr = PRED["cells"][f"{m},{k},{p},{q}"]
        lab = f"m={m} k={k} p={p} q={q}"
        if k < m:
            rec("H6", abs(r["phi"]) <= 1e-9, lab + f" phi={r['phi']}")
            continue
        rec("H1", abs(r["phi"] - pr["phi"]) <= 1e-6, lab + f" obs={r['phi']:.6f} pred={pr['phi']:.6f}")
        rec("H2", abs(r["normalized_phi"] - pr["score"]) <= 1e-9, lab + f" obs={r['normalized_phi']:.9f} pred={pr['score']:.9f}")
        e, s, N = family(r["reported"], m) if r["reported"] else (None, None, None)
        want = (m, 0, m * m) if pr["family"] == "hub->people" else (0, m, m * m)
        fam[(m, p, q)] = "hub->people" if (e, s) == (m, 0) else ("people->hub" if (e, s) == (0, m) else "other")
        rec("H3", (e, s, N) == want, lab + f" obs (e,s,N)=({e},{s},{N}) want={want}")
        ok = (r["cause"] is not None and abs(r["cause"] - pr["cause"]) <= 1e-6 and abs(r["effect"] - pr["effect"]) <= 1e-6
              and ((r["cause"] < r["effect"]) == (pr["binding"] == "cause")))
        rec("H4", ok, lab + f" cause obs={r['cause']} pred={pr['cause']} effect obs={r['effect']} pred={pr['effect']}")
    for f in PRED["flank"]:
        for key, want in (("below", "people->hub"), ("above", "hub->people")):
            got = fam.get((f["m"], f["p"], f[key]))
            rec("H5", got == want, f"m={f['m']} p={f['p']} q={f[key]} got={got} want={want}")
    for n_, nn in ((3, 22), (6, 7896)):
        rec("H7", counts[n_][0] == nn and counts[n_][1], f"n={n_} pyphi={counts[n_][0]} expected={nn} set_equal={counts[n_][1]}")
    return sc, miss


def cut_counts():
    out = {}
    for n_ in (3, 6):
        sub = build(n_ - 1, n_ - 1, 0.05, 0.10)
        order = enumerate_cuts(sub)
        out[n_] = (len(set(order)), set(order) == {"".join(map(str, c)) for c in cut_matrices(n_)})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    a = ap.parse_args()
    if a.quick:
        for cell in [(3, 3, 0.05, 0.0693), (2, 1, 0.05, 0.10)]:
            r = run_cell(cell)
            pr = PRED["cells"][",".join(map(str, cell))]
            print(f"m={cell[0]} k={cell[1]} p={cell[2]} q={cell[3]} phi obs={r['phi']:.6f} pred={pr['phi']:.6f}")
        return
    cs = cells()
    if a.jobs > 1:
        with ProcessPoolExecutor(a.jobs) as ex:
            rows = list(ex.map(run_cell, cs))
    else:
        rows = [run_cell(c) for c in cs]
    counts = cut_counts()
    sc, miss = score(rows, counts)
    for h in sorted(sc):
        print(f"{h}: {sc[h][0]}/{sc[h][1]}")
        for lab in miss.get(h, [])[:8]:
            print("   miss:", lab)
    if a.write:
        out = Path(__file__).parent / "results"
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(pyphi=version("pyphi"), scores=sc, misses=miss, cut_counts={str(k_): list(v) for k_, v in counts.items()}, rows=rows), separators=(",", ":")))


if __name__ == "__main__":
    main()
