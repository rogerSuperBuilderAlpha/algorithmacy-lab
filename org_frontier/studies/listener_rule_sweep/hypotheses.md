# Hypotheses: which listener rules a platform can host, and what they cost

Fixed before any system with a new listener rule is scored. Written 2026-11-28.

## Disclosure (a peek)

I meant to test an XOR listener. Building the system once, before writing any prediction, stopped with "the state (1,1,1,1,1,1,1) cannot be reached in the given TPM". Nothing else about XOR was computed.
That error is the only thing seen. This study turns it into a rule and tests the rule on all sixteen two-input listener rules. The rule below is derived from the structure, not read off other results, but it is
a reaction to that peek and is labelled so.

## Gap

`listener_cost_derivation` and `listener_cut_values` support a price rule for listeners in the all-ones state: cutting a listener's outputs costs 1, cutting its inputs costs −log2 of the chance it keeps its
specified value when its inputs become fair coins, and a listener's price is the cheaper of the two. Only AND, OR, XNOR, three-input OR and copy-of-A listeners have been tried. This sweeps every two-input rule.

## Derivation (written before any run)

Model: k = 3 AND/AND triangle (P1, P2, P3, A), listener Ei' = f(Pi, A) for a truth table f over (Pi, A), Pi reads Ei (AND), all-ones state, 7 nodes.
- Reachability: the all-ones state needs a past state that leads to it. A = AND(P1,P2,P3) being 1 needs every P at 1 in the past; Pi = AND(A, other P's, Ei) being 1 needs A and Ei at 1 in the past. So the
  past has P = A = 1, and then Ei is f(1,1). The all-ones state is reachable exactly when f(1,1) = 1. That is 8 of the 16 truth tables.
- Price: for a reachable rule with m ones in its truth table (m of 4 input pairs), the chance of keeping the value 1 under fair-coin inputs is m/4. The input cut costs −log2(m/4); the output cut costs 1;
  the price is min(1, −log2(m/4)): m = 1 (AND) price 1; m = 2 (XNOR, copy of Pi, copy of A) price 1; m = 3 (OR and the two "or-not" rules) price log2(4/3); m = 4 (constant 1) has no inputs to cut and is left out.
- Whole φ of three listeners with the same rule = 3 × price.

## Systems

For each of the 7 reachable, non-constant truth tables f: system (f, f, f), all 61,888 partitions scored with `new_big_phi.evaluate_partition`; reported value = PyPhi's choice.
Control: m = 2 AND-rule listeners whole φ 2.0; stop as written if it fails.

## Predictions

- H1: for the 16 truth tables, building the all-ones system succeeds for exactly the 8 with f(1,1) = 1 and raises the unreachable-state error for the other 8.
- H2: whole φ of each of the 7 reachable non-constant systems = 3 × min(1, −log2(m/4)): AND 3.0; XNOR, copy of Pi, copy of A 3.0; OR and the two "or-not" rules 1.245112 (to 1e-6).
- H3: in each of the 7 systems the chosen cut isolates E1, E2, E3 as single-node parts and nothing else.
- No prediction about the number of tied partitions. A copy rule reads one input, so its cut counts differ from the two-input rules; if that breaks H2 for them, report it as refuted.
