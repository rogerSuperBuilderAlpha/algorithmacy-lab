# Hypotheses: XOR and the other f(1,1) = 0 listener rules, in a state they can reach

Fixed before any system with an f(1,1) = 0 listener rule is scored in this state. Written 2026-11-30.

## Gap

`listener_rule_sweep` supported two claims in the all-ones state: that state is reachable exactly when the listener rule has f(1,1) = 1, and for each reachable non-constant two-input rule the whole φ of three identical listeners is 3 × min(1, −log2(m/4)), m = number of ones in the truth table. The eight rules with f(1,1) = 0, XOR among them, could not be built in that state at all. The backlog asked for those rules in a state they can reach, for example one with the listeners off. This study is that test. No system below was built or scored before these predictions were written.

## Derivation (written before any run)

Model: the same k = 3 AND/AND triangle (P1, P2, P3, A) with listeners Ei' = f(Pi, A) for a truth table f over (Pi, A), and Pi reads Ei (AND). Node order is (P1, P2, P3, A, E1, E2, E3). The state under test is (1, 1, 1, 1, 0, 0, 0): platforms and A on, listeners off.

- Reachability: a past state must map to this one. A = 1 needs every P at 1 in the past. Each Pi = 1 needs A, the other P's, and Ei at 1 in the past, because Pi updates as AND of those inputs. So the only candidate past is all ones. From that past, Ei becomes f(1, 1). The listeners-off state is therefore reachable exactly when f(1, 1) = 0: 8 of the 16 truth tables. (This state is not a fixed point: the next state has the platforms off. The study still scores this state, because it is the natural reachable counterpart of all-ones for these rules.)
- Price: the earlier rule was: cutting a listener's outputs costs 1; cutting its inputs costs −log2 of the chance it keeps its specified value when its inputs become fair coins; the listener's price is the cheaper of the two. In this state the specified value is 0, not 1, so the chance of keeping it is z/4, z = number of zeros in the truth table (z = 4 − m). The price is min(1, −log2(z/4)): z = 1 (NAND) price 1; z = 2 (XOR, not-Pi, not-A) price 1; z = 3 (NOR and the two "and-not" rules) price log2(4/3); z = 4 (constant 0) is left out, as constant 1 was left out of the earlier sweep.
- Whole φ of three listeners with the same rule = 3 × price.

This is an extension of a rule tested only in all-ones, and this state is transient, so the price prediction can fail.

## Systems

For each of the 7 reachable, non-constant truth tables f: system (f, f, f) in the listeners-off state, all 61,888 partitions scored with `new_big_phi.evaluate_partition`; reported value = PyPhi's choice.
Control: m = 2 AND-rule listeners, all-ones whole φ 2.0 (the same control as `listener_rule_sweep`); stop as written if it fails. The control does not score any f(1,1) = 0 system.

## Predictions

- H1: for the 16 truth tables, building the listeners-off system succeeds for exactly the 8 with f(1,1) = 0 and raises the unreachable-state error for the other 8.
- H2: whole φ of each of the 7 reachable non-constant systems = 3 × min(1, −log2(z/4)): NAND, XOR, not-Pi, and not-A 3.0; NOR and the two "and-not" rules 1.245112 (to 1e-6).
- H3: in each of the 7 systems the chosen cut isolates E1, E2, E3 as single-node parts and nothing else.
- No prediction about the number of tied partitions. A copy rule (not-Pi, not-A) reads one input, so its cut counts may differ from the two-input rules; if that breaks H2 or H3 for them, report it as refuted.
