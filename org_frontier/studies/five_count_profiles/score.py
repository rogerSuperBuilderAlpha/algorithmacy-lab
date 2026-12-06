"""Score hypotheses.md from the stored five_party_ties results (no PyPhi). Run from the repo root:
python org_frontier/studies/five_count_profiles/score.py [--write]"""
import json, sys
from pathlib import Path

HERE = Path(__file__).parent
SRC = HERE.parent / "five_party_ties" / "results" / "results.json"
EPS = 1e-9


def kind(p):
    c = [int(ch) for ch in p]
    return c


rows = {r["profile"]: r for r in json.loads(SRC.read_text())["rows"] if r["group"] == "symmetric"}


def prof(f):
    return "".join(str(int(f(c))) for c in range(6))


def comp(p):
    return "".join("1" if ch == "0" else "0" for ch in p)


def flip(p):
    return comp(p)[::-1]


M = set()
for k in (2, 3, 4):
    M.add(prof(lambda c, k=k: c >= k))
for k in (2, 3):
    M.add(prof(lambda c, k=k: c == k))
M |= {comp(p) for p in list(M)}
binds = {p: r["phi_tie_max"] > EPS for p, r in rows.items()}
out = dict(
    n_profiles=len(rows), n_bind=sum(binds.values()), n_not_bind=len(rows) - sum(binds.values()),
    M=sorted(M), M_size=len(M), M_fail_to_bind=sum(1 for p in M if not binds[p]),
    nonbinders=sorted(p for p in rows if not binds[p]),
    nonbinders_outside_M=sorted(p for p in rows if not binds[p] and p not in M),
    binders_inside_M=sorted(p for p in M if binds[p]),
    ands=dict(AND5="000001", OR5="011111", NOR5="100000", NAND5="111110"),
    ands_bind=sum(1 for p in ("000001", "011111", "100000", "111110") if binds[p]),
    flip_tie_max_equal=sum(1 for p in rows if abs(rows[p]["phi_tie_max"] - rows[flip(p)]["phi_tie_max"]) <= 1e-6),
    flip_default_equal=sum(1 for p in rows if abs(rows[p]["phi"] - rows[flip(p)]["phi"]) <= 1e-6),
    flip_binding_equal=sum(1 for p in rows if binds[p] == binds[flip(p)]),
    flip_fixed_points=sorted(p for p in rows if flip(p) == p),
)
print(json.dumps(out, indent=1))
if "--write" in sys.argv:
    (HERE / "results" / "score.json").write_text(json.dumps(out, indent=1))
