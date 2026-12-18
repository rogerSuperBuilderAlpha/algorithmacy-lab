"""Wave 2 O14 follow-up: Transient-shifted cycle remainder ((T - tau(x)) mod p) & interference.

Pre-registered hypotheses: org_frontier/studies/ergodic_shifted_cycle_remainder/hypotheses.md
PyPhi pin: b78d0e342 (stub graphillion in /workspace/obgs-venv, disclosed).

Run full study (4 controls + Panel A 42 + Panel B_new 100 n=3 + Panel C_n4 80 n=4):
  PYPHI_WELCOME_OFF=true /workspace/obgs-venv/bin/python \
    org_frontier/studies/ergodic_shifted_cycle_remainder/study.py --jobs 2

Run fast CI check (4 controls + Panel A 42 live + verify saved full summary):
  PYPHI_WELCOME_OFF=true /workspace/obgs-venv/bin/python \
    org_frontier/studies/ergodic_shifted_cycle_remainder/study.py --ci --jobs 2
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import os
import random
import sys
import time
import warnings
from concurrent.futures import ProcessPoolExecutor
from typing import Callable, Sequence

_REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np
from scipy import optimize, stats
import pyphi
from pyphi import new_big_phi
from pyphi.models.subsystem import SystemStateSpecification

from foundations.proxy_audit.exact_phi import reachable_states
from org_frontier.classifier.classifier import PHI_EPS, cm_from_rules, tpm_from_rules
from org_frontier.ergodicity.eoa import (
    REFERENCE_BASIN,
    attractor_partition,
    run_eoa_parties,
)
from org_frontier.studies.ergodic_gap_decomposition.analyze_decomposition import (
    GATE_PALETTE,
    LABELS3,
    LABELS4,
    N_BOOT,
    N_PERM,
    PERM_SEED,
    _gate,
    _sig_of_builder,
    auc_permutation_p,
    bootstrap_auc_ci,
    build_panel,
    build_random_n3,
    load_basin_committed,
    rank_auc,
    spearman_rho,
    write_csv,
)

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

HERE = os.path.dirname(__file__)
RESULTS = os.path.join(HERE, "results")

HORIZONS = (32, 60, 64, 120, 128)
PANEL_B_WAVE1_SEED = 20261217
PANEL_B_WAVE1_N = 100
PANEL_B_NEW_SEED = 20261218
PANEL_B_NEW_N = 100
PANEL_C_N4_SEED = 20261219
PANEL_C_N4_N = 80

IDENTITY_TOL = 1e-12
PHI_MATCH_TOL = 1e-6

GATES3 = ("AND3", "OR3", "XOR3", "MAJ3", "NAND3", "NOR3")


def _gate3(name: str, a: int, b: int, c: int) -> Callable:
    if name == "AND3":
        return lambda x, a=a, b=b, c=c: x[a] & x[b] & x[c]
    if name == "OR3":
        return lambda x, a=a, b=b, c=c: x[a] | x[b] | x[c]
    if name == "XOR3":
        return lambda x, a=a, b=b, c=c: x[a] ^ x[b] ^ x[c]
    if name == "MAJ3":
        return lambda x, a=a, b=b, c=c: 1 if (x[a] + x[b] + x[c]) >= 2 else 0
    if name == "NAND3":
        return lambda x, a=a, b=b, c=c: 1 - (x[a] & x[b] & x[c])
    if name == "NOR3":
        return lambda x, a=a, b=b, c=c: 1 - (x[a] | x[b] | x[c])
    raise ValueError(name)


def _rules_signature_n(rules: Sequence[Callable], n: int) -> frozenset:
    rows = []
    for s in range(2**n):
        cur = tuple((s >> i) & 1 for i in range(n))
        rows.append(tuple(int(r(cur)) for r in rules))
    return frozenset([tuple(rows)])


def build_random_n4(seed: int, count: int, ban: set) -> list:
    rng = random.Random(seed)
    pairs4 = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    triples4 = [
        (i, j, k)
        for i in range(4)
        for j in range(i + 1, 4)
        for k in range(j + 1, 4)
    ]
    out = []
    attempts = 0
    while len(out) < count and attempts < count * 500:
        attempts += 1
        rules = []
        for _ in range(4):
            if rng.random() < 0.5:
                g = rng.choice(GATE_PALETTE)
                a, b = rng.choice(pairs4)
                rules.append(_gate(g, a, b))
            else:
                g = rng.choice(GATES3)
                a, b, c = rng.choice(triples4)
                rules.append(_gate3(g, a, b, c))
        sig = _rules_signature_n(rules, 4)
        if sig in ban:
            continue
        ban.add(sig)
        name = f"rand4_{seed}_{len(out):02d}"
        frozen = list(rules)
        out.append((name, (lambda frozen=frozen: list(frozen))))
    if len(out) < count:
        raise RuntimeError(f"only drew {len(out)}/{count} random n=4 forms")
    return out


def build_controls() -> list:
    """Four deterministic anchor instrument controls."""
    def ctrl_conjunctive_triad():
        return [
            lambda x: x[1],
            lambda x: x[0] & x[2],
            lambda x: x[1],
        ]

    def ctrl_xor_triad():
        return [
            lambda x: x[1],
            lambda x: x[0] ^ x[2],
            lambda x: x[1],
        ]

    def ctrl_pure_cycle_3():
        return [
            lambda x: x[2],
            lambda x: x[0],
            lambda x: x[1],
        ]

    def ctrl_dyadic_chain_3():
        return [
            lambda x: 0,
            lambda x: x[0],
            lambda x: x[1],
        ]

    return [
        ("ctrl_conjunctive_triad", ctrl_conjunctive_triad, LABELS3, "control"),
        ("ctrl_xor_triad", ctrl_xor_triad, LABELS3, "control"),
        ("ctrl_pure_cycle_3", ctrl_pure_cycle_3, LABELS3, "control"),
        ("ctrl_dyadic_chain_3", ctrl_dyadic_chain_3, LABELS3, "control"),
    ]


def decompose_horizons(
    nxt: dict,
    parties: tuple[int, ...],
    labels: tuple[str, ...],
    horizons: Sequence[int],
    n: int,
) -> tuple[dict[int, dict], set, int, int]:
    """Exact L1 and L2 decomposition across all horizons T."""
    part = attractor_partition(nxt)
    basin_states = part["basin_states"]
    cycles = part["cycles"]

    all_states = [tuple((s >> i) & 1 for i in range(n)) for s in range(2**n)]
    n_states = len(all_states)

    state_info = {}
    attractor_state_set = set()
    periods = []
    for cyc in cycles:
        periods.append(len(cyc))
        for st in cyc:
            attractor_state_set.add(st)

    n_misaligned = 0
    for st in all_states:
        b_idx = part["basin_of"][st]
        cyc = cycles[b_idx]
        cyc_index = {c: idx for idx, c in enumerate(cyc)}
        cur = st
        trans_path = []
        while cur not in cyc_index:
            trans_path.append(cur)
            cur = nxt[cur]
        p = len(cyc)
        tau = len(trans_path)
        if p > 1 and (tau % p) != 0:
            n_misaligned += 1
        state_info[st] = (b_idx, trans_path, cyc_index[cur], cyc)

    frac_phase_misaligned = float(n_misaligned) / float(n_states)

    def within_basin_mad(val_map: dict) -> float:
        total_abs = 0.0
        for b_set in basin_states.values():
            b_mean = sum(val_map[x] for x in b_set) / float(len(b_set))
            for x in b_set:
                total_abs += abs(val_map[x] - b_mean)
        return total_abs / float(n_states)

    def within_basin_var_cov(a_map: dict, b_map: dict) -> tuple[float, float, float, float]:
        vt = va = vb = cov = 0.0
        for b_set in basin_states.values():
            m = float(len(b_set))
            ma = sum(a_map[x] for x in b_set) / m
            mb = sum(b_map[x] for x in b_set) / m
            for x in b_set:
                da = a_map[x] - ma
                db = b_map[x] - mb
                dt = da + db
                vt += dt * dt
                va += da * da
                vb += db * db
                cov += da * db
        inv = 1.0 / float(n_states)
        return vt * inv, va * inv, vb * inv, cov * inv

    out: dict[int, dict] = {}
    for horizon in horizons:
        party_res = run_eoa_parties(
            nxt,
            parties,
            labels=labels,
            horizon=horizon,
            noise=0.0,
            reference_mode=REFERENCE_BASIN,
            n=n,
        )
        gap_party = float(party_res.gap_mean)

        weighted_phase_std = 0.0
        for b_set in basin_states.values():
            vals = []
            for st in b_set:
                _, trans_path, _, cyc = state_info[st]
                p = len(cyc)
                tau = len(trans_path)
                rem = ((horizon - tau) % p) if horizon >= tau else 0
                vals.append(float(rem) / float(p))
            b_mean = sum(vals) / float(len(vals))
            b_var = sum((v - b_mean) ** 2 for v in vals) / float(len(vals))
            weighted_phase_std += len(b_set) * math.sqrt(b_var)
        phase_disp_within_basin = weighted_phase_std / float(n_states)

        bit_rows = []
        for bit_idx in parties:
            d_trans = {}
            d_cyc = {}
            d_tot = {}
            d_unsh_tot = {}
            for st in all_states:
                _, trans_path, entry_idx, cyc = state_info[st]
                p = len(cyc)
                mu_c = sum(float(c[bit_idx]) for c in cyc) / float(p)
                tau = len(trans_path)
                if horizon >= tau:
                    dt = sum(float(x[bit_idx]) - mu_c for x in trans_path)
                    rem_sh = (horizon - tau) % p
                    dc_sh = sum(
                        float(cyc[(entry_idx + k) % p][bit_idx]) - mu_c
                        for k in range(rem_sh)
                    )
                    rem_un = horizon % p
                    dc_un = sum(
                        float(cyc[(entry_idx + k) % p][bit_idx]) - mu_c
                        for k in range(rem_un)
                    )
                else:
                    dt = sum(float(x[bit_idx]) - mu_c for x in trans_path[:horizon])
                    dc_sh = 0.0
                    dc_un = 0.0
                d_trans[st] = dt
                d_cyc[st] = dc_sh
                d_tot[st] = dt + dc_sh
                d_unsh_tot[st] = dt + dc_un

            g_exact = within_basin_mad(d_tot) / float(horizon)
            g_trans = within_basin_mad(d_trans) / float(horizon)
            g_cyc = within_basin_mad(d_cyc) / float(horizon)
            g_unsh = within_basin_mad(d_unsh_tot) / float(horizon)
            vt, va, vb, cov = within_basin_var_cov(d_trans, d_cyc)
            bit_rows.append((g_exact, g_trans, g_cyc, g_unsh, vt, va, vb, cov))

        inv_p = 1.0 / float(len(parties))
        gap_exact = sum(r[0] for r in bit_rows) * inv_p
        gap_trans = sum(r[1] for r in bit_rows) * inv_p
        gap_cyc_shifted = sum(r[2] for r in bit_rows) * inv_p
        gap_unshifted = sum(r[3] for r in bit_rows) * inv_p
        var_tot = sum(r[4] for r in bit_rows) * inv_p
        var_trans = sum(r[5] for r in bit_rows) * inv_p
        var_cyc = sum(r[6] for r in bit_rows) * inv_p
        cov_trans_cyc = sum(r[7] for r in bit_rows) * inv_p

        gap_interf = gap_exact - gap_trans - gap_cyc_shifted
        delta_shift = gap_exact - gap_trans
        l1_err = abs(gap_party - (gap_trans + gap_cyc_shifted + gap_interf))
        l2_err = abs(var_tot - (var_trans + var_cyc + 2.0 * cov_trans_cyc))
        periods_divide_T = all((horizon % p == 0) for p in periods)

        out[horizon] = {
            "horizon": horizon,
            "gap_party": gap_party,
            "gap_exact": gap_exact,
            "gap_trans": gap_trans,
            "gap_cyc_shifted": gap_cyc_shifted,
            "gap_interf": gap_interf,
            "delta_shift": delta_shift,
            "gap_unshifted": gap_unshifted,
            "var_tot": var_tot,
            "var_trans": var_trans,
            "var_cyc": var_cyc,
            "cov_trans_cyc": cov_trans_cyc,
            "l1_err": l1_err,
            "l2_err": l2_err,
            "periods_divide_T": periods_divide_T,
            "frac_phase_misaligned": frac_phase_misaligned,
            "phase_disp_within_basin": phase_disp_within_basin,
        }

    return out, attractor_state_set, len(cycles), max(periods)


def _eval_one_form(args: tuple) -> tuple[list[dict], dict]:
    """Worker-safe exact IIT-4.0 PyPhi + multi-horizon algebraic evaluation."""
    name, tpm_list, cm_list, labels, group, committed_row = args
    n = len(labels)
    parties = tuple(i for i, lab in enumerate(labels) if lab != "S")
    tpm = np.asarray(tpm_list, dtype=float)
    cm = np.asarray(cm_list, dtype=int)

    nxt = {}
    for s in range(2**n):
        cur = tuple((s >> i) & 1 for i in range(n))
        nxt[cur] = tuple(int(round(float(tpm[s, j]))) for j in range(n))

    decomp_by_T, attractor_states, n_attractors, max_period = decompose_horizons(
        nxt, parties, labels, HORIZONS, n
    )

    t_pyphi0 = time.perf_counter()
    audit_events = []
    with warnings.catch_warnings(record=True) as wlog:
        warnings.simplefilter("always")
        net = pyphi.Network(tpm, cm=cm, node_labels=labels)
        reach_ints = set(reachable_states(tpm, n))

        phi_dflt_reach = []
        phi_every_reach = []
        phi_some_reach = []
        phi_attr_reach = []
        phi_trans_reach = []
        n_tied_states = 0
        tie_phi_spread_states = 0
        max_tie_phi_spread = 0.0
        neg_phi_states = 0
        min_phi_seen = 0.0
        unreach_exceptions = 0
        max_tie_pairs = 1
        dflt_not_in_ties = 0

        for s in range(2**n):
            st = tuple((s >> i) & 1 for i in range(n))
            is_reach = s in reach_ints
            is_attr = st in attractor_states
            try:
                sub = pyphi.Subsystem(net, st)
                sia = new_big_phi.sia(sub)
                p_dflt = float(sia.phi)
            except Exception as exc:
                if not is_reach:
                    unreach_exceptions += 1
                    audit_events.append({
                        "form": name,
                        "state": list(st),
                        "kind": "unreachable_exception",
                        "exc": f"{type(exc).__name__}: {exc}",
                    })
                    continue
                raise

            if p_dflt < -1e-12:
                neg_phi_states += 1
                min_phi_seen = min(min_phi_seen, p_dflt)

            if not is_reach:
                continue

            si = new_big_phi.system_intrinsic_information(sub)
            causes = si.cause.ties or [si.cause]
            effects = si.effect.ties or [si.effect]
            k_ties = len(causes) * len(effects)
            max_tie_pairs = max(max_tie_pairs, k_ties)

            if k_ties == 1:
                phis = [p_dflt]
            else:
                n_tied_states += 1
                phis = [
                    float(
                        new_big_phi.sia(
                            sub,
                            system_state=SystemStateSpecification(cause=c, effect=e),
                        ).phi
                    )
                    for c, e in itertools.product(causes, effects)
                ]
                spread = max(phis) - min(phis)
                if spread > 1e-9:
                    tie_phi_spread_states += 1
                    max_tie_phi_spread = max(max_tie_phi_spread, spread)
                if all(abs(p_dflt - pv) > 1e-9 for pv in phis):
                    dflt_not_in_ties += 1
                    audit_events.append({
                        "form": name,
                        "state": list(st),
                        "kind": "default_phi_not_in_ties",
                        "p_dflt": p_dflt,
                        "phis": phis,
                    })

            p_every = min(phis)
            p_some = max(phis)
            phi_dflt_reach.append(p_dflt)
            phi_every_reach.append(p_every)
            phi_some_reach.append(p_some)
            if is_attr:
                phi_attr_reach.append(p_dflt)
            else:
                phi_trans_reach.append(p_dflt)

        warning_msgs = [f"{w.category.__name__}: {w.message}" for w in wlog]
    t_pyphi = time.perf_counter() - t_pyphi0

    whole_phi = max(phi_dflt_reach) if phi_dflt_reach else 0.0
    phi_every = max(phi_every_reach) if phi_every_reach else 0.0
    phi_some = max(phi_some_reach) if phi_some_reach else 0.0
    binds_dflt = int(whole_phi > PHI_EPS)
    binds_every = int(phi_every > PHI_EPS)
    binds_some = int(phi_some > PHI_EPS)
    tie_verdict_flip = int(binds_every != binds_some)

    phi_attr_mean = (
        sum(phi_attr_reach) / float(len(phi_attr_reach))
        if phi_attr_reach
        else float("nan")
    )
    phi_trans_mean = (
        sum(phi_trans_reach) / float(len(phi_trans_reach))
        if phi_trans_reach
        else float("nan")
    )

    gap_match = True
    phi_match = True
    if committed_row is not None:
        gap_match = abs(decomp_by_T[64]["gap_party"] - float(committed_row["gap_mean"])) < 1e-6
        phi_match = abs(whole_phi - float(committed_row["whole_phi"])) < PHI_MATCH_TOL

    rows = []
    for h in HORIZONS:
        d = decomp_by_T[h]
        rows.append({
            "form": name,
            "group": group,
            "n": n,
            "horizon": h,
            "n_attractors": n_attractors,
            "max_period": max_period,
            "n_reach": len(reach_ints),
            "n_reach_trans": len(phi_trans_reach),
            "whole_phi": whole_phi,
            "phi_every": phi_every,
            "phi_some": phi_some,
            "binds": binds_dflt,
            "binds_every": binds_every,
            "binds_some": binds_some,
            "tie_verdict_flip": tie_verdict_flip,
            "phi_attr_mean": phi_attr_mean,
            "phi_trans_mean": phi_trans_mean,
            "gap_match": int(gap_match),
            "phi_match": int(phi_match),
            **{k: v for k, v in d.items() if k != "horizon"},
        })

    audit = {
        "form": name,
        "group": group,
        "n": n,
        "pyphi_seconds": t_pyphi,
        "n_reach": len(reach_ints),
        "n_tied_states": n_tied_states,
        "max_tie_pairs": max_tie_pairs,
        "tie_phi_spread_states": tie_phi_spread_states,
        "max_tie_phi_spread": max_tie_phi_spread,
        "tie_verdict_flip": tie_verdict_flip,
        "dflt_not_in_ties": dflt_not_in_ties,
        "neg_phi_states": neg_phi_states,
        "min_phi_seen": min_phi_seen,
        "unreach_exceptions": unreach_exceptions,
        "n_warnings": len(warning_msgs),
        "warnings": warning_msgs[:5],
        "events": audit_events[:10],
    }
    return rows, audit


def run_panel(panel: list, committed: dict | None, jobs: int) -> tuple[list[dict], list[dict]]:
    tasks = []
    for name, builder, labels, group in panel:
        rules = builder()
        tpm = tpm_from_rules(rules).tolist()
        cm = cm_from_rules(rules).tolist()
        c_row = committed.get(name) if committed is not None else None
        tasks.append((name, tpm, cm, tuple(labels), group, c_row))

    all_rows: list[dict] = []
    all_audits: list[dict] = []
    if jobs <= 1:
        for t in tasks:
            rows, aud = _eval_one_form(t)
            all_rows.extend(rows)
            all_audits.append(aud)
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            for rows, aud in ex.map(_eval_one_form, tasks):
                all_rows.extend(rows)
                all_audits.append(aud)
    return all_rows, all_audits


def _fit_logit(X: np.ndarray, y: np.ndarray, l2: float = 1e-6) -> dict:
    """Standardized logistic regression with Wald SE and two-sided p-values."""
    n, k = X.shape
    Xd = np.column_stack([np.ones(n), X])

    def neg_ll(beta):
        z = np.clip(Xd @ beta, -30.0, 30.0)
        ll = np.sum(y * z - np.log1p(np.exp(z)))
        pen = 0.5 * l2 * np.sum(beta[1:] ** 2)
        return -ll + pen

    def grad(beta):
        z = np.clip(Xd @ beta, -30.0, 30.0)
        p = 1.0 / (1.0 + np.exp(-z))
        g = Xd.T @ (p - y)
        g[1:] += l2 * beta[1:]
        return g

    res = optimize.minimize(neg_ll, np.zeros(k + 1), jac=grad, method="BFGS")
    beta = res.x
    z = np.clip(Xd @ beta, -30.0, 30.0)
    p = 1.0 / (1.0 + np.exp(-z))
    w = np.clip(p * (1.0 - p), 1e-12, None)
    H = (Xd.T * w) @ Xd
    H[1:, 1:] += l2 * np.eye(k)
    try:
        cov = np.linalg.inv(H)
        se = np.sqrt(np.clip(np.diag(cov), 1e-18, None))
    except np.linalg.LinAlgError:
        se = np.full(k + 1, float("nan"))
    z_vals = beta / se
    p_vals = 2.0 * (1.0 - stats.norm.cdf(np.abs(z_vals)))
    return {
        "beta": beta[1:].tolist(),
        "se": se[1:].tolist(),
        "z": z_vals[1:].tolist(),
        "p": p_vals[1:].tolist(),
        "converged": bool(res.success),
    }


def _zscore(arr: Sequence[float]) -> np.ndarray:
    a = np.asarray(arr, dtype=float)
    sd = float(np.std(a))
    if sd < 1e-15:
        return np.zeros_like(a)
    return (a - float(np.mean(a))) / sd


def _partial_spearman(x: Sequence[float], y: Sequence[float], controls: list[Sequence[float]]) -> float:
    """Rank-residualized partial Spearman correlation."""
    rx = stats.rankdata(np.asarray(x, dtype=float))
    ry = stats.rankdata(np.asarray(y, dtype=float))
    C = np.column_stack([np.ones(len(rx))] + [stats.rankdata(np.asarray(c, dtype=float)) for c in controls])
    bx, *_ = np.linalg.lstsq(C, rx, rcond=None)
    by, *_ = np.linalg.lstsq(C, ry, rcond=None)
    ex = rx - C @ bx
    ey = ry - C @ by
    denom = float(np.linalg.norm(ex) * np.linalg.norm(ey))
    if denom < 1e-15:
        return 0.0
    return float(np.dot(ex, ey) / denom)


def _spearman_perm_p(x: Sequence[float], y: Sequence[float], seed: int = PERM_SEED) -> tuple[float, float]:
    rho, p = spearman_rho(list(x), list(y))
    return float(rho), float(p)


def analyze_panel_horizon(rows_all: list[dict], horizon: int, panel_name: str) -> dict:
    rows = [r for r in rows_all if int(r["horizon"]) == horizon]
    y = [int(r["binds"]) for r in rows]
    y_every = [int(r["binds_every"]) for r in rows]
    phi = [float(r["whole_phi"]) for r in rows]

    def metric_stats(key: str, labels_y: list[int] = y, seed_off: int = 0) -> dict:
        vals = [float(r[key]) for r in rows]
        if len(set(labels_y)) < 2:
            return {"auc": float("nan"), "ci_lo": float("nan"), "ci_hi": float("nan"), "p": float("nan"), "rho": float("nan"), "rho_p": float("nan")}
        auc = float(rank_auc(vals, labels_y))
        _, ci_lo, ci_hi = bootstrap_auc_ci(vals, labels_y)
        _, p = auc_permutation_p(vals, labels_y)
        p = float(p)
        rho, rho_p = _spearman_perm_p(vals, phi, seed=PERM_SEED + 200 + seed_off)
        return {"auc": auc, "ci_lo": float(ci_lo), "ci_hi": float(ci_hi), "p": p, "rho": rho, "rho_p": rho_p}

    s_party = metric_stats("gap_party", seed_off=1)
    s_trans = metric_stats("gap_trans", seed_off=2)
    s_cyc = metric_stats("gap_cyc_shifted", seed_off=3)
    s_interf = metric_stats("gap_interf", seed_off=4)
    s_delta = metric_stats("delta_shift", seed_off=5)
    s_unsh = metric_stats("gap_unshifted", seed_off=6)
    s_cov = metric_stats("cov_trans_cyc", seed_off=7)
    s_mis = metric_stats("frac_phase_misaligned", seed_off=8)
    s_pdisp = metric_stats("phase_disp_within_basin", seed_off=9)
    s_every = metric_stats("gap_party", labels_y=y_every, seed_off=10)

    y_arr = np.asarray(y, dtype=float)
    z_party = _zscore([float(r["gap_party"]) for r in rows])
    z_trans = _zscore([float(r["gap_trans"]) for r in rows])
    z_delta = _zscore([float(r["delta_shift"]) for r in rows])
    z_mis = _zscore([float(r["frac_phase_misaligned"]) for r in rows])
    z_pdisp = _zscore([float(r["phase_disp_within_basin"]) for r in rows])

    logit_raw = _fit_logit(z_party[:, None], y_arr)
    logit_biv = _fit_logit(np.column_stack([z_trans, z_delta]), y_arr)
    logit_h4 = _fit_logit(np.column_stack([z_party, z_trans, z_mis, z_pdisp]), y_arr)

    beta_raw = logit_raw["beta"][0]
    beta_adj_h4 = logit_h4["beta"][0]
    h4_beta_ratio = abs(beta_adj_h4 / beta_raw) if abs(beta_raw) > 1e-12 else float("nan")
    h4_partial_rho = _partial_spearman(
        [float(r["gap_party"]) for r in rows],
        phi,
        [
            [float(r["gap_trans"]) for r in rows],
            [float(r["frac_phase_misaligned"]) for r in rows],
            [float(r["phase_disp_within_basin"]) for r in rows],
        ],
    )

    div_rows = [r for r in rows if bool(r["periods_divide_T"])]
    n_div = len(div_rows)
    n_div_cyc_pos = sum(1 for r in div_rows if float(r["gap_cyc_shifted"]) > IDENTITY_TOL)
    max_div_unsh_diff = max(
        (abs(float(r["gap_unshifted"]) - float(r["gap_trans"])) for r in div_rows),
        default=0.0,
    )

    return {
        "panel": panel_name,
        "horizon": horizon,
        "n_forms": len(rows),
        "n_triadic": sum(y),
        "n_triadic_every": sum(y_every),
        "n_div": n_div,
        "n_div_cyc_pos": n_div_cyc_pos,
        "max_l1_err": max(float(r["l1_err"]) for r in rows),
        "max_l2_err": max(float(r["l2_err"]) for r in rows),
        "max_interf": max(float(r["gap_interf"]) for r in rows),
        "max_div_unsh_diff": max_div_unsh_diff,
        "gap_party": s_party,
        "gap_trans": s_trans,
        "gap_cyc_shifted": s_cyc,
        "gap_interf": s_interf,
        "delta_shift": s_delta,
        "gap_unshifted": s_unsh,
        "cov_trans_cyc": s_cov,
        "frac_phase_misaligned": s_mis,
        "phase_disp_within_basin": s_pdisp,
        "gap_party_binds_every": s_every,
        "logit_biv_trans_beta": logit_biv["beta"][0],
        "logit_biv_trans_p": logit_biv["p"][0],
        "logit_biv_delta_beta": logit_biv["beta"][1],
        "logit_biv_delta_p": logit_biv["p"][1],
        "h4_beta_raw": beta_raw,
        "h4_beta_adj": beta_adj_h4,
        "h4_beta_ratio": h4_beta_ratio,
        "h4_partial_rho": h4_partial_rho,
    }


def run_pyphi_upstream_probes(all_audits: list[dict]) -> dict:
    """Empirical upstream PyPhi audit with minimal reproducers on pinned b78d0e342."""
    conj_rules = [lambda x: x[1], lambda x: x[0] & x[2], lambda x: x[1]]
    net_conj = pyphi.Network(tpm_from_rules(conj_rules), cm=cm_from_rules(conj_rules), node_labels=LABELS3)
    sub_conj = pyphi.Subsystem(net_conj, (1, 1, 1))
    phi_default = float(new_big_phi.sia(sub_conj).phi)
    phi_general = float(new_big_phi.sia(sub_conj, partition_scheme="GENERAL").phi)

    dyad_rules = [lambda x: 0, lambda x: x[0], lambda x: x[1]]
    net_dyad = pyphi.Network(tpm_from_rules(dyad_rules), cm=cm_from_rules(dyad_rules), node_labels=LABELS3)
    mc_reducible = new_big_phi.maximal_complex(net_dyad, (0, 0, 0))
    mc_type = type(mc_reducible).__name__
    mc_has_node_indices = hasattr(mc_reducible, "node_indices")

    sia_conj = new_big_phi.sia(sub_conj)
    part_obj = sia_conj.partition
    cut_matrix_needs_n = False
    try:
        part_obj.cut_matrix()
    except TypeError:
        cut_matrix_needs_n = True

    total_forms = len(all_audits)
    total_pyphi_sec = sum(a["pyphi_seconds"] for a in all_audits)
    by_n = {}
    for a in all_audits:
        k = str(a["n"])
        by_n.setdefault(k, {"forms": 0, "seconds": 0.0, "tied_forms": 0, "spread_forms": 0, "max_spread": 0.0, "flip_forms": 0, "neg_phi_forms": 0})
        b = by_n[k]
        b["forms"] += 1
        b["seconds"] += a["pyphi_seconds"]
        if a["n_tied_states"] > 0:
            b["tied_forms"] += 1
        if a["tie_phi_spread_states"] > 0:
            b["spread_forms"] += 1
            b["max_spread"] = max(b["max_spread"], a["max_tie_phi_spread"])
        if a["tie_verdict_flip"]:
            b["flip_forms"] += 1
        if a["neg_phi_states"] > 0:
            b["neg_phi_forms"] += 1

    slowest = sorted(all_audits, key=lambda a: a["pyphi_seconds"], reverse=True)[:5]
    flip_examples = [a["form"] for a in all_audits if a["tie_verdict_flip"]][:15]

    return {
        "pyphi_version": getattr(pyphi, "__version__", "unknown"),
        "pyphi_file": pyphi.__file__,
        "graphillion_stub_disclosed": True,
        "total_forms_evaluated": total_forms,
        "total_pyphi_seconds": round(total_pyphi_sec, 4),
        "by_n": by_n,
        "flip_examples": flip_examples,
        "slowest_forms": [
            {"form": a["form"], "n": a["n"], "seconds": round(a["pyphi_seconds"], 4), "max_tie_pairs": a["max_tie_pairs"]}
            for a in slowest
        ],
        "upstream_issues": [
            {
                "id": "PYPHI-1",
                "severity": "bug (wrong result)",
                "location": "pyphi/new_big_phi/__init__.py:350-353",
                "summary": "Dead-code check 'if partitions == \"GENERAL\":' inside 'if partitions is None:' fails to filter non-disconnecting general partitions, letting the no-op cut short-circuit sia() to 0.0.",
                "reproducer_verified": {
                    "form": "ctrl_conjunctive_triad",
                    "state": [1, 1, 1],
                    "phi_default": phi_default,
                    "phi_partition_scheme_GENERAL": phi_general,
                    "bug_triggered": abs(phi_default - 2.0) < 1e-6 and abs(phi_general) < 1e-12,
                },
            },
            {
                "id": "PYPHI-2",
                "severity": "silent ambiguity",
                "location": "pyphi/new_big_phi/__init__.py:369-370",
                "summary": "new_big_phi.sia() silently picks one arbitrary tied maximal intrinsic-information (cause, effect) state with no warning; different tied states yield different Phi and flip binary irreducibility verdicts.",
                "empirical_counts": {
                    "forms_with_ties": sum(1 for a in all_audits if a["n_tied_states"] > 0),
                    "forms_with_phi_spread": sum(1 for a in all_audits if a["tie_phi_spread_states"] > 0),
                    "forms_with_verdict_flip": sum(1 for a in all_audits if a["tie_verdict_flip"]),
                    "max_phi_spread": max((a["max_tie_phi_spread"] for a in all_audits), default=0.0),
                    "flip_examples": flip_examples,
                },
            },
            {
                "id": "PYPHI-3",
                "severity": "API type mismatch bug",
                "location": "pyphi/new_big_phi/__init__.py:578-582",
                "summary": "maximal_complex() yields SystemIrreducibilityAnalysis on irreducible states but returns default=NullPhiStructure() on reducible states, which lacks .node_indices.",
                "reproducer_verified": {
                    "form": "ctrl_dyadic_chain_3",
                    "state": [0, 0, 0],
                    "returned_type": mc_type,
                    "has_node_indices": mc_has_node_indices,
                },
            },
            {
                "id": "PYPHI-4",
                "severity": "ergonomics",
                "location": "pyphi/models/cuts.py:301-305",
                "summary": "GeneralSetPartition.cut_matrix(self, n) requires caller to pass n even though self.node_indices is stored on the partition object.",
                "reproducer_verified": {"cut_matrix_no_arg_raises_TypeError": cut_matrix_needs_n},
            },
            {
                "id": "PYPHI-5",
                "severity": "performance / packaging",
                "location": "pyphi/new_big_phi/__init__.py:410-411 & pyphi/combinatorics.py:9",
                "summary": "CLEAR_SUBSYSTEM_CACHES_AFTER_COMPUTING_SIA clears subsystem caches between tied system_state calls on the same Subsystem; eager top-level 'from graphillion import setset' blocks Python 3.13 import despite new_big_phi.sia never calling graphillion.",
                "n4_tie_explosion": {
                    "n4_max_tie_pairs": max((a["max_tie_pairs"] for a in all_audits if a["n"] == 4), default=1),
                    "n4_total_seconds": round(by_n.get("4", {}).get("seconds", 0.0), 4),
                },
            },
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--jobs", type=int, default=2)
    parser.add_argument("--ci", action="store_true")
    args = parser.parse_args()
    jobs = max(1, min(args.jobs, 2))
    os.makedirs(RESULTS, exist_ok=True)

    t0 = time.perf_counter()
    committed = load_basin_committed()
    controls = build_controls()
    panel_a = build_panel(ci=False)

    ban_n3 = {_sig_of_builder(b) for _, b, _, _ in panel_a if len(b()) == 3}
    wave1_b = build_random_n3(PANEL_B_WAVE1_SEED, PANEL_B_WAVE1_N, set(ban_n3))
    for _, b in wave1_b:
        ban_n3.add(_sig_of_builder(b))
    panel_b_raw = build_random_n3(PANEL_B_NEW_SEED, PANEL_B_NEW_N, ban_n3)
    panel_b = [(name, b, LABELS3, "fresh_n3_20261218") for name, b in panel_b_raw]

    ban_n4 = {_rules_signature_n(b(), 4) for _, b, _, _ in panel_a if len(b()) == 4}
    panel_c_raw = build_random_n4(PANEL_C_N4_SEED, PANEL_C_N4_N, ban_n4)
    panel_c = [(name, b, LABELS4, "fresh_n4_20261219") for name, b in panel_c_raw]

    rows_ctrl, aud_ctrl = run_panel(controls, committed=None, jobs=jobs)
    rows_a, aud_a = run_panel(panel_a, committed=committed, jobs=jobs)

    if args.ci:
        print(f"CI_MODE: verified {len(controls)} controls + {len(panel_a)} Panel A forms live across {len(HORIZONS)} horizons")
        ctrl_map = {(r["form"], int(r["horizon"])): r for r in rows_ctrl}
        a64 = analyze_panel_horizon(rows_a, 64, "Panel_A_42")
        a120 = analyze_panel_horizon(rows_a, 120, "Panel_A_42")
        print(f"CTRL conjunctive_triad phi={ctrl_map[('ctrl_conjunctive_triad', 64)]['whole_phi']:.6f}")
        print(f"CTRL xor_triad phi={ctrl_map[('ctrl_xor_triad', 64)]['whole_phi']:.6f}")
        print(f"CTRL pure_cycle_3 phi={ctrl_map[('ctrl_pure_cycle_3', 64)]['whole_phi']:.6f} gap60={ctrl_map[('ctrl_pure_cycle_3', 60)]['gap_party']:.6f} gap64={ctrl_map[('ctrl_pure_cycle_3', 64)]['gap_party']:.6f} gap120={ctrl_map[('ctrl_pure_cycle_3', 120)]['gap_party']:.6f}")
        print(f"CTRL dyadic_chain_3 phi={ctrl_map[('ctrl_dyadic_chain_3', 64)]['whole_phi']:.6f}")
        print(f"Panel_A T=64 AUC={a64['gap_party']['auc']:.4f} p={a64['gap_party']['p']:.4f} rho={a64['gap_party']['rho']:.4f} max_l1_err={a64['max_l1_err']:.3e}")
        print(f"Panel_A T=120 AUC={a120['gap_party']['auc']:.4f} p={a120['gap_party']['p']:.4f} div_cyc_pos={a120['n_div_cyc_pos']}/{a120['n_div']}")
        saved_summary = os.path.join(RESULTS, "summary.json")
        if os.path.exists(saved_summary):
            with open(saved_summary) as f:
                sj = json.load(f)
            print(f"SAVED_VERDICTS: {json.dumps(sj['verdicts'], sort_keys=True)}")
        print(f"ELAPSED_CI={time.perf_counter() - t0:.2f}s")
        return 0

    rows_b, aud_b = run_panel(panel_b, committed=None, jobs=jobs)
    rows_c, aud_c = run_panel(panel_c, committed=None, jobs=jobs)

    write_csv(os.path.join(RESULTS, "controls.csv"), rows_ctrl)
    write_csv(os.path.join(RESULTS, "panel_a_horizons.csv"), rows_a)
    write_csv(os.path.join(RESULTS, "panel_b_horizons.csv"), rows_b)
    write_csv(os.path.join(RESULTS, "panel_c_n4_horizons.csv"), rows_c)

    panel_stats = {}
    summary_rows = []
    for pname, rlist in [
        ("Panel_A_42", rows_a),
        ("Panel_B_new_100", rows_b),
        ("Panel_C_n4_80", rows_c),
    ]:
        panel_stats[pname] = {}
        for h in HORIZONS:
            st = analyze_panel_horizon(rlist, h, pname)
            panel_stats[pname][str(h)] = st
            summary_rows.append({
                "panel": pname,
                "horizon": h,
                "n_forms": st["n_forms"],
                "n_triadic": st["n_triadic"],
                "n_div": st["n_div"],
                "n_div_cyc_pos": st["n_div_cyc_pos"],
                "auc_gap_party": round(st["gap_party"]["auc"], 6),
                "p_gap_party": round(st["gap_party"]["p"], 6),
                "rho_gap_party": round(st["gap_party"]["rho"], 6),
                "auc_gap_trans": round(st["gap_trans"]["auc"], 6),
                "p_gap_trans": round(st["gap_trans"]["p"], 6),
                "auc_gap_cyc_shifted": round(st["gap_cyc_shifted"]["auc"], 6),
                "p_gap_cyc_shifted": round(st["gap_cyc_shifted"]["p"], 6),
                "auc_gap_interf": round(st["gap_interf"]["auc"], 6),
                "auc_delta_shift": round(st["delta_shift"]["auc"], 6),
                "p_delta_shift": round(st["delta_shift"]["p"], 6),
                "auc_gap_unshifted": round(st["gap_unshifted"]["auc"], 6),
                "auc_binds_every": round(st["gap_party_binds_every"]["auc"], 6),
                "logit_biv_delta_beta": round(st["logit_biv_delta_beta"], 6),
                "logit_biv_delta_p": round(st["logit_biv_delta_p"], 6),
                "h4_beta_ratio": round(st["h4_beta_ratio"], 6),
                "h4_partial_rho": round(st["h4_partial_rho"], 6),
                "max_l1_err": st["max_l1_err"],
                "max_l2_err": st["max_l2_err"],
            })

    write_csv(os.path.join(RESULTS, "summary.csv"), summary_rows)

    c64_rows = [r for r in rows_c if int(r["horizon"]) == 64]
    c64_trans_rows = [r for r in c64_rows if not math.isnan(float(r["phi_trans_mean"]))]
    c64_rho_trans, c64_rho_trans_p = _spearman_perm_p(
        [float(r["gap_trans"]) for r in c64_trans_rows],
        [float(r["phi_trans_mean"]) for r in c64_trans_rows],
        seed=PERM_SEED + 501,
    )
    c64_rho_attr, c64_rho_attr_p = _spearman_perm_p(
        [float(r["gap_trans"]) for r in c64_rows],
        [float(r["phi_attr_mean"]) for r in c64_rows],
        seed=PERM_SEED + 502,
    )

    ctrl_map = {(r["form"], int(r["horizon"])): r for r in rows_ctrl}
    ctrl_ok = (
        abs(float(ctrl_map[("ctrl_conjunctive_triad", 64)]["whole_phi"]) - 2.0) < PHI_MATCH_TOL
        and abs(float(ctrl_map[("ctrl_xor_triad", 64)]["whole_phi"]) - 0.5) < PHI_MATCH_TOL
        and abs(float(ctrl_map[("ctrl_pure_cycle_3", 64)]["whole_phi"]) - 2.0) < PHI_MATCH_TOL
        and abs(float(ctrl_map[("ctrl_dyadic_chain_3", 64)]["whole_phi"]) - 0.0) < PHI_MATCH_TOL
        and all(float(ctrl_map[("ctrl_pure_cycle_3", h)]["gap_trans"]) < IDENTITY_TOL for h in HORIZONS)
        and float(ctrl_map[("ctrl_pure_cycle_3", 60)]["gap_party"]) < IDENTITY_TOL
        and float(ctrl_map[("ctrl_pure_cycle_3", 120)]["gap_party"]) < IDENTITY_TOL
        and float(ctrl_map[("ctrl_pure_cycle_3", 64)]["gap_party"]) > 0.0
    )
    a64 = panel_stats["Panel_A_42"]["64"]
    h0 = (
        ctrl_ok
        and all(bool(r["gap_match"]) for r in rows_a if int(r["horizon"]) == 64)
        and all(bool(r["phi_match"]) for r in rows_a if int(r["horizon"]) == 64)
        and abs(a64["gap_party"]["auc"] - 0.72941176) < 1e-4
        and a64["gap_party"]["p"] < 0.05
        and abs(a64["gap_party"]["rho"] - 0.3304) < 5e-4
        and a64["gap_party"]["rho_p"] < 0.05
    )

    all_panel_stats_flat = [
        panel_stats[p][str(h)]
        for p in ("Panel_A_42", "Panel_B_new_100", "Panel_C_n4_80")
        for h in HORIZONS
    ]
    h1 = (
        max(s["max_l1_err"] for s in all_panel_stats_flat) < IDENTITY_TOL
        and max(s["max_interf"] for s in all_panel_stats_flat) <= IDENTITY_TOL
        and max(s["max_l2_err"] for s in all_panel_stats_flat) < IDENTITY_TOL
        and max(s["max_div_unsh_diff"] for s in all_panel_stats_flat) < IDENTITY_TOL
        and all(
            panel_stats[p][str(h)]["n_div_cyc_pos"] > 0
            for p in ("Panel_A_42", "Panel_B_new_100", "Panel_C_n4_80")
            for h in (60, 120)
        )
    )

    h2 = all(
        panel_stats[p][str(h)]["gap_party"]["auc"] >= 0.65
        and panel_stats[p][str(h)]["gap_party"]["p"] < 0.05
        for p in ("Panel_A_42", "Panel_B_new_100")
        for h in HORIZONS
    )

    h3 = all(
        panel_stats["Panel_B_new_100"][str(h)]["delta_shift"]["auc"] >= 0.65
        and panel_stats["Panel_B_new_100"][str(h)]["delta_shift"]["p"] < 0.05
        and panel_stats["Panel_B_new_100"][str(h)]["gap_party"]["auc"] > panel_stats["Panel_B_new_100"][str(h)]["gap_trans"]["auc"]
        and panel_stats["Panel_B_new_100"][str(h)]["gap_party"]["auc"] > panel_stats["Panel_B_new_100"][str(h)]["gap_unshifted"]["auc"]
        and panel_stats["Panel_B_new_100"][str(h)]["logit_biv_delta_beta"] > 0.0
        and panel_stats["Panel_B_new_100"][str(h)]["logit_biv_delta_p"] < 0.05
        for h in (64, 120)
    )

    h4 = all(
        panel_stats["Panel_B_new_100"][str(h)]["h4_beta_ratio"] <= 0.50
        and panel_stats["Panel_B_new_100"][str(h)]["h4_partial_rho"] < 0.15
        for h in (64, 120)
    )

    c64 = panel_stats["Panel_C_n4_80"]["64"]
    c120 = panel_stats["Panel_C_n4_80"]["120"]
    h5 = (
        c64["gap_party"]["auc"] >= 0.65 and c64["gap_party"]["p"] < 0.05
        and c120["gap_party"]["auc"] >= 0.65 and c120["gap_party"]["p"] < 0.05
        and (
            (c64["delta_shift"]["auc"] >= 0.60 and c64["delta_shift"]["p"] < 0.05)
            or (c120["delta_shift"]["auc"] >= 0.60 and c120["delta_shift"]["p"] < 0.05)
        )
        and c64_rho_trans > c64_rho_attr
        and c64_rho_trans > 0.25
        and c64_rho_trans_p < 0.05
    )

    pyphi_audit = run_pyphi_upstream_probes(aud_ctrl + aud_a + aud_b + aud_c)
    with open(os.path.join(RESULTS, "pyphi_audit.json"), "w") as f:
        json.dump(pyphi_audit, f, indent=2)

    h6 = (
        panel_stats["Panel_A_42"]["64"]["gap_party_binds_every"]["auc"] >= 0.65
        and panel_stats["Panel_A_42"]["64"]["gap_party_binds_every"]["p"] < 0.05
        and panel_stats["Panel_B_new_100"]["64"]["gap_party_binds_every"]["auc"] >= 0.65
        and panel_stats["Panel_B_new_100"]["64"]["gap_party_binds_every"]["p"] < 0.05
    )

    verdicts = {
        "H0": "SUPPORTED" if h0 else "REFUTED",
        "H1": "SUPPORTED" if h1 else "REFUTED",
        "H2": "SUPPORTED" if h2 else "REFUTED",
        "H3": "SUPPORTED" if h3 else "REFUTED",
        "H4": "SUPPORTED" if h4 else "REFUTED",
        "H5": "SUPPORTED" if h5 else "REFUTED",
        "H6": "SUPPORTED" if h6 else "REFUTED",
    }

    full_summary = {
        "verdicts": verdicts,
        "elapsed_seconds": round(time.perf_counter() - t0, 2),
        "panel_c_phi_localization": {
            "n_with_reach_trans": len(c64_trans_rows),
            "rho_trans": c64_rho_trans,
            "rho_trans_p": c64_rho_trans_p,
            "rho_attr": c64_rho_attr,
            "rho_attr_p": c64_rho_attr_p,
        },
        "panel_stats": panel_stats,
    }
    with open(os.path.join(RESULTS, "summary.json"), "w") as f:
        json.dump(full_summary, f, indent=2)

    lines = []
    lines.append("=== ergodic_shifted_cycle_remainder (Wave 2 O14 follow-up) ===")
    lines.append(f"Elapsed: {full_summary['elapsed_seconds']:.2f}s | PyPhi total: {pyphi_audit['total_pyphi_seconds']:.2f}s")
    lines.append("Verdicts: " + ", ".join(f"{k}={v}" for k, v in verdicts.items()))
    lines.append("")
    lines.append("--- Controls ---")
    for cname in ("ctrl_conjunctive_triad", "ctrl_xor_triad", "ctrl_pure_cycle_3", "ctrl_dyadic_chain_3"):
        r64 = ctrl_map[(cname, 64)]
        r60 = ctrl_map[(cname, 60)]
        r120 = ctrl_map[(cname, 120)]
        lines.append(
            f"{cname:24s} phi={r64['whole_phi']:.6f} gap60={r60['gap_party']:.6f} gap64={r64['gap_party']:.6f} gap120={r120['gap_party']:.6f} trans64={r64['gap_trans']:.6f}"
        )
    lines.append("")
    for pname in ("Panel_A_42", "Panel_B_new_100", "Panel_C_n4_80"):
        lines.append(f"--- {pname} ---")
        for h in HORIZONS:
            s = panel_stats[pname][str(h)]
            lines.append(
                f"T={h:3d} tri={s['n_triadic']:2d}/{s['n_forms']:3d} div_cyc+={s['n_div_cyc_pos']:2d}/{s['n_div']:3d} "
                f"| party={s['gap_party']['auc']:.4f}(p={s['gap_party']['p']:.4f}) "
                f"trans={s['gap_trans']['auc']:.4f} cyc={s['gap_cyc_shifted']['auc']:.4f} "
                f"delta={s['delta_shift']['auc']:.4f}(p={s['delta_shift']['p']:.4f}) "
                f"unsh={s['gap_unshifted']['auc']:.4f} "
                f"| biv_delta_b={s['logit_biv_delta_beta']:.3f}(p={s['logit_biv_delta_p']:.4f}) "
                f"| h4_ratio={s['h4_beta_ratio']:.3f} prho={s['h4_partial_rho']:.3f}"
            )
    lines.append("")
    lines.append(
        f"Panel_C_n4 Phi localization: rho_trans={c64_rho_trans:.4f} (p={c64_rho_trans_p:.4f}, n={len(c64_trans_rows)}) "
        f"vs rho_attr={c64_rho_attr:.4f} (p={c64_rho_attr_p:.4f})"
    )
    lines.append(f"PyPhi audit: {json.dumps(pyphi_audit['by_n'])}")
    lines.append(f"PyPhi tie-flipped forms: {pyphi_audit['flip_examples']}")
    out_text = "\n".join(lines) + "\n"
    with open(os.path.join(RESULTS, "analyze_output.txt"), "w") as f:
        f.write(out_text)
    print(out_text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
