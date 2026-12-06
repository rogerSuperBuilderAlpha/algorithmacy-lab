# Do two kinds of noise compose in a parity hub? A product formula, tested

Fixed before this study's computation.

## Gap

`hub_noise_laws`: a parity hub (hub plus m = n − 1 people, state all-ones) with noise p flipping the hub's output has effect φ = g(p) and cause = system φ = 2^(2−n) · g(p), where g(x) = (1 − x)(1 + log2(1 − x)).
`hub_placements`: with noise q flipping each person's copy of the hub, effect φ = min(a, F(m, q)), cause = system φ = 2^(2−n) · min(a, F(m, q)) / (a + q^m), a = (1 − q)^m, F(m, q) = m · a · (1 + log2(1 − q)).
`hub_placements/BACKLOG.md` item 5 asks whether the formulas compose when both noises act at once. (Reading noise on the hub equals commit noise at p_eff, so commit noise stands for both.)

## The guess (a product, written before any combined cell was run)

Let h(n, q) = min(a, F(m, q)) / (a + q^m) · 2^(2−n) be the people-noise system φ, and e(m, q) = min(a, F(m, q)) the people-noise effect φ.

- Effect φ with both noises: g(p) · e(m, q).
- Cause φ and system φ with both noises: g(p) · h(n, q).

Both reduce to the known formulas at q = 0 and at p = 0 (at q = 0, a = 1 and e = 1; the 1/(a + q^m) factor is 1). Whether they hold between is the test. I have not run or inspected any cell with both noises.

## Setup

Parity hub, n = 3..6 nodes, whole system, all-ones state, PyPhi pin `b78d0e342`, `new_big_phi.sia`. The hub's output column is first given people-side noise (each person's column flips with probability q), then the hub's column is flipped with probability p (commit noise). Tolerance 1e-6 for φ.
Grid G: n = 3, 4, 5; p in {0.05, 0.10, 0.20}; q in {0.05, 0.10, 0.20, 0.30, 0.45}: 45 cells. Extra n = 6 cells: (p, q) = (0.10, 0.10), (0.10, 0.30): 2 cells.
Crossing cells X: n = 3 at q = 0.262893 and 0.322893, n = 4 at q = 0.340039 and 0.400039, each with p = 0.10 and p = 0.20: 8 cells (q* is 0.292893 for n = 3 and 0.370039 for n = 4 and is ± 0.03).

## Predictions

- **H1 (effect product, 47 cells).** Effect φ = g(p) · e(m, q) in the 45 grid cells and the 2 n = 6 cells. 47 of 47.
- **H2 (cause and system product, same 47 cells).** Cause φ = system φ = g(p) · h(n, q). 47 of 47.
- **H3 (the crossing does not move, 8 cells X).** Commit noise does not change which cut is chosen on either side of the people-noise crossing: the minimum effect cut matrix is Cut P (people's outgoing links cut, hub's kept) at the lower q and Cut H (hub's outgoing links cut, people's links to the hub kept) at the upper q, as found in `which_cut_wins`. 8 of 8.
- **H4 (two noises hurt more than either, 47 cells).** System φ with both noises is strictly smaller than with commit noise alone (2^(2−n) g(p)) and strictly smaller than with people noise alone (h(n, q)), in every cell. 47 of 47.
- **H5 (the product is exact on the effect side only at the all-or-nothing extremes, a weaker claim for sanity).** In the cells where H1 fails, if any, I make no prediction about the sign of the error; the misses will be listed with their ratio (observed/predicted).

## What would count as refutation

A hypothesis with even one miss is reported as refuted with the number that held and the misses. If H1 or H2 fails I will report that as the result; a repair found afterwards is post-hoc and will be labelled so.

## Exploration disclosed

Nothing was run for this study before this file was committed. The one-person reading of `which_cut_wins` (Cut P and Cut H) was merged work from earlier today.
