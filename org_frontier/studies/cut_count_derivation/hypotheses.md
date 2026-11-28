# Hypotheses: why is raw φ exactly the cut count for AND/AND and OR/OR?

Fixed before any per-partition cause/effect split of this kind is produced. Written 2026-11-28.

## Gap

`pairs_cut` showed that in the complete AND/AND all-ones and OR/OR all-zeros systems (k = 2..6) every partition's raw φ equals the number
of ones in its cut matrix. Its BACKLOG asks why. Raw φ is the smaller of a cause value and an effect value (IIT 4.0, PyPhi `b78d0e342`).

Derivation I will test (written here, before the run). In the complete wiring every node reads every other node. Take AND/AND in the
all-ones state. Unpartitioned, the next state is all ones with probability 1, so the effect repertoire at the specified state is 1.
A cut connection replaces that input by a fair coin; an AND node with c cut inputs, the others being 1, is 1 with probability 2^-c. The
partitioned probability of the all-ones state is therefore the product of 2^-c over nodes = 2^-(number of cut connections), and the effect
value is log2(1 / 2^-count) = count. OR/OR in the all-zeros state is the mirror image (the node is 0 with probability 2^-c). The cause side
should also give the count, but I have not derived it. What I already know and cannot predict honestly: the identity for the minimum of cause and effect
(pairs_cut), k = 2..6. The new ground is each side separately, the repertoire values the derivation uses, and a state where the derivation should fail.

## Model

Complete wiring, matching rules, reusing `cut_ties.build`. Systems: AND/AND all-ones and OR/OR all-zeros, k = 2, 3, 4, 5 (22, 150, 1061,
7896 partitions). Scope test: AND/AND in the all-zeros state, k = 2, 3, 4. Every partition is scored with
`new_big_phi.evaluate_partition`; the cause and effect values are read from its `cause.phi` and `effect.phi`, the repertoire values from
`effect.repertoire` and `effect.partitioned_repertoire` at the system state. PHI_EPS = 1e-9. Control: k = 3 AND/AND all-ones, 150 partitions.

## Predictions

- H1: in all eight matched systems, every partition has effect value = cut-matrix count (within 1e-9).
- H2: in all eight matched systems, every partition has cause value = cut-matrix count (within 1e-9).
- H3: in all eight matched systems, every partition has unpartitioned effect repertoire 1.0 at the state and partitioned value 2^-count (within 1e-9).
- H4 (scope): AND/AND in the all-zeros state, k = 2, 3, 4. The derivation predicts the partitioned probability of the zero state is
  (1 - 2^-(n-1)) for each node that has every one of its n-1 inputs cut and 1 for every other node, so the effect value is
  -sum over such nodes of log2(1 - 2^-(n-1)). (a) the effect value matches this formula for every partition; (b) the raw φ
  (smaller of cause and effect) differs from the cut count for at least one partition at each k.
