"""competency_ces_noise: the cause-effect structure of the 16 platform competency forms across noise levels.

python -m org_frontier.studies.competency_ces_noise.run            # print (CI)
python -m org_frontier.studies.competency_ces_noise.run --write    # also save results/results.json
python -m org_frontier.studies.competency_ces_noise.run --quick    # CI: 8 form-levels instead of 96
Hypotheses fixed in hypotheses.md (commit b850bd28) before this file existed.
Model identical to org_frontier/studies/platform_competency_triad and PR #1427 (competency_ces), with the
noise level eta as a parameter (nodes 0 = A, 1 = P, 2 = C). Sequential, one process.
"""

import argparse
import json
import os
from itertools import product
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import compute, new_big_phi  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

TOL = 1e-6
ETAS = (0.01, 0.05, 0.1, 0.2, 0.3, 0.4)
STATES = [tuple((k >> i) & 1 for i in range(3)) for k in range(8)]  # little-endian: (A, P, C)
GATE_FREE = ("bare", "K", "I", "I+K")
INTEGRATED = (("S+I", "AND"), ("S+I", "XOR"), ("S+I+K", "AND"), ("S+I+K", "XOR"))

# PR #1427 (competency_ces) results at eta = 0.1: set, gate, state, phi, n_d, sum_d, n_r, sum_r, triadic
REF_1427 = [
    ["bare","AND",[0,0,0],0,2,1.526394,2,1.526394,False],
    ["bare","XOR",[0,0,0],0,2,1.526394,2,1.526394,False],
    ["K","AND",[0,0,0],0,3,2.289592,3,2.289592,False],
    ["K","XOR",[0,0,0],0,3,2.289592,3,2.289592,False],
    ["I","AND",[0,0,0],0,2,1.526394,2,1.144796,False],
    ["I","XOR",[0,0,0],0,2,1.526394,2,1.144796,False],
    ["I+K","AND",[0,0,0],0,3,1.759475,4,1.377877,False],
    ["I+K","XOR",[0,0,0],0,3,1.759475,4,1.377877,False],
    ["S","AND",[0,0,0],0,2,0.559394,1,0.326313,False],
    ["S","XOR",[0,0,0],0,1,0.381599,1,0.190799,False],
    ["S+K","AND",[0,0,0],0,3,1.322591,4,1.150765,False],
    ["S+K","XOR",[0,0,0],0,2,1.144796,3,1.144796,False],
    ["S+I","AND",[1,1,1],1.155438,4,3.352154,8,4.826085,False],
    ["S+I","XOR",[0,0,0],0.376945,2,1.144796,2,1.144796,False],
    ["S+I+K","AND",[1,1,1],1.155438,6,4.350888,39,12.769433,True],
    ["S+I+K","XOR",[0,1,1],0.61819,2,1.128205,1,0.0954,False]
]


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
            row.append(0.5 if f is None else (1 - eta if f(s) else eta))
        tpm.append(row)
    return np.array(tpm), cm


def sia_phi(sub):
    try:
        r = new_big_phi.sia(sub)
        return float(r.phi), r
    except Exception:  # reducible system: PyPhi raises/returns a null result
        return 0.0, None


def structure(sub):
    """CES at the subsystem's state; congruence-filtered when the system has a defined state."""
    phi, s = sia_phi(sub)
    dist = compute.ces(sub)
    if s is not None and getattr(s, "system_state", None) is not None:
        dist = dist.resolve_congruence(s.system_state)
    rels = new_big_phi.compute_relations(dist)
    mechs = [tuple(d.mechanism) for d in dist]
    return dict(
        phi=round(phi, 6),
        n_d=len(mechs),
        sum_d=round(float(dist.sum_phi()), 6),
        n_r=int(len(rels)),
        sum_r=round(float(rels.sum_phi()), 6),
        triadic=(0, 1, 2) in mechs,
        mechs=["".join("APC"[i] for i in m) for m in mechs],
    )


def form(S, I, K, gate, eta):
    tpm, cm = rules(S, I, K, gate, eta)
    net = pyphi.Network(tpm, cm=cm, node_labels=("A", "P", "C"))
    best = None
    for st in STATES:
        phi, _ = sia_phi(pyphi.Subsystem(net, st))
        if best is None or phi > best[0] + 1e-12:
            best = (phi, st)
    st = best[1]
    r = structure(pyphi.Subsystem(net, st))
    name = "+".join(n for n, f in (("S", S), ("I", I), ("K", K)) if f) or "bare"
    r.update(set=name, gate=gate, eta=eta, state=list(st))
    return r


def fmt(r):
    return (f"phi={r['phi']:.6f} n_d={r['n_d']} sum_d={r['sum_d']:.6f} n_r={r['n_r']} "
            f"sum_r={r['sum_r']:.6f} triadic={r['triadic']} mechs={','.join(r['mechs'])}")


def quick():
    rows = {}
    for eta in (0.1, 0.4):
        for s, g in INTEGRATED:
            S, I, K = 1, 1, int(s.endswith("K"))
            r = form(S, I, K, g, eta)
            rows[(eta, s, g)] = r
            print(f"eta={eta} {s:>6} {g} state={r['state']}: {fmt(r)}", flush=True)
    ok = True
    for s, g, st, phi, n_d, sd, n_r, sr, tri in REF_1427:
        if (s, g) in INTEGRATED:
            r = rows[(0.1, s, g)]
            ok &= (r["state"] == st and r["n_d"] == n_d and r["n_r"] == n_r and r["triadic"] == tri
                   and all(abs(r[k] - v) <= TOL for k, v in (("phi", phi), ("sum_d", sd), ("sum_r", sr))))
    print(f"C1 quick: eta=0.1 integrated forms reproduce PR #1427: {'PASS' if ok else 'FAIL'}")
    if not ok:
        raise SystemExit("CONTROL FAILED")
    for e in (0.1, 0.4):
        ia, ik = rows[(e, "S+I", "AND")], rows[(e, "S+I+K", "AND")]
        xa, xk = rows[(e, "S+I", "XOR")], rows[(e, "S+I+K", "XOR")]
        print(f"eta={e} AND K-effect: dPhi={ik['phi'] - ia['phi']:+.6f} dSum_d={ik['sum_d'] - ia['sum_d']:+.6f} "
              f"ratio_d={ik['sum_d'] / ia['sum_d']:.6f} dRel={ik['n_r'] - ia['n_r']:+d}")
        print(f"eta={e} XOR K-effect: dPhi={xk['phi'] - xa['phi']:+.6f} dSum_d={xk['sum_d'] - xa['sum_d']:+.6f} "
              f"dSum_r={xk['sum_r'] - xa['sum_r']:+.6f} dRel={xk['n_r'] - xa['n_r']:+d}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--quick", action="store_true",
                    help="CI check: four integrated forms at eta 0.1 and 0.4 only; checks C1 on those forms")
    a = ap.parse_args()
    if a.quick:
        return quick()
    rows = []
    for eta in ETAS:
        for S, I, K in product((0, 1), repeat=3):
            for gate in ("AND", "XOR"):
                r = form(S, I, K, gate, eta)
                rows.append(r)
                print(f"eta={eta} {r['set']:>6} {gate} state={r['state']}: {fmt(r)}", flush=True)
    R = {(r["eta"], r["set"], r["gate"]): r for r in rows}

    # controls
    c1 = True
    for s, g, st, phi, n_d, sd, n_r, sr, tri in REF_1427:
        r = R[(0.1, s, g)]
        c1 &= (r["state"] == st and r["n_d"] == n_d and r["n_r"] == n_r and r["triadic"] == tri
               and all(abs(r[k] - v) <= TOL for k, v in (("phi", phi), ("sum_d", sd), ("sum_r", sr))))
    print(f"C1 eta=0.1 reproduces PR #1427 (16 forms): {'PASS' if c1 else 'FAIL'}")
    c2 = all(
        all(R[(e, s, "AND")][k] == R[(e, s, "XOR")][k] for k in ("phi", "n_d", "sum_d", "n_r", "sum_r", "triadic"))
        for e in ETAS for s in GATE_FREE)
    print(f"C2 gate-irrelevant cases match at every level: {'PASS' if c2 else 'FAIL'}")
    if not (c1 and c2):
        raise SystemExit("CONTROL FAILED")

    # per-level summary lines (these are what the findings quote)
    for e in ETAS:
        ia, ik = R[(e, "S+I", "AND")], R[(e, "S+I+K", "AND")]
        xa, xk = R[(e, "S+I", "XOR")], R[(e, "S+I+K", "XOR")]
        print(f"eta={e} AND K-effect: dPhi={ik['phi'] - ia['phi']:+.6f} dSum_d={ik['sum_d'] - ia['sum_d']:+.6f} "
              f"ratio_d={ik['sum_d'] / ia['sum_d']:.6f} dRel={ik['n_r'] - ia['n_r']:+d}")
        print(f"eta={e} XOR K-effect: dPhi={xk['phi'] - xa['phi']:+.6f} dSum_d={xk['sum_d'] - xa['sum_d']:+.6f} "
              f"dSum_r={xk['sum_r'] - xa['sum_r']:+.6f} dRel={xk['n_r'] - xa['n_r']:+d}")

    zero12 = [(r["set"], r["gate"]) for r in rows if r["eta"] == 0.1 and r["phi"] <= TOL]
    discord = {}
    for e in ETAS:
        lv = [r for r in rows if r["eta"] == e]
        discord[e] = sum(1 for x in lv for y in lv if x["phi"] > y["phi"] + TOL and x["sum_d"] < y["sum_d"] - TOL)
        print(f"eta={e} discordant pairs (higher phi, lower sum_d): {discord[e]}")

    def tri_ok(e):
        return R[(e, "S+I+K", "AND")]["triadic"]

    h = {
        "H1": all(tri_ok(e) for e in ETAS)
        and not any(r["triadic"] for r in rows if (r["set"], r["gate"]) != ("S+I+K", "AND")),
        "H2": all(R[(e, "S+I+K", "AND")]["n_r"] == 39 and R[(e, "S+I", "AND")]["n_r"] == 8
                  and R[(e, "S+I+K", "XOR")]["n_r"] == 1 for e in ETAS),
        "H3": all(abs(R[(e, "S+I+K", "AND")]["phi"] - R[(e, "S+I", "AND")]["phi"]) <= TOL
                  and R[(e, "S+I+K", "AND")]["sum_d"] > R[(e, "S+I", "AND")]["sum_d"] for e in ETAS),
        "H4": all(R[(e, "S+I+K", "XOR")]["phi"] > R[(e, "S+I", "XOR")]["phi"] + TOL
                  and R[(e, "S+I+K", "XOR")]["sum_r"] < R[(e, "S+I", "XOR")]["sum_r"] - TOL for e in ETAS),
        "H5": len(zero12) == 12 and all(
            all(R[(e, s, g)]["sum_d"] > TOL for e in ETAS)
            and all(R[(ETAS[i + 1], s, g)]["sum_d"] < R[(ETAS[i], s, g)]["sum_d"] for i in range(len(ETAS) - 1))
            for s, g in zero12),
        "H6": all(discord[e] >= 1 for e in ETAS),
        "H7": all(R[(ETAS[i + 1], s, g)]["phi"] <= R[(ETAS[i], s, g)]["phi"] + TOL
                  for s, g in INTEGRATED for i in range(len(ETAS) - 1)),
        "H8": all(R[(e, "S+I+K", "AND")]["sum_d"] / R[(e, "S+I", "AND")]["sum_d"] >= 1.2 for e in ETAS),
    }
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(
            dict(etas=list(ETAS), hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
                 rows=rows), indent=2) + "\n")


if __name__ == "__main__":
    main()
