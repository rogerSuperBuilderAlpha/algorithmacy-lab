# partition_order_pick — hypotheses (fixed before computing)

**Disclosure.** These hypotheses were first committed on 7 Dec 2026 (commit `d4166d34` on
`study/dec7-partition-order-pick`) before any run. That run scored H1–H4 as supported, but its
branch was deleted before a PR was opened, and its outputs were lost in a box refresh. This file
re-commits the same hypotheses, unchanged, before a fresh run on 13 Dec 2026. The fresh run is the
scored run; every number in `FINDINGS.md` comes from it. It is a replication, not a blind test.

**Question.** `new_big_phi.sia` walks the partitions in the order `system_partitions` yields them.
It keeps a new candidate only if its key (normalized φ, −φ) is strictly smaller, so among exact
ties the first one wins. It also stops at the first partition whose raw φ is not positive
(`shortcircuit_func=utils.is_falsy`). So the reported MIP may depend on the order of partitions.
`negative_phi_early_stop` (#1372) found that, in the default order, the early stop happened to land
on the full-search minimum. Does the pick, or the value, change when the order changes?

**Cases (fixed).**

- A. Three-party OR hub, independent input noise (`input_tpm`), η = 0.1, state 0000 (#1371:
  1.854569, near-ties with raw φ 1, 2 and 3 times the cheapest cut).
- B. Three-party 2-of-3 hub, `input_tpm`, η = 0.1, state 0000 (#1373: 0.026981, three mirror
  single-party cuts with bit-identical raw φ, `len(sia.ties)` = 3).
- C. Five-party 3-of-5 hub with a shared error block of k = 3 parties (`block_tpm` from
  #1367/#1372), η = 0.2, ρ = 1.0, state 000000 (#1372: −0.067251).
- D. Same as C with ρ = 0.5 (#1372: −0.001384).

**Orders (fixed).** The default order plus 20 random permutations of the partition list
(`random.Random(seed).shuffle`, seeds 0–19), passed to `sia(partitions=...)`. `PARALLEL = False`.

**Readings.** For every order: reported whole Φ and reported partition (full printed form). For
every case, from scoring all partitions once: the number of partitions with raw φ ≤ 0 and the full-
search minimum.

**Control.** C1: the default order reproduces A 1.854569, B 0.026981, C −0.067251, D −0.001384
(±5e-7).

## H1 — A does not depend on order

All 20 permutations report the same partition as the default order, and the same Φ (±1e-12).

## H2 — B's value is fixed but its label is not

All 20 permutations report Φ equal to the default (±1e-12), and at least 2 distinct partitions are
reported across the 20.

## H3 — the negative value depends on order

In C, at least one permutation reports a whole Φ that differs from −0.067251 by more than 1e-6.

## H4 — the early stop explains every negative pick

In C and D, in every permutation, the reported Φ equals the raw φ of the first partition in that
order with raw φ not positive (±1e-12), and is never below the full-search minimum.

## Prediction

H1–H4 hold. H3 is the least certain: it needs more than one partition with raw φ ≤ 0.
