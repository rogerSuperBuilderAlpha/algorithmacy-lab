"""weight_tie_selectivity_derivation: derive the #1473 swap formulas from the rule and IIT 4.0 definitions.

python -m org_frontier.studies.weight_tie_selectivity_derivation.study --jobs 2 --write   # full run
python -m org_frontier.studies.weight_tie_selectivity_derivation.study --quick            # CI check
Hypotheses fixed in hypotheses.md (commit 5113c403) before this file existed. derive.py makes no PyPhi call;
PyPhi is used only to list system partitions with their normalization factors, and to check.
"""

import argparse
import json
import os
import time
from fractions import Fraction as F
from multiprocessing import Pool
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402
from pyphi.conf import config  # noqa: E402
from pyphi.partition import system_partitions  # noqa: E402

from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import table_of  # noqa: E402
from org_frontier.studies.weight_tie_selectivity_derivation.census import network  # noqa: E402
from org_frontier.studies.weight_tie_selectivity_derivation.derive import Hub, Poly  # noqa: E402

W3, W4 = (2, 1, 1), (2, 1, 1, 1)
TOL = 1e-12
# #1473 formulas, expanded: p, p_cut, selectivity denominator
P1473 = {"A": (Poly([1, -1, -1, 1]), Poly([1, F(-3, 2), F(1, 2)]), 3),
         "B": (Poly([1, 0, -2, 1]), Poly([1, F(-3, 4)]), 5)}
ROLE = {2: {"0000": "A", "1000": "B"}, 3: {"0000": "B", "1000": "A"}}
C1 = {"0000": 0.017671800, "1000": 0.016637715}


def st(x):
    return tuple(int(c) for c in x)


def cuts_for(N):
    _, net = network((1,) * (N - 1), 1, 0.1)
    sub = pyphi.Subsystem(net, (0,) * N)
    out = []
    for p in system_partitions(sub.node_indices, node_labels=sub.node_labels,
                               partition_scheme=config.SYSTEM_PARTITION_TYPE):
        out.append((" / ".join(x.strip() for x in str(p).splitlines()), np.array(p.cut_matrix(N), dtype=int).tolist(),
                    float(new_big_phi.normalization_factor(p)), p))
    return out


def check3(args):
    """(2,1,1): every partition, derived phi_c/phi_e vs PyPhi evaluate_partition; sia vs derived Phi."""
    q, e, x = args
    hub = Hub(W3, q)
    s = st(x)
    cuts = cuts_for(4)
    _, net = network(W3, q, e)
    sub = pyphi.Subsystem(net, s)
    ss = new_big_phi.system_intrinsic_information(sub)
    spec = hub.specify(s, e)
    err = 0.0
    for lab, cm, nf, p in cuts:
        ev = new_big_phi.evaluate_partition(p, sub, ss)
        phc, phe, _, _ = hub.phi_cut(s, spec, cm, e)
        err = max(err, abs(phc - float(ev.cause.phi)), abs(phe - float(ev.effect.phi)))
    sia = new_big_phi.sia(sub)
    b = hub.big_phi(s, e, [(lab, cm, nf) for lab, cm, nf, _ in cuts])
    return dict(q=q, eta=e, state=x, n_cuts=len(cuts), max_cut_err=err, pyphi_phi=float(sia.phi), derived_phi=b["phi"],
                phi_err=abs(float(sia.phi) - b["phi"]), pyphi_cut=" / ".join(y.strip() for y in str(sia.partition).splitlines()),
                derived_cut=b["cut"], c_star=list(spec["c"]), pyphi_c=list(ss.cause.state), e_star=list(spec["eff"]),
                pyphi_e=list(ss.effect.state), side="cause" if b["phi_c"] <= b["phi_e"] else "effect",
                Z=str(spec["Z"]), Z_const=spec["Z"].is_const(), p=str(spec["p_c"]), p_cut=str(b["p_c_cut"]),
                p_poly=spec["p_c"].c, p_cut_poly=b["p_c_cut"].c, Z_poly=spec["Z"].c)


def check4(e):
    hub = Hub(W4, 2)
    cuts = cuts_for(5)
    _, net = network(W4, 2, e)
    out = []
    for x in ("00000", "10000"):
        s = st(x)
        sia = new_big_phi.sia(pyphi.Subsystem(net, s))
        b = hub.big_phi(s, e, [(lab, cm, nf) for lab, cm, nf, _ in cuts])
        sp = b["spec"]
        out.append(dict(eta=e, state=x, pyphi_phi=float(sia.phi), derived_phi=b["phi"], phi_err=abs(float(sia.phi) - b["phi"]),
                        pyphi_cut=" / ".join(y.strip() for y in str(sia.partition).splitlines()), derived_cut=b["cut"],
                        phi_c=b["phi_c"], phi_e=b["phi_e"], side="cause" if b["phi_c"] <= b["phi_e"] else "effect",
                        Z=str(sp["Z"]), Z_const=sp["Z"].is_const(), c_star=list(sp["c"]), e_star=list(sp["eff"]),
                        p_c=str(sp["p_c"]), p_c_cut=str(b["p_c_cut"]), p_e=str(sp["p_e"]), p_e_cut=str(b["p_e_cut"])))
    return out


def dense(xs):
    hub = Hub(W4, 2)
    cuts = [(lab, cm, nf) for lab, cm, nf, _ in cuts_for(5)]
    res = []
    for e in xs:
        a = hub.big_phi(st("00000"), e, cuts)
        b = hub.big_phi(st("10000"), e, cuts)
        res.append((e, a["phi"], b["phi"], a["cut"], b["cut"]))
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    jobs = max(1, min(a.jobs, 2))
    t0 = time.time()
    # C2: derived TPM = input_tpm
    c2 = True
    for w, q in ((W3, 2), (W3, 3), (W4, 2)):
        hub = Hub(w, q)
        for e in (0.1, 0.228, 0.45):
            tpm = input_tpm(table_of(w, q), len(w), e)
            for k, s in enumerate(hub.states()):
                for j in range(hub.N):
                    c2 &= abs(hub.node_prob(j, 1, s).ev(e) - tpm[k, j]) <= 1e-15
    print(f"C2 derived TPM equals input_tpm: {'PASS' if c2 else 'FAIL'}", flush=True)
    etas3 = (0.10, 0.228) if a.quick else tuple(round(0.02 + 0.04 * i, 2) for i in range(12)) + (0.228,)
    tasks = [(q, e, x) for q in (2, 3) for e in etas3 for x in ("0000", "1000")]
    with Pool(jobs) as pool:
        rows = pool.map(check3, tasks)
        cut_err = max(r["max_cut_err"] for r in rows)
        phi_err = max(r["phi_err"] for r in rows)
        print(f"(2,1,1): {len(rows)} cases x {rows[0]['n_cuts']} partitions; max |derived - PyPhi| per-cut phi_c/phi_e = {cut_err:.3e}; "
              f"Phi = {phi_err:.3e}", flush=True)
        same_states = all(r["c_star"] == r["pyphi_c"] and r["e_star"] == r["pyphi_e"] for r in rows)
        same_cut = all(r["pyphi_cut"] == r["derived_cut"] for r in rows)
        print(f"specified cause/effect states match PyPhi: {same_states}; weakest cut matches: {same_cut}", flush=True)
        c1 = all(abs(r["pyphi_phi"] - C1[r["state"]]) < 5e-10 for r in rows if r["q"] == 2 and r["eta"] == 0.10)
        print(f"C1 PyPhi values at eta 0.10: {'PASS' if c1 else 'FAIL'}", flush=True)
        h1 = all(r["Z_const"] and r["Z_poly"][0] == Hub(W3, r["q"]).count_commit(st(r["state"])[0]) for r in rows)
        h1 &= all(r["Z_poly"][0] == P1473[ROLE[r["q"]][r["state"]]][2] for r in rows)
        h2 = all(r["p_poly"] == P1473[ROLE[r["q"]][r["state"]]][0].c and r["p_cut_poly"] == P1473[ROLE[r["q"]][r["state"]]][1].c
                 for r in rows)
        for q in (2, 3):
            for x in ("0000", "1000"):
                r = next(r for r in rows if r["q"] == q and r["state"] == x and r["eta"] == 0.228)
                print(f"  q{q} {x}: side={r['side']} cut={r['derived_cut'].split(' / [')[0]} c*={r['c_star']} "
                      f"sel = p/({r['Z']}), p = {r['p']}, p_cut = {r['p_cut']}", flush=True)
        print(f"selectivity denominators = commit counts (3 for S=0, 5 for S=1 at q2): {h1}", flush=True)
        print(f"derived p, p_cut identical to #1473 polynomials: {h2}", flush=True)
        if a.quick:
            ok = c1 and c2 and h1 and h2 and cut_err <= TOL and phi_err <= TOL
            if not ok:
                raise SystemExit("CHECK FAILED")
            print("QUICK PASS")
            return
        etas4 = tuple(round(0.05 * i, 2) for i in range(1, 10))
        r4 = [x for out in pool.map(check4, etas4) for x in out]
        for r in r4:
            print(f"(2,1,1,1) q2 eta={r['eta']:.2f} {r['state']}: PyPhi {r['pyphi_phi']:.9f} derived {r['derived_phi']:.9f} "
                  f"side={r['side']} cut={r['derived_cut'].split(' / [')[0]} Z={r['Z']} c*={r['c_star']} e*={r['e_star']}", flush=True)
            print(f"     cause p={r['p_c']} p_cut={r['p_c_cut']} | effect p={r['p_e']} p_cut={r['p_e_cut']}", flush=True)
        grid = [round(0.05 + 0.001 * i, 3) for i in range(351)]
        chunks = [grid[i::jobs] for i in range(jobs)]
        dn = sorted(x for part in pool.map(dense, chunks) for x in part)
    gaps = [a_ - b_ for _, a_, b_, _, _ in dn]
    print(f"dense grid 0.05..0.40 step 0.001: {len(dn)} points, min Phi(00000)-Phi(10000) = {min(gaps):.9f} "
          f"at eta {dn[gaps.index(min(gaps))][0]}", flush=True)
    print(f"cuts used on dense grid: 00000 {sorted(set(x[3].split(' / [')[0] for x in dn))}; "
          f"10000 {sorted(set(x[4].split(' / [')[0] for x in dn))}", flush=True)
    t45 = [r for r in r4 if r["eta"] == 0.45]
    h = {
        "H1": h1,
        "H2": h2,
        "H3": cut_err <= TOL and phi_err <= TOL and same_cut and len(set(etas3)) >= 12,
        "H4": all(r["phi_err"] <= TOL for r in r4) and all(r["Z_const"] for r in r4)
        and {r["state"]: r["Z"] for r in r4} == {"00000": "4", "10000": "12"},
        "H5": all(g > 0 for g in gaps),
        "H6": all(r["side"] == "effect" for r in t45) and t45[0]["p_e"] == t45[1]["p_e"]
        and t45[0]["p_e_cut"] == t45[1]["p_e_cut"] and all(abs(r["derived_phi"] - (-0.091047020)) < 5e-10 for r in t45),
    }
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    print(f"total {time.time() - t0:.0f} s")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        for r in rows:
            for k in ("p_poly", "p_cut_poly", "Z_poly"):
                r[k] = [str(v) for v in r[k]]
        (out / "results.json").write_text(json.dumps(dict(
            hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()}, three_party=rows, four_party=r4,
            dense=[dict(eta=e, phi_00000=x, phi_10000=y, cut_00000=c0, cut_10000=c1_) for e, x, y, c0, c1_ in dn]),
            indent=2) + "\n")


if __name__ == "__main__":
    main()
