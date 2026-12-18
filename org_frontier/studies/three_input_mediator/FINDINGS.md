# three_input_mediator — findings

Hypotheses: [`hypotheses.md`](hypotheses.md), commit 745bd7ba, pushed before `run.py` existed.
Every number below is in [`results/run_output.txt`](results/run_output.txt) and
[`results/results.json`](results/results.json) (`python -m org_frontier.studies.three_input_mediator.run --write`,
PyPhi b78d0e342).

**Forms.** W, S, C. Parties copy S. Mediator `S' = f(W, C, S)` for all 256 three-input rules: the mediator
reads both parties and its own last state. Deterministic and flip noise η = 0.1 on every node.
Classes: 104 threshold rules (20 of them monotone), 152 non-threshold.

**Control C1: PASS.** f = W AND C: whole Φ 2.000000, core W+S+C. f = W XOR C: 0.500000.

| | verdict | what the run shows |
|---|---|---|
| H1 mediator must read both parties | **SUPPORTED** | every rule not reading both W and C has whole Φ 0, both settings |
| H2 self-memory does not beat AND | **SUPPORTED** | the maximum is 2.000000 (46 rules) |
| H3 non-threshold ceiling 0.5 | **REFUTED** | 48 of 148 non-threshold rules that read W and C exceed 0.5: 32 at 2.000000, 16 at 1.000000 |
| H4 three-way parity is ordinary parity | **REFUTED** | W XOR C XOR S: whole Φ 0.500000 as predicted, but the core is S alone (Φ 1.000000), not W+S+C |
| H5 noise does not rescue | **SUPPORTED** | no zero rule is above 0 at η = 0.1 |

**Deterministic whole Φ of rules reading W and C, by class:**

| class | reads S | n | values |
|---|---|---|---|
| monotone | no | 2 | 2.0: 2 |
| monotone | yes | 9 | 0: 6, 2.0: 3 |
| other threshold | no | 6 | 0: 4, 2.0: 2 |
| other threshold | yes | 63 | 0: 56, 2.0: 7 |
| non-threshold | no | 2 | 0.5: 2 |
| non-threshold | yes | 146 | 0: 60, 0.5: 38, 1.0: 16, 2.0: 32 |

## What decides it (exploratory, not pre-registered)

Split each rule into its two slices: the two-input gate on W, C when the mediator's own last state is 0,
and when it is 1. Name each slice A (AND-type), P (parity), w or c (one party), 0 (constant).

| slices | n | whole Φ |
|---|---|---|
| no AND-type slice (0P, PP, Pc, Pw, cw) | 36 | max 0.500000 |
| at least one parity slice (0P, AP, PP, Pc, Pw) | 60 | min 0.500000, max 2.000000 |
| AP | 32 | 0.5: 12, 1.0: 16, 2.0: 4 |
| AA | 64 | 0: 34, 2.0: 30 |

So the line between "can reach 2.0" and "stuck at 0.5 or below" is not threshold versus non-threshold.
It is whether the mediator, in at least one of its own states, combines the parties AND-style. And a
parity slice anywhere keeps the triad from dropping to 0. The 32 non-threshold rules at 2.000000 all give
1.155438 at η = 0.1, the same value as plain AND.

## Limits

Three nodes; parties only copy S; one noise level.
