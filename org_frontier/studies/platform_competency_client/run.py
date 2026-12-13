"""platform_competency_client: what if the counterpart lacks the competencies the worker has?

python -m org_frontier.studies.platform_competency_client.run            # print (CI)
python -m org_frontier.studies.platform_competency_client.run --write    # also save results/results.json
Hypotheses fixed in hypotheses.md (commit 3852af5c) before this file existed.
Nodes: 0 = A (arbiter), 1 = P (worker, P' = A AND P), 2 = C (counterpart). Noise 0.1.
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

ETA = 0.1
STATES = [tuple((k >> i) & 1 for i in range(3)) for k in range(8)]  # (A, P, C)
# variant: (arbiter reads client?, client reads arbiter?, client keeps track?)
VARIANTS = {
    "full client": (1, 1, 0),
    "client cannot read verdict": (1, 0, 0),
    "client cannot state intent": (0, 1, 0),
    "client has neither": (0, 0, 0),
    "client keeps track": (1, 1, 1),
}


def build(variant, gate):
    reads_c, c_reads_a, c_keeps = VARIANTS[variant]
    g = (lambda p, c: p & c) if gate == "AND" else (lambda p, c: p ^ c)
    a = (lambda s: g(s[1], s[2])) if reads_c else (lambda s: s[1])
    p = lambda s: s[0] & s[1]  # noqa: E731
    if c_reads_a and c_keeps:
        c = lambda s: s[0] & s[2]  # noqa: E731
    elif c_reads_a:
        c = lambda s: s[0]  # noqa: E731
    else:
        c = None
    cm = np.zeros((3, 3), dtype=int)
    cm[1, 0] = 1  # P -> A
    cm[0, 1] = 1  # A -> P
    cm[1, 1] = 1  # P -> P
    if reads_c:
        cm[2, 0] = 1
    if c_reads_a:
        cm[0, 2] = 1
    if c_keeps and c_reads_a:
        cm[2, 2] = 1
    tpm = [[0.5 if f is None else (1 - ETA if f(s) else ETA) for f in (a, p, c)] for s in STATES]
    return pyphi.Network(np.array(tpm), cm=cm, node_labels=("A", "P", "C"))


def best_phi(net, nodes=None):
    best = 0.0
    for st in STATES:
        try:
            sub = pyphi.Subsystem(net, st, nodes=nodes)
            phi = float(new_big_phi.sia(sub).phi)
        except Exception:  # reducible or unreachable state: PyPhi gives a null result or raises
            phi = 0.0
        best = max(best, phi)
    return round(best, 9)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    rows = []
    for variant in VARIANTS:
        for gate in ("AND", "XOR"):
            net = build(variant, gate)
            r = dict(variant=variant, gate=gate, phi=best_phi(net), phi_pair_AP=best_phi(net, nodes=(0, 1)))
            rows.append(r)
            print(f"{variant:>27} {gate}: whole-system phi={r['phi']:.6f}  pair {{A,P}} phi={r['phi_pair_AP']:.6f}", flush=True)
    R = {(r["variant"], r["gate"]): r for r in rows}
    G = ("AND", "XOR")
    ph = lambda v, g: R[(v, g)]["phi"]  # noqa: E731
    pp = lambda v, g: R[(v, g)]["phi_pair_AP"]  # noqa: E731
    c1 = abs(ph("full client", "AND") - 1.155438) < 1e-6 and abs(ph("full client", "XOR") - 0.61819) < 1e-6
    c2 = abs(ph("client cannot state intent", "AND") - ph("client cannot state intent", "XOR")) <= 1e-9 and abs(
        ph("client has neither", "AND") - ph("client has neither", "XOR")) <= 1e-9
    print(f"C1 full client matches platform_competency_triad: {'PASS' if c1 else 'FAIL'}")
    print(f"C2 gate-irrelevant variants match: {'PASS' if c2 else 'FAIL'}")
    if not (c1 and c2):
        raise SystemExit("CONTROL FAILED")
    zero = ("client cannot read verdict", "client cannot state intent", "client has neither")
    h = {
        "H1": c1,
        "H2": all(ph("client cannot read verdict", g) <= 1e-9 for g in G),
        "H3": all(ph("client cannot state intent", g) <= 1e-9 for g in G),
        "H4": all(pp(v, g) > 1e-9 for v in zero for g in G if ph(v, g) <= 1e-9),
        "H5": all(ph("client keeps track", g) >= ph("full client", g) - 1e-9 for g in G),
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
