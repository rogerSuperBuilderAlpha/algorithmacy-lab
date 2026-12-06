# Findings: own-rule listeners on the matching-rule triangle

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (75eca6fa, branch `study/nov28-topo-batch9`) before the full run. All
numbers from `run.py --write` (results/results.json), PyPhi IIT 4.0 (pin `b78d0e342`), PHI_EPS = 1e-9. Control passed: the copy-listener
m = 1 AND/AND system gives whole Φ 2.0 and top 12.0. The full run was done once.

Disclosure (a peek): the `--quick` run, executed after the hypotheses were pushed and before the full run, printed the m = 1 AND-rule
listener system: whole Φ 1.0, top 12.0. So H1 was already known to be refuted before the full run.

## Hypotheses

- H1 (one own-rule listener, either rule: whole Φ 2.0): **REFUTED**. AND-rule 1.0; OR-rule 0.415037.
- H2 (two listeners, either rule: 2.0): **REFUTED**. AND-rule 2.0 (matches), OR-rule 0.830075.
- H3 (three listeners, either rule: 3.0): **REFUTED**. AND-rule 3.0 (matches), OR-rule 1.245112.
- H4 (AND-rule and OR-rule listeners give the same whole Φ at every m): **REFUTED**, they differ at every m.
- H5 (top φ 12.0 with P1 P2 P3 A among the tied top subsystems in all six): **SUPPORTED**; in fact P1 P2 P3 A is the only top subsystem.

| listener rule | m | reachable states | whole Φ | top φ | top subsystem |
|---|---:|---:|---:|---:|---|
| AND(Pi, A) | 1 | 8 | 1.000000 | 12.0 | P1 P2 P3 A |
| OR(Pi, A) | 1 | 8 | 0.415037 | 12.0 | P1 P2 P3 A |
| AND(Pi, A) | 2 | 11 | 2.000000 | 12.0 | P1 P2 P3 A |
| OR(Pi, A) | 2 | 12 | 0.830075 | 12.0 | P1 P2 P3 A |
| AND(Pi, A) | 3 | 19 | 3.000000 | 12.0 | P1 P2 P3 A |
| OR(Pi, A) | 3 | 19 | 1.245112 | 12.0 | P1 P2 P3 A |

## Post hoc (not pre-registered; `post_hoc.py`, run on results.json)

Whole Φ divided by the number of listeners is 1.0 for every AND-rule system and 0.415037499 = log2(4/3) for every OR-rule system
(all six match within 1e-6). I noticed log2(4/3) from the OR-rule numbers and then checked it; I did not predict it. I have no
explanation of why a listener adds exactly 1 or log2(4/3) to the whole-system score, or why the copy listener at m = 1 gives 2.0 while
the AND-rule listener gives 1.0. Three listeners with AND rules and copy listeners both give 3.0, but I did not test other m.

Compared with copy listeners (2.0, 2.0, 3.0 at m = 1, 2, 3, from `triangle_exclusive` and the earlier post): the answer to the backlog
question is that the whole-system score does depend on the listener being a pure copy here, at m = 1 and for the OR rule at all m.

## Not tested

XOR listener rule; listeners that read each other; k = 4 matching triangle; whether the per-listener increments (1 and log2(4/3)) hold at m > 3.

## Note added 2026-11-28 (wiring clarification)

In `run.py` (`system`), platform Pi reads A, the other two platforms and, for i <= m, its own listener Ei, as in `triangle_exclusive` (whose docstring says
"Pi also reads Ei"). So the listeners are inputs of the platforms' AND rules, not passive watchers, for the own-rule listeners here and for the copy listeners they are compared with.
This was not stated in the README, the post or the sections above. No number changes; text-only note, written while running `listeners_matching_four`.
