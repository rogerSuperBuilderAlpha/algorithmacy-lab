# Which cut makes the parity hub's repair? Reading min(a, F) as two named cuts

Fixed before this study's computation.

## Gap

`hub_placements` found that a parity hub with m = n − 1 people, each person's copy of the hub flipped with rate q,
has effect φ = min(a, F(m, q)) with a = (1 − q)^m and F(m, q) = m · a · (1 + log2(1 − q)). The formula was fitted after
32 cells failed the first guess and tested on 20 new cells. `hub_placements/BACKLOG.md` item 1 asks why: which cut is
the minimum on each side of q* = 1 − 2^(1/m − 1)? This study reads the cut PyPhi chose and tests whether the two
branches are the values of two specific, named cuts.

## What was looked at before this file (disclosed)

I ran the whole-system analysis once for four cells (parity hub, people noise): n = 3 at q = 0.28 and 0.31, n = 4 at q = 0.34 and 0.39,
all at state all-ones, and printed the effect φ, the minimum effect partition's cut matrix, the set-partition label and the specified
effect state. Observations: every one of the four partitions is the complete partition (n parts). Below q* the cut matrix has
row 0 (the hub) all zero and every person's row all ones off the diagonal, e.g. n = 3: [[0,0,0],[1,0,1],[1,1,0]]. Above q* the hub's row
is [0,1,…,1], each person's entry for the hub is 0 and each person's entries for other people are 1,
e.g. n = 3: [[0,1,1],[0,0,1],[0,1,0]]. Effect φ in these four cells: 0.5184 (= a), 0.442457 (= F), 0.287496 (= a), 0.19535 (= F).
Nothing else was inspected. I read the matrix as: row i, column j is 1 when the connection from node i to node j is cut.
Convention is PyPhi's `cut_matrix`; the reading of rows as "source" is mine and is tested by H1 and H2 through behaviour, not assumed.

## Named cuts

- **Cut P ("people's outputs cut")**: row 0 all zero; every person's row all ones except the diagonal.
- **Cut H ("hub's outputs cut")**: row 0 = [0,1,…,1]; for each person i, entry (i, 0) = 0, entry (i, i) = 0, and entry (i, j) = 1
  for every other person j.
Both are complete partitions (n parts) with the same set-partition label.

## Setup

Parity hub of n nodes (hub = node 0, parity of the m = n − 1 people; people copy the hub), people-side noise q on each person's copy,
state all-ones, whole system, PyPhi pin `b78d0e342`, `new_big_phi.sia`, and `new_big_phi.integration_value` for the effect direction,
with the specified effect state taken from the sia, to value each named cut separately. Tolerance 1e-6.

## Predictions

- **H1 (which cut PyPhi picks, 16 cells).** n = 3, 4, 5, 6 at q = q* − 0.06, q* − 0.01, q* + 0.01, q* + 0.06 (with q*
  rounded to 6 digits). The minimum effect partition's cut matrix is exactly Cut P at the two lower rates and exactly Cut H at the two
  upper rates. 16 of 16.
- **H2 (what each named cut is worth, same 16 cells).** The effect value of Cut P equals a = (1 − q)^m and the effect value of Cut H
  equals F(m, q), in every cell and on both sides of q*. 32 values, 32 of 32. So the repair is "the smaller of two cuts' values".
- **H3 (equal weighting).** In all 16 cells Cut P and Cut H have the same normalization factor, so PyPhi's choice by normalised φ is
  the choice by raw φ. 16 of 16.
- **H4 (new, n = 7).** At n = 7: H1's cut pattern and H2's two values hold. 2 cells, 2 of 2 on
  the cut pattern, 4 of 4 on values.
- **H5 (the cause side and the system follow).** In the 18 cells (H1 + H4), the cause partition and the system partition have
  the same cut matrix as the effect partition. 18 of 18.
- **H6 (at the crossing).** At n = 3 and q = q*(2) (the exact crossing, 0.292893 for m = 2 so n = 3), effect φ equals both a and F to 1e-6 and the
  chosen cut is Cut P or Cut H (either). 1 cell.

## What would count as refutation

A hypothesis with even one miss is reported as refuted with the number that held and a list of misses.

## Exploration disclosed

Only the four cells above were inspected, once. Nothing in this study was run before this file was committed. In H6, m = 2 means n = 3.

## Correction before any run (second commit)

H4 above wrote "q* = 0.43" for n = 7. The correct value is q*(m = 6) = 1 − 2^(1/6 − 1) = 0.438769. H4's two cells are q = 0.428769 and 0.448769
(q* − 0.01 and q* + 0.01), with H4's predictions unchanged. For H1, q* for n = 3, 4, 5, 6 is 0.370039 (m=3 gives n=4)...
stated exactly: n = 3 uses m = 2, q* = 0.292893; n = 4 uses m = 3, q* = 0.370039; n = 5 uses m = 4, q* = 0.405396; n = 6 uses m = 5, q* = 0.425651.

Second arithmetic fix, also before any run: the first correction's 0.438788 was a typing error; the value is 0.438769, so H4's cells are 0.428769 and 0.448769. The code computes q* from the formula.
