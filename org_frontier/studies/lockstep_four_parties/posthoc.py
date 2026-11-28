"""Post-hoc tabulation from results/results.json (found after H1-H10 were scored; descriptions, not tests).

Run from the repo root: python org_frontier/studies/lockstep_four_parties/posthoc.py [--write]
"""
import itertools
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).parent))
import run as R  # noqa: E402

HERE = Path(__file__).parent
EPS = 1e-9
res = json.loads((HERE / "results" / "results.json").read_text())
rows = res["rows"]


def stabilizer(bits):
    """How many of the 24 renamings of the parties leave the table unchanged (1 = no symmetry at all)."""
    return sum(1 for pm in R.PERM_MAP if tuple(bits[m] for m in pm) == tuple(bits))


def cycle_type(bits):
    """Cycle types of the non-identity renamings that leave the table unchanged."""
    out = []
    for p, pm in zip(R.PERMS, R.PERM_MAP):
        if p != (0, 1, 2, 3) and tuple(bits[m] for m in pm) == tuple(bits):
            seen, cyc = set(), []
            for s in range(4):
                if s in seen:
                    continue
                n, x = 0, s
                while x not in seen:
                    seen.add(x)
                    x = p[x]
                    n += 1
                cyc.append(n)
            out.append("".join(map(str, sorted(cyc, reverse=True))))
    return tuple(sorted(out))


out = {}
by_stab = defaultdict(lambda: [0, 0, 0])  # tables, bind some, bind every
for r in rows:
    k = stabilizer(R.to_bits(r["rep"]))
    t = by_stab[k]
    t[0] += r["size"]
    t[1] += r["size"] * (r["phi_some"] > EPS)
    t[2] += r["size"] * (r["phi_every"] > EPS)
out["by_symmetry_group_order"] = {str(k): dict(tables=v[0], binds_some=v[1], binds_every=v[2]) for k, v in sorted(by_stab.items())}
by_sens = defaultdict(lambda: [0, 0, 0])
for r in rows:
    k = ",".join(map(str, r["sens"]))
    t = by_sens[k]
    t[0] += r["size"]
    t[1] += r["size"] * (r["phi_some"] > EPS)
    t[2] += r["size"] * (r["phi_every"] > EPS)
out["by_influence_profile"] = {k: dict(tables=v[0], binds_some=v[1], binds_every=v[2]) for k, v in sorted(by_sens.items())}
# no-transposition-symmetry tables that bind: which other renamings fix them?
ct = Counter()
for r in rows:
    if r["klass"] == "none":
        key = ("+".join(cycle_type(R.to_bits(r["rep"]))) or "identity only", r["phi_some"] > EPS, r["phi_every"] > EPS)
        ct[key] += r["size"]
out["none_class_by_other_symmetry"] = {f"{a} | some={b} | every={c}": n for (a, b, c), n in sorted(ct.items(), key=str)}
# count-only (full) tables: table of counts
full = []
for r in rows:
    if r["klass"] == "full":
        bits = R.to_bits(r["rep"])
        prof = [bits[R.IDX[tuple([1] * k + [0] * (4 - k))]] for k in range(5)]
        full.append(dict(by_count_0_to_4=prof, phi_some=r["phi_some"], phi_every=r["phi_every"]))
out["full_by_count"] = sorted(full, key=lambda d: d["by_count_0_to_4"])
out["binding_phi_values_some"] = {str(round(k, 6)): v for k, v in sorted(Counter(round(r["phi_some"], 6) for r in rows if r["phi_some"] > EPS).items())}
if "--write" in sys.argv:
    (HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps({k: v for k, v in out.items() if k != "full_by_count"}, indent=1))
for f in out["full_by_count"]:
    print(f)
