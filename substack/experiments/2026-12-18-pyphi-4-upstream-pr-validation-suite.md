# Stress-Testing Six Upstream Fixes for PyPhi 4.0 Before Opening a Single PR

When you run tens of thousands of exact Integrated Information Theory (IIT 4.0) evaluations across real organizational coordination models, you start finding bugs that unit tests never hit.

Over our last two waves of experiments in `algorithmacy-lab`, our PyPhi 4.0 harness uncovered six concrete issues in PyPhi itself (`b78d0e342`): a redundant hot-path computation inside every partition evaluation, broken exception pickling under `multiprocessing.Pool`, an ignored validation config flag, spurious connectivity edges from floating-point roundoff, node-relabeling symmetry breaks on both negative and positive `Φ`, and false-positive irreducibility near node outages.

Before opening upstream issues and pull requests on `wmayner/pyphi`, we built a clean validation suite (`org_frontier/studies/pyphi_upstream_pr_suite_validation/`) to test all six fixes **individually and together as one combined stack** across `n = 3, 4, 5` TPMs—strictly via reversible in-memory wrappers so the installed `pyphi` package on disk stayed 100% untouched (verified by SHA-256 across all 77 `.py` files).

## What Worked Cleanly

Five of the six fixes—plus the combined default stack—passed every single pre-registered bar with zero numerical drift on non-tied `Φ > 0` states:

1. **Hoisting `subsystem.apply_cut(partition)` out of the CAUSE/EFFECT loop (PR-1):** PyPhi was rebuilding the exact same cut subsystem twice per partition. Computing it once cut total wall time by **1.416×** (`9.416 s → 6.649 s`, and **1.513×** at `n = 5`) with **`0.0`** difference across all 70 tested states. (The per-call median was `1.150×` because 54/70 calls short-circuited on the first partition, where setup dominates—an informative nuance.)
2. **Fixing `StateUnreachableError` pickling (PR-2):** A 2-line `__reduce__` cut pickle and `multiprocessing.Pool(2)` error-message corruption from **22 / 22 (100%) → 0 / 22 (0%)**.
3. **Honoring `VALIDATE_SUBSYSTEM_STATES = False` (PR-3):** Guarding zero-normalization in `backward_tpm()` cut unreachable-state `Subsystem` crashes from **17 / 17 → 0 / 17**, with `0.0` change on reachable states.
4. **Adding `atol=1e-12` to `infer_cm()` (PR-4):** Eliminated **46 → 0 (100%)** spurious floating-point edges on macro-timescale `P^k` and sparse modular networks, preserved **100%** of planted weak edges down to `1e-6` (and even `1e-9`), and sped up downstream `n = 4, 5` `sia()` calls by **39.63× median (26.68× overall)** with **0** `Φ > 0` mismatches.
5. **Clamping short-circuited `Φ <= 0` and adding canonical `maximal_complexes()` (PR-5):** Cut negative-`Φ` relabeling failures from **28 / 71 (up to 0.3468 bits) → 0 / 71**, `maximal_complex` relabeling failures from **2 / 24 → 0 / 24**, and `NullPhiStructure` crashes from **22 → 0**, with zero `Φ > 0` changes and no slowdown (**-7.58%**).
6. **Critical Bug Bundle (PR-6):**
   - **`PYPHI-COL-06` (positive-`Φ` symmetry break):** On the exact-symmetry `Two_Independent_Algos` pricing model, unpatched PyPhi broke positive-`Φ` symmetry on **22 / 256** subset-state pairs by up to **0.8213 bits** (flipping `+0.408019` to `-0.413267`). Evaluating all tied `system_state` pairs reduced breaks to **0 / 256** (max error `1.32e-16`).
   - **`PYPHI-SHOCK-03` (near-outage false positive):** At `q = 0.9999`, default `PRECISION = 6` flagged a false-positive `Φ = 2.029e-6` on `Mediated_Star_AND`; `PRECISION = 9` eliminated **100%** of false positives, matching `PRECISION = 12`.
   - **`PYPHI-ERG-01` (`MapReduce` sequential crash):** Guarding `shortcircuit_func=None` cut `TypeError` crashes from **20 / 20 → 0 / 20**.

## The Combined-Stack Takeaway

Running all six patches together produced **0 interaction errors**, **`0.0`** difference on non-tied `Φ > 0` states, and a **1.527× overall wall-clock speedup** (**1.427×** on coupled `n = 4, 5` networks and **115.56×** on sparse/macro-timescale `n = 4, 5` networks).

Just as importantly, the combined benchmark revealed a clear API boundary: turning `PYPHI-COL-06` all-ties enumeration on *unconditionally* slowed symmetric XOR rings (**0.708×** overall) because symmetric rings carry many tied cause/effect states. That gives a clean upstream roadmap—exported in `results/upstream_pr_pack.json`—where PR-1 through PR-5 plus `PRECISION=9` and the `shortcircuit_func=None` guard ship as zero-regression defaults, while canonical `system_state` tie resolution ships as an opt-in parameter for symmetry-critical analyses.

*Full code, CSVs, and ready-to-file upstream PR pack: [`org_frontier/studies/pyphi_upstream_pr_suite_validation/`](../../org_frontier/studies/pyphi_upstream_pr_suite_validation/)*
