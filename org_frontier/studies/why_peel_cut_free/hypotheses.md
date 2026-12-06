# Hypotheses: why peeling an ignore-listener off with its platform costs nothing

Fixed before any new directed-cut measurement or any non-XOR Family B system is scored. Written 2026-11-30.

## Gap

`listener_zero_any_a` supported that one Family A listener is enough for whole φ = 0 in the listeners-off state, and that the chosen cut's two parts are that listener with its own platform and the rest. It did not say which way the cut runs, or why the cut is free. This study writes that derivation down and tests it.

## Peek (disclosed)

After `listener_zero_any_a` was merged, I inspected the already-reported S3 system (XOR, XOR, NOR) only. PyPhi lists three directed versions of the same two parts {P3, E3} | rest:

- both ways cut: raw φ = 1
- only the pair's outgoing links cut: raw φ = 1
- only the incoming links into the pair cut: raw φ = 0, and the forward-looking (effect) part of that score is 0, because the next-state probability is 1 both before and after the cut

I did not inspect the other eight one-A-plus-two-XOR systems, and I did not build or score any system whose Family B listeners are something other than XOR.

## Derivation (written before any new run)

Same model and listeners-off state as `listener_zero_any_a`. Node order (P1, P2, P3, A, E1, E2, E3). Each platform's next value is the AND of A, the other two platforms, and its own listener. A is the AND of the three platforms. Listener Ei is f(Pi, A).

In this state every listener is off, so each platform's next value is 0 no matter what A and the other platforms are doing. For a Family A listener, f(1, 0) = 0 and f(1, 1) = 0, so while its platform is on, the listener's next value is 0 no matter what A is doing. The pair (platform, Family A listener) therefore does not use any incoming link from the rest to produce its next values. The rest may still read the platform (A does). So a cut that blocks only what the rest writes to that pair, and leaves what the pair writes to the rest, leaves the whole next state unchanged. The forward-looking part of the score is then 0, and the whole score is 0.

A Family B listener, while its platform is on, is a NOT of A (f(1, 0) = 1 and f(1, 1) = 0). Cutting A's incoming link to that listener would change its next value, so this argument does not apply to a Family B pair. It does still apply to a Family A pair when the other two listeners are Family B rules other than XOR.

## Systems

(1) The eight remaining one-A-plus-two-XOR systems from `listener_zero_any_a` (every Family A rule and placement except the already-inspected S3). For each, only the three directed versions of the {Pi, Ei} | rest cut are evaluated, not a full partition scan. S3 is re-evaluated as a reproduction, not as a new test.

(2) Nine new systems: the Family A listener is at E1 (NOR, notPi, or A_and_notPi); the other two listeners share one Family B rule, one of NAND, notA, or Pi_and_notA. Each of these nine is a full scan of all 61,888 partitions with `new_big_phi.evaluate_partition`; reported value = PyPhi's choice.

Controls: m = 2 AND-rule listeners, all-ones whole φ 2.0; S3 reproduction as above (incoming-only raw φ = 0, the other two directions raw φ > 0, to 1e-9). Stop as written if either fails.

## Predictions

- H1: in each of the eight systems in (1), among the three directed versions of the {Pi, Ei} | rest cut, only the incoming-only version has raw φ = 0 (to 1e-9) and effect φ = 0; the other two have raw φ > 0.
- H2: all nine systems in (2) have whole φ = 0 (to 1e-9).
- H3: in each of those nine, the chosen cut has exactly two parts, one of which is E1+P1 and nothing else, and the incoming-only directed version of that cut has raw φ = 0 (to 1e-9).
