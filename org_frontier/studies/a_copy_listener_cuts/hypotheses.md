# Hypotheses: which cut sets the value when the A-copying listener is added?

Fixed before any all-partition scan of these systems. Written 2026-11-28.

## Gap

`listeners_matching_reader` found that a fourth listener that copies A (E4' = A) and is read by P1 adds exactly 1.0 to the whole φ when E1..E3 use the AND rule (3.0 → 4.0)
and exactly 0 when they use the OR rule (3·log2(4/3) = 1.245112 both with and without it). Nobody knows why; the reported value only comes from PyPhi's `sia`, which gives the winning cut but I never looked at it.
This is a descriptive study first: it does not try to derive the 1.0, it looks at which cuts decide the value. A derivation test comes after, only if the cuts suggest one.

## Model

Systems (all-ones state): base-AND and base-OR (k = 3 triangle with listeners E1..E3 of rule AND or OR, 7 nodes, 61888 partitions) and the same with the A-copying listener E4 read by P1
(`listeners_matching_reader.system(rule, "P1")`, 8 nodes, 545835 partitions, if the count is that). For each, every partition is scored with `new_big_phi.evaluate_partition`; tie handling is
PyPhi's (smallest normalized φ, then largest raw φ). Recorded: the minimum normalized φ, how many partitions reach it (to 1e-9), and for PyPhi's chosen partition its parts, its cut links,
its raw φ, its cause value and effect value. PHI_EPS = 1e-9. Control: k = 2 listeners, AND rule, whole φ 2.0 (as in `listeners_matching_four`); stop as written if it fails.

## Predictions (these are guesses, not derivations)

- H1: the chosen partition's raw φ from the full scan equals the known whole φ in all four systems: 3.0, 1.245112 (base) and 4.0, 1.245112 (with A-copy).
- H2: in the OR system with the A-copying listener, the chosen partition cuts no link that touches E4 (the extra listener is not part of what decides the value).
- H3: in the AND system with the A-copying listener, the chosen partition cuts at least one link that touches E4.
- H4: in each of the four systems more than one partition reaches the minimum normalized φ.
