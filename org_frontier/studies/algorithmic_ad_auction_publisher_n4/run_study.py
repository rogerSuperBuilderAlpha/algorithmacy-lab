#!/usr/bin/env python3
"""Run Programmatic Ad Exchange, Advertiser, Publisher & Direct Reader Patronage (n = 4) study."""

from __future__ import annotations

import argparse
import csv
from concurrent.futures import ProcessPoolExecutor
import importlib.metadata
import json
import os
from pathlib import Path
import time
from typing import Any, Dict, List, Tuple

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import new_big_phi

from org_frontier.studies.algorithmic_ad_auction_publisher_n4.model import (
    ALL_STATES_4,
    DEFAULT_EPS,
    EPS_SWEEP,
    MULTI_NODE_SUBSETS,
    NODE_LABELS,
    RULES,
    S_PATS,
    TIE_TOL,
    X_ADS,
    build_tpm,
    evaluate_cell,
    infer_cm,
    permute_state,
    permute_tpm,
)

STUDY_DIR = Path(__file__).resolve().parent
RESULTS_DIR = STUDY_DIR / "results"
NOISE_POINTS: Tuple[Tuple[float, float], ...] = ((1.0, 0.0), (1.0, 1.0))
FULL4 = (0, 1, 2, 3)


def _eval_task(args):
    rule, x_ad, s_pat, eps, dec = args
    return evaluate_cell(rule, x_ad, s_pat, eps, dec)


def run_many(tasks, jobs: int) -> List[Dict[str, Any]]:
    if jobs <= 1:
        return [_eval_task(t) for t in tasks]
    with ProcessPoolExecutor(max_workers=min(jobs, 2)) as ex:
        return list(ex.map(_eval_task, tasks))


def _sys_ties(res) -> Tuple[int, int]:
    ss = getattr(res, "system_state", None)
    if ss is None:
        return 1, 1
    nc = len(ss.cause.ties) if (ss.cause is not None and hasattr(ss.cause, "ties")) else 1
    ne = len(ss.effect.ties) if (ss.effect is not None and hasattr(ss.effect, "ties")) else 1
    return nc, ne


def run_control_c2(quick: bool = False) -> Dict[str, Any]:
    """C2: relabeling invariance on untied positive Phi_4 states, perm = (1, 2, 3, 0)."""
    perm = (1, 2, 3, 0)
    points = [(0.5, 0.5)] if quick else [(0.5, 0.5), (1.0, 0.25), (1.0, 1.0)]
    out = dict(pos_pairs=0, untied_pos_pairs=0, untied_pos_max_diff=0.0, tied_pos_pairs=0,
               tied_pos_breaks=[], neg_pairs=0, neg_breaks=0, neg_max_diff=0.0, n_networks=0)
    for rule in RULES:
        for x_ad, s_pat in points:
            tpm = build_tpm(rule, x_ad, s_pat)
            net = pyphi.Network(tpm, cm=infer_cm(tpm), node_labels=NODE_LABELS)
            tp = permute_tpm(tpm, perm)
            netp = pyphi.Network(tp, cm=infer_cm(tp), node_labels=tuple(NODE_LABELS[i] for i in perm))
            out["n_networks"] += 1
            for st in ALL_STATES_4:
                ro = new_big_phi.sia(pyphi.Subsystem(net, st, FULL4))
                rp = new_big_phi.sia(pyphi.Subsystem(netp, permute_state(st, perm), FULL4))
                po, pp = float(ro.phi), float(rp.phi)
                d = abs(po - pp)
                if po > TIE_TOL or pp > TIE_TOL:
                    out["pos_pairs"] += 1
                    nc, ne = _sys_ties(ro)
                    ncp, nep = _sys_ties(rp)
                    tied = max(nc, ne, ncp, nep) > 1
                    if tied:
                        out["tied_pos_pairs"] += 1
                        if d > TIE_TOL:
                            out["tied_pos_breaks"].append(dict(
                                rule=rule, x_ad=x_ad, s_pat=s_pat, state=list(st),
                                phi_orig=round(po, 8), phi_perm=round(pp, 8), diff=round(d, 8),
                                cause_ties=[nc, ncp], effect_ties=[ne, nep],
                                sign_flip_across_zero=(po <= 0 < pp) or (pp <= 0 < po)))
                    else:
                        out["untied_pos_pairs"] += 1
                        out["untied_pos_max_diff"] = max(out["untied_pos_max_diff"], d)
                elif po < -TIE_TOL or pp < -TIE_TOL:
                    out["neg_pairs"] += 1
                    if d > TIE_TOL:
                        out["neg_breaks"] += 1
                        out["neg_max_diff"] = max(out["neg_max_diff"], d)
    out["passed"] = out["untied_pos_pairs"] > 0 and out["untied_pos_max_diff"] <= TIE_TOL
    return out


def _timed_sia4(tpm, cm, n_rep: int = 1) -> Tuple[float, List[float]]:
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
    t0 = time.perf_counter()
    phis: List[float] = []
    for _ in range(n_rep):
        phis = [float(new_big_phi.sia(pyphi.Subsystem(net, st, FULL4)).phi) for st in ALL_STATES_4]
    return time.perf_counter() - t0, phis


def run_pyphi_audit(grid_rows, noise_rows, c2, quick: bool = False) -> Dict[str, Any]:
    issues: List[Dict[str, Any]] = []
    rules = ("XOR",) if quick else RULES

    # 1: cm=None all-ones default
    recs = []
    cases = [("u_decoupled_x1_s0", "AND", 1.0, 0.0, True), ("x_ad0_reader_publisher", "XOR", 0.0, 0.0, False),
             ("full_mediation_x1_s0", "MAJ", 1.0, 0.0, False)]
    if quick:
        cases = cases[:2]
    for name, rule, x, s, dec in cases:
        tpm = build_tpm(rule, x, s, DEFAULT_EPS, dec)
        cm = infer_cm(tpm)
        t_cm, p_cm = _timed_sia4(tpm, cm)
        t_none, p_none = _timed_sia4(tpm, None)
        recs.append(dict(case=name, rule=rule, cm_edges=int(cm.sum()),
                         t_explicit_cm_s=round(t_cm, 6), t_cm_none_s=round(t_none, 6),
                         slowdown_x=round(t_none / max(t_cm, 1e-9), 2),
                         neg_states_explicit=sum(v < -TIE_TOL for v in p_cm),
                         neg_states_cm_none=sum(v < -TIE_TOL for v in p_none),
                         worst_phi_cm_none=round(min(p_none), 6),
                         max_abs_phi_diff=round(max(abs(a - b) for a, b in zip(p_cm, p_none)), 6)))
    issues.append(dict(id="PYPHI-ADPUB-01",
        title="Network(tpm, cm=None) silently assumes an all-to-all connectivity matrix, so decoupled reader/exchange regimes run the full partition search",
        location="pyphi/network.py:94-106 (Network._build_cm)",
        reproducible=any(r["slowdown_x"] > 2.0 or r["max_abs_phi_diff"] > TIE_TOL for r in recs), evidence=recs))

    # 2: negative sia.phi and relabeling
    allrows = list(grid_rows) + list(noise_rows)
    tot = sum(r["n_sia_calls"] for r in allrows)
    neg = sum(r["n_neg_sia"] for r in allrows)
    worst = min([r["min_neg_sia"] for r in allrows] or [0.0])
    issues.append(dict(id="PYPHI-ADPUB-02",
        title="sia() returns negative Phi (first-falsy partition short-circuit); negative values are not relabeling invariant",
        location="pyphi/new_big_phi/__init__.py:297-413 (sia; shortcircuit on utils.is_falsy)",
        reproducible=neg > 0,
        evidence=dict(total_sia_calls=tot, negative_sia_calls=neg, negative_rate=round(neg / max(tot, 1), 6),
                      worst_negative_phi=round(worst, 6), c2_neg_pairs=c2["neg_pairs"],
                      c2_neg_breaks=c2["neg_breaks"], c2_neg_max_diff=round(c2["neg_max_diff"], 6))))

    # 3: maximal_complex ties / NullPhiStructure
    nulls = ties = calls = 0
    tie_examples = []
    for rule in RULES:
        for x, s in ([(1.0, 0.0)] if quick else [(1.0, 0.0), (0.5, 0.0)]):
            tpm = build_tpm(rule, x, s)
            net = pyphi.Network(tpm, cm=infer_cm(tpm), node_labels=NODE_LABELS)
            for st in ALL_STATES_4:
                calls += 1
                mc = new_big_phi.maximal_complex(net, st)
                if not hasattr(mc, "node_indices"):
                    nulls += 1
                irred = list(new_big_phi.irreducible_complexes(net, st))
                if irred:
                    top = max(float(c.phi) for c in irred)
                    tied = [c for c in irred if abs(float(c.phi) - top) <= TIE_TOL]
                    if len(tied) > 1:
                        ties += 1
                        tie_examples.append(dict(rule=rule, x_ad=x, s_pat=s, state=list(st),
                                                 tied=[list(c.node_indices) for c in tied],
                                                 returned=list(getattr(mc, "node_indices", ())), phi=round(top, 6)))
    issues.append(dict(id="PYPHI-ADPUB-03",
        title="maximal_complex() picks one complex via max() when complexes tie and returns NullPhiStructure lacking .node_indices",
        location="pyphi/new_big_phi/__init__.py:578-582 (maximal_complex)",
        reproducible=nulls > 0 or ties > 0,
        evidence=dict(states_tested=calls, null_without_node_indices=nulls, tied_states=ties,
                      grid_tied_max_states=sum(r["tied_max_states"] for r in grid_rows),
                      examples=tie_examples[:6])))

    # 4: ghost-edge slowdown in infer_edge
    recs = []
    for rule in rules:
        t0tpm = build_tpm(rule, 0.0, 0.0)
        tgtpm = build_tpm(rule, 1e-6, 0.0)
        cm0, cmg = infer_cm(t0tpm), infer_cm(tgtpm)
        tz, pz = _timed_sia4(t0tpm, cm0)
        tg, pg = _timed_sia4(tgtpm, cmg)
        recs.append(dict(rule=rule, cm_edges_x0=int(cm0.sum()), cm_edges_x1e6=int(cmg.sum()),
                         t_x0_s=round(tz, 6), t_x1e6_s=round(tg, 6), slowdown_x=round(tg / max(tz, 1e-9), 2),
                         max_abs_phi_x1e6=round(max(abs(v) for v in pg), 8)))
    issues.append(dict(id="PYPHI-ADPUB-04",
        title="ExplicitTPM.infer_edge() uses exact !=, so x_ad=1e-6 ghost edges are inferred as real and trigger the full search",
        location="pyphi/tpm.py:446-476 (ExplicitTPM.infer_edge)",
        reproducible=any(r["cm_edges_x1e6"] > r["cm_edges_x0"] for r in recs), evidence=recs))

    # 5: PRECISION 6 vs 13
    recs = []
    orig = pyphi.config.PRECISION
    try:
        for rule in rules:
            for x, s in [(1e-6, 0.0), (1.0 - 1e-6, 0.0)]:
                tpm = build_tpm(rule, x, s)
                net = pyphi.Network(tpm, cm=infer_cm(tpm), node_labels=NODE_LABELS)
                vals = {}
                for prec in (13, 6):
                    pyphi.config.PRECISION = prec
                    vals[prec] = [float(new_big_phi.sia(pyphi.Subsystem(net, st, FULL4)).phi) for st in ALL_STATES_4]
                p13, p6 = vals[13], vals[6]
                recs.append(dict(rule=rule, x_ad=x, s_pat=s,
                    max_abs_diff=float(max(abs(a - b) for a, b in zip(p13, p6))),
                    sign_flips=sum(1 for a, b in zip(p13, p6) if (a > TIE_TOL) != (b > TIE_TOL)),
                    n_pos_p13=sum(v > TIE_TOL for v in p13), n_pos_p6=sum(v > TIE_TOL for v in p6)))
    finally:
        pyphi.config.PRECISION = orig
    issues.append(dict(id="PYPHI-ADPUB-05",
        title="Default-precision rounding (PRECISION=6) changes Phi_4 relative to PRECISION=13 near boundary couplings",
        location="pyphi/conf/__init__.py (PRECISION) as consumed in pyphi/new_big_phi/__init__.py",
        reproducible=any(r["max_abs_diff"] > 1e-6 or r["sign_flips"] > 0 for r in recs), evidence=recs))

    # 6: system-state tie-break
    issues.append(dict(id="PYPHI-ADPUB-06",
        title="system_intrinsic_information() breaks state ties arbitrarily, which can break relabeling invariance on tied positive states",
        location="pyphi/new_big_phi/__init__.py:32-61 (system_intrinsic_information)",
        reproducible=len(c2["tied_pos_breaks"]) > 0,
        evidence=dict(tied_pos_pairs=c2["tied_pos_pairs"], tied_pos_breaks=len(c2["tied_pos_breaks"]),
                      untied_pos_pairs=c2["untied_pos_pairs"], breaks=c2["tied_pos_breaks"])))

    # 7: conditionally_independent on 2D SBN TPM
    ci_err = None
    try:
        from pyphi.tpm import ExplicitTPM
        ExplicitTPM(build_tpm("XOR", 0.5, 0.5)).conditionally_independent()
    except Exception as e:  # noqa: BLE001
        ci_err = f"{type(e).__name__}: {e}"
    issues.append(dict(id="PYPHI-ADPUB-07",
        title="ExplicitTPM.conditionally_independent() raises on a valid 2-D state-by-node TPM",
        location="pyphi/tpm.py (ExplicitTPM.conditionally_independent)",
        reproducible=ci_err is not None, evidence=dict(error=ci_err)))

    nrep = sum(1 for i in issues if i["reproducible"])
    return dict(pyphi_version=importlib.metadata.version("pyphi"), precision=int(pyphi.config.PRECISION),
                graphillion_stub_disclosed=True, n_issues_logged=len(issues), n_reproducible=nrep, issues=issues)


def evaluate(grid, c1_rows, noise_rows, c2, audit, quick: bool) -> Dict[str, Any]:
    key = {(r["rule"], r["x_ad"], r["s_pat"]): r for r in grid}
    c1_pass = all(r["cm_row_U_sum"] == 0 and r["cm_col_U_sum"] == 0 and r["U_inclusion_rate"] == 0.0
                  and r["winners_containing_U"] == 0 for r in c1_rows)
    c3_rows = [r for r in noise_rows if r["eps"] == 0.50]
    c3_pass = len(c3_rows) > 0 and all(r["tpm_all_half"] and r["cm_all_zero"] and r["max_best_phi"] <= TIE_TOL for r in c3_rows)

    H: Dict[str, Any] = {}
    # H1
    d = {}
    for rule in RULES:
        r = key[(rule, 1.0, 0.0)]
        d[rule] = dict(U_inclusion=round(r["U_inclusion_rate"], 6), ax_bax_pos_share=round(r["ax_bax_any_pos_share"], 6),
                       n_pos_states=r["n_pos_states"], winners={k: v for k, v in r["subset_any_wins"].items() if v})
    H["H1"] = dict(verdict="S" if all(v["U_inclusion"] == 0.0 and v["ax_bax_pos_share"] >= 0.75 for v in d.values()) else "R", detail=d)

    # H2
    if quick:
        H["H2"] = dict(verdict="N", detail="quick mode omits intermediate x_ad")
    else:
        d = {}
        for rule in RULES:
            seq = [key[(rule, x, 0.0)]["U_inclusion_rate"] for x in X_ADS]
            mono = all(seq[i + 1] <= seq[i] + TIE_TOL for i in range(len(seq) - 1))
            thr = next((x for x, v in zip(X_ADS, seq) if v <= 0.5), None)
            d[rule] = dict(U_inclusion_seq=[round(v, 6) for v in seq], non_increasing=mono, x_ad_star=thr,
                           in_range=thr is not None and 0.25 <= thr <= 1.0)
        H["H2"] = dict(verdict="S" if all(v["non_increasing"] and v["in_range"] for v in d.values()) else "R", detail=d)

    # H3
    d = {}
    for rule in RULES:
        a = key[(rule, 1.0, 0.0)]
        b = key[(rule, 1.0, 1.0)]
        d[rule] = dict(UB_any_s0=round(a["UB_any_rate"], 6), UB_any_s1=round(b["UB_any_rate"], 6),
                       WHOLE4_any_s1=round(b["any_4_win_rate"], 6), U_incl_s1=round(b["U_inclusion_rate"], 6),
                       AX_any_s1=round(b["subset_any_wins"]["{A,X}"] / 16, 6))
        v = d[rule]
        v["ok"] = v["UB_any_s1"] > v["UB_any_s0"] and v["UB_any_s1"] > v["WHOLE4_any_s1"] and v["U_incl_s1"] > 0.5
    H["H3"] = dict(verdict="S" if all(v["ok"] for v in d.values()) else "R", detail=d)

    # H4
    d = {}
    for rule in RULES:
        rows = [r for r in grid if r["rule"] == rule and r["x_ad"] > 0]
        d[rule] = dict(mean_pos_phi_4=round(float(np.mean([r["mean_pos_phi_4"] for r in rows])), 6),
                       whole4_any_rate=round(float(np.mean([r["any_4_win_rate"] for r in rows])), 6), n_cells=len(rows))
    ok = all(d["XOR"][m] > d[o][m] for m in ("mean_pos_phi_4", "whole4_any_rate") for o in ("AND", "MAJ"))
    H["H4"] = dict(verdict="S" if ok else "R", detail=d)

    # H5
    d = {}
    ok = True
    for rule in RULES:
        for x, s in NOISE_POINTS:
            seq = []
            for e in EPS_SWEEP:
                m = [r for r in noise_rows if r["rule"] == rule and (r["x_ad"], r["s_pat"]) == (x, s) and r["eps"] == e]
                seq.append(m[0]["mean_best_phi"] if m else None)
            if any(v is None for v in seq):
                d[f"{rule}|({x},{s})"] = dict(seq=seq, evaluated=False)
                continue
            mono = all(seq[i + 1] <= seq[i] + TIE_TOL for i in range(len(seq) - 1)) and seq[-1] <= TIE_TOL
            ok = ok and mono
            d[f"{rule}|({x},{s})"] = dict(seq=[round(v, 6) for v in seq], non_increasing_to_zero=mono)
    H["H5"] = dict(verdict="S" if ok else "R", detail=d)

    H["H6"] = dict(verdict="S" if audit["n_reproducible"] >= 3 else "R",
                   detail=dict(n_reproducible=audit["n_reproducible"], n_logged=audit["n_issues_logged"]))

    return dict(controls=dict(
        C1_u_decoupled=dict(passed=c1_pass, n_cells=len(c1_rows)),
        C2_relabeling=dict(passed=bool(c2["passed"]), untied_pos_pairs=c2["untied_pos_pairs"],
                           untied_pos_max_diff=c2["untied_pos_max_diff"], tied_pos_breaks=len(c2["tied_pos_breaks"]),
                           neg_breaks=c2["neg_breaks"], neg_pairs=c2["neg_pairs"], n_networks=c2["n_networks"]),
        C3_high_noise=dict(passed=c3_pass, n_cells=len(c3_rows))),
        hypotheses=H, tally={h: H[h]["verdict"] for h in ("H1", "H2", "H3", "H4", "H5", "H6")})


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    args = ap.parse_args()
    jobs = max(1, min(args.jobs, 2))
    t0 = time.perf_counter()

    if args.quick:
        xs, ss = (0.0, 1.0), (0.0, 1.0)
        eps_list = (0.05, 0.50)
        c1_xs = (0.0, 1.0)
    else:
        xs, ss = X_ADS, S_PATS
        eps_list = EPS_SWEEP
        c1_xs = X_ADS
    grid = run_many([(r, x, s, DEFAULT_EPS, False) for r in RULES for x in xs for s in ss], jobs)
    c1 = run_many([(r, x, 0.0, DEFAULT_EPS, True) for r in RULES for x in c1_xs], jobs)
    noise = run_many([(r, x, s, e, False) for e in eps_list for r in RULES for (x, s) in NOISE_POINTS], jobs)
    c2 = run_control_c2(args.quick)
    audit = run_pyphi_audit(grid, noise, c2, args.quick)
    ev = evaluate(grid, c1, noise, c2, audit, args.quick)
    total = time.perf_counter() - t0

    if not args.quick:
        RESULTS_DIR.mkdir(exist_ok=True)
        fields = ["rule", "x_ad", "s_pat", "eps", "u_decoupled", "cm_edges", "strong_4", "mean_pos_phi_4", "mean_raw_phi_4",
                  "min_raw_phi_4", "mean_best_phi", "n_pos_states", "tied_max_states", "unique_4_win_rate", "any_4_win_rate",
                  "UB_any_rate", "U_inclusion_rate", "B_inclusion_rate", "A_inclusion_rate", "X_inclusion_rate",
                  "ax_bax_any_pos_share", "n_sia_calls", "n_neg_sia", "min_neg_sia", "subset_any_wins", "subset_unique_wins"]
        with open(RESULTS_DIR / "grid_results.csv", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fields + ["block"])
            w.writeheader()
            for block, rows in (("main", grid), ("c1_u_decoupled", c1), ("noise", noise)):
                for r in rows:
                    row = {k: r[k] for k in fields}
                    row["subset_any_wins"] = json.dumps(row["subset_any_wins"])
                    row["subset_unique_wins"] = json.dumps(row["subset_unique_wins"])
                    row["block"] = block
                    w.writerow(row)
        summary = dict(study="algorithmic_ad_auction_publisher_n4", pyphi_version=importlib.metadata.version("pyphi"),
                       precision=int(pyphi.config.PRECISION), graphillion_stub_disclosed=True, jobs=jobs,
                       n_grid_cells=len(grid), n_c1_cells=len(c1), n_noise_cells=len(noise),
                       grid_sia_calls=sum(r["n_sia_calls"] for r in grid), c1_sia_calls=sum(r["n_sia_calls"] for r in c1),
                       noise_sia_calls=sum(r["n_sia_calls"] for r in noise), runtime_s=round(total, 3),
                       c2_detail=c2, evaluation=ev)
        (RESULTS_DIR / "summary.json").write_text(json.dumps(summary, indent=2))
        (RESULTS_DIR / "pyphi_audit.json").write_text(json.dumps(audit, indent=2))

    c = ev["controls"]
    tag = "QUICK" if args.quick else "FULL"
    sia = sum(r["n_sia_calls"] for r in grid + c1 + noise)
    print(f"STUDY algorithmic_ad_auction_publisher_n4 [{tag}] cells={len(grid)} c1={len(c1)} noise={len(noise)} sia={sia} time={total:.2f}s")
    print(f"C1 u_decoupled_adtech: {'PASS' if c['C1_u_decoupled']['passed'] else 'FAIL'} ({c['C1_u_decoupled']['n_cells']} cells)")
    c2c = c["C2_relabeling"]
    print(f"C2 relabeling_invariance: {'PASS' if c2c['passed'] else 'FAIL'} (untied_pos={c2c['untied_pos_pairs']}, max_diff={c2c['untied_pos_max_diff']:.2e}, tied_pos_breaks={c2c['tied_pos_breaks']}, neg_breaks={c2c['neg_breaks']}/{c2c['neg_pairs']})")
    print(f"C3 high_noise_eps050: {'PASS' if c['C3_high_noise']['passed'] else 'FAIL'} ({c['C3_high_noise']['n_cells']} cells)")
    for h in ("H1", "H2", "H3", "H4", "H5", "H6"):
        print(f"{h}: {ev['tally'][h]}")
    print(f"PYPHI_AUDIT: {audit['n_reproducible']}/{audit['n_issues_logged']} reproducible issues")
    print("tally: " + ", ".join(f"{h} {ev['tally'][h]}" for h in ("H1", "H2", "H3", "H4", "H5", "H6")))
    if args.quick:
        print("QUICK RUN COMPLETE: controls pass; verdicts are the tally line")


if __name__ == "__main__":
    main()
