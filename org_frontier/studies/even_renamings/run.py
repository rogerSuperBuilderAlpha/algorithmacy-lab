"""Why is the number of binding renamings always even? (see hypotheses.md)

Run from the repo root: python org_frontier/studies/even_renamings/run.py [--quick] [--write]
Analysis only: reads the PyPhi results stored by numbering_anatomy and applies its renaming model.
"""
import argparse, itertools, json, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parents[2]
SRC = ROOT / "org_frontier/studies/numbering_anatomy/results/results.json"
PERMS = list(itertools.permutations(range(4)))
INDEX = {p: k for k, p in enumerate(PERMS)}


def moved(c, p):
    bits = [(c >> i) & 1 for i in range(5)]
    new = [0] * 5
    for m in range(4):
        new[p[m]] = bits[m]
    new[4] = bits[4]
    return sum(b << i for i, b in enumerate(new))


def binding_set(cls, eps):
    out = set()
    for k, p in enumerate(PERMS):
        best = 0.0
        for st in cls["states"]:
            pick = min(st["ties"], key=lambda t: moved(t[0], p))
            best = max(best, pick[2])
        if best > eps:
            out.add(k)
    return out


def compose(p, g):  # (p o g)[m] = p[g[m]]
    return tuple(p[g[m]] for m in range(4))


def stabilisers(B):
    Bp = {PERMS[k] for k in B}
    right = [g for g in PERMS if {compose(p, g) for p in Bp} == Bp]
    left = [g for g in PERMS if {compose(g, p) for p in Bp} == Bp]
    return len(right), len(left)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    res = json.loads(SRC.read_text())
    classes, eps = res["classes"], res["phi_eps"]
    print(f"classes {len(classes)}; renamings {len(PERMS)}")
    if a.quick:
        return
    rows = []
    for c in classes:
        B = binding_set(c, eps)
        r, l = stabilisers(B)
        rows.append(dict(rep=c["rep"], size=len(B), right=r, left=l, binding=sorted(B)))
    sens = [r for r in rows if 0 < r["size"] < 24]
    s_big = [r for r in sens if r["size"] in (10, 14)]
    s_mid = [r for r in sens if r["size"] in (4, 8, 12)]
    scored = dict(
        classes=len(rows), empty=sum(r["size"] == 0 for r in rows), full=sum(r["size"] == 24 for r in rows),
        sensitive=len(sens),
        right_nontrivial=sum(r["right"] >= 2 for r in sens), left_nontrivial=sum(r["left"] >= 2 for r in sens),
        either_nontrivial=sum(max(r["right"], r["left"]) >= 2 for r in sens),
        sizes_10_14=len(s_big), sizes_10_14_exactly2=sum(max(r["right"], r["left"]) == 2 for r in s_big),
        sizes_4_8_12=len(s_mid), sizes_4_8_12_at_least4=sum(max(r["right"], r["left"]) >= 4 for r in s_mid))
    post = dict(
        stabiliser_sizes=dict(sorted(Counter(str((r["size"], r["right"], r["left"])) for r in sens).items())),
        both_nontrivial=sum(r["right"] >= 2 and r["left"] >= 2 for r in sens),
        only_right=sum(r["right"] >= 2 and r["left"] < 2 for r in sens),
        only_left=sum(r["left"] >= 2 and r["right"] < 2 for r in sens))
    out = dict(scored=scored, post_hoc=post, rows=rows)
    print(json.dumps(dict(scored=scored, post_hoc=post), indent=1))
    if a.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(out, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()
