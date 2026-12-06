# Findings: the backward-looking 3 is the number of rest inputs to the platform

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (`5ba9efdf`, branch `study/nov30-topo-batch28`) before any 2-platform or 4-platform system was built or scored. PyPhi IIT 4.0 (pin `b78d0e342`).
Controls passed (m = 2 AND-rule listeners, all-ones whole φ 2.0; S3 incoming-only cause φ 3, raw φ 0, effect φ 0). The run was done once. The k = 3 S3 directed cuts reproduced and were not counted as a new test.

## Hypotheses

- H1 (in each of the three 2-platform systems, the incoming-only directed cut of {P1, E1} | rest has cause φ = 2, raw φ = 0, and effect φ = 0, to 1e-9): **SUPPORTED** (3 of 3).
- H2 (in each of those three, whole φ = 0 and the chosen cut has exactly two parts, one of which is E1+P1 and nothing else): **SUPPORTED** (3 of 3). Each full scan (n = 5) had exactly one partition at the minimum.
- H3 (in each of the three 4-platform systems, the incoming-only directed cut of {P1, E1} | rest has cause φ = 4, raw φ = 0, and effect φ = 0, to 1e-9): **SUPPORTED** (3 of 3).

## What this does and does not show

- The backward-looking part of the free incoming cut equals the number of rest inputs to the platform (A and the other k − 1 platforms), so it is 2, 3, or 4 when there are 2, 3, or 4 platforms.
- At k = 2 the whole score is 0 and the cheapest cut is still the incoming peel of the Family A listener with its platform. At k = 4 only the three directed cuts were evaluated, not a full partition scan.
- Only this one state, AND-rule platforms, and one Family A listener at E1 with XOR partners. The cause-side numbers for the other two directed versions were not predicted. After the run, the outgoing-only cut had cause φ = k and cutting both ways had cause φ = 2k, at k = 2 and k = 4, matching the post-hoc pattern already noted at k = 3.
