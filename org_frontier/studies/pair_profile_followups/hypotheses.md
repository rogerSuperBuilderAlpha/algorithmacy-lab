# Hypotheses: pair_profile_followups (two follow-ups to pair_profile_reduction, PR #1430)

Pre-registered 13 December 2026, before any study script exists. Branch `study/dec13-pair-profile-followups`.

Same systems as `pair_profile_reduction`: person A (0), intermediary M (1), person B (2). A' = fA(M), B' = fB(M),
fA, fB in {always 0, always 1, copy, negate}; M' = fM(A, B), any of 16 two-input rules (bit index a | (b << 1)).
Network id n = fA + 4*fB + 16*fM. Φ is `new_big_phi.sia(...).phi`, PyPhi 1.2.1.dev1470+gb78d0e342, threshold 1e-6.
In #1430, the XOR/XNOR networks (fM = 6, 9) with non-constant people gave triad Φ = 0.5 with every pair at 0
(16 cells), and the 8 one-pattern rules (fM in {1, 2, 4, 7, 8, 11, 13, 14}) gave 8 cells where triad Φ = 2.0 ties
the pairs AM = MB = 2.0 ("the 8 tie cells", identified from #1430's results/cells.csv).

## Part R: the left-out node held at random instead of fixed (deterministic)

For each pair, build a stand-alone 2-node network in which the left-out node is replaced by a fair coin: each
pair node's probability of turning on is its rule averaged over the left-out node's two values. Pair Φ is the Φ of
that 2-node network at the pair's part of the current state. Cells: the 320 reachable cells of #1430 (triad Φ taken
from that run, recomputed here). Pair states PyPhi rejects as unreachable in the 2-node network count as Φ = 0
(reported).

- **RC (control).** In every network where fM ignores B (fM in {0, 5, 10, 15}), the random-B pair AM equals the
  held-B pair AM (from #1430's method, recomputed) in every reachable cell, to 1e-6.
- **R1 (gap persists).** In all 16 XOR/XNOR cells, all three random-background pairs have Φ = 0.
- **R2 (ties split downward).** In all 8 tie cells, the best random-background pair is strictly below 2.0, so the
  triad is strictly above its best pair.
- **R3.** Random-background Φ_AB = 0 in all 320 cells.
- **R4.** The random-background pair profile still does not fix triad Φ: some profile is shared by cells whose triad
  Φ differs by more than 1e-6.

## Part N: noise

Each node's next state is flipped with probability e: P(on) = e + (1 - 2e) f. Pairs are PyPhi subsystems with the
left-out node held at its current state (as in #1430). Main run: e = 0.10, all 256 networks x 8 states. Sweep:
e in {0.05, 0.20} on the 16 networks that hold either an XOR/XNOR cell or a tie cell in #1430.

- **NC (control).** copy/AND/copy (n = 138) at state (1, 1, 1): triad Φ = 1.533412 at e = 0.05, 1.155438 at e = 0.10,
  0.610634 at e = 0.20 (published in q123_reproducibility / multivalued_iit4_port), to 1e-6.
- **N1 (gap survives).** At e = 0.10, in all 8 XOR/XNOR networks with non-constant people, triad Φ > best pair Φ
  in all 8 states (64 cells).
- **N2 (ties split upward).** At e = 0.10, in all 8 tie cells (same network and state), triad Φ > best pair Φ.
- **N3.** At e = 0.10, Φ_AB = 0 in all 2,048 cells.
- **N4.** At e = 0.10, triad Φ > 0 only in networks whose fM reads both people and whose fA and fB are non-constant.
- **N5.** At e = 0.10, the pair profile (rounded to 6 decimals) does not fix triad Φ: some profile is shared by
  cells whose triad Φ differs by more than 1e-6.
- **N6 (gap across noise).** N1 holds at e = 0.05 and e = 0.20 as well (64 cells each).

Each hypothesis is reported SUPPORTED or REFUTED from `score.py` on the full runs, as written here; nothing will be
changed after the runs. If RC or NC fails, that part stops and only its control is reported. Also reported (not
tests): the triad/best-pair ratio range in the XOR and tie cells, and whether any pair beats the triad.
