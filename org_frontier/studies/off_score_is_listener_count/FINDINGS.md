# Findings: the off-state 3 × log2(16/15) is the number of Family B listeners, except when the network is smaller

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (`c115c10d`, branch `study/nov30-topo-batch30`) before any system with fewer than three Family B listeners, or with two platforms, was built or scored in the listeners-off state. PyPhi IIT 4.0 (pin `b78d0e342`).
Controls passed (m = 2 AND-rule listeners, all-ones whole φ 2.0; the already-published k = 3, three-XOR-listener listeners-off system, whole φ = 3 × log2(16/15) = 0.2793282131744444 to 1e-9, with P1, P2, and P3 each a singleton in the chosen cut). The run was done once. The three-XOR reproduction was a control and was not counted as a new test.

## Hypotheses

- H1 (k = 3 platforms, m = 2 XOR listeners on P1 and P2: whole φ = 2 × log2(16/15) to 1e-9, and the chosen cut has P1 and P2 as singleton parts and does not have P3 as a singleton part): **SUPPORTED**. Whole φ = 0.18621880878296293. Chosen parts: {P1}, {P2}, {A, E1, E2, P3}. Three partitions tied at the minimum; PyPhi reported this one.
- H2 (k = 3 platforms, m = 1 XOR listener on P1: whole φ = log2(16/15) to 1e-9, and the chosen cut has P1 as a singleton part and does not have P2 or P3 as a singleton part): **SUPPORTED**. Whole φ = 0.09310940439148145. Chosen parts: {P1}, {A, E1, P2, P3}. One partition at the minimum.
- H3 (k = 2 platforms, m = 2 XOR listeners: whole φ = 2 × log2(16/15) to 1e-9, and the chosen cut has P1 and P2 as singleton parts): **REFUTED**. The chosen cut did have P1 and P2 as singleton parts, as predicted (parts {P1}, {P2}, {A, E1, E2}; three partitions tied at the minimum). The score did not match: whole φ = 0.38529015588479165, not 2 × log2(16/15) = 0.1862188087829629.

## What this does and does not show

- With three platforms, dropping from three XOR listeners to two, then to one, shrinks the listeners-off score from 3 × log2(16/15) to 2 × that unit, then to one times that unit. The cheapest cut isolates only the platforms that have an off XOR listener, not a platform that has no listener. In that setting, the 3 is the number of off Family B listeners, not the number of platforms.
- That score formula does not carry over when there are only two platforms (and two XOR listeners). The cheapest cut still isolates both platforms, but the score is larger than two times the same unit.
- Only XOR listeners, AND-rule platforms, and this one state. NAND, not-A, and platform-and-not-A were not tested at m < 3.
- After the run, the k = 2 score equals 2 × log2(8/7) to 1e-9 (0.38529015588479165). In every three-platform system here, the leftover group after isolating the listener-platforms had four people (16 possible states). In the two-platform system it had three (8 possible states). That pattern was not predicted.

## Reproduce

```
python org_frontier/studies/off_score_is_listener_count/run.py --write
python org_frontier/studies/off_score_is_listener_count/run.py --quick
```
