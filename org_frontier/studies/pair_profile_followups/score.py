"""Score pair_profile_followups against hypotheses.md.

python org_frontier/studies/pair_profile_followups/score.py
"""
import csv, os
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
EPS = 1e-6


def load(name, nums):
    rows = list(csv.DictReader(open(os.path.join(HERE, "results", name))))
    for r in rows:
        r["n"], r["fA"], r["fB"], r["fM"] = int(r["n"]), int(r["fA"]), int(r["fB"]), int(r["fM"])
        r["unr"] = sum(1 for k in nums if r[k] == "unreachable")
        for k in nums:
            r[k] = 0.0 if r[k] == "unreachable" else float(r[k])
    return rows


def v(b):
    return "SUPPORTED" if b else "REFUTED"


def both(fm):
    da = any(((fm >> (a | (b << 1))) & 1) != ((fm >> ((1 - a) | (b << 1))) & 1) for a in (0, 1) for b in (0, 1))
    db = any(((fm >> (a | (b << 1))) & 1) != ((fm >> (a | ((1 - b) << 1))) & 1) for a in (0, 1) for b in (0, 1))
    return da and db


def xor_cell(r):
    return r["fM"] in (6, 9) and r["fA"] in (2, 3) and r["fB"] in (2, 3)


def shares(rows, keyf):
    prof = defaultdict(list)
    for r in rows:
        prof[keyf(r)].append(r["triad"])
    return {p: vs for p, vs in prof.items() if max(vs) - min(vs) > EPS}


# ---------------- Part R ----------------
allR = list(csv.DictReader(open(os.path.join(HERE, "results", "part_R.csv"))))
R = load("part_R.csv", ["triad", "AM", "MB", "AB", "rAM", "rMB", "rAB"])
raw = {(int(a["n"]), a["state"]): a for a in allR}
cells = [r for r in R if all(raw[(r["n"], r["state"])][k] != "unreachable" for k in ("AM", "MB", "AB"))]
pair_unr_only = len(R) - len(cells)
print(f"PART R: triad-reachable cells {len(R)}; cells with triad and all three held pairs accepted (the #1430 set) {len(cells)}; "
      f"triad-reachable but a held pair rejected {pair_unr_only}")
print(f"  random-background pairs rejected by PyPhi (counted as 0), in the {len(cells)} cells: {sum(int(r['r_unreachable']) > 0 for r in cells)} cells")

ctrl = [r for r in cells if r["fM"] in (0, 5, 10, 15)]
bad = [r for r in ctrl if abs(r["rAM"] - r["AM"]) > EPS]
print(f"RC fM ignores B: {len(ctrl)} cells, random-B pair AM differs from held-B pair AM in {len(bad)} -> {'PASS' if not bad else 'FAIL'}")

xor = [r for r in cells if xor_cell(r) and r["triad"] > EPS and max(r["AM"], r["MB"], r["AB"]) <= EPS]
b = [r for r in xor if max(r["rAM"], r["rMB"], r["rAB"]) > EPS]
print(f"R1 XOR/XNOR cells {len(xor)}; with a random-background pair > 0: {len(b)} -> {v(len(xor) == 16 and not b)}")

ties = [r for r in cells if abs(r["triad"] - 2) <= EPS and abs(r["AM"] - 2) <= EPS and abs(r["MB"] - 2) <= EPS]
best = [max(r["rAM"], r["rMB"], r["rAB"]) for r in ties]
print(f"R2 tie cells {len(ties)}; best random-background pair < 2.0 in {sum(x < 2 - EPS for x in best)}/{len(ties)} -> {v(len(ties) == 8 and all(x < 2 - EPS for x in best))}")
print("   tie-cell random-background pairs (n state rAM rMB rAB): " + "; ".join(f"{r['n']} {r['state']} {r['rAM']:.6f} {r['rMB']:.6f} {r['rAB']:.6f}" for r in ties))

h3 = [r for r in cells if abs(r["rAB"]) > EPS]
print(f"R3 random-background phi_AB != 0: {len(h3)}/{len(cells)} -> {v(not h3)}")

m = shares(cells, lambda r: (round(r["rAM"], 6), round(r["rMB"], 6), round(r["rAB"], 6)))
print(f"R4 random-background profiles shared by cells with different triad phi: {len(m)} -> {v(len(m) > 0)}")
for p in sorted(m, key=lambda p: -len(m[p])):
    print(f"   profile rAM={p[0]:.6f} rMB={p[1]:.6f} rAB={p[2]:.6f}: {len(m[p])} cells, triad values {sorted(set(round(x, 6) for x in m[p]))}")

dist = sorted(set((round(r["rAM"], 6), round(r["rMB"], 6), round(r["rAB"], 6)) for r in cells))
print(f"D1 distinct random-background profiles {len(dist)}; distinct random pair values {sorted(set(x for p in dist for x in p))}")
print(f"D2 cells where a random-background pair beats the triad: {sum(max(r['rAM'], r['rMB'], r['rAB']) > r['triad'] + EPS for r in cells)}")
print(f"D3 cells with triad phi > 0: {sum(r['triad'] > EPS for r in cells)}; with a random-background pair > 0: {sum(max(r['rAM'], r['rMB'], r['rAB']) > EPS for r in cells)}")

ex = [r for r in R if r not in cells]
print(f"D4 triad-reachable cells where PyPhi rejected a held pair: {len(ex)}; of these triad phi > 0: {sum(r['triad'] > EPS for r in ex)}, "
      f"rejected pairs by name AM/MB/AB: {sum(raw[(r['n'], r['state'])]['AM'] == 'unreachable' for r in ex)}/{sum(raw[(r['n'], r['state'])]['MB'] == 'unreachable' for r in ex)}/{sum(raw[(r['n'], r['state'])]['AB'] == 'unreachable' for r in ex)}; "
      f"distinct triad values {sorted(set(round(r['triad'], 6) for r in ex))}")
D4 = [r for r in ex if r["triad"] > EPS]
print(f"D5 triad-positive cells among the rejected-pair cells with the accepted pairs all 0: {sum(1 for r in D4 if max(r['AM'], r['MB'], r['AB']) <= EPS)}/{len(D4)}")

pos_all = [r for r in R if r["triad"] > EPS]
print(f"D6 triad-reachable cells {len(R)}; with triad phi > 0: {len(pos_all)} (0.5: {sum(abs(r['triad'] - 0.5) <= EPS for r in pos_all)}, 2.0: {sum(abs(r['triad'] - 2) <= EPS for r in pos_all)}); "
      f"with triad phi > 0 and every accepted pair 0: {sum(max(r['AM'], r['MB'], r['AB']) <= EPS for r in pos_all)}")

# ---------------- Part N ----------------
tie_keys = {(r["n"], r["state"]) for r in ties}
ks = ["triad", "AM", "MB", "AB"]
N = {e: load(f"part_N_e{e}.csv", ks) for e in ("0.05", "0.10", "0.20")}
print()
print("PART N:")
c = {e: [r for r in N[e] if r["n"] == 138 and r["state"] == "111"][0]["triad"] for e in N}
want = {"0.05": 1.533412, "0.10": 1.155438, "0.20": 0.610634}
okc = all(abs(c[e] - want[e]) < EPS for e in N)
print("NC copy/AND/copy (138) at 111: " + ", ".join(f"e={e} {c[e]:.6f}" for e in N) + f" -> {'PASS' if okc else 'FAIL'}")

n10 = N["0.10"]
print(f"   e=0.10 cells {len(n10)}; pair subsystems rejected as unreachable (counted as 0): {sum(r['unr'] for r in n10)}; triad rejected: 0")


def gap(rows):
    sel = [r for r in rows if xor_cell(r) and r["fM"] in (6, 9)]
    ok = [r for r in sel if r["triad"] > max(r["AM"], r["MB"], r["AB"]) + EPS]
    return sel, ok


sel, ok = gap(n10)
print(f"N1 e=0.10 XOR/XNOR cells {len(sel)}; triad > best pair in {len(ok)} -> {v(len(sel) == 64 and len(ok) == 64)}")
t = [r for r in n10 if (r["n"], r["state"]) in tie_keys]
tok = [r for r in t if r["triad"] > max(r["AM"], r["MB"], r["AB"]) + EPS]
print(f"N2 e=0.10 tie cells {len(t)}; triad > best pair in {len(tok)} -> {v(len(t) == 8 and len(tok) == 8)}")
h3 = [r for r in n10 if abs(r["AB"]) > EPS]
print(f"N3 e=0.10 phi_AB != 0: {len(h3)}/{len(n10)} -> {v(not h3)}")
pos = [r for r in n10 if r["triad"] > EPS]
bad = [r for r in pos if not (both(r["fM"]) and r["fA"] in (2, 3) and r["fB"] in (2, 3))]
print(f"N4 e=0.10 triad phi > 0 cells {len(pos)}; outside the predicted rules {len(bad)} -> {v(not bad)}")
if bad:
    print("   outside: " + "; ".join(f"{r['n']}({r['fA']},{r['fB']},{r['fM']}) {r['state']} {r['triad']:.6f}" for r in bad[:10]))
m = shares(n10, lambda r: (round(r["AM"], 6), round(r["MB"], 6), round(r["AB"], 6)))
print(f"N5 e=0.10 pair profiles shared by cells with different triad phi: {len(m)} -> {v(len(m) > 0)}")
for p in sorted(m, key=lambda p: -len(m[p]))[:5]:
    print(f"   profile AM={p[0]:.6f} MB={p[1]:.6f} AB={p[2]:.6f}: {len(m[p])} cells, {len(set(round(x, 6) for x in m[p]))} distinct triad values")
res = []
for e in ("0.05", "0.20"):
    sel, ok = gap(N[e])
    res.append((e, len(sel), len(ok)))
    print(f"   e={e} XOR/XNOR cells {len(sel)}; triad > best pair in {len(ok)}")
print(f"N6 gap at e=0.05 and e=0.20 -> {v(all(s == 64 and o == 64 for _, s, o in res))}")

print()
print("DESCRIPTIVE:")
for e in ("0.05", "0.10", "0.20"):
    sel, _ = gap(N[e])
    rat = [r["triad"] / max(r["AM"], r["MB"], r["AB"]) for r in sel if max(r["AM"], r["MB"], r["AB"]) > EPS]
    tt = [r for r in N[e] if (r["n"], r["state"]) in tie_keys]
    tr = [r["triad"] / max(r["AM"], r["MB"]) for r in tt if max(r["AM"], r["MB"]) > EPS]
    xv = [r["triad"] for r in sel]
    xp = [max(r["AM"], r["MB"], r["AB"]) for r in sel]
    print(f"e={e}: XOR/XNOR triad phi range {min(xv):.6f}..{max(xv):.6f}, best pair range {min(xp):.6f}..{max(xp):.6f}"
          + (f", triad/best-pair ratio {min(rat):.3f}..{max(rat):.3f}" if rat else "")
          + (f"; tie cells triad/best-pair ratio {min(tr):.3f}..{max(tr):.3f}" if tr else "")
          + f"; cells where a pair beats the triad (all rows): {sum(max(r['AM'], r['MB'], r['AB']) > r['triad'] + EPS for r in N[e])}/{len(N[e])}"
          + f"; negative triad values: {sum(r['triad'] < -EPS for r in N[e])}")

for e in ("0.05", "0.10", "0.20"):
    sel, _ = gap(N[e])
    p = [r for r in sel if r["triad"] > EPS]
    ng = [r for r in sel if r["triad"] < -EPS]
    print(f"e={e} XOR/XNOR cells: triad > 0 in {len(p)} (values {sorted(set(round(r['triad'], 6) for r in p))}), triad < 0 in {len(ng)} (values {sorted(set(round(r['triad'], 6) for r in ng))}), "
          f"triad > best pair in {sum(r['triad'] > max(r['AM'], r['MB'], r['AB']) + EPS for r in sel)}; positive-state cells with every pair 0: {sum(max(r['AM'], r['MB'], r['AB']) <= EPS for r in p)}/{len(p)}")
    tt = [r for r in N[e] if (r["n"], r["state"]) in tie_keys]
    print(f"e={e} tie cells (n state triad AM MB): " + "; ".join(f"{r['n']} {r['state']} {r['triad']:.6f} {r['AM']:.6f} {r['MB']:.6f}" for r in tt))
    neg = [r for r in N[e] if r["triad"] < -EPS]
    print(f"e={e} all cells with triad < 0: {len(neg)} of {len(N[e])}; min {min(r['triad'] for r in N[e]):.6f}")
