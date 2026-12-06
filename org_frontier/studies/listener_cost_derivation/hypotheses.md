# Hypotheses: where the per-listener costs come from, and the no-OR branch

Fixed before any system with a new listener rule is scored. Written 2026-11-28.

## Gap

`a_copy_listener_cuts` and `tie_family_mixed` support: whole φ = (number of cheapest-to-isolate listeners) × (their cost), with cost 1 for an AND-rule listener, log2(4/3) = 0.415037 for an OR-rule listener, and 1 for the
A-copying listener E4. The costs were read off tables. The no-OR branch (no listener cheaper than 1) rests on one earlier system, and nothing says where the costs come from.

## Derivation (written before any new run)

Isolating a listener E removes it from the rest by cutting one direction of its links. In the all-ones state, with the effect-side calculation of `cut_count_derivation`:

- Cutting E's outputs: each reader of E sees a fair coin instead of E. The reader is an AND-rule platform, so it keeps the value 1 with probability 1/2: cost log2(1 / (1/2)) = 1. This is the same for every listener, E4 included.
- Cutting E's inputs: E's inputs become fair coins. E keeps the value 1 with probability P_1(rule): AND of 2 inputs 1/4 (cost 2); OR of 2 inputs 3/4 (cost log2(4/3)); a copy of one input 1/2 (cost 1); XNOR of 2 inputs 1/2 (cost 1); OR of r inputs 1 − 2^-r (cost −log2(1 − 2^-r)).
- A listener's isolation cost is the cheaper of the two: c = min(1, −log2 P_1(rule)). That gives AND 1, OR 0.415037, copy 1, as seen.
- Every isolation of one node cuts n − 1 links, so the normalization is the same per listener, all cheapest listeners tie, and PyPhi's largest-raw tie-break returns their sum.

## Model

k = 3 AND/AND triangle, listeners E1..E3 (Ei' = rule_i(Pi, A) unless stated; Pi reads Ei), all-ones state, optional A-copying listener E4 read by P1, as in `tie_family_mixed`. New listener rules:
XNOR(Pi, A), and OR3 for E1 = OR(P1, A, P2). Every partition is scored with `new_big_phi.evaluate_partition` (61888 partitions at 7 nodes, 510313 at 8). Reported value = PyPhi's choice.
Systems (rules of E1, E2, E3; copy):
S1 (AND, AND, XNOR) 7 nodes; S2 (XNOR, XNOR, XNOR) 7 nodes; S3 (AND, XNOR, XNOR) + copy, 8 nodes; S4 (OR3, AND, AND) 7 nodes.
Control: m = 2 AND-rule listeners, whole φ 2.0; stop as written if it fails.

## Predictions

- H1 (no-OR branch): whole φ = 3.0 for S1 and S2 and 4.0 for S3 (to 1e-6).
- H2 (new cost from the derivation): whole φ = −log2(1 − 2^-3) = log2(8/7) = 0.192645 for S4 (to 1e-6).
- H3: in S1, S2 and S3 the chosen cut isolates every listener (each as a single-node part, 3, 3 and 4 listeners) and nothing else; in S4 it isolates E1 alone.
- No prediction is made about the number of tied partitions.
