# Hypotheses: the leftover unit also holds for other Family B listeners

Fixed before any NAND or not-A listeners-off system is built or scored for this leftover-unit question. Written 2026-11-30.

## Gap

`leftover_unit_follows_group_size` derives the listeners-off leftover unit m × log2(2^r / (2^r − 1)) from the fact that each isolated platform is an AND of r unconstrained inputs and is specified to go off. The tests of that unit used only XOR listeners. The derivation does not use the other cells of XOR. It uses only that the listener is currently off (so the platform is specified to go off) and that, with the platform and the hub currently on, a Family B listener stays off. NAND and not-A are also Family B, so the same unit and the same cut should hold for them.

## Peek (disclosed)

No NAND or not-A system has been built or scored in the listeners-off state for this leftover-unit question. The already-published XOR leftover-unit results, including the two new leftover sizes in `leftover_unit_follows_group_size` if that study's numbers are already in hand when this is run, are not re-used as tests here.

## Derivation (written before any NAND or not-A leftover-unit system is scored)

In the listeners-off state, a Family B listener is off when its platform and the hub are on. The platform's next value is the AND of the hub, the other platforms, and that off listener, so the platform is specified to go off, just as with XOR. The cheapest cut still blocks only incoming links to the isolated platforms, so those r inputs are unconstrained and the AND is off with probability (2^r − 1) / 2^r. The leftover group's next state stays fixed, because the cut does not block outgoing links: a NAND or not-A listener that still sees its platform on and the hub on stays off, and the hub and any unlistened platforms still see the isolated platforms on. So the partitioned probability and the score should be the same as for XOR: m × log2(2^r / (2^r − 1)), with the cheapest cut isolating only the platforms that have a listener.

## Systems

(1) k = 1 platform, m = 1 NAND listener. Nodes (P1, A, E1). P1 is the AND of A and E1. A is just P1. E1 is the NAND of P1 and A. State (1, 1, 0). r = 2. Full partition scan; reported value = PyPhi's choice.

(2) k = 1 platform, m = 1 not-A listener. Same wiring as (1), except E1 is 1 when A is off and 0 when A is on. State (1, 1, 0). r = 2. Full partition scan; reported value = PyPhi's choice.

(3) k = 4 platforms, m = 1 NAND listener on P1 (no listeners on P2, P3, or P4). Nodes (P1, P2, P3, P4, A, E1). Each platform is the AND of A, the other three platforms, and its own listener if it has one. A is the AND of the four platforms. E1 is the NAND of P1 and A. State (1, 1, 1, 1, 1, 0). r = 5. Full partition scan; reported value = PyPhi's choice.

(4) k = 4 platforms, m = 1 not-A listener on P1 (no listeners on P2, P3, or P4). Same wiring as (3), except E1 is not-A. State (1, 1, 1, 1, 1, 0). r = 5. Full partition scan; reported value = PyPhi's choice.

Controls: m = 2 AND-rule listeners, all-ones whole φ 2.0; the already-published k = 3, one-XOR-listener system in this state, whole φ = log2(16/15) (to 1e-9), with P1 a singleton and P2, P3 not singletons. Stop as written if either fails.

## Predictions

- H1: system (1) has whole φ = log2(4/3) (to 1e-9), and the chosen cut has P1 as a singleton part and does not have A or E1 as a singleton part.
- H2: system (2) has whole φ = log2(4/3) (to 1e-9), and the chosen cut has P1 as a singleton part and does not have A or E1 as a singleton part.
- H3: system (3) has whole φ = log2(32/31) (to 1e-9), and the chosen cut has P1 as a singleton part and does not have P2, P3, or P4 as a singleton part.
- H4: system (4) has whole φ = log2(32/31) (to 1e-9), and the chosen cut has P1 as a singleton part and does not have P2, P3, or P4 as a singleton part.
