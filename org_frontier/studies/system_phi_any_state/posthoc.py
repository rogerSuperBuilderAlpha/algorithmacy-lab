"""POST-HOC (written after the run showed H6 at 369/412, just under the 90% bar).
For the 412 tied cells: which of the tied best states does PyPhi pick? Compares PyPhi's specified states with the tied candidates in laws.py's value order
and tests a stated rule for every tie. Everything produced here is labelled post-hoc; nothing in the pre-registered scores changes."""
import json
import sys
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from org_frontier.studies.system_phi_any_state.laws import TIE_SPEC, lik, cell_key  # noqa: E402
import math  # noqa: E402

R = json.loads((Path(__file__).parent / "results" / "results.json").read_text())["rows"]
P = json.loads((Path(__file__).parent / "predictions.json").read_text())["cells"]


def tied_sets(m, k, p, q, x):
    n = m + 1
    st = list(product((0, 1), repeat=n))
    D = sum(lik(x, c, m, k, p, q) for c in st)
    ic = {c: (lik(x, c, m, k, p, q) / D) * math.log2(lik(x, c, m, k, p, q) / D * 2 ** n) for c in st}
    pu = {e: sum(lik(e, c, m, k, p, q) for c in st) / 2 ** n for e in st}
    ie = {e: lik(e, x, m, k, p, q) * math.log2(lik(e, x, m, k, p, q) / pu[e]) for e in st}
    tc = [c for c in st if ic[c] >= max(ic.values()) - TIE_SPEC]
    te = [e for e in st if ie[e] >= max(ie.values()) - TIE_SPEC]
    return tc, te


def s(v):
    return "".join(map(str, v))


rules = {
    "first in product order": lambda t: t[0],
    "last in product order": lambda t: t[-1],
    "first with node 0 fastest": lambda t: sorted(t, key=lambda v: tuple(reversed(v)))[0],
    "last with node 0 fastest": lambda t: sorted(t, key=lambda v: tuple(reversed(v)))[-1],
}
tot = {k: [0, 0] for k in rules}
for r in R:
    x = tuple(int(c) for c in r["x"])
    if P[cell_key(r["m"], r["k"], r["p"], r["q"], x)]["clean"]:
        continue
    tc, te = tied_sets(r["m"], r["k"], r["p"], r["q"], x)
    for name, f in rules.items():
        if len(tc) > 1:
            tot[name][1] += 1
            tot[name][0] += s(f(tc)) == r["c_star"]
        if len(te) > 1:
            tot[name][1] += 1
            tot[name][0] += s(f(te)) == r["e_star"]
out = dict(tie_rules={k: v for k, v in tot.items()})
print(json.dumps(out))
(Path(__file__).parent / "results" / "posthoc.json").write_text(json.dumps(out))

# Is PyPhi's choice always inside the tied set, and does phi depend on which one it picks?
inside = [0, 0]
for r in R:
    x = tuple(int(c) for c in r["x"])
    if P[cell_key(r["m"], r["k"], r["p"], r["q"], x)]["clean"]:
        continue
    tc, te = tied_sets(r["m"], r["k"], r["p"], r["q"], x)
    inside[1] += 1
    inside[0] += (r["c_star"] in [s(v) for v in tc]) and (r["e_star"] in [s(v) for v in te])
print("pyphi pick inside tied set:", inside)
out["pick_inside_tied_set"] = inside
(Path(__file__).parent / "results" / "posthoc.json").write_text(json.dumps(out))

# Does PyPhi's phi equal the prediction for SOME choice of tied (cause state, effect state)?  (post-hoc: predict() with forced states)
from org_frontier.studies.system_phi_any_state import laws  # noqa: E402

orders = {}
some = [0, 0]
for r in R:
    x = tuple(int(c) for c in r["x"])
    if P[cell_key(r["m"], r["k"], r["p"], r["q"], x)]["clean"]:
        continue
    m, k, p, q = r["m"], r["k"], r["p"], r["q"]
    n = m + 1
    orders.setdefault(n, laws.pyphi_order(n))
    tc, te = tied_sets(m, k, p, q, x)
    D = sum(laws.lik(x, c, m, k, p, q) for c in product((0, 1), repeat=n))
    hit = False
    for c in tc:
        for e in te:
            rows, stop = [], None
            for i, bits in enumerate(orders[n]):
                Eh = tuple(j for j in range(1, n) if bits[j])
                S = tuple(j for j in range(1, n) if bits[j * n])
                cv, ev = laws.link_values(m, k, p, q, x, c, e, D, Eh, S)
                phi = min(cv, ev)
                rows.append((phi / sum(bits), phi))
                if phi <= laws.TIE:
                    stop = i
                    break
            seen = rows
            low = min(a for a, _ in seen)
            top = max(b for a, b in seen if a - low <= laws.TIE)
            if abs(top - r["phi"]) <= 1e-6:
                hit = True
                break
        if hit:
            break
    some[1] += 1
    some[0] += hit
print("phi equals the prediction for some tied (c*, e*):", some)
out["phi_for_some_tied_pair"] = some
(Path(__file__).parent / "results" / "posthoc.json").write_text(json.dumps(out))
