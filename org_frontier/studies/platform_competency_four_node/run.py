"""platform_competency_four_node: Round 2 of the platform competency track.

Part 1: add a second worker (W2) or a second client (C2) to the A/P/C platform triad (AND and XOR arbiter).
Part 2: compare Keeping Track memory rules P' = A AND P (original), A OR P, A XOR P on the triad.

python -m org_frontier.studies.platform_competency_four_node.run --quick   # CI: controls + Part 2 + S+I four-node (seconds)
python -m org_frontier.studies.platform_competency_four_node.run --jobs 2  # full run (all subsets, core membership)
python -m org_frontier.studies.platform_competency_four_node.run --jobs 2 --write   # also save results/results.json
Hypotheses fixed in hypotheses.md (commit ad27b192) before this file existed.
"""

import argparse
import json
import os
from itertools import combinations
from multiprocessing import Pool
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

ETA = 0.1
TOL = 1e-6
GATES = ("AND", "XOR")
K_RULES = ("S+I", "K_AND", "K_OR", "K_XOR")


def gate_fn(gate):
    if gate == "AND":
        return lambda *xs: int(all(xs))
    return lambda *xs: sum(xs) % 2


def states(n):
    return [tuple((k >> i) & 1 for i in range(n)) for k in range(2 ** n)]  # little-endian


def worker_rule(rule, me):
    if rule == "S+I":
        return lambda s: s[0]
    if rule == "K_AND":
        return lambda s: s[0] & s[me]
    if rule == "K_OR":
        return lambda s: s[0] | s[me]
    if rule == "K_XOR":
        return lambda s: s[0] ^ s[me]
    raise ValueError(rule)


def build(spec):
    """spec = ("tri", rule, gate) or ("four", ext, comp, gate); comp is "S+I" or "S+I+K"."""
    if spec[0] == "tri":
        _, rule, gate = spec
        labels = ("A", "P", "C")
        g = gate_fn(gate)
        fs = [lambda s: g(s[1], s[2]), worker_rule(rule, 1), lambda s: s[0]]
        selfloops = [1] if rule != "S+I" else []
    else:
        _, ext, comp, gate = spec
        labels = ("A", "P", "C", ext)
        g = gate_fn(gate)
        rule = "K_AND" if comp == "S+I+K" else "S+I"
        fs = [lambda s: g(s[1], s[2], s[3]), worker_rule(rule, 1), lambda s: s[0]]
        fs.append(worker_rule(rule, 3) if ext == "W2" else (lambda s: s[0]))
        selfloops = ([1, 3] if ext == "W2" else [1]) if comp == "S+I+K" else []
    n = len(labels)
    cm = np.zeros((n, n), dtype=int)
    for j in range(1, n):
        cm[j, 0] = 1  # every party feeds the arbiter
        cm[0, j] = 1  # every party reads the arbiter
    for j in selfloops:
        cm[j, j] = 1
    tpm = np.array([[1 - ETA if f(s) else ETA for f in fs] for s in states(n)])
    return pyphi.Network(tpm, cm=cm, node_labels=labels), n


def max_phi(task):
    spec, nodes = task
    net, n = build(spec)
    best, best_st = 0.0, None
    for st in states(n):
        try:
            phi = float(new_big_phi.sia(pyphi.Subsystem(net, st, nodes=nodes)).phi)
        except Exception:  # reducible / null result
            phi = 0.0
        if best_st is None or phi > best + 1e-12:
            best, best_st = max(phi, 0.0), st
    return spec, nodes, round(best, 9), list(best_st)


def name(spec):
    return f"triad {spec[1]} {spec[2]}" if spec[0] == "tri" else f"{spec[1]} {spec[2]} {spec[3]}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    jobs = max(1, min(a.jobs, 2))  # hard cap: at most 2 workers
    tasks = [(("tri", r, g), (0, 1, 2)) for r in K_RULES for g in GATES]
    four = [("four", e, c, g) for e in ("W2", "C2") for c in ("S+I", "S+I+K") for g in GATES]
    if a.quick:
        tasks += [(s, (0, 1, 2, 3)) for s in four if s[2] == "S+I"]
    else:
        tasks += [(s, sub) for s in four for k in (2, 3, 4) for sub in combinations(range(4), k)]
    if jobs > 1:
        with Pool(jobs) as pool:
            out = pool.map(max_phi, tasks, chunksize=1)
    else:
        out = [max_phi(t) for t in tasks]
    T = {}
    SUB = {}
    for spec, nodes, phi, st in out:
        if spec[0] == "tri":
            T[(spec[1], spec[2])] = dict(rule=spec[1], gate=spec[2], phi=phi, state=st)
        else:
            SUB.setdefault(spec, {})[nodes] = (phi, st)
    print("Part 2 / controls: triad, memory rule x gate")
    for r in K_RULES:
        for g in GATES:
            t = T[(r, g)]
            print(f"  triad {r:>5} {g}: phi={t['phi']:.6f} state={t['state']} K gain={t['phi'] - T[('S+I', g)]['phi']:+.6f}")
    tp = lambda r, g: T[(r, g)]["phi"]  # noqa: E731
    c1 = (abs(tp("S+I", "AND") - 1.155438) < TOL and abs(tp("S+I", "XOR") - 0.376945) < TOL
          and abs(tp("K_AND", "AND") - 1.155438) < TOL and abs(tp("K_AND", "XOR") - 0.61819) < TOL)
    print(f"C1 triad matches platform_competency_triad: {'PASS' if c1 else 'FAIL'}")
    whole = lambda s: SUB[s][(0, 1, 2, 3)][0]  # noqa: E731
    print("Part 1: four-node whole-system phi")
    rows4 = []
    for s in four:
        if s not in SUB:
            continue
        lab = ("A", "P", "C", s[1])
        sub = SUB[s]
        row = dict(ext=s[1], comp=s[2], gate=s[3], phi=whole(s), state=sub[(0, 1, 2, 3)][1])
        if len(sub) > 1:
            top = max(v[0] for v in sub.values())
            row["core"] = ["{" + ",".join(lab[i] for i in k) + "}" for k, v in sub.items() if v[0] >= top - TOL]
            row["core_phi"] = top
            row["subsets"] = {"{" + ",".join(lab[i] for i in k) + "}": v[0] for k, v in sub.items()}
        rows4.append(row)
        extra = f"  core={' '.join(row['core'])} core_phi={row['core_phi']:.6f}" if "core" in row else ""
        print(f"  {s[1]} {s[2]:>6} {s[3]}: whole-system phi={row['phi']:.6f} state={row['state']}{extra}")
    c2 = all(abs(whole(("four", "W2", "S+I", g)) - whole(("four", "C2", "S+I", g))) <= 1e-9 for g in GATES)
    print(f"C2 S+I second worker = second client: {'PASS' if c2 else 'FAIL'}")
    if not (c1 and c2):
        raise SystemExit("CONTROL FAILED")
    h = {
        "H7": abs(tp("K_OR", "AND") - tp("S+I", "AND")) > TOL or abs(tp("K_XOR", "AND") - tp("S+I", "AND")) > TOL,
        "H8": all(tp("K_XOR", g) > tp("S+I", g) + TOL for g in GATES),
        "H9": tp("K_OR", "XOR") > tp("S+I", "XOR") + TOL,
    }
    if not a.quick:
        E = ("W2", "C2")
        w = lambda e, c, g: whole(("four", e, c, g))  # noqa: E731
        R4 = {(r["ext"], r["comp"], r["gate"]): r for r in rows4}
        h = {
            "H1": all(abs(w(e, "S+I+K", "AND") - w(e, "S+I", "AND")) <= TOL for e in E),
            "H2": all(w(e, "S+I+K", "XOR") > w(e, "S+I", "XOR") + TOL for e in E),
            "H3": all(w(e, c, g) > TOL for e in E for c in ("S+I", "S+I+K") for g in GATES),
            "H4": w("W2", "S+I+K", "XOR") > w("C2", "S+I+K", "XOR") + TOL
            and abs(w("W2", "S+I+K", "AND") - w("C2", "S+I+K", "AND")) <= TOL,
            "H5": all(w(e, c, "AND") < 1.155438 - TOL for e in E for c in ("S+I", "S+I+K")),
            "H6": all(("{A,P,C," + e + "}" not in R4[(e, c, "AND")]["core"]) for e in E for c in ("S+I", "S+I+K"))
            and all(("{A,P,C," + e + "}" in R4[(e, c, "XOR")]["core"]) for e in E for c in ("S+I", "S+I+K")),
            **h,
        }
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write and not a.quick:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
            controls=dict(C1="PASS", C2="PASS"), triad=list(T.values()), four_node=rows4), indent=2) + "\n")


if __name__ == "__main__":
    main()
