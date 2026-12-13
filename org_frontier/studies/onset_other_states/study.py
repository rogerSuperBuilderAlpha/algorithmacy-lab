"""onset_other_states: the input-noise onset, the specified states and the weakest cut from states A = 1..1, B = (1, 0..0), C = (0, 1..1).

python -m org_frontier.studies.onset_other_states.study --jobs 2 --write   # full run
python -m org_frontier.studies.onset_other_states.study --quick            # CI check
Hypotheses fixed in hypotheses.md (commit 63f1c8b9; Amendment 1 committed before the full run) before any code of this study. closed.py and cuts.py make no PyPhi call;
PyPhi is used for its specified states, intrinsic information, sia (cut, phi) and the TPM builder, and nothing else.
"""

import argparse
import json
import math
import os
from multiprocessing import Pool
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import table_of  # noqa: E402
from org_frontier.studies.onset_other_states.census import network  # noqa: E402
from org_frontier.studies.onset_other_states.closed import G, closed, eta_star, predict_cut, s_cut, state_tuple  # noqa: E402
from org_frontier.studies.onset_other_states.cuts import Num, enumerate_cuts  # noqa: E402

RULES = {
    "1of2": ((1, 1), 1, 0.409062235), "1of3": ((1, 1, 1), 1, 0.357989281), "1of4": ((1,) * 4, 1, 0.320830270),
    "2of4": ((1,) * 4, 2, 0.451808471), "w211q2": ((2, 1, 1), 2, 0.459929629), "w2111q2": ((2, 1, 1, 1), 2, 0.426717458),
    "w3211q2": ((3, 2, 1, 1), 2, 0.395245001), "w3211q3": ((3, 2, 1, 1), 3, 0.442093477),
    "1of5": ((1,) * 5, 1, 0.291647825), "2of5": ((1,) * 5, 2, 0.416772830), "w21111q2": ((2, 1, 1, 1, 1), 2, 0.398633733),
    "w21111q3": ((2, 1, 1, 1, 1), 3, 0.469249350), "w22111q2": ((2, 2, 1, 1, 1), 2, 0.376718620),
}
TOL = 1e-12
_C = {}


def cuts(N):
    if N not in _C:
        _C[N] = enumerate_cuts(N)
    return _C[N]


def etas_for(es):
    return [("onset-5e-6", es - 5e-6), ("onset+5e-6", es + 5e-6), ("0.15", 0.15), ("0.25", 0.25), ("0.45", 0.45)]


def cm_of(part, N):
    return tuple(tuple(int(v) for v in r) for r in np.array(part.cut_matrix(N), dtype=int))


def point(args):
    nm, st, tag, e, es, do_sia = args
    w, q, _ = RULES[nm]
    n = len(w)
    N = n + 1
    sv = state_tuple(st, n)
    c = closed(w, q, e, st)
    _, net = network(w, q, e)
    sub = pyphi.Subsystem(net, sv)
    ss = new_big_phi.system_intrinsic_information(sub)
    out = dict(rule=nm, state=st, tag=tag, eta=e, n=n, do_sia=do_sia,
               eff_ok=tuple(ss.effect.state) == c["eff"], cause_ok=tuple(ss.cause.state) == c["cause"],
               ii_e_err=abs(float(ss.effect.intrinsic_information) - c["ii_e"]),
               ii_c_err=abs(float(ss.cause.intrinsic_information) - c["ii_c"]),
               eff_state="".join(map(str, ss.effect.state)), cause_state="".join(map(str, ss.cause.state)), a_derived=c["a"])
    if do_sia:
        pred = predict_cut(w, q, e, st)
        pa = predict_cut(w, q, e, st, "amended")
        d = c["h"].whole(sv, cuts(N))
        s = new_big_phi.sia(sub)
        pm = cm_of(s.partition, N)
        tp, td, ta = set(pred["cuts"]), set(d["tied_cuts"]), set(pa["cuts"])
        p1 = c["h"].pS1[(0,) * n]
        out.update(phi=float(s.phi), pred_phi=pred["phi"], derived_phi=d["phi"], pred_labels=pred["labels"], pa_phi=pa["phi"], pa_labels=pa["labels"], n_pa=len(ta),
                   h6a_set=ta == td, h6a_phi=abs(pa["phi"] - d["phi"]) <= TOL, h7a_in=pm in ta, h7a_phi=abs(pa["phi"] - float(s.phi)) <= TOL, n_pred=len(tp), n_derived=len(td),
                   h6_set=tp == td, h6_phi=abs(pred["phi"] - d["phi"]) <= TOL,
                   h7_in=pm in tp, h7_phi=abs(pred["phi"] - float(s.phi)) <= TOL,
                   pyphi_is_scut_all=pm == s_cut((1 << n) - 1, n), p1_formula=p1 * math.log2(p1 / c["f"]),
                   above=(es is not None and e > es),
                   cause_bound=all(r["phi_c"] <= r["phi_e"] + 1e-15 for r in pred["rows"]))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    jobs = max(1, min(a.jobs, 2))
    names = ["1of2", "w211q2", "w2111q2"] if a.quick else list(RULES)
    # C1: derived float TPM equals input_tpm
    c1 = True
    for nm in names:
        w, q, _ = RULES[nm]
        n = len(w)
        for e in (0.25, 0.45):
            tpm = input_tpm(table_of(w, q), n, e)
            h = Num(w, q, e)
            for k in range(2 ** (n + 1)):
                s = tuple((k >> i) & 1 for i in range(n + 1))
                c1 &= abs(h.pS1[s[1:]] - tpm[k, 0]) <= 1e-15 and all(tpm[k, j] == s[0] for j in range(1, n + 1))
    print(f"C1 derived TPM equals input_tpm ({len(names)} rules): {'PASS' if c1 else 'FAIL'}", flush=True)
    if not c1:
        raise SystemExit("CONTROL FAILED")
    es, es_B, grid = {}, {}, {}
    for nm in names:
        w, q, pub = RULES[nm]
        es[nm] = eta_star(w, q, "O")
        es_B[nm] = eta_star(w, q, "B")
        grid[nm] = all(G(Num(w, q, 0.0005 + 0.001 * k).pS1[(1,) * len(w)], Num(w, q, 0.5).f) > 0 for k in range(499))
        # A and C: no switch of the specified effect state anywhere on the grid
        grid[nm] = grid[nm] and eta_star(w, q, "A") is None and eta_star(w, q, "C") is None
    c2a = all(abs(es[nm] - RULES[nm][2]) <= 1e-9 for nm in names)
    print(f"C2a derived eta*(O) equals #1480's published value within 1e-9 ({len(names)} rules): {c2a}", flush=True)
    # predictions, from the formulas alone, before PyPhi is called
    print("predicted weakest cuts (formula only; out/s/g = out(M)/s(M)/group(M), M = the voters whose input to S is severed, as a bitmask; s is the pre-registered family, g the amended one):", flush=True)
    for nm in names:
        w, q, _ = RULES[nm]
        if len(w) > 4:
            continue
        for st in "ABC":
            for tag, e in etas_for(es[nm]):
                p = predict_cut(w, q, e, st)
                pa = predict_cut(w, q, e, st, "amended")
                lab = " ".join(f"{k}{m}" for k, m in p["labels"])
                laba = " ".join(f"{k}{m}" for k, m in pa["labels"])
                extra = "" if set(p["cuts"]) == set(pa["cuts"]) else f" | amended family: Phi {pa['phi']:+.9f} cuts [{laba}]"
                print(f"  {nm:8s} {st} {tag:10s} eta={e:.9f} predicted Phi {p['phi']:+.9f} cuts [{lab}]{extra}", flush=True)
    tasks = []
    for nm in names:
        w, q, _ = RULES[nm]
        do = len(w) <= 4
        pts = etas_for(es[nm])
        if a.quick:
            pts = [pts[0], pts[1], pts[3]]
        for st in "ABC":
            tasks += [(nm, st, tag, e, es[nm], do) for tag, e in pts]
        tasks += [(nm, "O", tag, e, es[nm], False) for tag, e in pts[:2]]
    with Pool(jobs) as pool:
        rows = pool.map(point, tasks, chunksize=1)
    print("PyPhi:", flush=True)
    for r in rows:
        line = (f"  {r['rule']:8s} {r['state']} {r['tag']:10s} eta={r['eta']:.9f} effect {r['eff_state']} cause {r['cause_state']} "
                f"derived effect a*={r['a_derived']} states match {r['eff_ok'] and r['cause_ok']}")
        if r["do_sia"]:
            line += (f" | Phi PyPhi {r['phi']:+.9f} predicted {r['pred_phi']:+.9f} ties predicted {r['n_pred']} (list {r['n_derived']}) "
                     f"same set {r['h6_set']} PyPhi cut in set {r['h7_in']} | amended family: same set {r['h6a_set']} PyPhi cut in set {r['h7a_in']}")
        print(line, flush=True)
    sp = [r for r in rows if r["state"] != "O"]
    ctl = [r for r in rows if r["state"] == "O"]
    c2 = all(r["eff_ok"] and r["cause_ok"] and r["ii_e_err"] <= TOL and r["ii_c_err"] <= TOL for r in ctl) and c2a
    print(f"C2 state O (#1480) re-run: derived eta*, effect and cause states and ii equal PyPhi at {len(ctl)} points: {'PASS' if c2 else 'FAIL'}", flush=True)
    if not c2:
        raise SystemExit("CONTROL FAILED")
    sia = [r for r in sp if r["do_sia"]]
    h1 = all(r["eff_ok"] and r["cause_ok"] for r in sp)
    h2 = all(r["ii_e_err"] <= TOL and r["ii_c_err"] <= TOL for r in sp)
    h3a = all(grid.values())
    h3b = True
    for nm in names:
        lo = next(r for r in sp if r["rule"] == nm and r["state"] == "B" and r["tag"] == "onset-5e-6")
        hi = next(r for r in sp if r["rule"] == nm and r["state"] == "B" and r["tag"] == "onset+5e-6")
        h3b &= (lo["eff_state"] == "0" + "1" * lo["n"] and hi["eff_state"] == "1" * (hi["n"] + 1)
                and abs(es_B[nm] - es[nm]) <= 1e-12 and abs(es_B[nm] - RULES[nm][2]) <= 1e-9)
    h4 = all((r["phi"] > 0) if r["state"] in "AC" else ((r["phi"] < 0) if r["above"] else (r["phi"] > 0)) for r in sia)
    b_above = [r for r in sia if r["state"] == "B" and r["above"]]
    h5 = all(r["pyphi_is_scut_all"] and abs(r["phi"] - r["p1_formula"]) <= TOL for r in b_above)
    h6 = all(r["h6_set"] and r["h6_phi"] for r in sia)
    h7 = all(r["h7_in"] and r["h7_phi"] for r in sia)
    h6a = all(r["h6a_set"] and r["h6a_phi"] for r in sia)
    h7a = all(r["h7a_in"] and r["h7a_phi"] for r in sia)
    h8 = all(r["cause_bound"] for r in sia if r["state"] == "A")
    print(f"H1 PyPhi's specified cause and effect states equal the derived ones at {len(sp)} points: {h1}", flush=True)
    print(f"H2 PyPhi's cause ii and effect ii equal the derived ii within 1e-12 at {len(sp)} points: {h2}", flush=True)
    print(f"H3a G(P(1..1)) > 0 on the 499-point grid and no switch of the A and C effect state ({len(names)} rules): {h3a}", flush=True)
    print(f"H3b B switches from effect 0 1..1 to 1 1..1 across eta*(O) and eta*(B) = eta*(O) = published ({len(names)} rules): {h3b}", flush=True)
    print(f"H4 sign of Phi: A and C positive, B positive below and negative above eta*(O) ({len(sia)} points): {h4}", flush=True)
    print(f"H5 B above the onset: PyPhi's cut is voter->S only and Phi = p1 log2(p1/f) ({len(b_above)} points): {h5}", flush=True)
    print(f"H6 predicted tie set equals the derived list's tied set and Phi ({sum(r['h6_set'] and r['h6_phi'] for r in sia)} of {len(sia)} points): {h6}", flush=True)
    print(f"H7 PyPhi's cut is in the predicted set and its Phi equals the predicted Phi ({sum(r['h7_in'] and r['h7_phi'] for r in sia)} of {len(sia)} points): {h7}", flush=True)
    print(f"H6a (Amendment 1: out(M) and group(M)) predicted tie set equals the derived list's tied set and Phi ({sum(r['h6a_set'] and r['h6a_phi'] for r in sia)} of {len(sia)} points): {h6a}", flush=True)
    print(f"H7a (Amendment 1) PyPhi's cut is in the predicted set and its Phi equals the predicted Phi ({sum(r['h7a_in'] and r['h7a_phi'] for r in sia)} of {len(sia)} points): {h7a}", flush=True)
    print(f"H8 state A is cause-bound ({sum(r['cause_bound'] for r in sia if r['state'] == 'A')} of {sum(r['state'] == 'A' for r in sia)} points): {h8}", flush=True)
    h = dict(H1=h1, H2=h2, H3a=h3a, H3b=h3b, H4=h4, H5=h5, H6=h6, H7=h7, H6a=h6a, H7a=h7a, H8=h8)
    if a.quick:
        print("QUICK PASS")
        return
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
                                                           eta_star=es, points=rows), indent=2, default=str) + "\n")


if __name__ == "__main__":
    main()
