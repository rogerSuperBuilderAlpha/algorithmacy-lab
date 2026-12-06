"""What mechanism makes the binding renamings come in swap pairs? (see hypotheses.md)

Run from the repo root: python org_frontier/studies/swap_mechanism/run.py [--quick] [--write]
Analysis only, on the PyPhi results stored by numbering_anatomy.
"""
import argparse, itertools, json
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parents[2]
SRC = ROOT / "org_frontier/studies/numbering_anatomy/results/results.json"
PERMS = list(itertools.permutations(range(4)))
ID = (0, 1, 2, 3)


def moved(c, p):
    bits = [(c >> i) & 1 for i in range(5)]
    new = [0] * 5
    for m in range(4):
        new[p[m]] = bits[m]
    new[4] = bits[4]
    return sum(b << i for i, b in enumerate(new))


def compose(p, g):
    return tuple(p[g[m]] for m in range(4))


def analyse(cls, eps):
    """Return (B as set of perm indices, family of (T_s, B_s))."""
    fam, phis = [], {}
    for st in cls["states"]:
        T = tuple(t[0] for t in st["ties"])
        Bs = frozenset(t[0] for t in st["ties"] if t[2] > eps)
        fam.append((T, Bs))
        for t in st["ties"]:
            phis[(len(fam) - 1, t[0])] = t[2]
    B = set()
    for k, p in enumerate(PERMS):
        best = 0.0
        for i, (T, _) in enumerate(fam):
            pick = min(T, key=lambda c: moved(c, p))
            best = max(best, phis[(i, pick)])
        if best > eps:
            B.add(k)
    return B, fam


def right_stab(B):
    Bp = {PERMS[k] for k in B}
    return [g for g in PERMS if g != ID and {compose(p, g) for p in Bp} == Bp]


def left_stab(B):
    Bp = {PERMS[k] for k in B}
    return [g for g in PERMS if g != ID and {compose(g, p) for p in Bp} == Bp]


def m1(fam, g):
    return all(moved(c, g) == c for T, _ in fam for c in T)


def m2(fam, g):
    f = {(frozenset(T), frozenset(Bs)) for T, Bs in fam}
    h = {(frozenset(moved(c, g) for c in T), frozenset(moved(c, g) for c in Bs)) for T, Bs in fam}
    return f == h


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    res = json.loads(SRC.read_text())
    eps = res["phi_eps"]
    print(f"classes {len(res['classes'])}; renamings {len(PERMS)}")
    if a.quick:
        return
    rows, pairs = [], []
    for c in res["classes"]:
        B, fam = analyse(c, eps)
        rs, ls = right_stab(B), left_stab(B)
        sens = 0 < len(B) < 24
        rows.append(dict(rep=c["rep"], size=len(B), sensitive=sens, right=[list(g) for g in rs], left_count=len(ls),
                         m1_any=any(m1(fam, g) for g in rs), m2_any=any(m2(fam, g) for g in rs),
                         m2_any_nonidentity=any(m2(fam, g) for g in PERMS if g != ID)))
        if sens:
            pairs += [dict(rep=c["rep"], g=list(g), m1=m1(fam, g), m2=m2(fam, g), left=len(ls) > 0) for g in rs]
    sens = [r for r in rows if r["sensitive"]]
    others = [r for r in rows if not r["sensitive"]]
    only_right = [r for r in sens if r["left_count"] == 0]
    only_right_pairs = [p for p in pairs if p["rep"] in {r["rep"] for r in only_right}]
    scored = dict(
        sensitive=len(sens), pairs=len(pairs), pairs_m1=sum(p["m1"] for p in pairs), pairs_m2=sum(p["m2"] for p in pairs),
        classes_with_m2_element=sum(r["m2_any"] for r in sens), classes_with_m1_element=sum(r["m1_any"] for r in sens),
        others=len(others), others_with_nonidentity_m2=sum(r["m2_any_nonidentity"] for r in others),
        only_right_classes=len(only_right),
        only_right_classes_explained=sum(all(p["m2"] for p in only_right_pairs if p["rep"] == r["rep"]) for r in only_right),
        only_right_pairs=len(only_right_pairs), only_right_pairs_m2=sum(p["m2"] for p in only_right_pairs))
    print(json.dumps(scored, indent=1))
    if a.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(dict(scored=scored, rows=rows, pairs=pairs), separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()
