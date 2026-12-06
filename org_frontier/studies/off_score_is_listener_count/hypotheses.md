# Hypotheses: the off-state 3 × log2(16/15) is the number of Family B listeners

Fixed before any system with fewer than three Family B listeners, or with two platforms, is built or scored in this state. Written 2026-11-30.

## Gap

`listener_zero_sweep` found that when all three listeners are Family B and off, whole φ = 3 × log2(16/15) and the cheapest cut isolates P1, P2, and P3 as single-node parts. It did not say whether the 3 is the number of platforms or the number of Family B listeners, because those two counts were the same. This study separates them.

## Peek (disclosed)

No system with fewer than three listeners, and no 2-platform system, has been built or scored in the listeners-off state for this question. The k = 3, three-Family-B result is already published.

## Derivation (written before any new run)

Same AND-rule platforms as `listener_zero_sweep`. In the listeners-off state, a platform that has its own Family B listener off has next value 0 no matter what A and the other platforms are doing, because that next value is the AND of those inputs and the off listener. A platform with no listener is not forced off that way: its next value is the AND of A and the other platforms, which are all on in this state, so it stays on.

The published cheapest cut isolated each of the three platforms as a singleton, and the score was 3 × log2(16/15). The derivation here is that each such singleton is a platform forced off by its own off Family B listener, and each one contributes log2(16/15). So the score should be m × log2(16/15) when there are m Family B listeners, and the chosen cut should isolate those m platforms as singletons, not a platform that has no listener.

## Systems

(1) k = 3 platforms, m = 2 XOR listeners on P1 and P2 (no listener on P3). Nodes (P1, P2, P3, A, E1, E2). State (1, 1, 1, 1, 0, 0). Full partition scan; reported value = PyPhi's choice.

(2) k = 3 platforms, m = 1 XOR listener on P1 (no listeners on P2 or P3). Nodes (P1, P2, P3, A, E1). State (1, 1, 1, 1, 0). Full partition scan; reported value = PyPhi's choice.

(3) k = 2 platforms, m = 2 XOR listeners. Nodes (P1, P2, A, E1, E2). State (1, 1, 1, 0, 0). Each platform's next value is the AND of A, the other platform, and its own listener. A is the AND of both platforms. Full partition scan; reported value = PyPhi's choice.

Controls: m = 2 AND-rule listeners, all-ones whole φ 2.0; the already-published k = 3, three-XOR-listener system in this state, whole φ = 3 × log2(16/15) (to 1e-9), with P1, P2, and P3 each a singleton in the chosen cut. Stop as written if either fails.

## Predictions

- H1: system (1) has whole φ = 2 × log2(16/15) (to 1e-9), and the chosen cut has P1 and P2 as singleton parts and does not have P3 as a singleton part.
- H2: system (2) has whole φ = log2(16/15) (to 1e-9), and the chosen cut has P1 as a singleton part and does not have P2 or P3 as a singleton part.
- H3: system (3) has whole φ = 2 × log2(16/15) (to 1e-9), and the chosen cut has P1 and P2 as singleton parts.
