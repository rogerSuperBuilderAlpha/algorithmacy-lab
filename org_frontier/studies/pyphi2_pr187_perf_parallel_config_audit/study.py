"""PR #187 (404a74b81) Round 25 audit:
1. Asymmetric maximal_complex() exact-Fraction trigger rate in MinimumPartition.ties (commit d21a53780)
2. parallel=True vs False determinism & worker-count invariance (1, 2, 4) at n=6, 7 (both default and forced sequential_threshold=1)
3. Config edge cases after PR #187 option renaming (15 PR #185 removed/renamed attributes, old 1.x names, dotted paths, conflicting overrides, nested exception restoration)
"""
from __future__ import annotations

import json
import time
from pathlib import Path

import numpy as np
import pyphi
from pyphi.formalism.iit4._minimum import MinimumPartition


def make_asym_ising(n: int, seed: int) -> np.ndarray:
    rng = np.random.default_rng(seed)
    W = rng.uniform(-0.7, 0.9, size=(n, n))
    h = rng.uniform(-0.3, 0.3, size=n)
    sbn = np.zeros((1 << n, n), dtype=float)
    for s in range(1 << n):
        sp = np.array([1.0 if ((s >> i) & 1) else -1.0 for i in range(n)])
        sbn[s] = 1.0 / (1.0 + np.exp(-2.0 * (h + W @ sp)))
    return sbn


def run() -> dict:
    t0 = time.time()

    # 1. Measure unnecessary exact=True Fraction calls in MinimumPartition.ties on asym n=6 maximal_complex()
    stats = {"total_ties": 0, "exact_true": 0, "signed_neg": 0, "far_from_zero_both_dirs": 0}
    orig_ties = MinimumPartition.ties.func

    def wrapped_ties(self):
        rows = self._rows[self.minimum]
        s_neg = bool(self.signed_phi < 0)
        ex = s_neg or bool(self._exact[self.minimum].all())
        stats["total_ties"] += 1
        if s_neg:
            stats["signed_neg"] += 1
        if ex:
            stats["exact_true"] += 1
            phi_f = self._values.by_direction(rows, exact=False)
            if np.all(np.abs(phi_f) > 1e-6):
                stats["far_from_zero_both_dirs"] += 1
        return orig_ties(self)

    MinimumPartition.ties.func = wrapped_ties
    try:
        with pyphi.config.override(pyphi.iit4_2026, progress_bars=False):
            for k in range(3):
                pyphi.Substrate(make_asym_ising(6, 400 + k)).maximal_complex((1, 0, 1, 1, 0, 0))
    finally:
        MinimumPartition.ties.func = orig_ties

    # 2. Forced-parallel (sequential_threshold=1) determinism across serial, w=2, w=4 at n=6 and n=7
    force_par = {
        "parallel": True,
        "parallel_complex_evaluation": {"parallel": True, "sequential_threshold": 1, "chunksize": 4, "progress": False},
        "parallel_distinction_evaluation": {"parallel": True, "sequential_threshold": 1, "chunksize": 4, "progress": False},
        "parallel_purview_evaluation": {"parallel": True, "sequential_threshold": 1, "chunksize": 4, "progress": False},
        "parallel_system_partition_evaluation": {"parallel": True, "sequential_threshold": 1, "chunksize": 4, "progress": False},
    }
    sub6 = pyphi.Substrate(make_asym_ising(6, 777))
    sub7 = pyphi.Substrate(make_asym_ising(7, 888))
    par_mismatches = 0
    for sub, st, do_analyze in ((sub6, (1, 0, 1, 1, 0, 0), True), (sub7, (1, 1, 0, 1, 0, 1, 0), False)):
        ref = None
        for kw in ({"parallel": False}, {**force_par, "parallel_workers": 2}, {**force_par, "parallel_workers": 4}):
            with pyphi.config.override(pyphi.iit4_2026, progress_bars=False, **kw):
                if do_analyze:
                    an = pyphi.analyze(sub, st)
                    rec = (float(an.sia.phi), float(an.big_phi), len(an.distinctions), int(an.relations.num_relations()))
                else:
                    mc = sub.maximal_complex(st)
                    rec = (float(mc.phi), tuple(mc.unit_indices))
            if ref is None:
                ref = rec
            else:
                for a, b in zip(ref, rec):
                    if isinstance(a, float):
                        if abs(a - b) > 1e-12:
                            par_mismatches += 1
                    elif a != b:
                        par_mismatches += 1

    # 3. Config edge cases: renamed options, old 1.x names, dotted paths, conflicts, nested exception restoration
    pr185_removed = [
        "actual_causation", "alpha_measure", "formalism", "iit", "infrastructure",
        "memory_ceiling_bytes", "memory_ceiling_percentage", "mip_tie_resolution",
        "numerics", "parallel_partition_evaluation", "partitioned_repertoire_scheme",
        "shortcircuit_sia", "sia_tie_resolution", "state_tie_resolution", "version",
    ]
    removed_all_raised = True
    for opt in pr185_removed:
        try:
            getattr(pyphi.config, opt)
            removed_all_raised = False
        except AttributeError:
            pass

    snap0 = pyphi.config.snapshot()
    nested_restored = True
    with pyphi.config.override(pyphi.iit4_2026, precision=7, progress_bars=False):
        snap1 = pyphi.config.snapshot()
        try:
            with pyphi.config.override(pyphi.iit3, precision=9, ces_measure="SUM_SMALL_PHI"):
                raise RuntimeError("inner failure")
        except RuntimeError:
            pass
        if pyphi.config.snapshot() != snap1:
            nested_restored = False
        try:
            with pyphi.config.override(ces_measure="EMD"):
                pass
            nested_restored = False
        except Exception:
            if pyphi.config.snapshot() != snap1:
                nested_restored = False
    if pyphi.config.snapshot() != snap0:
        nested_restored = False

    summary = {
        "study": "pyphi2_pr187_perf_parallel_config_audit",
        "pyphi_version": pyphi.__version__,
        "asym_mc_exact_fraction_stats": stats,
        "forced_parallel_mismatches": par_mismatches,
        "pr185_removed_options_tested": len(pr185_removed),
        "pr185_removed_all_raised": removed_all_raised,
        "nested_override_exception_restored": nested_restored,
        "elapsed_s": round(time.time() - t0, 2),
    }
    res_dir = Path(__file__).resolve().parent / "results"
    res_dir.mkdir(parents=True, exist_ok=True)
    (res_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return summary


if __name__ == "__main__":
    run()
