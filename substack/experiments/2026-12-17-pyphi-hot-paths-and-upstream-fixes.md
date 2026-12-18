# Where PyPhi 4.0 Actually Spends Its Time — and Nine Concrete Fixes We Found by Running Real Experiments

*Study:* [`org_frontier/studies/pyphi_state_space_cache_benchmark/`](../../org_frontier/studies/pyphi_state_space_cache_benchmark/)  
*Software:* PyPhi 4.0 pinned at `b78d0e342` (with stub `graphillion`, which does not affect IIT 4.0 `sia()` or `SET_UNI/BI` partitions)

---

When you run hundreds of exact Integrated Information Theory (IIT 4.0) experiments on organizational coordination models, you stop treating the solver as a black box. You start noticing where it slows down, where small floating-point settings nudge an answer, and where edge cases trip up parallel runs.

We built a reproducible benchmark suite across **six real organizational transition-matrix regimes**—deterministic rules, near-deterministic rules (`ε = 1e-4`), continuous stochastic logistic rules, sparse and modular hierarchies, high-inertia sticky routines (`λ = 0.95`), and symmetric tied systems—for 3-, 4-, and 5-node networks. Every test ran against stock PyPhi 4.0 without changing a single file in the installed library (verified by SHA-256 across all 77 Python files in `pyphi/`).

The benchmark gave us one big surprise and nine concrete, ready-to-file upstream contributions.

## The biggest surprise: PyPhi cuts every partition twice

Before running the profiler, we expected most of PyPhi's time to go into computing probability repertoires and intrinsic differences. Instead, call-level timing across 231 exact `sia()` runs showed that **`subsystem.apply_cut(partition)` alone accounts for 59.6% of total runtime at `n = 3`, 65.5% at `n = 4`, and 67.3% at `n = 5`**.

Looking inside `pyphi/new_big_phi/__init__.py` (lines 196–247) showed why: `evaluate_partition()` calls `integration_value()` separately for the cause direction and the effect direction, and `integration_value()` calls `subsystem.apply_cut(partition)` each time. Even though the cut subsystem is identical for both directions, PyPhi builds it from scratch twice—re-running node construction, TPM wrapping, and array hashing every time.

Simply moving `subsystem.apply_cut(partition)` out of that two-step loop delivered a **1.37× median wall-clock speedup** across 3-, 4-, and 5-node networks (**1.41×** at `n = 4`) with **0.0 difference** on every single state tested, including zero- and negative-`Φ` states.

## Three intuitive ideas that our data refuted (and why that matters)

Three of our six pre-registered hypotheses were refuted, and each refutation taught us something useful:

1. **Precision sensitivity is sharp, not everywhere.** Sweeping `pyphi.config.PRECISION` across `{4, 6, 8, 12}` over 191 states produced zero changes on deterministic, sparse/modular, stochastic logistic, and symmetric tied networks. Only near-deterministic (`13.6%` of states, 4 partition flips) and sticky (`16.7%` of states) networks moved, and by at most `8.3 × 10⁻⁵` bits on full systems—showing that large 1-bit jumps happen specifically when competing unidirectional and bidirectional cuts collide within `10^-PRECISION`.
2. **Eager partition pre-sorting in Python can backfire on noisy networks.** Sorting all candidate partitions by directional-cut total variation before evaluating them kept exact `0.0` error on all 62 positive-`Φ` states, but actually *slowed down* 5-node zero/negative-`Φ` states to `0.43×` because PyPhi's early exit already stops after 1–4 cuts on stochastic networks, whereas scoring all 1,061 cuts up front in Python costs more than just testing a few cuts. Any upstream pre-ordering needs to be lazy or vectorized.
3. **Keeping parent caches alive isn't enough.** Turning off `CLEAR_SUBSYSTEM_CACHES_AFTER_COMPUTING_SIA` gave only a `1.02×–1.10×` speedup on repeated and tied-state evaluations, because the dominant cost lives inside the freshly created `cut_subsystem` objects rather than the parent `Subsystem`.

## Clean bugs any PyPhi user can hit right now

Beyond performance, the suite confirmed five clean defects with minimal reproducers:

- **Corrupted error messages across parallel workers (`pyphi/exceptions.py:13–19`):** `StateUnreachableError` has no `__reduce__` method, so pickling it across `multiprocessing` workers double-wraps the message on **20/20 (100%)** unreachable states. A 2-line `__reduce__` fixes **100%** of cases.
- **A config flag that doesn't stop the error (`pyphi/subsystem.py:111–113`, `pyphi/tpm.py:697–699`):** Setting `VALIDATE_SUBSYSTEM_STATES = False` still raises `StateUnreachableError` on **20/20 (100%)** unreachable states because `_backward_tpm` runs unconditionally.
- **Order-dependent negative `Φ` (`pyphi/new_big_phi/__init__.py:386`):** Reordering partitions changed the returned negative `sia.phi` on **50/64 (78.1%)** of negative-`Φ` states (by up to `3.43` bits) because early short-circuiting exits on the first non-positive cut it encounters.
- **Unreachable dead code (`pyphi/new_big_phi/__init__.py:350–352`):** Inside `if partitions is None:`, PyPhi checks `if partitions == "GENERAL":` instead of `partition_scheme == "GENERAL"`, so the disconnecting-partition filter can never run.
- **`maximal_complex()` edge cases (`pyphi/new_big_phi/__init__.py:579–583`):** Returns `NullPhiStructure` (which has no `.node_indices`) on null networks and silently drops tied maximal complexes.

All benchmark scripts, raw CSVs, and the full ranked PR table live in [`org_frontier/studies/pyphi_state_space_cache_benchmark/`](../../org_frontier/studies/pyphi_state_space_cache_benchmark/).
