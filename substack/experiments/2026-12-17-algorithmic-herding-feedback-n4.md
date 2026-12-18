# Does a recommender system ever bind users and trends into one whole?

*Based on [`org_frontier/studies/algorithmic_herding_feedback_n4/`](../../org_frontier/studies/algorithmic_herding_feedback_n4/) — 102 system configurations, 1,632 states, exact IIT-4.0 PyPhi.*

When two users (`U1`, `U2`) interact with a recommender (`R`) and a shared popularity feed (`C`), two failure modes are easy to picture. If the recommender personalizes everything and ignores the crowd (`p = 1, h = 0`), the shared feed drops out and users split into separate pairs with the recommender. If popularity herding takes over (`p = 0, h = 1`), everyone copies the same trend in lockstep and no individual user makes a difference anymore.

We tested whether a balanced "mixed curation" middle ground—combining moderate personalization `p`, moderate herding feedback `h`, and algorithmic exploration noise `ε`—binds all four nodes into a single irreducible whole under exact Integrated Information Theory (IIT 4.0).

## What happened

Across a 100-cell grid (`p, h ∈ {0, 0.25, 0.5, 0.75, 1}` and `ε ∈ {0, 0.05, 0.15, 0.30}`) plus deterministic boundary controls, the two failure modes behaved as predicted—and the middle ground delivered a surprise:

1. **Pure personalization splits the system into dyads (H1 supported).** Whenever herding feedback `h = 0`, the 4-node system has zero positive integration (`max_whole_phi = 0.0` across all 20 cells). At `(p = 1.0, h = 0.0, ε = 0.0)`, the shared feed disconnects completely and **10 of 12 (83.3%)** integrated states have strictly 2-node maximal complexes (`{U1, R}` or `{U2, R}`).
2. **Extreme herding collapses integration completely (H2 supported).** At `(p = 0.0, h = 1.0, ε = 0.0)`, only 4 of 16 states are reachable, all users copy the trend in lockstep (`P_π(U1 = U2) = 1.0`), and every multi-node subset scores `0.0` on all 16 states.
3. **The full 4-node system never wins as the maximal complex (H3 refuted).** Across all 1,600 parametric states, `{U1, U2, R, C}` is **0 out of 1,600** times the maximal complex. Positive 4-node integration (`whole_phi > 0`) does appear in **18 of 100 cells (36 states)**—exclusively in the two counter-aligned states `1100` and `0011`, where both users agree with each other while opposing both the recommender and the trend feed. Yet even at its peak (`+0.179401` bits at `p = 1.00, h = 0.50, ε = 0.05`), the 3-node user-recommender triad `{U1, U2, R}` scores higher (`0.195560` bits). Even on a deterministic XOR control (`B4_balanced_tetradic`), where the 4-node system scores `1.000000` bits in all 16 states, three 2-node loops (`{R, C}`, `{U1, R}`, `{U2, C}`) tie at `2.000000` bits.
4. **Exploration noise does not rescue extreme herding, but it unlocks 4-node integration in mixed curation (H4, H5, H6 refuted).** At `(p = 0.0, h = 1.0)`, adding noise `ε` never creates positive `whole_phi`. Inside the mixed-curation interior, however, noise produces a clear **stochastic resonance** on the counter-aligned states `1100` and `0011`: at `(p = 1.00, h = 0.50)`, `max_whole_phi` jumps from `0.000000` at `ε = 0` to `+0.179401` at `ε = 0.05` before decaying to `+0.158092` (`ε = 0.15`) and `+0.129230` (`ε = 0.30`). Because those counter-aligned states carry zero stationary probability at `ε = 0`, moderate exploration noise is what gives them nonzero ergodic weight (raising stationary-weighted positive `Φ_whole` from `0.000000` to `0.008278` bits at `p = 0.75, h = 0.50, ε = 0.30`).

## Four PyPhi bugs caught along the way

Following our standing PyPhi audit rule, this run turned up four concrete upstream issues in PyPhi (`b78d0e342`), logged with minimal reproducers in `results/pyphi_audit.json`:
- **Negative `φ_s` and symmetry breaking (`pyphi/new_big_phi/__init__.py:389–407`):** 4,263 negative-`Φ` evaluations across 92/102 cells (down to `-1.321928` bits), producing 369 exact `U1 ↔ U2` and `0 ↔ 1` symmetry violations on perfectly symmetric TPMs.
- **`StateUnreachableError` message doubling on pickle (`pyphi/exceptions.py:15–19`):** Raising `StateUnreachableError` inside a `ProcessPoolExecutor` worker doubles the formatted message on unpickling because `__reduce__` is missing.
- **`VALIDATE_SUBSYSTEM_STATES = False` silently bypassed (`pyphi/subsystem.py:111–113`, `pyphi/tpm.py:699`):** `backward_tpm` still raises `StateUnreachableError` on unreachable states (210 occurrences across 24 cells).
- **`maximal_complex()` return-type mismatch and silent tie-dropping (`pyphi/new_big_phi/__init__.py:578–582`):** Returns `SystemIrreducibilityAnalysis` on non-empty results vs. `NullPhiStructure` on empty results, silently drops ties (152 sampled tied states across 76 cells), and lets 1-node self-looping singletons outscore multi-node systems.

*Full code, preregistered hypotheses, and exact tables: [`org_frontier/studies/algorithmic_herding_feedback_n4/`](../../org_frontier/studies/algorithmic_herding_feedback_n4/).*
