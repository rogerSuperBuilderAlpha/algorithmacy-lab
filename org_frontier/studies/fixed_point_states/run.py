"""fixed_point_states: is a mediator triad integrated only at states it would stay in?

python -m org_frontier.studies.fixed_point_states.run            # full run, print (scored run)
python -m org_frontier.studies.fixed_point_states.run --write    # also save results/results.json
python -m org_frontier.studies.fixed_point_states.run --quick    # C1 plus four Part A forms (CI)
Hypotheses fixed in hypotheses.md (commit 2ff68c37) before this file existed.
Nodes: 0 = W, 1 = S (mediator), 2 = C. States little-endian (W, S, C), printed as WSC.
Two-input rule k: r_k(x, y) = (k >> (2*x + y)) & 1, so AND = 8, OR = 14, XOR = 6.
"""

import argparse
import json
import os
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

TOL = 1e-9
STATES = [tuple((k >> i) & 1 for i in range(3)) for k in range(8)]
NAMES = {0: "FALSE", 1: "NOR", 2: "NOT_X_AND_Y", 3: "NOT_X", 4: "X_AND_NOT_Y", 5: "NOT_Y", 6: "XOR",
         7: "NAND", 8: "AND", 9: "XNOR", 10: "Y", 11: "NOT_X_OR_Y", 12: "X", 13: "X_OR_NOT_Y", 14: "OR", 15: "TRUE"}


def r(k, x, y):
    return (k >> (2 * x + y)) & 1


def form_A(f, pw, pc):
    """S' = f(W, C); W' = S xor pw; C' = S xor pc."""
    return lambda s: (s[1] ^ pw, r(f, s[0], s[2]), s[1] ^ pc)


def form_B(f, h):
    """S' = f(W, C); W' = h(S, W); C' = h(S, C)."""
    return lambda s: (r(h, s[1], s[0]), r(f, s[0], s[2]), r(h, s[1], s[2]))


def network(rule, eta):
    tpm = np.array([[(1 - 2 * eta) * b + eta for b in rule(s)] for s in STATES], dtype=float)
    cm = np.zeros((3, 3), dtype=int)
    for s in STATES:
        for i in range(3):
            t = list(s)
            t[i] ^= 1
            a, b = rule(s), rule(tuple(t))
            for j in range(3):
                if a[j] != b[j]:
                    cm[i, j] = 1
    return pyphi.Network(tpm, cm=cm, node_labels=("W", "S", "C"))


def st(x):
    return "".join(map(str, x))


def cell(net, s):
    sub = pyphi.Subsystem(net, s)
    try:
        phi = float(new_big_phi.sia(sub).phi)
    except Exception:  # reducible or input-free system: no positive Phi
        phi = 0.0
    try:
        ss = new_big_phi.system_intrinsic_information(sub)
        cs, es = st(ss.cause.state), st(ss.effect.state)
    except Exception:
        cs, es = None, None
    return phi, cs, es


def run_form(tag, rule, eta):
    net = network(rule, eta)
    fixed = [st(s) for s in STATES if tuple(rule(s)) == s]
    cells = {}
    for s in STATES:
        phi, cs, es = cell(net, s)
        cells[st(s)] = dict(phi=round(phi, 9), cause=cs, effect=es)
    pos = [k for k, v in cells.items() if v["phi"] > TOL]
    return dict(form=tag, eta=eta, fixed=fixed, positive=pos, cells=cells)


def score(rows):
    nec = [(r["form"], r["eta"], s) for r in rows for s in r["positive"] if s not in r["fixed"]]
    slf = [(r["form"], r["eta"], s) for r in rows for s in r["positive"]
           if not (r["cells"][s]["cause"] == s and r["cells"][s]["effect"] == s)]
    suf = [(r["form"], r["eta"], s) for r in rows if r["positive"] for s in r["fixed"] if s not in r["positive"]]
    return nec, slf, suf


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--quick", action="store_true")
    a = ap.parse_args()

    c1 = run_form("A f=AND pW=0 pC=0", form_A(8, 0, 0), 0.1)
    c1max = max(v["phi"] for v in c1["cells"].values())
    ok = abs(c1max - 1.155438) <= 1e-6
    print(f"C1 AND straight eta=0.1 max phi={c1max:.6f} (#1407 1.155438): {'PASS' if ok else 'FAIL'}", flush=True)
    if not ok:
        raise SystemExit("CONTROL FAILED")
    if a.quick:
        for f, pw, pc in ((8, 0, 0), (6, 0, 0), (4, 0, 0), (14, 1, 1)):
            x = run_form(f"A f={NAMES[f]} pW={pw} pC={pc}", form_A(f, pw, pc), 0.1)
            print(f"{x['form']} eta=0.1 fixed={x['fixed']} positive={x['positive']} "
                  + " ".join(f"{k}:{v['phi']:.6f}" for k, v in x["cells"].items()), flush=True)
        return

    A = [run_form(f"A f={NAMES[f]} pW={pw} pC={pc}", form_A(f, pw, pc), eta)
         for eta in (0.1, 0.2) for f in range(16) for pw in (0, 1) for pc in (0, 1)]
    print(f"Part A done: {len(A)} (form, eta), {8 * len(A)} cells", flush=True)
    B = [run_form(f"B f={NAMES[f]} h={NAMES[h]}", form_B(f, h), 0.1) for f in range(16) for h in range(16)]
    print(f"Part B done: {len(B)} forms, {8 * len(B)} cells", flush=True)

    for name, rows in (("A", A), ("B", B)):
        phis = [v["phi"] for r_ in rows for v in r_["cells"].values()]
        print(f"Part {name}: cells={len(phis)} positive={sum(p > TOL for p in phis)} "
              f"zero={sum(abs(p) <= TOL for p in phis)} negative={sum(p < -TOL for p in phis)} "
              f"binding (form, eta)={sum(1 for r_ in rows if r_['positive'])} "
              f"fixed points in binders={sum(len(r_['fixed']) for r_ in rows if r_['positive'])}")
    nA, sA, uA = score(A)
    nB, sB, uB = score(B)
    by = {}
    for r_ in A:
        by.setdefault(r_["form"], {})[r_["eta"]] = set(r_["positive"])
    h4bad = [k for k, v in by.items() if v[0.1] != v[0.2]]
    h5bad = [(r_["form"], r_["eta"]) for r_ in A if len(r_["positive"]) > 2]
    H = {"H1": not nA, "H2": not sA, "H3": not uA, "H4": not h4bad, "H5": not h5bad,
         "H6": not nB, "H7": not sB, "H8": not uB}
    detail = {"H1": nA, "H2": sA, "H3": uA, "H4": h4bad, "H5": h5bad, "H6": nB, "H7": sB, "H8": uB}
    for k, v in H.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'} (violations {len(detail[k])}) {detail[k][:6]}")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in H.items()},
            violations={k: [list(map(str, x)) if isinstance(x, tuple) else x for x in v] for k, v in detail.items()},
            partA=A, partB=B), indent=1) + "\n")


if __name__ == "__main__":
    main()
