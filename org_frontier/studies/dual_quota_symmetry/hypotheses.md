# Hypotheses: is "quota q and quota W − q + 1 give the same whole Φ" a bit-flip symmetry? (written before any new Φ was computed)

## What is being tested

`maj3_other_rules` found, after the fact, that on its 60-point grids (flip noise ε = 0.400 … 0.495, three reading noises η) whole Φ of R1 = weights (1,1,1) quota 1 and R2 = quota 3 are equal to 3×10⁻¹⁶, and that R3 = (2,1,1) quota 2 and R4 = quota 3 are equal to 1.6×10⁻¹⁶. Idea: with total weight W, quota q and quota q′ = W − q + 1 are *duals*: the rule f′(x) = 1 − f(¬x), where ¬x flips every party's vote. If the whole system is conjugated by flipping every node's state (0 ↔ 1), the table of f turns into the table of f′, and the two noise types in `dummy_party_noise.noisy_tpm` (reading noise η on the parties' votes as S sees them, flip noise ε on each party copying S) are symmetric under that flip, so the whole transition table should map to the dual rule's exactly. IIT's Φ should be unchanged by relabelling the 0 and 1 of every node. If so the equality is a symmetry, not an accident of three-party rules, and it should break when the noise is made one-sided.

Setting: exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), whole Φ = largest Φ over reachable states (the `whole()` of `maj3_other_rules`). Two (η, ε) points: P1 = (0.25, 0.43), P2 = (0.15, 0.30). A threshold-rule family F with W = total weight and quotas q = 1 … W: weights (1,1,1), (2,1,1), (3,1,1), (2,2,1) (three parties); (1,1,1,1) and (2,1,1,1) (four parties).

## What I already saw (disclosed)

The R1 = R2 and R3 = R4 equalities from `maj3_other_rules` (post-hoc, only on its grids). I computed no Φ for any other weights, any four-party rule, any non-threshold rule or any one-sided noise before writing this. I timed one four-party Φ (MAJ4-type, 7.7 s) and discarded its value.

## Predictions

- **H1 (exact transition-table duality).** For every rule in F and both points, the dual-quota table equals the dual of the table (`table_of(w, W − q + 1)` = 1 − `table_of(w, q)` with all votes flipped), and the whole transition matrix of the dual rule equals the original conjugated (`T′[s, j] = 1 − T[¬s, j]`, ¬ flipping all n + 1 bits) with largest absolute difference ≤ 10⁻¹². Predicted: holds for every (rule, q, point).
- **H2 (equal whole Φ for dual quotas).** For every rule in F and both points, whole Φ at quota q and at quota W − q + 1 agree to 10⁻⁹. Predicted: all of them (including four-party rules).
- **H3 (it is about dual truth tables, not thresholds).** For 12 random three-party truth tables (seed 20261128, with table ≠ its dual and not constant) and both points, whole Φ of f and of its dual f′ agree to 10⁻⁹. Predicted: 12 of 12 tables at both points.
- **H4 (one-sided noise breaks it).** Change the flip noise so that a party's output copies S exactly when S is 0 and flips S's 1 to 0 with probability ε (S = 1 ↦ output 1 with probability 1 − ε, S = 0 ↦ output 0 exactly), keeping η as is. At P1, whole Φ of OR3 = (1,1,1) q = 1 and AND3 = (1,1,1) q = 3 differ by more than 10⁻⁶, and whole Φ of (2,1,1) q = 2 and q = 3 differ by more than 10⁻⁶. Predicted: both pairs differ (2 of 2).
- **H5 (the hand-checked duals are not all equal to each other).** Within F, whole Φ at P1 takes at least 10 distinct values (distinct to 10⁻⁶) over the rules with distinct truth tables, so the equality is specific to dual pairs. Predicted: yes. (Exact count of distinct truth tables in F is computed by `run.py`.)

## Control (stop as written if it fails)

The control gate passes; the table-built transition matrix for MAJ3 (weights (1,1,1), quota 2) equals `noisy_tpm((1,1,1), 2, 0.25, 0.43)` to 10⁻¹⁵; and whole Φ of MAJ3 at P1 is 0.025077 within 10⁻⁶ of the `maj3_boundary_test` value. If any fails the run stops and reports it; nothing else is scored.

## Scoring rules

Computed from `results/results.json` by `run.py --write`; each hypothesis SUPPORTED if every case in it holds, else REFUTED with the count that held. Anything found after the scores is post-hoc and labelled.
