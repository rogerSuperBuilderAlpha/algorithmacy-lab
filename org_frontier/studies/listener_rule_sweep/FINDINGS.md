# Findings: which listener rules the triangle can host, and what they cost

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (0ffac6d3, branch `study/nov28-topo-batch22`) before any system was scored. PyPhi IIT 4.0 (pin `b78d0e342`).
Control passed (m = 2 AND-rule listeners, all-ones whole φ 2.0). The run was done once. Disclosure: before writing the hypotheses I built an XOR-listener system once and saw only the unreachable-state error;
H1 is the explanation of that error, tested on all 16 truth tables.

## Hypotheses

- H1 (reachable exactly when f(1,1) = 1): **SUPPORTED** (8 of 8 reachable, 8 of 8 unreachable).
- H2 (whole φ = 3 × min(1, −log2(m/4))): **SUPPORTED** for all seven (to 1e-6).
- H3 (chosen cut isolates E1, E2, E3 only): **SUPPORTED** (7 of 7).

| rule | ones m | whole φ | predicted | tied at the minimum |
|---|---:|---:|---:|---:|
| AND | 1 | 3.000000 | 3.0 | 7 |
| XNOR | 2 | 3.000000 | 3.0 | 17 |
| copy of Pi | 2 | 3.000000 | 3.0 | 17 |
| copy of A | 2 | 3.000000 | 3.0 | 17 |
| OR | 3 | 1.245112 | 1.245112 | 7 |
| Pi or not A | 3 | 1.245112 | 1.245112 | 7 |
| A or not Pi | 3 | 1.245112 | 1.245112 | 7 |

Not predicted, noted: the number of tied partitions is 7 for AND and the three-ones rules and 17 for the two-ones rules.

## What this does and does not show

- The price rule holds for every non-constant two-input rule the all-ones state allows, including rules that ignore one input (copy of Pi, copy of A) and the two "or-not" rules, which were not tried before.
- Only the all-ones state, three identical listeners, AND-rule platforms. The constant-1 rule was left out. Rules with f(1,1) = 0 (XOR among them) need another state to be studied at all.
