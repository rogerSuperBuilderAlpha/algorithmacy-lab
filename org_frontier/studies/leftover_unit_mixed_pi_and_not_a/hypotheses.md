# Hypotheses: a mixed pair that includes platform-and-not-A still uses the leftover unit

Fixed before any listeners-off system with two different Family B listener rules, one of them platform-and-not-A, is built or scored. Written 2026-11-30.

## Gap

`leftover_unit_other_family_b` and `leftover_unit_platform_and_not_a` tested one listener rule at a time. They did not test two listeners that use different Family B rules when one of those rules is platform-and-not-A. `mixed_family_b_partners` mixed Family B rules, but not in this leftover-unit listeners-off setting, and it did not use platform-and-not-A.

## Peek (disclosed)

No mixed-rule leftover-unit system that includes a platform-and-not-A listener has been built or scored. The already-published same-rule leftover-unit scores are not re-used as tests here. The already-run one-platform platform-and-not-A exception (raw score 2 × log2(4/3), all three people isolated) is disclosed and is not re-used as a test.

## Derivation (written before any mixed-rule leftover-unit system is scored)

The leftover-unit argument does not need the two listeners to share a rule. It only needs each listened platform, in this state, to be specified off, and each listener to stay off when it still sees its platform on and the hub on. That is true of XOR, NAND, not-A, and platform-and-not-A. The cheapest cut should still isolate only the listened platforms, and the score should be m × log2(2^r / (2^r − 1)), with r = k + 1. At two or three platforms the competing cut that also fully blocks a platform-and-not-A listener cannot cut enough links to beat that leftover unit, by the same counting already written for the one-listener case.

## Systems

(1) k = 2 platforms, m = 2 listeners: E1 is platform-and-not-A, E2 is XOR. Nodes (P1, P2, A, E1, E2). Each platform is the AND of A, the other platform, and its own listener. A is the AND of the two platforms. State (1, 1, 1, 0, 0). r = 3. Full partition scan; reported value = PyPhi's choice.

(2) k = 3 platforms, m = 2 listeners: E1 is platform-and-not-A, E2 is XOR (no listener on P3). Nodes (P1, P2, P3, A, E1, E2). Same construction. State (1, 1, 1, 1, 0, 0). r = 4. Full partition scan; reported value = PyPhi's choice.

(3) k = 3 platforms, m = 2 listeners: E1 is platform-and-not-A, E2 is NAND. Same nodes and state as (2).

(4) k = 3 platforms, m = 2 listeners: E1 is platform-and-not-A, E2 is not-A. Same nodes and state as (2).

Controls: m = 2 AND-rule listeners, all-ones whole φ 2.0; the already-published k = 3, one-XOR-listener leftover-unit system, whole φ = log2(16/15) (to 1e-9), with P1 a singleton and P2, P3 not singletons. Stop as written if either fails.

## Predictions

- H1: system (1) has whole φ = 2 × log2(8/7) (to 1e-9), and the chosen cut has P1 and P2 as singleton parts.
- H2: system (2) has whole φ = 2 × log2(16/15) (to 1e-9), and the chosen cut has P1 and P2 as singleton parts and does not have P3 as a singleton part.
- H3: system (3) has whole φ = 2 × log2(16/15) (to 1e-9), and the chosen cut has P1 and P2 as singleton parts and does not have P3 as a singleton part.
- H4: system (4) has whole φ = 2 × log2(16/15) (to 1e-9), and the chosen cut has P1 and P2 as singleton parts and does not have P3 as a singleton part.
