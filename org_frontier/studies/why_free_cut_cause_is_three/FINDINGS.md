# Findings: why the backward-looking part of the free cut is 3

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (`20bee56e`, branch `study/nov30-topo-batch27`) before any new cause-side measurement or any reading of saved `cause_phi` values from `why_peel_cut_free`. PyPhi IIT 4.0 (pin `b78d0e342`).
Controls passed (m = 2 AND-rule listeners, all-ones whole φ 2.0; S3 incoming-only cause φ 3, raw φ 0, effect φ 0). The run was done once. The already-inspected S3 directed cuts reproduced and were not counted as a new H1 test.

## Hypotheses

- H1 (in each of the eight remaining one-A-plus-two-XOR systems, the incoming-only directed cut of {Pi, Ei} | rest has cause φ = 3, to 1e-9): **SUPPORTED** (8 of 8).
- H2 (in each of the nine Family B-partner systems, the incoming-only directed cut of {P1, E1} | rest has cause φ = 3, to 1e-9): **SUPPORTED** (9 of 9).

In every H1 and H2 case, including the S3 reproduction, the incoming-only cut had cause φ = 3, raw φ = 0, and effect φ = 0.

## What this does and does not show

- The backward-looking part of the free incoming cut is 3 because current P_i = 1 constrains three rest inputs (A and the other two platforms) to have been on, and the incoming-only cut removes that constraint.
- This holds for every Family A rule and placement tested, and when the other two listeners are NAND, not-A, or Pi-and-not-A, not only XOR.
- Only this one state, AND-rule platforms, k = 3, and one Family A listener at a time. The cause-side numbers for the other two directed versions were not predicted. After the run, the outgoing-only cut also had cause φ = 3 (raw φ = 1, effect φ = 1), and the remaining directed version (cutting both ways) had cause φ = 6 (raw φ = 1, effect φ = 1), in all 17 new systems and in the S3 reproduction.
