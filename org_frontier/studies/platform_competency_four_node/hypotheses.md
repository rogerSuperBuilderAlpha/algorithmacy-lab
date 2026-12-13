# platform_competency_four_node — hypotheses (fixed before any script exists)

**Question.** `platform_competency_triad` (#1407, in `contrib`) found that Keeping Track (K) adds nothing to
the arbiter–worker–client triad when the arbiter needs both inputs (AND: Φ 1.155438 → 1.155438) but raises Φ
when the arbiter takes the odd-one-out (XOR: 0.376945 → 0.618190). Two follow-ups queued in #1420/#1421:

1. Does that pattern survive with four parties? Add a second worker (W2) or a second client (C2).
2. Is the zero gain under AND a property of the particular memory rule used (P' = A AND P), or does it hold
   for other ways of combining memory with the verdict (P' = A OR P, P' = A XOR P)?

**Fixed conventions (same as `platform_competency_triad`).** Binary nodes; each node turns on with probability
0.9 when its rule is true and 0.1 when false (noise η = 0.1). Exact IIT 4.0 system Φ (PyPhi
`new_big_phi.sia`, pinned commit b78d0e342). States little-endian in node order. Φ of a system is the largest
Φ over all of its states; a state where PyPhi returns a null result or raises counts as Φ = 0. Nodes outside a
subsystem are held fixed at the state's values (background conditions).

Competency sets (from the triad study):
- S+I: A' = g(inputs), every worker P' = A, every client C' = A.
- S+I+K: as S+I but every worker keeps track, P' = A AND P (the original rule). Clients never keep track.

**Part 1 — four-node forms.** Node order (A, P, C, X), X = W2 or C2.
- W2 (second worker, same competencies as P): A' = g(P, C, W2); W2' = A (S+I) or A AND W2 (S+I+K); P as above; C' = A.
- C2 (second client): A' = g(P, C, C2); C2' = A; P as above; C' = A.
- g is the three-input AND (all on) or the three-input XOR (odd number on, i.e. parity).
- 2 extensions × 2 competency sets × 2 gates = 8 networks. For each: whole-system Φ (max over 16 states), and
  the **core** = the subset of ≥ 2 nodes with the largest Φ (each subset's Φ is its own max over the 16 states,
  outside nodes as background). Ties within 1e-6 are all reported; the core "includes all four" only if the full
  set is among the tied maxima.

**Part 2 — alternative K rules on the triad.** Node order (A, P, C), A' = g(P, C) (two-input AND or XOR), C' = A.
Worker rule: S+I (P' = A), K_AND (P' = A AND P, original), K_OR (P' = A OR P), K_XOR (P' = A XOR P).
4 rules × 2 gates = 8 networks. K gain = Φ(rule) − Φ(S+I) under the same gate.

**Decision rules.** "Equal" means |difference| ≤ 1e-6. "Gain" means difference > 1e-6. Every hypothesis is
reported SUPPORTED or REFUTED; there is no partial credit.

**Controls (must pass or the run stops).**
- C1: triad S+I AND Φ = 1.155438, S+I XOR Φ = 0.376945, S+I+K (K_AND) AND Φ = 1.155438, S+I+K XOR Φ = 0.618190
  (to 1e-6), exactly as in `platform_competency_triad/results/results.json`.
- C2: under S+I a second worker and a second client have identical rules (both read A only), so the W2 and C2
  networks must give identical whole-system Φ for each gate (to 1e-9).

**Hypotheses — Part 1 (four nodes).**
- **H1.** K's zero gain under AND survives at n = 4: Φ(S+I+K, AND) = Φ(S+I, AND) for both W2 and C2.
- **H2.** K's gain under XOR survives at n = 4: Φ(S+I+K, XOR) > Φ(S+I, XOR) for both W2 and C2.
- **H3.** Every four-node S+I and S+I+K network has whole-system Φ > 0 (the fourth party is not cut loose).
- **H4.** Under XOR with K, two workers who keep track integrate more than one: Φ(W2, S+I+K, XOR) > Φ(C2, S+I+K, XOR).
  Under AND with K the two extensions are equal: Φ(W2, S+I+K, AND) = Φ(C2, S+I+K, AND).
- **H5.** Adding a fourth party under AND lowers whole-system Φ below the triad's 1.155438, for both extensions
  and both competency sets.
- **H6.** Core membership: under AND the core is a strict subset (it leaves out at least one of the four nodes) in
  all four AND networks; under XOR the core includes all four nodes in all four XOR networks.

**Hypotheses — Part 2 (memory rules).**
- **H7.** The zero gain under AND is specific to the original rule: at least one of K_OR, K_XOR gives a non-zero
  K gain (|Φ(rule, AND) − 1.155438| > 1e-6) under the AND gate.
- **H8.** K_XOR gives a gain under both gates: Φ(K_XOR, g) > Φ(S+I, g) for g = AND and XOR.
- **H9.** K_OR gives a gain under the XOR gate: Φ(K_OR, XOR) > 0.376945.

Every number in the write-up will come from `run.py` output in this folder. Refutations will be stated plainly.
