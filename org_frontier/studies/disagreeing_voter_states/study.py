"""disagreeing_voter_states: states whose voters disagree (e.g. hub 0, voters 1 0 0): no possible cause, what PyPhi returns, effect-side onset, weakest cut.

python -m org_frontier.studies.disagreeing_voter_states.study --jobs 2 --write   # full run
python -m org_frontier.studies.disagreeing_voter_states.study --quick            # CI check
Hypotheses fixed in hypotheses.md (commit f853e25a; Amendments 1 and 2 committed before the full run) before any code of this study. closed.py and cuts.py (copied from #1495) make no PyPhi call;
PyPhi is used for its TPM builder, Subsystem validation, intrinsic information and sia, and nothing else.
"""

import argparse
import json
import math
import os
from itertools import product
from multiprocessing import Pool
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402
from pyphi.conf import config  # noqa: E402
from pyphi.direction import Direction  # noqa: E402
from pyphi.exceptions import StateUnreachableError  # noqa: E402
import pyphi.subsystem as _psub  # noqa: E402
from pyphi.tpm import ExplicitTPM  # noqa: E402

from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import table_of  # noqa: E402
from org_frontier.studies.disagreeing_voter_states.census import network  # noqa: E402
from org_frontier.studies.disagreeing_voter_states.closed import G, _mean_p, closed, eta_star, group_cut, out_cut, state_tuple  # noqa: E402
from org_frontier.studies.disagreeing_voter_states.cuts import Num, enumerate_cuts, ordered_cuts  # noqa: E402
from pyphi.partition import system_partitions  # noqa: E402

RULES = {
    "1of2": ((1, 1), 1), "1of3": ((1, 1, 1), 1), "1of4": ((1,) * 4, 1), "2of4": ((1,) * 4, 2),
    "w211q2": ((2, 1, 1), 2), "w2111q2": ((2, 1, 1, 1), 2), "w3211q2": ((3, 2, 1, 1), 2), "w3211q3": ((3, 2, 1, 1), 3),
}
TOL = 1e-12
BASE = (0.15, 0.25, 0.45)
CUT_X4 = [(1, 0, 0, 0), (0, 0, 0, 1), (1, 1, 0, 0), (0, 1, 1, 1)]
_C = {}


def cuts(N):
    if N not in _C:
        _C[N] = enumerate_cuts(N)
    return _C[N]


def disagreeing(n):
    return [x for x in product((0, 1), repeat=n) if 0 < sum(x) < n]


def tval(w, q, x):
    return int(sum(a * b for a, b in zip(w, x)) >= q)


def a_of(w, q, x, e):
    h = Num(w, q, e)
    return 1 if G(h.pS1[x], h.f) > 0 else 0


def eta_star_x(w, q, x):
    """First eta in (0, 0.5) where the effect state of voters x switches (scan from 1e-6 in 1e-4 steps, bisect to 1e-13); None if none."""
    a0 = a_of(w, q, x, 1e-6)
    prev, k = 1e-6, 1
    while prev < 0.5 - 1e-4:
        cur = min(1e-6 + k * 1e-4, 0.5 - 1e-9)
        if a_of(w, q, x, cur) != a0:
            lo, hi = prev, cur
            while hi - lo > 1e-13:
                m = (lo + hi) / 2
                lo, hi = (m, hi) if a_of(w, q, x, m) == a0 else (lo, m)
            return hi
        prev, k = cur, k + 1
    return None


def mixed(w, q, e, s0, x):
    n = len(w)
    h = Num(w, q, e)
    f = h.f
    P = h.pS1[x]
    a = 1 if G(P, f) > 0 else 0
    pe, fa = (P, f) if a == 1 else (1 - P, 1 - f)
    return dict(h=h, a=a, p_e=pe, eff=(a,) + (s0,) * n, ii_e=pe * (math.log2(pe / fa) + 1))


def predict_cut(w, q, e, s0, x):
    """Closed-form prediction: Phi < 0 iff some M has phi_e(M) < 0; weakest cuts in the families out(M), group(M); phi = min(0, phi_e)."""
    n = len(w)
    N = n + 1
    c = mixed(w, q, e, s0, x)
    h = c["h"]
    cands, neg = [], False
    for mask in range(1, 2 ** n):
        idx = [i for i in range(n) if (mask >> i) & 1]
        k = len(idx)
        ge = _mean_p(h, x, idx, c["a"])
        phe = c["p_e"] * math.log2(c["p_e"] / ge)
        neg |= phe < -TOL
        phi = min(0.0, phe)
        cands.append((phi / (k * n), phi, out_cut(mask, n)))
        cands.append((phi / (k * (N - k)), phi, group_cut(mask, n)))
    best = min(c0[0] for c0 in cands)
    if not neg:
        return dict(neg=False, phi=0.0, cuts=set(), c=c)
    tied = [c0 for c0 in cands if c0[0] - best <= TOL]
    return dict(neg=True, phi=max(c0[1] for c0 in tied), cuts={c0[2] for c0 in tied}, c=c)


def list_pred(c, s, N):
    """The same quantities from the full derived list of system partitions (phi_c = 0, phi = min(0, phi_e))."""
    h = c["h"]
    rows = []
    for cm, nsev in cuts(N).items():
        mask = sum(1 << (i - 1) for i in range(1, N) if cm[i][0])
        sev = sum(1 << (j - 1) for j in range(1, N) if cm[0][j])
        pec = h.fwd(c["eff"], s, mask, sev)
        phe = c["p_e"] * math.log2(c["p_e"] / pec) if pec > 0 else math.inf
        ph = min(0.0, phe)
        rows.append((ph / nsev, ph, cm, phe))
    best = min(r[0] for r in rows)
    tied = [r for r in rows if r[0] - best <= TOL]
    # Amendment 2: PyPhi's sia stops at the first partition (in its list order) whose phi is 0
    phis = {r[2]: r[1] for r in rows}
    bkey, bcut, bphi = (math.inf, -math.inf), None, None
    for cm in ordered_cuts(N):
        ph = phis[cm]
        key = (ph / sum(sum(r) for r in cm), -ph)
        if key < bkey:
            bkey, bcut, bphi = key, cm, ph
        if ph == 0.0:
            break
    return dict(neg=best < -TOL, phi=max(r[1] for r in tied), tied={r[2] for r in tied}, zero_ok={r[2] for r in rows if r[3] >= -TOL},
                phis=phis, rule_cut=bcut, rule_phi=bphi)


_ORIG_BACKWARD = _psub._backward_tpm


def _zero_guard(forward_tpm, state, indices):
    """Counterfactual patch (Amendment 1): an all-zero backward TPM where PyPhi raises StateUnreachableError."""
    try:
        return _ORIG_BACKWARD(forward_tpm, state, indices)
    except StateUnreachableError:
        return ExplicitTPM(np.zeros(np.asarray(forward_tpm.tpm).shape))


def pyphi_order(N):
    _, net = network((1,) * (N - 1), 1, 0.1)
    sub = pyphi.Subsystem(net, (0,) * N)
    return [cm_of(p, N) for p in system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme=config.SYSTEM_PARTITION_TYPE)]


def cm_of(part, N):
    return tuple(tuple(int(v) for v in r) for r in np.array(part.cut_matrix(N), dtype=int))


def prob_of_state(tpm, s):
    """p(s | c) for all previous states c (row k of the state-by-node TPM, node j = bit j of k)."""
    N = len(s)
    out = []
    for k in range(2 ** N):
        p = 1.0
        for j in range(N):
            p *= tpm[k, j] if s[j] == 1 else 1 - tpm[k, j]
        out.append(p)
    return out


def point(args):
    nm, s0, x, tag, e, do_cut = args
    w, q = RULES[nm]
    n = len(w)
    N = n + 1
    s = (s0,) + x
    tpm, net = network(w, q, e)
    ps = prob_of_state(tpm, s)
    out = dict(rule=nm, s0=s0, x="".join(map(str, x)), tag=tag, eta=e, n=n, do_cut=do_cut, h1=max(ps) == 0.0)
    try:
        pyphi.Subsystem(net, s)
        out["h2"] = False
    except StateUnreachableError:
        out["h2"] = True
    c = mixed(w, q, e, s0, x)
    try:
        with config.override(VALIDATE_SUBSYSTEM_STATES=False):
            pyphi.Subsystem(net, s)
        out["h2b"] = False
    except StateUnreachableError:
        out["h2b"] = True
    _psub._backward_tpm = _zero_guard
    try:
        return _patched(out, net, s, w, q, e, s0, x, N, c, do_cut)
    finally:
        _psub._backward_tpm = _ORIG_BACKWARD


def _patched(out, net, s, w, q, e, s0, x, N, c, do_cut):
    with config.override(VALIDATE_SUBSYSTEM_STATES=False):
        sub = pyphi.Subsystem(net, s)
        sse = new_big_phi.system_intrinsic_information(sub, directions=[Direction.EFFECT])
        ssb = new_big_phi.system_intrinsic_information(sub)
        rep = np.asarray(sub.cause_repertoire(sub.node_indices, sub.node_indices))
        sd = new_big_phi.sia(sub)
        out.update(h3=tuple(sse.effect.state) == c["eff"] and abs(float(sse.effect.intrinsic_information) - c["ii_e"]) <= TOL,
                   eff_state="".join(map(str, sse.effect.state)), a_derived=c["a"],
                   h5=bool(np.all(rep == 0)) and abs(float(ssb.cause.intrinsic_information)) <= 1e-15,
                   ii_c=float(ssb.cause.intrinsic_information),
                   h6=isinstance(sd, new_big_phi.NullSystemIrreducibilityAnalysis) and float(sd.phi) == 0.0 and sd.partition is None
                   and [r.name for r in sd.reasons] == ["NO_CAUSE"], reasons=[r.name for r in sd.reasons])
        if do_cut:
            pr = predict_cut(w, q, e, s0, x)
            ld = list_pred(c, s, N)
            with config.override(SHORTCIRCUIT_SIA=False):
                so = new_big_phi.sia(sub)
                if N - 1 <= 3:
                    pc = {}
                    for p in system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme=config.SYSTEM_PARTITION_TYPE):
                        pc[cm_of(p, N)] = float(new_big_phi.evaluate_partition(p, sub, ssb).phi)
                    out["h7d"] = all(abs(pc[cm] - v) <= TOL for cm, v in ld["phis"].items()) and set(pc) == set(ld["phis"])
            phi = float(so.phi)
            pm = cm_of(so.partition, N) if so.partition is not None else None
            out.update(phi=phi, pred_phi=pr["phi"], pred_neg=pr["neg"], list_neg=ld["neg"], n_pred=len(pr["cuts"]), n_list=len(ld["tied"]) if ld["neg"] else 0,
                       h7a=(phi <= 1e-15) and ((phi < -TOL) == pr["neg"]) and pr["neg"] == ld["neg"],
                       h7b=(pr["cuts"] == ld["tied"] and abs(pr["phi"] - ld["phi"]) <= TOL) if pr["neg"] else None,
                       h7c=((pm in pr["cuts"]) if pr["neg"] else (pm in ld["zero_ok"])) and abs(phi - pr["phi"]) <= TOL,
                       h7e=pm == ld["rule_cut"] and abs(phi - ld["rule_phi"]) <= TOL)
    return out


def controls(nm):
    w, q = RULES[nm]
    n = len(w)
    ok = True
    for st in "OABC":
        sv = state_tuple(st, n)
        c = closed(w, q, 0.25, st)
        _, net = network(w, q, 0.25)
        sub = pyphi.Subsystem(net, sv)
        ss = new_big_phi.system_intrinsic_information(sub)
        ok &= (tuple(ss.effect.state) == c["eff"] and tuple(ss.cause.state) == c["cause"] and abs(float(ss.effect.intrinsic_information) - c["ii_e"]) <= TOL
               and abs(float(ss.cause.intrinsic_information) - c["ii_c"]) <= TOL and max(prob_of_state(network(w, q, 0.25)[0], sv)) > 0)
    return ok


def reach(nm):
    w, q = RULES[nm]
    n = len(w)
    tpm, _ = network(w, q, 0.25)
    states = [tuple(st) for st in product((0, 1), repeat=n + 1)]
    pos = [st for st in states if max(prob_of_state(tpm, st)) > 0]
    return len(pos) == 4 and all(len(set(st[1:])) == 1 for st in pos)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    jobs = max(1, min(a.jobs, 2))
    names = ["1of2", "w211q2"] if a.quick else list(RULES)
    c1 = True
    for nm in names:
        w, q = RULES[nm]
        n = len(w)
        for e in (0.25, 0.45):
            tpm = input_tpm(table_of(w, q), n, e)
            h = Num(w, q, e)
            for k in range(2 ** (n + 1)):
                st = tuple((k >> i) & 1 for i in range(n + 1))
                c1 &= abs(h.pS1[st[1:]] - tpm[k, 0]) <= 1e-15 and all(tpm[k, j] == st[0] for j in range(1, n + 1))
    print(f"C1 derived TPM equals input_tpm ({len(names)} rules): {'PASS' if c1 else 'FAIL'}", flush=True)
    with Pool(jobs) as pool:
        c2l = pool.map(controls, names, chunksize=1)
        rl = pool.map(reach, names, chunksize=1)
    c3 = all(ordered_cuts(N) == pyphi_order(N) for N in (3, 4, 5))
    print(f"C3 derived ordered cut list equals PyPhi's as a sequence (N = 3, 4, 5): {'PASS' if c3 else 'FAIL'}", flush=True)
    c2 = all(c2l) and c3
    print(f"C2 control states O, A, B, C: Subsystem accepted, PyPhi states and ii equal #1495's closed forms ({len(names)} rules): {'PASS' if c2 else 'FAIL'}", flush=True)
    if not (c1 and c2):
        raise SystemExit("CONTROL FAILED")
    tasks, onset, h4a, h4c_pts = [], {}, True, []
    nstates = 0
    for nm in names:
        w, q = RULES[nm]
        n = len(w)
        for x in disagreeing(n):
            # H4a: the scan of G(P(x; eta)) changes sign iff t(x) = 0
            signs = {a_of(w, q, x, 0.0005 + 0.001 * k) for k in range(499)}
            h4a &= (len(signs) == 2) == (tval(w, q, x) == 0)
            es = eta_star_x(w, q, x)
            onset[(nm, x)] = es
            for s0 in (0, 1):
                nstates += 1
                cut_state = (n <= 3) or (x in CUT_X4)
                if a.quick:
                    cut_state = cut_state and nm == "1of2" or (nm == "w211q2" and x in [(1, 0, 0), (0, 1, 1)])
                pts = [(t, e) for t, e in zip(("0.15", "0.25", "0.45"), BASE)]
                if es is not None:
                    pts += [("onset-5e-6", es - 5e-6), ("onset+5e-6", es + 5e-6)]
                for t, e in pts:
                    tasks.append((nm, s0, x, t, e, cut_state))
    with Pool(jobs) as pool:
        rows = pool.map(point, tasks, chunksize=2)
    cutr = [r for r in rows if r["do_cut"]]
    print(f"states tested: {nstates} disagreeing states of {len(names)} rules, {len(rows)} points, {len(cutr)} with the cut check", flush=True)
    print("cut check (PyPhi with the short-circuit off):", flush=True)
    for r in cutr:
        print(f"  {r['rule']:8s} hub {r['s0']} voters {r['x']} {r['tag']:10s} eta={r['eta']:.9f} Phi PyPhi {r['phi']:+.9f} predicted {r['pred_phi']:+.9f} "
              f"negative predicted {r['pred_neg']} (list {r['list_neg']}) ties predicted {r['n_pred']} (list {r['n_list']}) PyPhi cut ok {r['h7c']} first-zero rule ok {r['h7e']}", flush=True)
    h1 = all(r["h1"] for r in rows) and all(rl)
    h2 = all(r["h2"] for r in rows)
    h2b = all(r["h2b"] for r in rows)
    h3 = all(r["h3"] for r in rows)
    on = [r for r in rows if r["tag"].startswith("onset")]
    h4b = all((r["eff_state"][0] == "0") == (r["tag"] == "onset-5e-6") for r in on)
    noon = [r for r in rows if r["tag"] in ("0.15", "0.25", "0.45") and onset[(r["rule"], tuple(int(ch) for ch in r["x"]))] is None]
    h4c = all(r["eff_state"][0] == "1" for r in noon)
    h4 = h4a and h4b and h4c
    h5 = all(r["h5"] for r in rows)
    h6 = all(r["h6"] for r in rows)
    h7a = all(r["h7a"] for r in cutr)
    neg = [r for r in cutr if r["pred_neg"]]
    h7b = all(r["h7b"] for r in neg)
    h7c = all(r["h7c"] for r in cutr)
    h7d_rows = [r for r in cutr if "h7d" in r]
    h7d = all(r["h7d"] for r in h7d_rows)
    h7e = all(r["h7e"] for r in cutr)
    print(f"H1 p(s|c) is exactly 0 for all previous states at {len(rows)} points; the reachable states are the 4 uniform-voter states ({len(names)} rules): {h1}", flush=True)
    print(f"H2 Subsystem raises StateUnreachableError at {sum(r['h2'] for r in rows)} of {len(rows)} points: {h2}", flush=True)
    print(f"H2b the derivation's claim that a Subsystem is built with validation off holds at {sum(not r['h2b'] for r in rows)} of {len(rows)} points (PyPhi raises StateUnreachableError at {sum(r['h2b'] for r in rows)}): {not h2b}", flush=True)
    print("counterfactual (the zero-backward-TPM patch of Amendment 1; not PyPhi's behaviour):", flush=True)
    print(f"H3p effect state and ii_e equal the derived ones at {sum(r['h3'] for r in rows)} of {len(rows)} points: {h3}", flush=True)
    print(f"H4a the scan of G(P(x)) changes sign iff t(x) = 0 (all voter patterns): {h4a}", flush=True)
    print(f"H4bp effect state 0 below and 1 above eta*(x) at {len(on)} onset probes: {h4b}", flush=True)
    print(f"H4cp effect state 1 at {len(noon)} points of states without an onset: {h4c}", flush=True)
    print(f"H5p cause repertoire all zero and cause ii = 0 at {sum(r['h5'] for r in rows)} of {len(rows)} points: {h5}", flush=True)
    print(f"H6p default sia is a null analysis, Phi 0, no partition, reasons [NO_CAUSE] at {sum(r['h6'] for r in rows)} of {len(rows)} points: {h6}", flush=True)
    print(f"H7ap Phi <= 0 and negative exactly where predicted ({sum(r['h7a'] for r in cutr)} of {len(cutr)} points; {len(neg)} predicted negative): {h7a}", flush=True)
    print(f"H7bp predicted tie set equals the derived list's tied set and Phi ({sum(bool(r['h7b']) for r in neg)} of {len(neg)} negative points): {h7b}", flush=True)
    print(f"H7cp PyPhi's cut and Phi match the prediction ({sum(r['h7c'] for r in cutr)} of {len(cutr)} points): {h7c}", flush=True)
    print(f"H7d (Amendment 2) PyPhi's phi of every partition equals min(0, phi_e) of the derived list ({sum(r['h7d'] for r in h7d_rows)} of {len(h7d_rows)} points, n <= 3): {h7d}", flush=True)
    print(f"H7e (Amendment 2) PyPhi's sia equals the first-zero-stop rule on the derived ordered list ({sum(r['h7e'] for r in cutr)} of {len(cutr)} points): {h7e}", flush=True)
    h = dict(H1=h1, H2=h2, H2b=not h2b, H4a=h4a, H3p=h3, H4bp=h4b, H4cp=h4c, H5p=h5, H6p=h6, H7ap=h7a, H7bp=h7b, H7cp=h7c, H7d=h7d, H7e=h7e)
    if a.quick:
        print("QUICK PASS")
        return
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    print("H3, H4b, H4c, H5, H6, H7 as pre-registered: PyPhi raises before returning anything (H2b): REFUTED")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        fails = [r for r in rows if not all(r.get(k, True) is not False for k in ("h1", "h2", "h3", "h5", "h6", "h7b", "h7d", "h7e")) or not r["h2b"]]  # H2b, H7a, H7c fail by design (refuted)
        (out / "results.json").write_text(json.dumps(dict(
            hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()}, n_points=len(rows),
            onsets={f"{nm} {''.join(map(str, x))}": v for (nm, x), v in onset.items()}, cut_points=[{k: v for k, v in r.items() if k in ("rule", "s0", "x", "tag", "eta", "phi", "pred_phi", "pred_neg", "list_neg", "n_pred", "h7a", "h7b", "h7c", "h7d", "h7e")} for r in cutr],
            failing_points=[{k: v for k, v in r.items() if k in ("rule", "s0", "x", "tag", "eta")} for r in fails]),
            indent=2, default=str) + "\n")


if __name__ == "__main__":
    main()
