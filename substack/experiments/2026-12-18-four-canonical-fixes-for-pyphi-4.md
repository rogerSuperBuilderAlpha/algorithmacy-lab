# Four Small Fixes That Make PyPhi 4.0 Invariant and 45× Faster

When you rename the nodes in a network—calling Node 0 "Alice" and Node 1 "Bob", or vice versa—nothing about the network has changed. The math should give the exact same answer.

Over the past few weeks of running large-scale Integrated Information Theory (IIT 4.0) experiments in PyPhi 4.0 (`b78d0e342`, running with our disclosed `graphillion` stub), we kept running into four quiet software bugs where renaming nodes or taking a matrix power changed PyPhi's answer or slowed it down by an order of magnitude.

Before proposing fixes upstream, we built a **324-network benchmark** spanning 3-, 4-, and 5-node systems—symmetric triads and quads, continuous logistic networks, weighted quorums, multi-step macro-timescale systems, read-only observer networks, and near-identity chains—and tested four clean, backward-compatible prototypes without touching PyPhi's installed code.

Here is what we found.

## 1. `maximal_complex()` silently drops ties—and breaks on 24% of networks when you relabel nodes

PyPhi's `maximal_complex()` uses Python's built-in `max()`. When two or more sub-networks tie for the highest integration score, Python keeps whichever one happens to come first in node-index order and throws the rest away. On our 324-network corpus, simply relabeling the nodes changed the complex PyPhi returned on **70 of 289 (24.22%)** positive-integration networks—and **29 of 32 (90.6%)** near-identity chains. It also returned a `NullPhiStructure` object (which crashes when you read `.phi` or `.node_indices`) on **149** states.

**The fix (PR Design A):** Add `maximal_complexes()` returning *all* tied maximal complexes (plus a label-sorted canonical tie-break option and a proper empty-result object).
- **Result:** Relabeling failures dropped from **24.22% to 0.00% (0 / 289)** with essentially **zero timing overhead (`-1.94%`)**.

## 2. Negative `φ_s` early-exit breaks relabeling on 57% of negative states—and clamping to 0 beats full search

When PyPhi searches for a system's weakest cut, it stops early as soon as it finds any cut with `φ_s ≤ 0`. Because cuts are checked in node-index order, stopping on the *first* negative cut means the negative number PyPhi returns depends on how you numbered the nodes. On our benchmark, **121 of 211 (57.35%)** negative-`Φ` states gave a different number after relabeling—by up to **1.22 bits**.

We tested two fixes:
- **Design B1 (clamped early-exit):** Keep the fast early exit, and simply clamp non-positive early-exit scores to `0.0`. Every positive `Φ > 0` result stayed **100% identical (198 / 198, zero mismatches)**, relabeling failures fell to **0.00% (0 / 211)**, and runtime stayed flat (**`-5.04%`**).
- **Design B2 (full minimization):** Turn off early exit and evaluate every single cut. That was **4.65× slower** at `n = 3`, **12.27× slower** at `n = 4`, and **29.05× slower** at `n = 5`—and **still failed relabeling on 3 of 211 (1.42%) states** because an upstream tie in the system's target cause/effect state changed before the cut search even started.

**Takeaway:** Clamping non-positive early-exit values to `0.0` is strictly better as the default; full search should be an opt-in diagnostic.

## 3. Tied cause/effect states are common (43%), rarely change `Φ` (0.9%), but flip the verdict when they do

On **346 of 803 (43.09%)** evaluated states, multiple cause or effect states tied for maximum intrinsic information. PyPhi silently picks the first one. Only **3 of 346 (0.87%)** tied states produced different `Φ` values across the ties (up to **0.415 bits** on `sym4_quad_veto_mix`), which refuted our prediction that the rate would exceed 2%. Yet **all 3 of those cases flipped whether the system counted as integrated (`Φ > 0`) or reducible (`Φ = 0`)**. Exposing an opt-in `system_state_ties` mode costs **1.50×** overall and **0%** whenever there is no tie.

## 4. Adding a `1e-12` tolerance to `infer_cm()` wipes out 100% of ghost edges and speeds up `sia()` by 45×

PyPhi's `ExplicitTPM.infer_cm()` decides whether node A influences node B using exact floating-point inequality (`!=`). When you raise a transition matrix to a power (`P^2`, `P^3`) or pass a read-only observer network through a state-by-state conversion, ordinary `1e-16` rounding dust turns absent connections into fake edges.

Across 92 networks with absent edges, exact `!=` invented **513 fake edges** on **76 networks (82.61%)**. Adding `atol=1e-12` eliminated **513 of 513 (100.00%)** fake edges while keeping **40 of 40 (100%)** genuine weak edges down to `1e-6`. And because PyPhi's strong-connectivity check can now prune decoupled nodes immediately, downstream `sia()` ran **45.07× faster** (median) than default all-ones connectivity and **41.87× faster** than exact-`!=` `infer_cm()`, with **zero** change on any `Φ > 0` state.

*(Bonus catch while building the benchmark: passing `shortcircuit_func=None` to `MapReduce` crashes PyPhi with a `TypeError` in sequential mode—logged alongside the four PR specs in `results/pyphi_audit.json`.)*

---

*Full code, pre-registered hypotheses, 324-form CSV, and upstream PR specifications live in `org_frontier/studies/pyphi_tie_breaking_canonical_fix/`.*
