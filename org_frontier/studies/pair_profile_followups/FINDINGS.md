# Findings: two follow-ups to "do a triad's pairs fix its Φ?"

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (`d9466da7`, branch `study/dec13-pair-profile-followups`) before
`study.py` existed. PyPhi 1.2.1.dev1470+gb78d0e342, `new_big_phi.sia`, threshold 1e-6. Each run was done once
(`study.py`, `results/part_*.csv`) and scored by `score.py` (`results/score_output.txt`). Every number below is from
those files. The runs used `/workspace/weights-venv`; the same PyPhi commit is installed in `/workspace/ties2-venv`, and
networks 138 and 106 were re-run there (both parts) and matched the CSVs. Verdicts are as written in hypotheses.md,
unchanged after the runs.

## Setup

Same systems as [pair_profile_reduction](../pair_profile_reduction/FINDINGS.md) (PR #1430): person A, intermediary M, person B;
A' = fA(M), B' = fB(M), M' = fM(A, B); 256 networks x 8 states = 2,048 cells.

- **Part R (random background).** Each pair is a stand-alone 2-node network in which the left-out person is a fair coin.
- **Part N (noise).** Every node flips its next state with probability e. Pairs hold the left-out node at its current state, as in #1430.

## Which cells count as "reachable"

PyPhi accepts the triad state in **840** of the 2,048 cells (this equals the number of distinct states the 256 networks can move to, counted
separately from PyPhi). In 520 of those, PyPhi rejects at least one pair as unreachable even though the triad state is reachable (a pair
subsystem with the third node held fixed can lack a cause the triad has): AM rejected 168 times, MB 168, AB 360. #1430 put the triad and all
three pairs inside one `try`, so it dropped those 520 cells and its "320 reachable cells" means "cells where the triad **and** all three pairs
were accepted". This study keeps the 320 as the test set (as pre-registered) and reports the other 520 as descriptive (D4-D6).

## Controls

- **RC PASS.** In the 64 cells (of the 320) where fM ignores B, the random-B pair AM equals the held-B pair AM in all 64 (difference <= 1e-6).
- **NC PASS.** copy/AND/copy (n = 138) at state 111: triad Φ = 1.533412 (e = 0.05), 1.155438 (e = 0.10), 0.610634 (e = 0.20).

## Part R: left-out person held at random

- **R1 SUPPORTED.** All 16 XOR/XNOR cells (people non-constant): all three random-background pairs are 0.
- **R2 SUPPORTED.** All 8 tie cells: the best random-background pair is 1.000000 (AM and MB), the triad is 2.000000, so the triad is strictly above.
- **R3 SUPPORTED.** Random-background Φ_AB = 0 in all 320 cells.
- **R4 SUPPORTED.** One random-background profile (all three pairs 0) holds 168 cells with triad Φ values 0.0 and 0.5.

Descriptive: 9 distinct random-background profiles; distinct pair values 0.0, 0.276692, 1.0, 2.0. A random-background pair is above the triad in 144 of 320 cells. Triad Φ > 0 in 24 cells; a random-background pair is > 0 in 152 cells. No random-background pair was rejected by PyPhi (0 of 320 cells).

## Part N: noise

At e = 0.10 PyPhi rejected no pair or triad state (0 of 2,048 cells).

- **N1 REFUTED.** 64 XOR/XNOR cells (8 networks x 8 states): the triad beats its best pair in only 32. In every one of the 8 networks, 4 states give triad Φ = **+0.376945** (all pairs 0) and 4 give **-0.331635** (all pairs 0).
- **N2 SUPPORTED.** All 8 tie cells: triad Φ = 1.155438 against best pair 0.655332 (ratio 1.763).
- **N3 SUPPORTED.** Φ_AB = 0 in all 2,048 cells.
- **N4 SUPPORTED.** 48 cells have triad Φ > 0, none outside the predicted rules: 32 XOR/XNOR cells (+0.376945) and 16 one-pattern-rule cells (1.155438, pairs AM = MB = 0.655332), which are the 8 tie cells plus 8 more in the same networks that were unreachable without noise.
- **N5 SUPPORTED.** 9 pair profiles are shared by cells with different triad Φ. The all-zero profile holds 1,344 cells with 6 distinct triad values.
- **N6 REFUTED.** At e = 0.05 and e = 0.20 the XOR/XNOR triad beats its best pair in 32 of 64 cells each.

Across noise (XOR/XNOR cells, all pairs 0 in every state):

| e | triad Φ in the 32 positive states | triad Φ in the 32 negative states | tie cells: triad / best pair | cells with triad Φ < 0 (all rows) |
|---|---|---|---|---|
| 0.05 | +0.438635 | -0.569033 | 1.533412 / 0.825703 (1.857) | 56 of 128 |
| 0.10 | +0.376945 | -0.331635 | 1.155438 / 0.655332 (1.763) | 166 of 2,048 |
| 0.20 | +0.255274 | -0.128771 | 0.610634 / 0.365018 (1.673) | 51 of 128 |

**Negative Φ.** PyPhi returned negative triad Φ in these noisy runs (minimum -1.034606 at e = 0.05, -0.552724 at e = 0.10, -0.203374 at e = 0.20). The study reports the values as returned and applies the pre-registered rule to them unchanged. The reason for the sign was not investigated here, so the N1/N6 refutation says the either-or gap does not hold in every state under noise; it does not say what the negative values mean. In the 32 positive states per noise level the gap holds (triad above best pair in 32 of 32, all pairs 0).

## Correction to #1430 (descriptive D4-D6, from part_R.csv)

- 840 cells have a reachable triad state; 320 of them have all three pairs accepted.
- Triad Φ > 0 in **48** of the 840, not 24: 32 at 0.5 and 16 at 2.0. The extra 24 are in the 520 cells where a pair was rejected (16 at 0.5, 8 at 2.0).
- The conclusion does not change. In all 32 XOR/XNOR cells every accepted pair is 0; in all 16 one-pattern cells the accepted pairs AM and MB are 2.0 (AB is 0 where accepted). Φ_AB is nonzero in none of the cells where it was accepted.

## Reading

Making the third person a coin flip does not rescue the pairs. The either-or rules still score 0 in every pair, so the triad's 0.5 is still invisible to them, and the AND/OR-like ties break the other way: the pair is 1.0 against the triad's 2.0. Adding noise leaves the pairs at 0 for the either-or rules, but the triad's own Φ goes both up (+0.376945) and down (-0.331635) by state at e = 0.10, so "the triad is above its pairs" holds in half the states. For AND/OR-like rules the triad exceeds its best pair at every noise level tested.

## Not tested

The cause of the negative Φ values; marginalising the left-out person in the noisy case; noise on only some nodes; four parties; why exactly 0.5 (deterministic) and 0.376945 (e = 0.10); IIT 3.0.
