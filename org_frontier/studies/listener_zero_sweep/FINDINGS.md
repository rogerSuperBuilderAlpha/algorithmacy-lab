# Findings: XOR and the other f(1,1) = 0 listener rules in the listeners-off state

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (301ecfb7, branch `study/nov30-topo-batch23`) before any of these systems was built or scored. PyPhi IIT 4.0 (pin `b78d0e342`).
Control passed (m = 2 AND-rule listeners, all-ones whole φ 2.0). The run was done once. Nothing about these systems was looked at before the hypotheses commit.

## Hypotheses

- H1 (listeners-off state reachable exactly when f(1,1) = 0): **SUPPORTED** (8 of 8 reachable, 8 of 8 unreachable).
- H2 (whole φ = 3 × min(1, −log2(z/4))): **REFUTED** for all seven non-constant rules.
- H3 (chosen cut isolates E1, E2, E3 only): **REFUTED** for all seven.

| rule | zeros z | f(1,0) | whole φ | predicted | chosen cut | tied at the minimum |
|---|---:|---:|---:|---:|---|---:|
| NOR | 3 | 0 | 0.000000 | 1.245112 | isolate A | 14 |
| A and not Pi | 3 | 0 | 0.000000 | 1.245112 | isolate A | 14 |
| not Pi | 2 | 0 | 0.000000 | 3.0 | isolate A | 14 |
| NAND | 1 | 1 | 0.279328 | 3.0 | isolate P1, P2, P3 | 7 |
| XOR | 2 | 1 | 0.279328 | 3.0 | isolate P1, P2, P3 | 7 |
| not A | 2 | 1 | 0.279328 | 3.0 | isolate P1, P2, P3 | 7 |
| Pi and not A | 3 | 1 | 0.279328 | 1.245112 | isolate P1, P2, P3 | 7 |

Each scored system has n = 7 and 61,888 partitions. The constant-0 rule was reachable (H1) and was left out of the scores, as planned. The listeners-off state is not a fixed point; the next state has the platforms off.

## After the run (not predicted)

Read off the table above, not tested on any other system:

- The seven rules split on f(1,0): whether the listener would be on if its platform were on and A were off. The three rules with f(1,0) = 0 have whole φ = 0, and the chosen cut isolates A. The four rules with f(1,0) = 1 have whole φ = 0.2793282131744444, which equals 3 × log2(16/15) to the printed precision, and the chosen cut isolates P1, P2, and P3 as single-node parts (leaving A with the three listeners).
- The number of tied partitions is 14 in the φ = 0 family and 7 in the other.

No derivation of either observation is claimed here. That is the next study.

## What this does and does not show

- The reachability rule from the wiring holds in this state, as it did for all-ones in `listener_rule_sweep`.
- The price rule, which held for every reachable two-input rule in all-ones, does not transfer to this transient listeners-off state. The cheapest cut is never the listener-isolation cut the rule assumed, and the scores are much smaller than 3 × price.
- Only this one state, three identical listeners, AND-rule platforms, k = 3. The all-zeros fixed point was not scored.
