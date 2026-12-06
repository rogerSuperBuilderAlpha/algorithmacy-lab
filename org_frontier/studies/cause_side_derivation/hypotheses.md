# Hypotheses: why is the cause value also the cut count?

Fixed before any cause-side repertoire of this kind is read. Written 2026-11-28.

## Gap

`cut_count_derivation` derived the effect side of "raw φ = cut count" (a cut input becomes a fair coin, so the partitioned probability of the state is 2^-count) and
checked, but could not derive, the cause side. I have now read the PyPhi source (`b78d0e342`) for how the whole-system cause value is computed. With the
configured distance (GENERALIZED_INTRINSIC_DIFFERENCE), `new_big_phi.integration_value` uses `forward_repertoire` in both directions. For the cause direction that is
`repertoire.forward_cause_probability`: the probability that the *current* state follows the *specified cause state*, computed as an effect repertoire with the roles of
mechanism and purview swapped, on the cut subsystem. It is not a Bayesian "which past caused this" distribution. That reading is the derivation I test; I have not
run it on any partition.

If it is right: when the specified cause state equals the current state (all ones for AND/AND, all zeros for OR/OR), the cause calculation is the same calculation as
the effect one, so the cause value is the count too, and in any other system where the specified cause and effect states coincide with the current state the cause
value equals the effect value.

What I already know and cannot predict honestly: cause value = count in AND/AND all-ones and OR/OR all-zeros for k = 2..5 (`cut_count_derivation`, H2) and that AND/AND all-zeros
cause values differ from the count at k = 2..4 (same study). The new ground is the repertoire values on the cause side, the specified states, and OR/OR all-ones.

## Model

Complete wiring, matching rules, `cut_ties.build`. Systems: AND/AND all-ones and OR/OR all-zeros k = 2..5 (22, 150, 1061, 7896 partitions); AND/AND all-zeros and OR/OR all-ones k = 2..4.
Per partition (`new_big_phi.evaluate_partition`): the cause value, the effect value, and `cause.repertoire` / `cause.partitioned_repertoire` (single probabilities). PHI_EPS = 1e-9.
Control: k = 3 AND/AND all-ones, 150 partitions, reported φ 12.0.

## Predictions

- H1: for the eight matched systems (AND/AND ones, OR/OR zeros), the specified cause state and effect state are both the current state, and in every partition the cause-side unpartitioned
  probability is 1.0 and the partitioned one is 2^-count.
- H2: for AND/AND all-zeros, k = 2..4, the specified cause state and effect state are both all zeros, and in every partition the cause value equals the effect value.
- H3: for OR/OR all-ones, k = 2..4, the same: both specified states all ones, cause value = effect value in every partition, and the raw φ differs from the cut count in at least one partition per k.
- H4: for OR/OR all-ones, the effect value follows the mirrored formula: -sum over nodes that have every input cut of log2(1 - 2^-(n-1)).
