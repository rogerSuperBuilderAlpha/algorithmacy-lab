# Hypotheses: the leftover unit does not depend on which platform is listened to first

Fixed before any leftover-unit system whose only listeners sit on a later platform (not P1, or not the first m platforms in label order) is built or scored. Written 2026-11-30.

## Gap

Every leftover-unit test so far has put the off listeners on the first platforms in label order: one listener on P1, or two listeners on P1 and P2. The leftover-unit argument says the cheapest cut isolates each listened platform, whatever its label, and that the leftover group has size r = k + 1. That has not been tested when the only listener is on P2 or P3, or when two listeners sit on P2 and P4.

## Peek (disclosed)

No leftover-unit system in this state has been built whose listeners skip P1, or skip a platform between two listeners. This note only re-reads the already-published leftover-unit derivation. That re-reading is not a new test.

## Derivation (written before any later-platform leftover-unit system is scored)

The leftover-unit score is m × log2(2^r / (2^r − 1)), with r = k + 1. The cheapest cut isolates each platform that has an off listener, because that platform is an AND of the leftover group, and the cut noises all r of those inputs. The argument names the isolated platforms only as "the ones with off listeners." It does not use their being first in the label list. So with three platforms and one XOR listener on P2 (none on P1 or P3), the cheapest cut should isolate only P2, and the score should be log2(16/15). With four platforms and one XOR listener on P3, it should isolate only P3, and the score should be log2(32/31). With four platforms and XOR listeners on P2 and P4 (none on P1 or P3), it should isolate P2 and P4, and the score should be 2 × log2(32/31).

## Systems

(1) k = 3 platforms, m = 1 XOR listener on P2 (no listeners on P1 or P3). Nodes (P1, P2, P3, A, E2). Each platform is the AND of A, the other two platforms, and its own listener if it has one. A is the AND of the three platforms. E2 is the XOR of P2 and A. State (1, 1, 1, 1, 0). Leftover group after isolating P2 would be {P1, P3, A, E2}, so r = 4. Full partition scan; reported value = PyPhi's choice.

(2) k = 4 platforms, m = 1 XOR listener on P3 (no listeners on P1, P2, or P4). Nodes (P1, P2, P3, P4, A, E3). Same rules, with E3 the XOR of P3 and A. State (1, 1, 1, 1, 1, 0). Leftover group after isolating P3 would be {P1, P2, P4, A, E3}, so r = 5. Full partition scan; reported value = PyPhi's choice.

(3) k = 4 platforms, m = 2 XOR listeners on P2 and P4 (no listeners on P1 or P3). Nodes (P1, P2, P3, P4, A, E2, E4). E2 is the XOR of P2 and A; E4 is the XOR of P4 and A. State (1, 1, 1, 1, 1, 0, 0). Leftover group after isolating P2 and P4 would be {P1, P3, A, E2, E4}, so r = 5. Full partition scan; reported value = PyPhi's choice.

Controls: m = 2 AND-rule listeners, all-ones whole φ 2.0; the already-published k = 3, one-XOR-listener-on-P1 leftover-unit system, whole φ = log2(16/15) (to 1e-9), with P1 a singleton and P2, P3 not singletons. Stop as written if either fails. The published k = 3 system is a reproduction, not a new test.

## Predictions

- H1: system (1) has whole φ = log2(16/15) (to 1e-9), and the chosen cut has P2 as a singleton part and does not have P1 or P3 as a singleton part.
- H2: system (2) has whole φ = log2(32/31) (to 1e-9), and the chosen cut has P3 as a singleton part and does not have P1, P2, or P4 as a singleton part.
- H3: system (3) has whole φ = 2 × log2(32/31) (to 1e-9), and the chosen cut has P2 and P4 as singleton parts and does not have P1 or P3 as a singleton part.
