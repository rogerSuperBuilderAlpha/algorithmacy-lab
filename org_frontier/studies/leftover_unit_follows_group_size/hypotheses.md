# Hypotheses: the leftover unit is log2(2^r / (2^r − 1)) when the leftover group has r people

Fixed before any system with a leftover group of size other than 3 or 4 is built or scored in the listeners-off state. Written 2026-11-30.

## Gap

`off_score_is_listener_count` found that, with three platforms, the listeners-off score is m × log2(16/15) when there are m off XOR listeners, and the cheapest cut isolates those m platforms. With two platforms and two XOR listeners the cut still isolated both platforms, but the score was 2 × log2(8/7), not 2 × log2(16/15). After that run, those two units were log2(2^r / (2^r − 1)) for leftover groups of r = 4 and r = 3 people. That pattern was not predicted. This study derives the unit and tests it at two leftover sizes that have not been scored.

## Peek (disclosed)

No system with a leftover group of size other than 3 or 4 has been built or scored in this state for this question. The already-published k = 2 and k = 3 results were re-read, including the effect-side forward probabilities of their already-chosen cuts, to write the derivation below. Those re-readings are not new tests.

## Derivation (written before any new leftover size is scored)

Same AND-rule platforms and off XOR listeners as `off_score_is_listener_count`. In this family the cheapest cut isolates each platform that has an off XOR listener, leaving a leftover group of r people. In this family r = k + 1: the hub A, plus each of the k platforms either staying in the leftover (if it has no listener) or replaced there by its listener.

The whole-system score of that cut is the smaller of its backward-looking and forward-looking halves. In the already-published cases the backward-looking half is much larger, so the score is the forward-looking half.

Intact, the next state is fixed: each listened platform goes off (its AND includes its own off listener), the hub stays on, any platform with no listener stays on, and the listeners stay off. So the probability of that next state is 1.

The cheapest cut blocks only incoming links to the isolated platforms. Each such platform is an AND of exactly r inputs, all of them outside itself, so all of those inputs are noised by the cut. The AND of r unconstrained bits is on with probability 2^{−r} and off with probability (2^r − 1) / 2^r. The specified next value of each isolated platform is off, and the leftover group's next state stays fixed, because the cut does not block the isolated platforms' outgoing links. If the m isolated platforms are noised independently, the partitioned probability of the specified next state is ((2^r − 1) / 2^r)^m. The forward-looking score is the log ratio, m × log2(2^r / (2^r − 1)), and that is the whole-system score.

## Systems

(1) k = 1 platform, m = 1 XOR listener. Nodes (P1, A, E1). P1 is the AND of A and E1. A is just P1. E1 is the XOR of P1 and A. State (1, 1, 0). Leftover group after isolating P1 would be {A, E1}, so r = 2. Full partition scan; reported value = PyPhi's choice.

(2) k = 4 platforms, m = 1 XOR listener on P1 (no listeners on P2, P3, or P4). Nodes (P1, P2, P3, P4, A, E1). Each platform is the AND of A, the other three platforms, and its own listener if it has one. A is the AND of the four platforms. E1 is the XOR of P1 and A. State (1, 1, 1, 1, 1, 0). Leftover group after isolating P1 would be {P2, P3, P4, A, E1}, so r = 5. Full partition scan; reported value = PyPhi's choice.

(3) k = 4 platforms, m = 2 XOR listeners on P1 and P2 (no listeners on P3 or P4). Nodes (P1, P2, P3, P4, A, E1, E2). Same rules as (2), with E2 the XOR of P2 and A. State (1, 1, 1, 1, 1, 0, 0). Leftover group after isolating P1 and P2 would be {P3, P4, A, E1, E2}, so r = 5. Full partition scan; reported value = PyPhi's choice.

Controls: m = 2 AND-rule listeners, all-ones whole φ 2.0; the already-published k = 2, two-XOR-listener system in this state, whole φ = 2 × log2(8/7) (to 1e-9), with P1 and P2 each a singleton in the chosen cut; the already-published k = 3, one-XOR-listener system in this state, whole φ = log2(16/15) (to 1e-9), with P1 a singleton and P2, P3 not singletons. Stop as written if any of these fails.

## Predictions

- H1: system (1) has whole φ = log2(4/3) (to 1e-9), and the chosen cut has P1 as a singleton part and does not have A or E1 as a singleton part.
- H2: system (2) has whole φ = log2(32/31) (to 1e-9), and the chosen cut has P1 as a singleton part and does not have P2, P3, or P4 as a singleton part.
- H3: system (3) has whole φ = 2 × log2(32/31) (to 1e-9), and the chosen cut has P1 and P2 as singleton parts and does not have P3 or P4 as a singleton part.
