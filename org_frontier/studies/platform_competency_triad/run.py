"""platform_competency_triad: the three ALC competencies as added connections in the A/P/C triad.

python -m org_frontier.studies.platform_competency_triad.run            # print (CI)
python -m org_frontier.studies.platform_competency_triad.run --write    # also save results/results.json
Hypotheses fixed in hypotheses.md (commit 5c32406b) before this file existed.
Nodes: 0 = A (arbiter), 1 = P (participant), 2 = C (counterpart).
"""

import argparse
import json
import os
from itertools import product
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

ETA = 0.1
STATES = [tuple((k >> i) & 1 for i in range(3)) for k in range(8)]  # little-endian: (A, P, C)


def rules(S, I, K, gate):
    g = (lambda p, c: p & c) if gate == "AND" else (lambda p, c: p ^ c)
    a = (lambda s: g(s[1], s[2])) if S else (lambda s: s[2])
    if I and K:
        p = lambda s: s[0] & s[1]  # noqa: E731
    elif I:
        p = lambda s: s[0]  # noqa: E731
    elif K:
        p = lambda s: s[1]  # noqa: E731
    else:
        p = None  # no inputs: on with probability 0.5
    c = lambda s: s[0]  # noqa: E731
    cm = np.zeros((3, 3), dtype=int)
    cm[2, 0] = 1
    cm[0, 2] = 1
    if S:
        cm[1, 0] = 1
    if I:
        cm[0, 1] = 1
    if K:
        cm[1, 1] = 1
    tpm = []
    for s in STATES:
        row = []
        for f in (a, p, c):
            row.append(0.5 if f is None else (1 - ETA if f(s) else ETA))
        tpm.append(row)
    return np.array(tpm), cm


def p_alone(part):
    if part is None:
        return None
    for fa, ta in (("from_nodes", "to_nodes"),):
        if hasattr(part, fa):
            fr, to = set(getattr(part, fa)), set(getattr(part, ta))
            return fr == {1} or to == {1}
    txt = str(part)
    return None if not txt else ("P" in txt and txt.count("P") == 1 and ("A,C" in txt or "AC" in txt))


def case(S, I, K, gate):
    tpm, cm = rules(S, I, K, gate)
    net = pyphi.Network(tpm, cm=cm, node_labels=("A", "P", "C"))
    best = None
    for st in STATES:
        sub = pyphi.Subsystem(net, st)
        try:
            r = new_big_phi.sia(sub)
            phi, part = float(r.phi), r.partition
        except Exception as e:  # reducible system: PyPhi returns/raises a null result
            phi, part = 0.0, None
            print(f"   note {S}{I}{K} {gate} {st}: {type(e).__name__}", flush=True)
        if best is None or phi > best[0] + 1e-12:
            best = (phi, st, part)
    phi, st, part = best
    comp = "+".join(n for n, f in (("S", S), ("I", I), ("K", K)) if f) or "bare"
    return dict(set=comp, gate=gate, phi=round(phi, 9), state=list(st),
                cut=" / ".join(x.strip() for x in str(part).splitlines()) if part is not None else None,
                p_alone=p_alone(part) if phi > 1e-12 else True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    rows = []
    for S, I, K in product((0, 1), repeat=3):
        for gate in ("AND", "XOR"):
            r = case(S, I, K, gate)
            rows.append(r)
            print(f"{r['set']:>6} {gate}: phi={r['phi']:.6f} state={r['state']} p_alone={r['p_alone']} cut={r['cut']}", flush=True)
    R = {(r["set"], r["gate"]): r for r in rows}
    ph = lambda s, g: R[(s, g)]["phi"]  # noqa: E731
    G = ("AND", "XOR")
    c1 = all(abs(ph(s, "AND") - ph(s, "XOR")) <= 1e-9 for s in ("bare", "I", "K", "I+K"))
    print(f"C1 gate-irrelevant cases match: {'PASS' if c1 else 'FAIL'}")
    if not c1:
        raise SystemExit("CONTROL FAILED")
    h = {
        "H1": all(ph("bare", g) <= 1e-9 for g in G),
        "H2": all(ph(s, g) <= 1e-9 for s in ("S", "I", "K") for g in G),
        "H3": all(ph("S+I", g) > 1e-9 for g in G),
        "H4": all(ph("S+I+K", g) > ph("S+I", g) + 1e-9 for g in G),
        "H5": all(R[(s, g)]["p_alone"] is False for s in ("S+I", "S+I+K") for g in G),
    }
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(
            dict(hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()}, rows=rows), indent=2) + "\n")


if __name__ == "__main__":
    main()
