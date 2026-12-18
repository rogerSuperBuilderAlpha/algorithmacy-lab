# An Exact Zero-PyPhi Screen That Scales to Six-Party Coordination Forms

*Study: [`org_frontier/studies/dircut_exact_screen_n6/`](../../org_frontier/studies/dircut_exact_screen_n6/)*

In our [previous experiment](2026-12-17-proxy-cascade-failure-modes.md), we noticed something striking: across 2,200 four- and five-party coordination forms, every single form whose best directional cut had zero total-variation distance (`max_state_min_dircut_tv == 0.0`) had exact IIT-4.0 integrated information `Φ = 0`. Not a single exception in 1,529 screened forms.

That raised two immediate questions:
1. Is `max_state_min_dircut_tv == 0.0 => Φ = 0` actually a universal law—even on adversarial strongly connected forms, noisy systems, and six-party networks?
2. Does a classifier trained only on four- and five-party forms transfer with zero retraining to six-party forms, where exact IIT-4.0 must search **7,896** system partitions per state?

## Zero Counterexamples—and Why It Is a Theorem

We hunted for counterexamples across three new exact IIT-4.0 panels (PyPhi `b78d0e342`, `SET_UNI/BI`):
- **92 adversarial deterministic forms (`n = 3, 4, 5`)**, including 80 mined strongly connected forms with zero-TV directional cuts and 12 hand-crafted edge cases: **0 / 81** false negatives.
- **80 fresh six-party forms (`n = 6, k = 2`)**: **73 / 80 (91.25%)** were screened out with **0 / 73** false negatives.
- **80 noisy forms (`n = 3, 4`, bit-flip noise `ε ∈ {0.01, 0.05}`)**: Wave 1's deterministic shortcut formula broke down as expected (**0 / 80** screened, because noise makes every deterministic probability strictly less than 1), while the stochastic-exact total variation `TV(P(B'|s), P_cut(B'|s_B)) <= 1e-12` screened **44 / 80** noisy forms with **0 / 44** false negatives.

The reason is structural. In IIT 4.0, every directional bipartition cut `A -/-> B` is evaluated by marginalizing `A`'s inputs to `B` uniformly, and partition integration is `min(φ_cause, φ_effect)`. Whenever `TV(P(B'|s), P_cut(B'|s_B)) = 0`, the cut forward repertoire is identical to the uncut forward repertoire, forcing `φ_effect = 0` and therefore `Φ <= 0`. Combined with Wave 1, the empirical ledger now stands at **0 / 1,683** deterministic false negatives (`n = 3..6`) and **0 / 44** stochastic false negatives.

One surprise: we predicted that adding bit-flip noise `ε ∈ {0.01, 0.05}` to deterministic zero-TV forms would wake up positive `Φ > 0` on formerly unreachable states (H2c). Even though 16 of 20 strongly connected noisy evaluations gained nonzero directional-cut TV on newly reachable states, **0** woke up to `Φ > 0`—every one stayed at `max_phi = 0.0`.

## Zero-Retraining Transfer to Six Parties

On the 80 fresh `n = 6` forms (10 strongly connected, 6 triadic):
- **Single zero-PyPhi feature (`max_state_min_dircut_tv`):** **AUC = 0.9955**, screening **91.25%** of forms before PyPhi runs. Of the 7 forms that passed the screen, 6 were truly triadic.
- **Zero-retraining from `n = 4` only (`N = 1,000`):** Adding the 8 cut features raised AUC from **0.9831** to **0.9932** (missing our `+0.025` pre-registered delta bar only because `BASE` left just `0.0169` headroom), cut miss rate from **5.0%** to **2.5%**, and drove `cascade@10%` miss rate from **5.0%** down to **0.0%**.
- **Zero-retraining from `n = 4 + 5` (`N = 1,500`):** `BASE + CUT` reached **AUC = 0.9910**, **2.5% miss**, and **0.0% `cascade@10%` miss** (vs `BASE`'s 0.9786 / 5.0% / 1.25%).
- **Exact runtime saved:** Pre-screening saved **38.45s / 164.90s (23.32%)** of exact PyPhi time on `P6`, including **37.51s** across just 3 strongly connected zero-TV forms (78.52% of SC-reducible time, 1.48 percentage points shy of our 80% bar).

## What This Found Upstream in PyPhi

Running exact IIT-4.0 at `n = 6` surfaced concrete upstream contributions for `wmayner/pyphi`:
- **Silent zero bug at `n = 6` (`pyphi/new_big_phi/__init__.py:352`):** The dead-code check `if partitions == "GENERAL":` (instead of `partition_scheme == "GENERAL"`) lets the no-op cut leak through, making `sia(sub, partition_scheme="GENERAL")` silently return `phi = 0.0` on a true 6-node triadic system (`P6 idx=0`, true `phi = 0.415037`).
- **Exact zero-TV short-circuit (`pyphi/new_big_phi/__init__.py:372-394`):** Checking the `2^n - 2` directional bipartition cuts for zero forward-repertoire TV before enumerating 7,896 `SET_UNI/BI` partitions eliminates **37.51s** of wasted `n = 6` compute with zero approximation.
- **Stochastic-only negative-`φ` short-circuiting:** All **188** negative-`φ` states occurred on noisy TPMs (0 on deterministic `n = 3..6`).
