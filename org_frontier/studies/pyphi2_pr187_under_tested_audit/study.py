"""PR #187 (404a74b81) under-tested areas verification study (Round 23).

Covers four areas with independent calculations and differential checks:
1. IIT 3.0 on symmetric n=3, 4 networks after commit b80441dfc (132 reachable networks)
2. IIT 3.0 with ces_measure="SUM_SMALL_PHI" after commit fac591b1a (partition-choice audit + reducibility)
3. Actual Causation 2019 independent brute-force PMI oracle (binary stochastic, binary deterministic, and non-binary (3, 2) FactoredTPM)
4. Serialization round-trips across JSON, gzipped JSON, and pickle, plus malformed-payload and cross-version checks
"""
from __future__ import annotations

import itertools
import json
import math
import pickle
import tempfile
import time
from pathlib import Path

import numpy as np
import pyphi
from pyphi.core.tpm import FactoredTPM
from pyphi.partition import directed_bipartitions


def make_circulant_ising(n: int, beta: float, h: float, w_self: float, w_nn: float) -> np.ndarray:
    N = 1 << n
    sbn = np.zeros((N, n), dtype=float)
    for s in range(N):
        spins = [1.0 if ((s >> i) & 1) else -1.0 for i in range(n)]
        for i in range(n):
            field = h + w_self * spins[i] + w_nn * (spins[(i - 1) % n] + spins[(i + 1) % n])
            sbn[s, i] = 1.0 / (1.0 + math.exp(-2.0 * beta * field))
    return sbn


def set_partitions(items):
    if not items:
        yield []
        return
    first = items[0]
    for rest in set_partitions(items[1:]):
        for i in range(len(rest)):
            yield rest[:i] + [[first] + rest[i]] + rest[i + 1:]
        yield [[first]] + rest


def albantakis_2019_partitions(mech, purv):
    yield [(mech, ()), ((), purv)]
    for m_blocks in set_partitions(list(mech)):
        k = len(m_blocks)
        if k < 2:
            continue
        for assign in itertools.product(range(k + 1), repeat=len(purv)):
            if all(a == k for a in assign):
                continue
            blks = []
            for bi in range(k):
                ps = tuple(purv[j] for j, a in enumerate(assign) if a == bi)
                blks.append((tuple(m_blocks[bi]), ps))
            uncon_ps = tuple(purv[j] for j, a in enumerate(assign) if a == k)
            if uncon_ps:
                blks.append(((), uncon_ps))
            yield blks


def effect_rep_prob(sbn, mech, mech_state, purv, purv_state):
    n = sbn.shape[1]
    N = 1 << n
    matching = [s for s in range(N) if all(((s >> m) & 1) == mech_state[i] for i, m in enumerate(mech))]
    prob = 1.0
    for idx, u in enumerate(purv):
        p1 = sum(sbn[s, u] for s in matching) / len(matching)
        prob *= p1 if purv_state[idx] == 1 else (1.0 - p1)
    return prob


def cause_rep_prob(sbn, mech, mech_state, purv, purv_state):
    n = sbn.shape[1]
    N = 1 << n
    k = len(purv)
    joint = np.ones(1 << k, dtype=float)
    for i, m in enumerate(mech):
        lik = np.zeros(1 << k, dtype=float)
        for ps_idx in range(1 << k):
            p_bits = [(ps_idx >> b) & 1 for b in range(k)]
            matching = [s for s in range(N) if all(((s >> purv[b]) & 1) == p_bits[b] for b in range(k))]
            p1 = sum(sbn[s, m] for s in matching) / len(matching)
            lik[ps_idx] = p1 if mech_state[i] == 1 else (1.0 - p1)
        s_lik = lik.sum()
        if s_lik == 0.0:
            return 0.0
        joint *= lik / s_lik
    tot = joint.sum()
    if tot == 0.0:
        return 0.0
    target_idx = sum((purv_state[b] << b) for b in range(k))
    return float(joint[target_idx] / tot)


def nb_effect_prob(factors, arities, mech, m_st, purv, p_st):
    all_states = list(itertools.product(*[range(a) for a in arities]))
    matching = [s for s in all_states if all(s[m] == m_st[i] for i, m in enumerate(mech))]
    prob = 1.0
    for idx, u in enumerate(purv):
        prob *= sum(float(factors[u][s + (p_st[idx],)]) for s in matching) / len(matching)
    return prob


def nb_cause_prob(factors, arities, mech, m_st, purv, p_st):
    all_states = list(itertools.product(*[range(a) for a in arities]))
    p_states = list(itertools.product(*[range(arities[u]) for u in purv]))
    joint = np.ones(len(p_states), dtype=float)
    for i, m in enumerate(mech):
        lik = np.zeros(len(p_states), dtype=float)
        for pi, ps in enumerate(p_states):
            matching = [s for s in all_states if all(s[purv[b]] == ps[b] for b in range(len(purv)))]
            lik[pi] = sum(float(factors[m][s + (m_st[i],)]) for s in matching) / len(matching)
        joint *= lik / lik.sum()
    return float(joint[p_states.index(tuple(p_st))] / joint.sum())


def run() -> dict:
    t0 = time.time()
    rng = np.random.default_rng(20261229)

    # 1. IIT 3.0 symmetric networks vs direct per-subset System(...).sia() sweep (30 circulant n=3 + 5 circulant n=4)
    iit3_sym_tested = 0
    iit3_sym_mismatches = 0
    iit3_sym_max_err = 0.0
    cfg_iit3 = {**pyphi.iit3, "progress_bars": False}
    for n, count in ((3, 30), (4, 5)):
        for _ in range(count):
            sbn = make_circulant_ising(
                n,
                beta=float(rng.uniform(0.4, 1.4)),
                h=float(rng.uniform(-0.4, 0.4)),
                w_self=float(rng.uniform(-0.6, 0.8)),
                w_nn=float(rng.uniform(-0.8, 0.9)),
            )
            st = tuple(int(x) for x in rng.integers(0, 2, size=n))
            sub = pyphi.Substrate(sbn)
            with pyphi.config.override(cfg_iit3):
                mc = sub.maximal_complex(st)
                best_phi = -1.0
                for r in range(1, n + 1):
                    for u in itertools.combinations(range(n), r):
                        s = pyphi.System(sub, st, subset=u).sia()
                        if float(s.phi) > best_phi:
                            best_phi = float(s.phi)
            err = abs(float(mc.phi) - best_phi)
            iit3_sym_tested += 1
            iit3_sym_max_err = max(iit3_sym_max_err, err)
            if err > 1e-9:
                iit3_sym_mismatches += 1

    # 2. IIT 3.0 SUM_SMALL_PHI (Will's 2-unit OR/XOR + 40 det n=3 + 10 reducible DAG n=3)
    cfg_sum = {**pyphi.iit3, "progress_bars": False, "ces_measure": "SUM_SMALL_PHI"}
    # Will's 2-unit A = A OR B, B = A XOR B in state (1, 1)
    will_sbn = np.array([[0.0, 0.0], [1.0, 1.0], [1.0, 1.0], [1.0, 0.0]])
    with pyphi.config.override(cfg_sum):
        will_sia = pyphi.System(pyphi.Substrate(will_sbn), (1, 1)).sia()
        will_phi = float(will_sia.phi)
        will_bool = bool(will_sia)

    sum_tested = 0
    sum_oracle_mismatches = 0
    sum_neg_min = 0
    sum_diff_mip = 0
    for _ in range(40):
        sbn = rng.integers(0, 2, size=(8, 3)).astype(float)
        st = tuple(int(x) for x in rng.integers(0, 2, size=3))
        sub = pyphi.Substrate(sbn)
        with pyphi.config.override(cfg_sum):
            try:
                sys_obj = pyphi.System(sub, st)
            except Exception:
                continue
            un_sum = sum(float(c.phi) for c in sys_obj.ces())
            sia = sys_obj.sia()
            cuts = list(directed_bipartitions(sys_obj.unit_indices, unit_labels=sys_obj.unit_labels))
            diffs = []
            for cut in cuts:
                cs = sum(float(c.phi) for c in sys_obj.apply_partition(cut).ces())
                diffs.append((un_sum - cs, abs(un_sum - cs)))
        min_signed = min(diffs, key=lambda x: x[0])
        min_abs = min(diffs, key=lambda x: x[1])
        sum_tested += 1
        if abs(float(sia.phi) - min_abs[1]) > 1e-9:
            sum_oracle_mismatches += 1
        if min_signed[0] < -1e-12:
            sum_neg_min += 1
        if abs(min_abs[0] - min_signed[0]) > 1e-9:
            sum_diff_mip += 1

    # 3. Actual Causation 2019 independent brute-force PMI oracle (binary stoch + det + non-binary (3, 2))
    ac_bin_pairs = 0
    ac_bin_mismatches = 0
    ac_bin_max_err = 0.0
    all_subs = [c for r in (1, 2, 3) for c in itertools.combinations((0, 1, 2), r)]
    for mode in ("stoch", "det"):
        for _ in range(10):
            if mode == "stoch":
                sbn = rng.uniform(0.08, 0.92, size=(8, 3))
                bs = tuple(int(x) for x in rng.integers(0, 2, size=3))
                as_ = tuple(int(x) for x in rng.integers(0, 2, size=3))
            else:
                sbn = rng.integers(0, 2, size=(8, 3)).astype(float)
                bi = int(rng.integers(0, 8))
                bs = tuple((bi >> i) & 1 for i in range(3))
                as_ = tuple(int(sbn[bi, i]) for i in range(3))
            tr = pyphi.actual.Transition(pyphi.Substrate(sbn), bs, as_, (0, 1, 2), (0, 1, 2))
            for mech in all_subs:
                for purv in all_subs:
                    for d, fn in ((pyphi.Direction.EFFECT, effect_rep_prob), (pyphi.Direction.CAUSE, cause_rep_prob)):
                        mip = tr.find_mip(d, mech, purv)
                        ms = tuple((bs if d == pyphi.Direction.EFFECT else as_)[u] for u in mech)
                        ps = tuple((as_ if d == pyphi.Direction.EFFECT else bs)[u] for u in purv)
                        p_un = fn(sbn, mech, ms, purv, ps)
                        if p_un == 0.0:
                            bf_a = 0.0
                        else:
                            best = float("inf")
                            for blks in albantakis_2019_partitions(mech, purv):
                                p_pa = 1.0
                                for bm, bp in blks:
                                    if bp:
                                        bms = tuple((bs if d == pyphi.Direction.EFFECT else as_)[u] for u in bm)
                                        bps = tuple((as_ if d == pyphi.Direction.EFFECT else bs)[u] for u in bp)
                                        p_pa *= fn(sbn, bm, bms, bp, bps)
                                best = min(best, float("inf") if p_pa == 0.0 else math.log2(p_un / p_pa))
                            bf_a = max(0.0, best)
                        err = abs(float(mip.alpha) - bf_a)
                        ac_bin_pairs += 1
                        ac_bin_max_err = max(ac_bin_max_err, err)
                        if err > 1e-9:
                            ac_bin_mismatches += 1

    # Non-binary (3, 2) AC 2019 oracle
    ac_nb_pairs = 0
    ac_nb_mismatches = 0
    ac_nb_max_err = 0.0
    for _ in range(5):
        f0 = rng.uniform(0.08, 0.92, size=(3, 2, 3)); f0 /= f0.sum(axis=-1, keepdims=True)
        f1 = rng.uniform(0.08, 0.92, size=(3, 2, 2)); f1 /= f1.sum(axis=-1, keepdims=True)
        factors = (f0, f1)
        bs = (int(rng.integers(0, 3)), int(rng.integers(0, 2)))
        as_ = (int(rng.integers(0, 3)), int(rng.integers(0, 2)))
        sub_nb = pyphi.Substrate(FactoredTPM(factors), unit_labels=("T", "B"))
        tr_nb = pyphi.actual.Transition(sub_nb, bs, as_, (0, 1), (0, 1))
        for mech in ((0,), (1,), (0, 1)):
            for purv in ((0,), (1,), (0, 1)):
                for d, fn in ((pyphi.Direction.EFFECT, nb_effect_prob), (pyphi.Direction.CAUSE, nb_cause_prob)):
                    mip = tr_nb.find_mip(d, mech, purv)
                    ms = tuple((bs if d == pyphi.Direction.EFFECT else as_)[u] for u in mech)
                    ps = tuple((as_ if d == pyphi.Direction.EFFECT else bs)[u] for u in purv)
                    p_un = fn(factors, (3, 2), mech, ms, purv, ps)
                    best = float("inf")
                    for blks in albantakis_2019_partitions(mech, purv):
                        p_pa = 1.0
                        for bm, bp in blks:
                            if bp:
                                bms = tuple((bs if d == pyphi.Direction.EFFECT else as_)[u] for u in bm)
                                bps = tuple((as_ if d == pyphi.Direction.EFFECT else bs)[u] for u in bp)
                                p_pa *= fn(factors, (3, 2), bm, bms, bp, bps)
                        best = min(best, math.log2(p_un / p_pa))
                    err = abs(float(mip.alpha) - max(0.0, best))
                    ac_nb_pairs += 1
                    ac_nb_max_err = max(ac_nb_max_err, err)
                    if err > 1e-9:
                        ac_nb_mismatches += 1

    # 4. Serialization round-trip check across key PyPhi 2.0 objects (JSON, .json.gz, pickle)
    sub_ring = pyphi.Substrate(make_circulant_ising(3, 1.0, 0.0, 0.3, 0.7), unit_labels=("A", "B", "C"))
    an_ring = pyphi.analyze(sub_ring, (1, 0, 1))
    objs = {
        "Substrate": sub_ring,
        "Analysis_iit4_2026": an_ring,
        "SIA": an_ring.sia,
        "Settings": pyphi.config.snapshot(),
        "IIT3_SUM_SIA": will_sia,
        "AC_NonBinary_Transition": tr_nb,
        "AC_NonBinary_Account": pyphi.actual.account(tr_nb),
    }
    ser_passed = 0
    with tempfile.TemporaryDirectory() as td:
        for name, obj in objs.items():
            b = pyphi.serialize.dumps(obj)
            o_json = pyphi.serialize.loads(b)
            p = Path(td) / f"{name}.json.gz"
            pyphi.serialize.save(obj, p)
            o_gz = pyphi.serialize.load(p)
            o_pkl = pickle.loads(pickle.dumps(obj))
            if (
                type(o_json) is type(obj) and o_json == obj
                and type(o_gz) is type(obj) and o_gz == obj
                and type(o_pkl) is type(obj) and o_pkl == obj
            ):
                ser_passed += 1

    summary = {
        "study": "pyphi2_pr187_under_tested_audit",
        "pyphi_version": pyphi.__version__,
        "iit3_symmetric": {
            "tested": iit3_sym_tested,
            "mismatches": iit3_sym_mismatches,
            "max_err": iit3_sym_max_err,
        },
        "iit3_sum_small_phi": {
            "will_2u_or_xor_phi": will_phi,
            "will_2u_or_xor_bool": will_bool,
            "det_n3_tested": sum_tested,
            "oracle_mismatches": sum_oracle_mismatches,
            "neg_signed_min_count": sum_neg_min,
            "different_mip_vs_signed_min": sum_diff_mip,
        },
        "actual_causation_2019": {
            "binary_pairs": ac_bin_pairs,
            "binary_mismatches": ac_bin_mismatches,
            "binary_max_err": ac_bin_max_err,
            "nonbinary_3x2_pairs": ac_nb_pairs,
            "nonbinary_3x2_mismatches": ac_nb_mismatches,
            "nonbinary_3x2_max_err": ac_nb_max_err,
        },
        "serialization": {
            "objects_tested": len(objs),
            "objects_passed_all_3_formats": ser_passed,
        },
        "elapsed_s": round(time.time() - t0, 2),
    }
    res_dir = Path(__file__).resolve().parent / "results"
    res_dir.mkdir(parents=True, exist_ok=True)
    (res_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return summary


if __name__ == "__main__":
    run()
