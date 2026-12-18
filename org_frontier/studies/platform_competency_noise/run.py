"""platform_competency_noise: does the platform_competency_triad pattern hold across noise levels?

python -m org_frontier.studies.platform_competency_noise.run            # print (CI)
python -m org_frontier.studies.platform_competency_noise.run --write    # also save results/results.json
Hypotheses fixed in hypotheses.md (commit 168e3963) before this file existed.
Same model as platform_competency_triad/run.py. Nodes: 0 = A (arbiter), 1 = P (worker), 2 = C (counterpart).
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

ETAS = (0.01, 0.05, 0.1, 0.2, 0.3, 0.4)
STATES = [tuple((k >> i) & 1 for i in range(3)) for k in range(8)]  # little-endian: (A, P, C)


def rules(S, I, K, gate, eta):
    g = (lambda p, c: p & c) if gate == "AND" else (lambda p, c: p ^ c)
    a = (lambda s: g(s[1], s[2])) if S else (lambda s: s[2])
    if I and K:
        p = lambda s: s[0] & s[1]  # noqa: E731
    elif I:
        p = lambda s: s[0]  # noqa: E731
    elif K:
        p = lambda s: s[1]  # noqa: E731
    else:
        p = None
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
    tpm = [[0.5 if f is None else (1 - eta if f(s) else eta) for f in (a, p, c)] for s in STATES]
    return np.array(tpm), cm


def phi_of(S, I, K, gate, eta):
    tpm, cm = rules(S, I, K, gate, eta)
    net = pyphi.Network(tpm, cm=cm, node_labels=("A", "P", "C"))
    best = 0.0
    for st in STATES:
        try:
            phi = float(new_big_phi.sia(pyphi.Subsystem(net, st)).phi)
        except Exception:  # reducible system: PyPhi gives a null result
            phi = 0.0
        best = max(best, phi)
    return round(best, 9)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    rows = []
    for eta in ETAS:
        for S, I, K in product((0, 1), repeat=3):
            for gate in ("AND", "XOR"):
                comp = "+".join(n for n, f in (("S", S), ("I", I), ("K", K)) if f) or "bare"
                rows.append(dict(eta=eta, set=comp, gate=gate, phi=phi_of(S, I, K, gate, eta)))
        print(f"eta={eta}: " + " ".join(
            f"{r['set']}/{r['gate']}={r['phi']:.6f}" for r in rows if r["eta"] == eta and r["set"] in ("S+I", "S+I+K")),
            flush=True)
    R = {(r["eta"], r["set"], r["gate"]): r["phi"] for r in rows}
    ph = lambda e, s, g: R[(e, s, g)]  # noqa: E731
    G = ("AND", "XOR")
    c1 = (abs(ph(0.1, "S+I", "AND") - 1.155438) < 1e-6 and abs(ph(0.1, "S+I", "XOR") - 0.376945) < 1e-6
          and abs(ph(0.1, "S+I+K", "AND") - 1.155438) < 1e-6 and abs(ph(0.1, "S+I+K", "XOR") - 0.61819) < 1e-6)
    c2 = all(abs(ph(e, s, "AND") - ph(e, s, "XOR")) <= 1e-9 for e in ETAS for s in ("bare", "I", "K", "I+K"))
    print(f"C1 eta 0.1 reproduces platform_competency_triad: {'PASS' if c1 else 'FAIL'}")
    print(f"C2 gate-irrelevant cases match: {'PASS' if c2 else 'FAIL'}")
    if not (c1 and c2):
        raise SystemExit("CONTROL FAILED")
    off = ("bare", "S", "I", "K", "I+K", "S+K")
    h = {
        "H1": all(ph(e, s, g) <= 1e-9 for e in ETAS for s in off for g in G),
        "H2": all(ph(e, s, g) > 1e-9 for e in ETAS for s in ("S+I", "S+I+K") for g in G),
        "H3": all(abs(ph(e, "S+I+K", "AND") - ph(e, "S+I", "AND")) <= 1e-9 for e in ETAS),
        "H4": all(ph(e, "S+I+K", "XOR") > ph(e, "S+I", "XOR") + 1e-9 for e in ETAS),
        "H5": all(ph(x, "S+I", "AND") > ph(y, "S+I", "AND") + 1e-9 for x, y in zip(ETAS, ETAS[1:])),
    }
    print("S+I AND by eta: " + " ".join(f"{e}:{ph(e, 'S+I', 'AND'):.6f}" for e in ETAS))
    print("K gain under XOR by eta: " + " ".join(f"{e}:{ph(e, 'S+I+K', 'XOR') - ph(e, 'S+I', 'XOR'):+.6f}" for e in ETAS))
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(
            dict(hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()}, rows=rows), indent=2) + "\n")


if __name__ == "__main__":
    main()
