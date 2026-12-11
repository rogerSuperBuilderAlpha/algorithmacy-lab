# negative_phi_early_stop — hypotheses (fixed before computing)

**Question.** `negative_phi_anatomy` (#1368) traced the negative whole Φ of the 3-of-5 hub with a
shared block of k = 3 parties to the effect side of the cut {P1} | rest. Main's
`why_11110_negative_mip` and its early-stop rule show something else: `new_big_phi.sia` stops
scoring partitions at the first one whose φ is ≤ 0 (`shortcircuit_func=utils.is_falsy`). A
negative whole Φ may therefore be the *first* non-positive cut, not the cheapest one. We did not
check this before opening #1366, #1367 and #1368.

**Cases (fixed).** The `shared_block_partial` (#1367) block TPM, copied verbatim. Five parties,
quota 3, k = 3, state 000000. η ∈ {0.1, 0.2} and ρ ∈ {0.0, 0.5, 0.75, 1.0}: 8 cases, 6 of them negative.

**Readings.** We score every partition PyPhi considers (`system_partitions`, configured scheme,
same order as `sia`) with `evaluate_partition`. For each case we record:

- the position and form of the reported partition;
- the position of the first partition with φ ≤ 0;
- the full-search minimum under PyPhi's own key (normalized φ, then −φ), with its raw φ.

**Controls.**

- C1: the reported φ matches #1368/#1367 at all 8 points, ±5e-7.
- C2: at ρ = 0 (positive whole Φ) the reported partition has the full-search minimum normalized φ
  (±1e-12).

## H1 — negative values are early stops

In all 6 negative cases, the reported partition is the first partition in scoring order with φ ≤ 0.

## H2 — the reported cut is not the cheapest

In at least one negative case, some partition has a strictly lower normalized φ than the reported
one (by more than 1e-12).

## H3 — still negative after a full search

In all 6 negative cases, the full-search minimum normalized φ is negative.

## Prediction

H1–H3 hold.
