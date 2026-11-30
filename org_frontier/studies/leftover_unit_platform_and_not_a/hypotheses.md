# Hypotheses: the leftover unit also holds for a platform-and-not-A listener

Fixed before any platform-and-not-A listeners-off system is built or scored for this leftover-unit question. Written 2026-11-30.

## Gap

`leftover_unit_other_family_b` found that NAND and not-A listeners give the same leftover unit and the same cut as XOR. The remaining Family B rule, platform-and-not-A, was not tested. The same derivation applies: in the listeners-off state this listener is off when its platform and the hub are on, so its platform is specified to go off, and with those two still on it stays off.

## Peek (disclosed)

No platform-and-not-A system has been built or scored in the listeners-off state for this leftover-unit question. The already-published XOR, NAND, and not-A leftover-unit results are not re-used as tests here.

## Derivation (written before any platform-and-not-A leftover-unit system is scored)

Platform-and-not-A is on only when its platform is on and the hub is off. In the listeners-off state the platform and the hub are both on, so this listener is off, like the other Family B rules. The cheapest cut still blocks only incoming links to the isolated platform, so that platform's r inputs are unconstrained and the AND is off with probability (2^r − 1) / 2^r. The leftover group's next state stays fixed, because the cut does not block outgoing links: a platform-and-not-A listener that still sees its platform on and the hub on stays off. So the score should be m × log2(2^r / (2^r − 1)), with the cheapest cut isolating only the platform that has a listener.

## Systems

(1) k = 1 platform, m = 1 platform-and-not-A listener. Nodes (P1, A, E1). P1 is the AND of A and E1. A is just P1. E1 is on only when P1 is on and A is off. State (1, 1, 0). r = 2. Full partition scan; reported value = PyPhi's choice.

(2) k = 4 platforms, m = 1 platform-and-not-A listener on P1 (no listeners on P2, P3, or P4). Nodes (P1, P2, P3, P4, A, E1). Each platform is the AND of A, the other three platforms, and its own listener if it has one. A is the AND of the four platforms. E1 is platform-and-not-A. State (1, 1, 1, 1, 1, 0). r = 5. Full partition scan; reported value = PyPhi's choice.

Controls: m = 2 AND-rule listeners, all-ones whole φ 2.0; the already-published k = 3, one-XOR-listener system in this state, whole φ = log2(16/15) (to 1e-9), with P1 a singleton and P2, P3 not singletons. Stop as written if either fails.

## Predictions

- H1: system (1) has whole φ = log2(4/3) (to 1e-9), and the chosen cut has P1 as a singleton part and does not have A or E1 as a singleton part.
- H2: system (2) has whole φ = log2(32/31) (to 1e-9), and the chosen cut has P1 as a singleton part and does not have P2, P3, or P4 as a singleton part.
