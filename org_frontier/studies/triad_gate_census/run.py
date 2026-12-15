"""triad_gate_census: all 16 two-input mediator gates x 4 party readout polarities, exact IIT-4.0.

python -m org_frontier.studies.triad_gate_census.run            # print, both noise settings
python -m org_frontier.studies.triad_gate_census.run --write    # also save results/results.json
python -m org_frontier.studies.triad_gate_census.run --quick    # deterministic only
Hypotheses fixed in hypotheses.md (Dec 7 commit 6de980c0) before this file existed.
"""
import argparse
import json
from pathlib import Path

import pyphi
from pyphi import new_big_phi

from foundations.proxy_audit.exact_phi import reachable_states
from org_frontier.studies.triad_gate_census._core import analyze, noisy_tpm, numeric_cm

LABELS = ("W", "S", "C")
TOL = 1e-9


def f_of(g):
    return lambda w, c: (g >> (w + 2 * c)) & 1


def gate_name(g):
    return "".join(str((g >> i) & 1) for i in range(4))  # f(0,0) f(1,0) f(0,1) f(1,1)


def kind(g):
    f = f_of(g)
    dw = any(f(0, c) != f(1, c) for c in (0, 1))
    dc = any(f(w, 0) != f(w, 1) for w in (0, 1))
    if not (dw and dc):
        return "one-or-none"
    return "and-type" if bin(g).count("1") in (1, 3) else "parity"


def sab(g):
    """sigma, a, b with f = sigma ^ ((W^a) & (C^b)) for an AND-type gate."""
    f = f_of(g)
    sigma = 0 if bin(g).count("1") == 1 else 1
    (w0, c0), = [(w, c) for w in (0, 1) for c in (0, 1) if f(w, c) != sigma]
    return sigma, 1 - w0, 1 - c0


def rules(g, pw, pc):
    f = f_of(g)
    return [lambda x: x[1] ^ pw, lambda x: f(x[0], x[2]), lambda x: x[1] ^ pc]


def g_from(fn):
    return sum(fn(w, c) << (w + 2 * c) for w in (0, 1) for c in (0, 1))


def moves(key):
    g, pw, pc = key
    f = f_of(g)
    return [
        (g_from(lambda w, c: f(1 - w, c)), 1 - pw, pc),          # relabel W
        (g_from(lambda w, c: f(w, 1 - c)), pw, 1 - pc),          # relabel C
        (g_from(lambda w, c: 1 - f(w, c)), 1 - pw, 1 - pc),      # relabel S
        (g_from(lambda w, c: f(c, w)), pc, pw),                  # swap W and C
    ]


def orbits(keys):
    parent = {k: k for k in keys}

    def find(k):
        while parent[k] != k:
            k = parent[k]
        return k
    for k in keys:
        for m in moves(k):
            parent[find(m)] = find(k)
    out = {}
    for k in keys:
        out.setdefault(find(k), []).append(k)
    return list(out.values())


def pair_complexes(key):
    """Two-node maximal complexes (members, phi) at each reachable state, deterministic."""
    t = noisy_tpm(rules(*key), (0.0,) * 3)
    net = pyphi.Network(t, cm=numeric_cm(t), node_labels=LABELS)
    seen = set()
    for i in reachable_states(t, 3):
        st = tuple((i >> k) & 1 for k in range(3))
        mc = new_big_phi.maximal_complex(net, st)
        if not isinstance(mc, new_big_phi.NullPhiStructure) and len(mc.node_indices) == 2 \
                and abs(float(mc.phi) - 2.0) < 1e-6:
            seen.add("+".join(LABELS[j] for j in mc.node_indices))
    return sorted(seen)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--quick", action="store_true", help="deterministic setting only")
    a = ap.parse_args()
    etas = (0.0,) if a.quick else (0.0, 0.1)
    keys = [(g, pw, pc) for g in range(16) for pw in (0, 1) for pc in (0, 1)]
    res = {}
    for eta in etas:
        for k in keys:
            g, pw, pc = k
            r = analyze(noisy_tpm(rules(*k), (eta,) * 3), LABELS)
            r.update(eta=eta, gate=gate_name(g), p_W=pw, p_C=pc, kind=kind(g))
            if r["kind"] == "and-type":
                s, aa, bb = sab(g)
                r.update(sigma=s, a=aa, b=bb, u=pw ^ aa ^ s, v=pc ^ bb ^ s)
            res[(eta,) + k] = r
            print(f"eta={eta:.1f} gate={r['gate']} pW={pw} pC={pc} kind={r['kind']:<11} "
                  f"uv={'%d%d' % (r['u'], r['v']) if 'u' in r else '--'} whole={r['whole_phi']:.6f} "
                  f"core={r['core'] or '-'} core_phi={r['core_phi']:.6f} irr_states={r['n_irreducible']}", flush=True)

    det = {k[1:]: v for k, v in res.items() if k[0] == 0.0}
    AND = g_from(lambda w, c: w & c)
    VETO = g_from(lambda w, c: w & (1 - c))
    XNOR = g_from(lambda w, c: 1 - (w ^ c))
    c1 = (abs(det[(AND, 0, 0)]["whole_phi"] - 2.0) < 1e-6 and det[(AND, 0, 0)]["core"] == "W+S+C"
          and det[(VETO, 0, 0)]["whole_phi"] < 1e-6 and det[(VETO, 0, 0)]["core"] == "W+S"
          and abs(det[(VETO, 0, 0)]["core_phi"] - 2.0) < 1e-6
          and abs(det[(XNOR, 0, 0)]["whole_phi"] - 0.5) < 1e-6)
    print(f"C1 atlas anchors (AND 2.0 W+S+C, veto 0 with core W+S 2.0, XNOR 0.5): {'PASS' if c1 else 'FAIL'}")
    if not c1:
        raise SystemExit("C1 FAILED")

    obs = orbits(keys)
    h1 = True
    for eta in etas:
        for ob in obs:
            vals = [res[(eta,) + k] for k in ob]
            h1 &= all(abs(v["whole_phi"] - vals[0]["whole_phi"]) <= TOL and abs(v["core_phi"] - vals[0]["core_phi"]) <= TOL
                      and v["core_size"] == vals[0]["core_size"] for v in vals)
    h = {"H1": h1}
    print(f"orbits under relabeling + swap: {len(obs)} (sizes {sorted(len(o) for o in obs)})")
    h["H2"] = all(v["whole_phi"] < TOL for v in res.values() if v["kind"] == "one-or-none")
    andt = [v for v in det.values() if v["kind"] == "and-type"]
    match = [v for v in andt if v["u"] == v["v"]]
    mism = [v for v in andt if v["u"] != v["v"]]
    rule_ok = (len(match) == 16 and len(mism) == 16
               and all(abs(v["whole_phi"] - 2.0) < 1e-6 and v["core"] == "W+S+C" for v in match)
               and all(v["whole_phi"] < TOL and v["core_size"] == 2 and abs(v["core_phi"] - 2.0) < 1e-6 for v in mism))
    print(f"parity rule u = v <=> whole triad (32 AND-type forms, deterministic): {rule_ok} "
          f"(matched {len(match)}, mismatched {len(mism)})")
    dropped_ok = all(("W" if v["u"] == 1 else "C") not in v["core"].split("+") for v in mism)
    print(f"dropped party is the one whose number is 1: {dropped_ok}")
    h["H3"] = rule_ok and dropped_ok
    both_pairs = [k for k in keys if k in det and det[k]["kind"] == "and-type" and det[k]["u"] != det[k]["v"]
                  and pair_complexes(k) == ["S+C", "W+S"]]
    print(f"mismatched forms where both W+S and S+C are 2.0 complexes at some state: {len(both_pairs)}/16")
    par = [v for v in det.values() if v["kind"] == "parity"]
    print(f"parity forms: {len(par)} (hypotheses.md said 16; 2 gates x 4 readouts is 8)")
    h["H4"] = len(par) == 8 and all(abs(v["whole_phi"] - 0.5) < 1e-6 and v["core"] == "W+S+C" for v in par)
    if not a.quick:
        n1 = [v for (e, *_), v in res.items() if e == 0.1 and v["kind"] == "and-type"]
        m1 = [v for v in n1 if v["u"] == v["v"]]
        x1 = [v for v in n1 if v["u"] != v["v"]]
        p00 = [v["whole_phi"] for v in m1 if v["u"] == 0]
        p11 = [v["whole_phi"] for v in m1 if v["u"] == 1]
        h["H5"] = (all(v["whole_phi"] > TOL for v in m1) and all(v["whole_phi"] < TOL for v in x1)
                   and max(p00 + p11) - min(p00 + p11) <= TOL)
        print(f"eta=0.1: matched whole phi range {min(v['whole_phi'] for v in m1):.6f}..{max(v['whole_phi'] for v in m1):.6f}; "
              f"(0,0) {min(p00):.6f}..{max(p00):.6f}; (1,1) {min(p11):.6f}..{max(p11):.6f}; "
              f"mismatched whole phi max {max(v['whole_phi'] for v in x1):.6f}")
    else:
        print("(quick: deterministic only; H5 and the noisy half of H1/H2 are scored on the full run)")
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write and not a.quick:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
            rows=list(res.values())), indent=2) + "\n")


if __name__ == "__main__":
    main()
