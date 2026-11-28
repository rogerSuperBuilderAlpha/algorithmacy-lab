"""Three-node family orbits: tie-aware verdicts on all 4,096 forms (see hypotheses.md).

Run from the repo root: python org_frontier/studies/three_node_orbits/run.py [--quick] [--write] [--jobs N]
"""
import argparse
import itertools
import json
import os
import sys
import warnings
from importlib.metadata import version
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")
warnings.filterwarnings("ignore")

from org_frontier.classifier.classifier import PHI_EPS  # noqa: E402
from org_frontier.tie_aware import classify_rules_ties  # noqa: E402

INS = [(1, 2), (0, 2), (0, 1)]  # node 0 = W reads (S, C); node 1 = S reads (W, C); node 2 = C reads (W, S)
GROUP = [(p, f) for p in itertools.permutations(range(3)) for f in itertools.product((0, 1), repeat=3)]


def tables(code):
    return (code & 15, (code >> 4) & 15, (code >> 8) & 15)


def ev(m, a, b):
    return (m >> (a | (b << 1))) & 1


def family_rules(code):
    t = tables(code)
    return [(lambda x, i=i: ev(t[i], x[INS[i][0]], x[INS[i][1]])) for i in range(3)]


def next_state(code, s):
    t = tables(code)
    x = [(s >> i) & 1 for i in range(3)]
    return tuple(ev(t[i], x[INS[i][0]], x[INS[i][1]]) for i in range(3))


def code_of(nxt):
    out = []
    for i in range(3):
        m = 0
        for a in (0, 1):
            for b in (0, 1):
                vals = {nxt[s][i] for s in range(8)
                        if ((s >> INS[i][0]) & 1) == a and ((s >> INS[i][1]) & 1) == b}
                if len(vals) != 1:
                    return None
                m |= vals.pop() << (a | (b << 1))
        out.append(m)
    return out[0] | (out[1] << 4) | (out[2] << 8)


def transform(code, perm, flip):
    """New node j is old node perm[j], with its value xored by flip[j]."""
    nxt = {s: next_state(code, s) for s in range(8)}
    new = {}
    for s in range(8):
        x = [(s >> i) & 1 for i in range(3)]
        old = [0] * 3
        for j in range(3):
            old[perm[j]] = x[j] ^ flip[j]
        y = nxt[sum(old[i] << i for i in range(3))]
        new[s] = tuple(y[perm[j]] ^ flip[j] for j in range(3))
    return code_of(new)


def orbits():
    seen, out = {}, []
    for c in range(4096):
        if c in seen:
            continue
        o = sorted({transform(c, p, f) for p, f in GROUP})
        assert None not in o
        for x in o:
            seen[x] = len(out)
        out.append(o)
    return out, seen


def depends(m, k):
    return any(ev(m, *((a, b) if k == 0 else (b, a))) != ev(m, *((1 - a, b) if k == 0 else (b, 1 - a)))
               for a in (0, 1) for b in (0, 1))


def reads_edges(code):
    return {(INS[i][k], i) for i, m in enumerate(tables(code)) for k in range(2) if depends(m, k)}


def strongly_connected(code):
    edges = reads_edges(code)
    for s in range(3):
        r, ch = {s}, True
        while ch:
            ch = False
            for a, b in edges:
                if a in r and b not in r:
                    r.add(b)
                    ch = True
        if len(r) < 3:
            return False
    return True


def node_type(m):
    """constant / one-input / XOR-type / AND-type for a two-input function table."""
    if m in (0, 15):
        return "const"
    if depends(m, 0) != depends(m, 1):
        return "one-input"
    return "xor" if m in (6, 9) else "and"


def read_form(code):
    v = classify_rules_ties(family_rules(code))
    return dict(code=code, phi_default=v.phi_default, phi_every=v.phi_every, phi_some=v.phi_some,
                n_tied_states=v.n_tied_states)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=4)
    args = ap.parse_args()
    orbs, orb_of = orbits()
    sc = [strongly_connected(c) for c in range(4096)]
    sizes = sorted({len(o) for o in orbs})
    print(f"orbits: {len(orbs)} sizes {sizes}; strongly connected forms {sum(sc)}")
    codes = [orbs[i][0] for i in range(0, len(orbs), 14)] if args.quick else list(range(4096))
    with Pool(args.jobs) as pool:
        rows = pool.map(read_form, codes, chunksize=8)
    by = {r["code"]: r for r in rows}
    tri = [r for r in rows if r["phi_some"] > PHI_EPS]
    print(f"forms {len(rows)}: default {sum(r['phi_default'] > PHI_EPS for r in rows)} "
          f"some {len(tri)} every {sum(r['phi_every'] > PHI_EPS for r in rows)}")
    if args.quick:
        return
    bad_orbit = []
    for i, o in enumerate(orbs):
        rs = [by[c] for c in o]
        if (len({r["phi_some"] > PHI_EPS for r in rs}) > 1 or len({r["phi_every"] > PHI_EPS for r in rs}) > 1
                or max(r["phi_some"] for r in rs) - min(r["phi_some"] for r in rs) > 1e-6
                or max(r["phi_every"] for r in rs) - min(r["phi_every"] for r in rs) > 1e-6):
            bad_orbit.append(i)
    exc = [r["code"] for r in tri if not sc[r["code"]]]
    sc_dyadic = [c for c in range(4096) if sc[c] and by[c]["phi_some"] <= PHI_EPS]
    dep = [r["code"] for r in rows if (r["phi_some"] > PHI_EPS) != (r["phi_every"] > PHI_EPS)]
    val = [r["code"] for r in rows if abs(r["phi_some"] - r["phi_every"]) > 1e-6]
    n_default = sum(r["phi_default"] > PHI_EPS for r in rows)
    distinct = sorted({round(r["phi_some"], 6) for r in tri})
    h = {"H1": len(orbs) == 112 and sizes == [2, 6, 8, 12, 16, 24, 48],
         "H2": not bad_orbit,
         "H3": not exc and len(sc_dyadic) == 288,
         "H4": not dep and not val and n_default == 2288 and len(tri) == 2288,
         "H5": 3 <= len(distinct) <= 12}
    print(f"orbits with a disagreement: {len(bad_orbit)}")
    print(f"binding but not strongly connected: {len(exc)}; strongly connected non-binding: {len(sc_dyadic)}")
    print(f"tie-dependent forms: {len(dep)}; forms whose value moves with tie choice: {len(val)}")
    print(f"distinct max-phi values among binding forms: {len(distinct)} {distinct}")
    for k, ok in h.items():
        print(f"{k}: {'SUPPORTED' if ok else 'REFUTED'}")
    # post-hoc: characterize the strongly connected non-binders
    ty = lambda c: tuple(sorted(node_type(m) for m in tables(c)))
    from collections import Counter
    post = dict(
        non_binder_orbits=sorted({orb_of[c] for c in sc_dyadic}),
        non_binder_type_counts={"/".join(k): v for k, v in sorted(Counter(ty(c) for c in sc_dyadic).items())},
        binder_type_counts={"/".join(k): v for k, v in sorted(Counter(
            ty(r["code"]) for r in tri if sc[r["code"]]).items())})
    print("post-hoc non-binder node-type signatures (sorted types):", post["non_binder_type_counts"])
    print("post-hoc binder node-type signatures:", post["binder_type_counts"])
    print(f"post-hoc non-binder orbits: {len(post['non_binder_orbits'])}")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS,
            hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
            n_orbits=len(orbs), orbit_sizes=sizes, strongly_connected=sum(sc),
            orbits_with_disagreement=bad_orbit, binding_not_strongly_connected=exc,
            strongly_connected_non_binders=sc_dyadic, distinct_phi=distinct, post_hoc=post,
            orbit_of_code=[orb_of[c] for c in range(4096)], rows=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
