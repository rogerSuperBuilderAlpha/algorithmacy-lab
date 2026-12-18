"""competency_ces: the cause-effect structure of the 16 platform competency forms.

python -m org_frontier.studies.competency_ces.run            # print (CI)
python -m org_frontier.studies.competency_ces.run --write    # also save results/results.json
Hypotheses fixed in hypotheses.md (commit 11c1b5d1) before this file existed.
Model identical to org_frontier/studies/platform_competency_triad (nodes 0 = A, 1 = P, 2 = C).
"""

import argparse
import json
import os
from itertools import product
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import compute, new_big_phi  # noqa: E402

from org_frontier.studies.platform_competency_triad.run import STATES, rules  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
TOL = 1e-6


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


def form(S, I, K, gate):
    tpm, cm = rules(S, I, K, gate)
    net = pyphi.Network(tpm, cm=cm, node_labels=("A", "P", "C"))
    best = None
    for st in STATES:
        phi, _ = sia_phi(pyphi.Subsystem(net, st))
        if best is None or phi > best[0] + 1e-12:
            best = (phi, st)
    st = best[1]
    r = structure(pyphi.Subsystem(net, st))
    name = "+".join(n for n, f in (("S", S), ("I", I), ("K", K)) if f) or "bare"
    r.update(set=name, gate=gate, state=list(st))
    if S and I:
        r["pair"] = structure(pyphi.Subsystem(net, st, nodes=(0, 1)))
    return r


def fmt(r):
    return (f"phi={r['phi']:.6f} n_d={r['n_d']} sum_d={r['sum_d']:.6f} n_r={r['n_r']} "
            f"sum_r={r['sum_r']:.6f} triadic={r['triadic']} mechs={','.join(r['mechs'])}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    rows = []
    for S, I, K in product((0, 1), repeat=3):
        for gate in ("AND", "XOR"):
            r = form(S, I, K, gate)
            rows.append(r)
            print(f"{r['set']:>6} {gate} state={r['state']}: {fmt(r)}", flush=True)
            if "pair" in r:
                print(f"{'':>6} {gate} pair AP: {fmt(r['pair'])}", flush=True)
    R = {(r["set"], r["gate"]): r for r in rows}
    G = ("AND", "XOR")
    c1 = all(R[(s, "AND")]["sum_d"] == R[(s, "XOR")]["sum_d"] for s in ("bare", "I", "K", "I+K"))
    print(f"C1 gate-irrelevant cases match: {'PASS' if c1 else 'FAIL'}")
    if not c1:
        raise SystemExit("CONTROL FAILED")
    integrated = ("S+I", "S+I+K")
    h = {
        "H1": all(r["sum_d"] > TOL for r in rows if r["phi"] <= TOL),
        "H2": all(R[(s, g)]["triadic"] for s in integrated for g in G)
        and not any(r["triadic"] for r in rows if r["set"] not in integrated),
        "H3": abs(R[("S+I+K", "AND")]["sum_d"] - R[("S+I", "AND")]["sum_d"]) <= TOL
        and R[("S+I+K", "XOR")]["sum_d"] > R[("S+I", "XOR")]["sum_d"] + TOL,
        "H4": R[("S+I", "AND")]["sum_d"] > R[("S+I", "AND")]["pair"]["sum_d"] + TOL
        and R[("S+I", "AND")]["sum_r"] > R[("S+I", "AND")]["pair"]["sum_r"] + TOL,
        "H5": any(x["phi"] > y["phi"] + TOL and x["sum_d"] < y["sum_d"] - TOL for x in rows for y in rows),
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
