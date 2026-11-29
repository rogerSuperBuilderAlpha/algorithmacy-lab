# Hypotheses: does the tie-family rule predict mixed listener rules?

Fixed before any mixed-rule system is scored. Written 2026-11-28.

## Rule under test (from `a_copy_listener_cuts`, found post hoc on four systems)

Isolating one listener cuts n − 1 links. The cheapest isolation cost (raw φ) of an AND-rule listener E_i = AND(P_i, A) is 1.0 (cutting its output to P_i), of an OR-rule listener is log2(4/3) = 0.415037
(cutting its two inputs), and of the A-copying listener E4 (read by P1) is 1.0. The weakest cuts are the isolations of the listeners with the cheapest cost; all subsets of that family tie on normalized φ, and PyPhi
reports the largest raw φ among the tied cuts, which isolates the whole family. So whole φ = (number of cheapest listeners) × (their cost).
For a system with at least one OR-rule listener among E1..E3 the cheapest family is exactly the OR-rule listeners (cost 0.415037 < 1.0), with or without the A-copying listener.

This has never been tested on a system that was not used to find it.

## Model

k = 3 AND/AND triangle, listeners E1..E3 (Ei' = rule_i(Pi, A), Pi reads Ei), all-ones state, optional A-copying listener E4 read by P1 (as `listeners_matching_reader`, reader P1).
Every partition scored with `new_big_phi.evaluate_partition` (61888 partitions at 7 nodes, 510313 at 8). Reported value = PyPhi's choice (smallest normalized φ, then largest raw φ).
Systems (rule of E1, E2, E3): 7 nodes: (AND, AND, OR), (OR, AND, AND), (AND, OR, OR). 8 nodes with the copy: (AND, AND, OR), (AND, OR, OR).
Control: m = 2 AND-rule listeners, whole φ 2.0; stop as written if it fails.

## Predictions

- H1: whole φ = 0.415037 for (AND, AND, OR), (OR, AND, AND) and (AND, AND, OR) with the copy; 0.830075 for (AND, OR, OR) with and without the copy (to 1e-6).
- H2: the number of partitions at the minimum normalized φ is 2^r − 1, where r is the number of OR-rule listeners (that is 1 for the one-OR systems and 3 for the two-OR systems), in all five systems.
- H3: in all five systems the chosen cut separates exactly the OR-rule listeners as single-node parts and no AND-rule listener, and not E4.
