# set_flips — when a voter set moves the hub's reading toward σ although every single voter pushes the other way

**Pre-registration.** Committed before any study code on this branch and before any PyPhi evaluation of the grid below. Branch `study/dec13-set-flips`, base `contrib`. Follows #1530 (`theta_bracket`, BACKLOG item "voter sets that flip when no single voter does").

## What I did before registering (disclosure)

- Model, notation and formulas are those of #1517, #1520, #1524, #1526 and #1530: hub S (node 0) reads n voters through table t with input noise η, voters copy S with flip probability q, S's output is flipped with probability p, state 0…0. σ = 1 iff P1 > θ (#1526). Here I do not change σ or θ; I study the sign of Φ.
- The derivation below is by algebra. I checked it numerically on the 278 points of the grid below with plain decimals (exact equality at every set at every point); H2 registers that check in the study code. I did not run PyPhi, and I did not look at any PyPhi result of any study through it. Nothing was developed on PyPhi output.
- Fresh tables: all 13 tables are new. No table, up to voter relabelling, is a table of #1512, #1517, #1520, #1524, #1526 or #1530. They all have f < ½ and no dummy input. All are n = 4: there are only 7 unused n = 3 classes with f < ½ and no dummy, and none has a point where a voter set flips and no single voter does, so I did not use n = 3. The (p, q) cells and η values are new.
- Tables were chosen by a scratch script (seed 20261240, not committed) from all unused classes, by formulas only (T, σ and the gains G_K below at each grid point):
  - **A (7 tables)**: at least 3 of the 18 grid points have a voter set that moves the reading toward σ while no single voter does ("set-only").
  - **B (2 tables)**: single voters move the reading toward σ at some points, and no set-only point.
  - **C (2 tables)**: no voter set moves the reading toward σ at any grid point (Φ > 0 everywhere).
  - **D (2 tables)**: from the formulas, the only tables among the unused classes where no interaction term points toward σ (see Theorem A) at some points: 1111000000000001 and 1111000100000001, 3 grid points each. No other unused class has such a point.
- **Boundary points.** For each A table and (p, q) cell where it exists I looked for an η at which the gain of a voter pair {j, k}, G_jk = s (T_jk(0) − T(0)), crosses 0, with σ constant nearby (|P1 − θ| > 0.01) and every single voter pushing away from σ at that η. I solved G_jk = +2e-4, +5e-5, −5e-5, −2e-4 for η by bisection, η rounded to 9 decimals, and checked |G_jk − target| < 2e-8, σ unchanged and all single voters still away. This uses the table, p, q and η only. It gave 44 boundary points (kind = pair : target); the other 234 are a regular grid.
- **What the prediction table shows before any run (so it is not a surprise later):** in the 278 points, a set moves the reading toward σ at 179 points (negative Φ), and at 56 of them it is set-only; 34 of those have a flipping pair, 35 a flipping triple, 22 have no flipping pair. The interaction screen (Theorem A) applies at only 6 points (the D tables), because nearly every table has some interaction term pointing toward σ at the grid η.
- PyPhi pinned at `b78d0e342`, `/workspace/obgs-venv/bin/python`; `graphillion` there is a one-file import stub (system φ does not use it).

## The inequalities

Notation. s = +1 if σ = 1 and −1 if σ = 0. T_K(0) is T at 0…0 with the voters in K averaged over their two values (K "cut", the others read 0). G_K = s (T_K(0) − T(0)). From #1524/#1530: Φ < 0 iff G_K > 0 for some voter set K, and the single-class effect value φ_e(K, ∅) is negative iff G_K > 0.

Let u = ½ − η, w(1) = η, w(0) = 1 − η, and for a voter set S

Δ_S = Σ_y t(y) · Π_{i∉S} w(y_i) · Π_{i∈S} (2 y_i − 1).

(Δ_j is the push of voter j; Δ_S is the mixed difference of the table over S, averaged over the other voters read through noise η.) Then

**G_K = s (1 − 2p) Σ_{∅≠S⊆K} u^|S| Δ_S**   (expansion; H2).

- Singles: G_j = s (1 − 2p) u Δ_j. Write a_j = −s Δ_j ≥ 0 when voter j pushes away from σ.
- **Pair inequality (the shortest test).** If a_j ≥ 0 and a_k ≥ 0, the pair {j, k} moves the reading toward σ iff **u · s Δ_jk > a_j + a_k**, that is s [ (½ − η) Δ_jk + Δ_j + Δ_k ] > 0. Only the table and η enter; p and q do not (for p < ½).
- General set: G_K > 0 iff Σ_{∅≠S⊆K} (½ − η)^|S| s Δ_S > 0. A set-only table point is one where this holds for some K with |K| ≥ 2 while s Δ_j ≤ 0 for every j.
- **Theorem A (screen).** If s Δ_S ≤ 0 for every S with |S| ≥ 2, then G_K ≤ 0 whenever every single G_j ≤ 0, so the single-voter rule is exact: Φ < 0 iff some single voter pushes toward σ. Contrapositive: a set-only point needs an interaction s Δ_S > 0 with |S| ≥ 2.
- Pair inequalities miss sets of three: at some set-only points only a triple (or a larger set) flips (22 of the 56 predicted set-only points).

## Grid

13 tables (name R<n>_<table bits, x = 0 first>), (p, q) cells (0.05, 0.3), (0.2, 0.12), (0.33, 0.36), η in {0.03, 0.1, 0.18, 0.26, 0.34, 0.42}: 18 regular points per table (234), plus 44 boundary points; 278 points.

| group | tables (ones in the table) |
|---|---|
| A (7) | R4_1000011100010000 (5), R4_0101011001100000 (6), R4_1001011101010000 (7), R4_1001000101100001 (6), R4_0100011101110000 (7), R4_0111100111000000 (7), R4_1001011100011000 (7) |
| B (2) | R4_0011011101010000 (7), R4_0010100101000000 (4) |
| C (2) | R4_0000011100110100 (6), R4_0001010110010101 (7) |
| D (2) | R4_1111000000000001 (5), R4_1111000100000001 (6) |

## Hypotheses

Tolerances: agreement of two numbers means |a − b| ≤ 1e-9 + 1e-6 |b|; a class value is negative if below −1e-9; Φ (all cuts) is m_tie, the smallest φ/E among cuts (ties within relative 1e-9 broken by the larger φ), and negative if m_tie < −1e-9, positive if m_tie > 1e-9. Every hypothesis is scored over all points where it applies; one failure refutes it. "Class" = (K, ∅), K a non-empty voter set cut from the hub, as stored by PyPhi in the SET_UNI/BI partition list.

- **H1.** The prediction table below equals what `--table` prints from the table, p, q, η alone, at all 278 points (the Φ_sa column to 2e-6 relative, every other column exactly).
- **H2.** The expansion is exact: G_K computed from T equals s (1 − 2p) Σ u^|S| Δ_S for every non-empty K at every point (decimal arithmetic, difference ≤ 1e-40).
- **H3.** For every class (K, ∅), every K, at every point: PyPhi's effect value φ_e(K, ∅) is negative (below −1e-9) iff G_K > 1e-9; and when G_K ≤ 1e-9, φ_e(K, ∅) is not below −1e-8.
- **H4.** (Theorem A.) At the points with no interaction toward σ (6 points, D tables), Φ is negative iff some single voter pushes toward σ, and also iff some single class (j, ∅) has negative φ_e.
- **H5.** At every set-only point, Φ is negative, no single class (j, ∅) is negative, and some class (K, ∅) with |K| ≥ 2 is negative.
- **H6.** The pair inequality is exact: at every point and every pair {j, k} with a_j ≥ 0, a_k ≥ 0 (1 − 2p > 0), the class ({j, k}, ∅) has negative φ_e iff u s Δ_jk > a_j + a_k.
- **H7.** At each negative point the winning cut class of #1524 (K* = argmin over K of log2(P_σ/P_σ^K)/(|K|(n + 1 − |K|)), predicted from the table) is among the cuts that attain m_tie, and its predicted φ equals m_tie.
- **H8.** The effect state is σ followed by zeros, and the cause part φ_c of every partition is ≥ −1e-12.
- **H9.** Φ is negative iff some voter set has G_K > 0; and the single-voter rule ("some single voter pushes toward σ") is wrong exactly at the set-only points.
- **H10.** H3 and H9 also hold at the 44 boundary points, where |G_jk| is 5e-5 or 2e-4 (T units) on either side of 0.

Not tested: the `sia` early stop (reported next to the true minimum, not studied), reliability ε vectors, dummy tables, six voters, κ and the fifth-voter threshold.

## Prediction table

Columns: σ; singles toward σ ("+" if voter j's push points toward σ, one character per voter); some interaction toward σ (is s Δ_S > 0 for some |S| ≥ 2); voter sets that move the reading toward σ (G_K > 0, as voter indices); set-only; sign of Φ from voter sets; the negative winner (#1524 rule, negative points only); Φ_sa (the sign-aware winner of #1520 by the formulas); its sign.

| rule | p | q | eta | kind | sigma | singles toward sigma | some interaction toward sigma | voter sets that move the reading toward sigma | set-only | sign (voter sets) | negative winner | Phi_sa | sign |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R4_1000011100010000 | 0.05 | 0.3 | 0.03 | grid | 1 | ---- | yes | - | no | pos | - | 2.332319e-03 | + |
| R4_1000011100010000 | 0.05 | 0.3 | 0.1 | grid | 1 | ---- | yes | - | no | pos | - | 5.573371e-03 | + |
| R4_1000011100010000 | 0.05 | 0.3 | 0.18 | grid | 1 | ---- | yes | - | no | pos | - | 6.269280e-03 | + |
| R4_1000011100010000 | 0.05 | 0.3 | 0.26 | grid | 1 | ---- | yes | 012 | yes | neg | K{0,1,2}M{} | -8.039850e-04 | - |
| R4_1000011100010000 | 0.05 | 0.3 | 0.34 | grid | 0 | ++-+ | yes | 0 1 3 01 03 13 23 013 023 123 0123 | no | neg | K{3}M{} | -1.924879e-02 | - |
| R4_1000011100010000 | 0.05 | 0.3 | 0.42 | grid | 0 | ---+ | yes | 3 03 13 23 013 023 123 0123 | no | neg | K{3}M{} | -9.083802e-03 | - |
| R4_1000011100010000 | 0.2 | 0.12 | 0.03 | grid | 1 | ---- | yes | - | no | pos | - | 1.750873e-03 | + |
| R4_1000011100010000 | 0.2 | 0.12 | 0.1 | grid | 1 | ---- | yes | - | no | pos | - | 4.171494e-03 | + |
| R4_1000011100010000 | 0.2 | 0.12 | 0.18 | grid | 1 | ---- | yes | - | no | pos | - | 4.687040e-03 | + |
| R4_1000011100010000 | 0.2 | 0.12 | 0.26 | grid | 1 | ---- | yes | 012 | yes | neg | K{0,1,2}M{} | -1.340172e-03 | - |
| R4_1000011100010000 | 0.2 | 0.12 | 0.34 | grid | 0 | ++-+ | yes | 0 1 3 01 03 13 23 013 023 123 0123 | no | neg | K{3}M{} | -3.243557e-02 | - |
| R4_1000011100010000 | 0.2 | 0.12 | 0.42 | grid | 0 | ---+ | yes | 3 03 13 23 013 023 123 0123 | no | neg | K{3}M{} | -1.520689e-02 | - |
| R4_1000011100010000 | 0.33 | 0.36 | 0.03 | grid | 1 | ---- | yes | - | no | pos | - | 9.778312e-04 | + |
| R4_1000011100010000 | 0.33 | 0.36 | 0.1 | grid | 1 | ---- | yes | - | no | pos | - | 2.321462e-03 | + |
| R4_1000011100010000 | 0.33 | 0.36 | 0.18 | grid | 1 | ---- | yes | - | no | pos | - | 2.605280e-03 | + |
| R4_1000011100010000 | 0.33 | 0.36 | 0.26 | grid | 1 | ---- | yes | 012 | yes | neg | K{0,1,2}M{} | -2.126340e-04 | - |
| R4_1000011100010000 | 0.33 | 0.36 | 0.34 | grid | 0 | ++-+ | yes | 0 1 3 01 03 13 23 013 023 123 0123 | no | neg | K{3}M{} | -5.205222e-03 | - |
| R4_1000011100010000 | 0.33 | 0.36 | 0.42 | grid | 0 | ---+ | yes | 3 03 13 23 013 023 123 0123 | no | neg | K{3}M{} | -2.424155e-03 | - |
| R4_0101011001100000 | 0.05 | 0.3 | 0.03 | grid | 0 | ---- | yes | - | no | pos | - | 1.558117e-03 | + |
| R4_0101011001100000 | 0.05 | 0.3 | 0.1 | grid | 0 | ---- | yes | - | no | pos | - | 4.992272e-04 | + |
| R4_0101011001100000 | 0.05 | 0.3 | 0.18 | grid | 0 | ---- | yes | 23 | yes | neg | K{2,3}M{} | -4.811466e-03 | - |
| R4_0101011001100000 | 0.05 | 0.3 | 0.26 | grid | 0 | --++ | yes | 2 3 23 | no | neg | K{2,3}M{} | -1.008619e-02 | - |
| R4_0101011001100000 | 0.05 | 0.3 | 0.34 | grid | 0 | --++ | yes | 2 3 23 123 | no | neg | K{2,3}M{} | -1.216664e-02 | - |
| R4_0101011001100000 | 0.05 | 0.3 | 0.42 | grid | 0 | --++ | yes | 2 3 12 13 23 023 123 0123 | no | neg | K{2,3}M{} | -9.166711e-03 | - |
| R4_0101011001100000 | 0.2 | 0.12 | 0.03 | grid | 0 | ---- | yes | - | no | pos | - | 2.482708e-03 | + |
| R4_0101011001100000 | 0.2 | 0.12 | 0.1 | grid | 0 | ---- | yes | - | no | pos | - | 8.311156e-04 | + |
| R4_0101011001100000 | 0.2 | 0.12 | 0.18 | grid | 0 | ---- | yes | 23 | yes | neg | K{2,3}M{} | -8.029657e-03 | - |
| R4_0101011001100000 | 0.2 | 0.12 | 0.26 | grid | 0 | --++ | yes | 2 3 23 | no | neg | K{2,3}M{} | -1.688874e-02 | - |
| R4_0101011001100000 | 0.2 | 0.12 | 0.34 | grid | 0 | --++ | yes | 2 3 23 123 | no | neg | K{2,3}M{} | -2.041581e-02 | - |
| R4_0101011001100000 | 0.2 | 0.12 | 0.42 | grid | 0 | --++ | yes | 2 3 12 13 23 023 123 0123 | no | neg | K{2,3}M{} | -1.535961e-02 | - |
| R4_0101011001100000 | 0.33 | 0.36 | 0.03 | grid | 0 | ---- | yes | - | no | pos | - | 4.108314e-04 | + |
| R4_0101011001100000 | 0.33 | 0.36 | 0.1 | grid | 0 | ---- | yes | - | no | pos | - | 1.317287e-04 | + |
| R4_0101011001100000 | 0.33 | 0.36 | 0.18 | grid | 0 | ---- | yes | 23 | yes | neg | K{2,3}M{} | -1.276117e-03 | - |
| R4_0101011001100000 | 0.33 | 0.36 | 0.26 | grid | 0 | --++ | yes | 2 3 23 | no | neg | K{2,3}M{} | -2.693205e-03 | - |
| R4_0101011001100000 | 0.33 | 0.36 | 0.34 | grid | 0 | --++ | yes | 2 3 23 123 | no | neg | K{2,3}M{} | -3.261916e-03 | - |
| R4_0101011001100000 | 0.33 | 0.36 | 0.42 | grid | 0 | --++ | yes | 2 3 12 13 23 023 123 0123 | no | neg | K{2,3}M{} | -2.450062e-03 | - |
| R4_1001011101010000 | 0.05 | 0.3 | 0.03 | grid | 1 | ---- | yes | - | no | pos | - | 1.827403e-03 | + |
| R4_1001011101010000 | 0.05 | 0.3 | 0.1 | grid | 1 | ---- | yes | - | no | pos | - | 4.181039e-03 | + |
| R4_1001011101010000 | 0.05 | 0.3 | 0.18 | grid | 1 | ---- | yes | 012 | yes | neg | K{0,1,2}M{} | -2.683908e-03 | - |
| R4_1001011101010000 | 0.05 | 0.3 | 0.26 | grid | 1 | +--- | yes | 0 01 02 012 | no | neg | K{0,1,2}M{} | -1.590328e-02 | - |
| R4_1001011101010000 | 0.05 | 0.3 | 0.34 | grid | 0 | --++ | yes | 2 3 13 23 023 123 0123 | no | neg | K{3}M{} | -1.584847e-02 | - |
| R4_1001011101010000 | 0.05 | 0.3 | 0.42 | grid | 0 | --++ | yes | 2 3 13 23 023 123 | no | neg | K{3}M{} | -8.120255e-03 | - |
| R4_1001011101010000 | 0.2 | 0.12 | 0.03 | grid | 1 | ---- | yes | - | no | pos | - | 1.301170e-03 | + |
| R4_1001011101010000 | 0.2 | 0.12 | 0.1 | grid | 1 | ---- | yes | - | no | pos | - | 2.971580e-03 | + |
| R4_1001011101010000 | 0.2 | 0.12 | 0.18 | grid | 1 | ---- | yes | 012 | yes | neg | K{0,1,2}M{} | -4.479051e-03 | - |
| R4_1001011101010000 | 0.2 | 0.12 | 0.26 | grid | 1 | +--- | yes | 0 01 02 012 | no | neg | K{0,1,2}M{} | -2.691537e-02 | - |
| R4_1001011101010000 | 0.2 | 0.12 | 0.34 | grid | 0 | --++ | yes | 2 3 13 23 023 123 0123 | no | neg | K{3}M{} | -2.672780e-02 | - |
| R4_1001011101010000 | 0.2 | 0.12 | 0.42 | grid | 0 | --++ | yes | 2 3 13 23 023 123 | no | neg | K{3}M{} | -1.360888e-02 | - |
| R4_1001011101010000 | 0.33 | 0.36 | 0.03 | grid | 1 | ---- | yes | - | no | pos | - | 6.902744e-04 | + |
| R4_1001011101010000 | 0.33 | 0.36 | 0.1 | grid | 1 | ---- | yes | - | no | pos | - | 1.572999e-03 | + |
| R4_1001011101010000 | 0.33 | 0.36 | 0.18 | grid | 1 | ---- | yes | 012 | yes | neg | K{0,1,2}M{} | -7.115285e-04 | - |
| R4_1001011101010000 | 0.33 | 0.36 | 0.26 | grid | 1 | +--- | yes | 0 01 02 012 | no | neg | K{0,1,2}M{} | -4.327234e-03 | - |
| R4_1001011101010000 | 0.33 | 0.36 | 0.34 | grid | 0 | --++ | yes | 2 3 13 23 023 123 0123 | no | neg | K{3}M{} | -4.288157e-03 | - |
| R4_1001011101010000 | 0.33 | 0.36 | 0.42 | grid | 0 | --++ | yes | 2 3 13 23 023 123 | no | neg | K{3}M{} | -2.170518e-03 | - |
| R4_1001000101100001 | 0.05 | 0.3 | 0.03 | grid | 1 | ---- | yes | - | no | pos | - | 1.606350e-03 | + |
| R4_1001000101100001 | 0.05 | 0.3 | 0.1 | grid | 1 | ---- | yes | - | no | pos | - | 3.322901e-03 | + |
| R4_1001000101100001 | 0.05 | 0.3 | 0.18 | grid | 1 | ---- | yes | - | no | pos | - | 3.061549e-03 | + |
| R4_1001000101100001 | 0.05 | 0.3 | 0.26 | grid | 1 | ---- | yes | 01 013 | yes | neg | K{0,1}M{} | -2.014429e-03 | - |
| R4_1001000101100001 | 0.05 | 0.3 | 0.34 | grid | 0 | --++ | yes | 2 3 02 12 23 012 023 123 0123 | no | neg | K{2}M{} | -1.909835e-02 | - |
| R4_1001000101100001 | 0.05 | 0.3 | 0.42 | grid | 0 | --++ | yes | 2 3 02 12 23 023 123 | no | neg | K{2}M{} | -7.972202e-03 | - |
| R4_1001000101100001 | 0.2 | 0.12 | 0.03 | grid | 1 | ---- | yes | - | no | pos | - | 1.177348e-03 | + |
| R4_1001000101100001 | 0.2 | 0.12 | 0.1 | grid | 1 | ---- | yes | - | no | pos | - | 2.431866e-03 | + |
| R4_1001000101100001 | 0.2 | 0.12 | 0.18 | grid | 1 | ---- | yes | - | no | pos | - | 2.240442e-03 | + |
| R4_1001000101100001 | 0.2 | 0.12 | 0.26 | grid | 1 | ---- | yes | 01 013 | yes | neg | K{0,1}M{} | -3.362432e-03 | - |
| R4_1001000101100001 | 0.2 | 0.12 | 0.34 | grid | 0 | --++ | yes | 2 3 02 12 23 012 023 123 0123 | no | neg | K{2}M{} | -3.221606e-02 | - |
| R4_1001000101100001 | 0.2 | 0.12 | 0.42 | grid | 0 | --++ | yes | 2 3 02 12 23 023 123 | no | neg | K{2}M{} | -1.334491e-02 | - |
| R4_1001000101100001 | 0.33 | 0.36 | 0.03 | grid | 1 | ---- | yes | - | no | pos | - | 6.420224e-04 | + |
| R4_1001000101100001 | 0.33 | 0.36 | 0.1 | grid | 1 | ---- | yes | - | no | pos | - | 1.323799e-03 | + |
| R4_1001000101100001 | 0.33 | 0.36 | 0.18 | grid | 1 | ---- | yes | - | no | pos | - | 1.219612e-03 | + |
| R4_1001000101100001 | 0.33 | 0.36 | 0.26 | grid | 1 | ---- | yes | 01 013 | yes | neg | K{0,1}M{} | -5.340849e-04 | - |
| R4_1001000101100001 | 0.33 | 0.36 | 0.34 | grid | 0 | --++ | yes | 2 3 02 12 23 012 023 123 0123 | no | neg | K{2}M{} | -5.173593e-03 | - |
| R4_1001000101100001 | 0.33 | 0.36 | 0.42 | grid | 0 | --++ | yes | 2 3 02 12 23 023 123 | no | neg | K{2}M{} | -2.126725e-03 | - |
| R4_0100011101110000 | 0.05 | 0.3 | 0.03 | grid | 0 | ---- | yes | - | no | pos | - | 1.877637e-03 | + |
| R4_0100011101110000 | 0.05 | 0.3 | 0.1 | grid | 0 | ---- | yes | - | no | pos | - | 3.260127e-03 | + |
| R4_0100011101110000 | 0.05 | 0.3 | 0.18 | grid | 0 | ---- | yes | - | no | pos | - | 1.483750e-03 | + |
| R4_0100011101110000 | 0.05 | 0.3 | 0.26 | grid | 0 | ---- | yes | 23 | yes | neg | K{2,3}M{} | -1.597667e-03 | - |
| R4_0100011101110000 | 0.05 | 0.3 | 0.34 | grid | 0 | ---- | yes | 23 | yes | neg | K{2,3}M{} | -3.939714e-03 | - |
| R4_0100011101110000 | 0.05 | 0.3 | 0.42 | grid | 0 | --++ | yes | 2 3 23 | no | neg | K{2,3}M{} | -3.876118e-03 | - |
| R4_0100011101110000 | 0.2 | 0.12 | 0.03 | grid | 0 | ---- | yes | - | no | pos | - | 3.124542e-03 | + |
| R4_0100011101110000 | 0.2 | 0.12 | 0.1 | grid | 0 | ---- | yes | - | no | pos | - | 5.421732e-03 | + |
| R4_0100011101110000 | 0.2 | 0.12 | 0.18 | grid | 0 | ---- | yes | - | no | pos | - | 2.468959e-03 | + |
| R4_0100011101110000 | 0.2 | 0.12 | 0.26 | grid | 0 | ---- | yes | 23 | yes | neg | K{2,3}M{} | -2.662631e-03 | - |
| R4_0100011101110000 | 0.2 | 0.12 | 0.34 | grid | 0 | ---- | yes | 23 | yes | neg | K{2,3}M{} | -6.576718e-03 | - |
| R4_0100011101110000 | 0.2 | 0.12 | 0.42 | grid | 0 | --++ | yes | 2 3 23 | no | neg | K{2,3}M{} | -6.472648e-03 | - |
| R4_0100011101110000 | 0.33 | 0.36 | 0.03 | grid | 0 | ---- | yes | - | no | pos | - | 4.949636e-04 | + |
| R4_0100011101110000 | 0.33 | 0.36 | 0.1 | grid | 0 | ---- | yes | - | no | pos | - | 8.582650e-04 | + |
| R4_0100011101110000 | 0.33 | 0.36 | 0.18 | grid | 0 | ---- | yes | - | no | pos | - | 3.911150e-04 | + |
| R4_0100011101110000 | 0.33 | 0.36 | 0.26 | grid | 0 | ---- | yes | 23 | yes | neg | K{2,3}M{} | -4.224991e-04 | - |
| R4_0100011101110000 | 0.33 | 0.36 | 0.34 | grid | 0 | ---- | yes | 23 | yes | neg | K{2,3}M{} | -1.045263e-03 | - |
| R4_0100011101110000 | 0.33 | 0.36 | 0.42 | grid | 0 | --++ | yes | 2 3 23 | no | neg | K{2,3}M{} | -1.028925e-03 | - |
| R4_0111100111000000 | 0.05 | 0.3 | 0.03 | grid | 0 | ---- | yes | - | no | pos | - | 1.827403e-03 | + |
| R4_0111100111000000 | 0.05 | 0.3 | 0.1 | grid | 0 | ---- | yes | - | no | pos | - | 4.181039e-03 | + |
| R4_0111100111000000 | 0.05 | 0.3 | 0.18 | grid | 0 | ---- | yes | 123 0123 | yes | neg | K{1,2,3}M{} | -1.435808e-02 | - |
| R4_0111100111000000 | 0.05 | 0.3 | 0.26 | grid | 1 | ++-+ | yes | 0 1 3 01 02 03 012 013 | no | neg | K{0}M{} | -2.197681e-02 | - |
| R4_0111100111000000 | 0.05 | 0.3 | 0.34 | grid | 1 | +--- | yes | 0 01 03 | no | neg | K{0}M{} | -1.044716e-02 | - |
| R4_0111100111000000 | 0.05 | 0.3 | 0.42 | grid | 1 | +--- | yes | 0 01 | no | neg | K{0}M{} | -3.850102e-03 | - |
| R4_0111100111000000 | 0.2 | 0.12 | 0.03 | grid | 0 | ---- | yes | - | no | pos | - | 1.301170e-03 | + |
| R4_0111100111000000 | 0.2 | 0.12 | 0.1 | grid | 0 | ---- | yes | - | no | pos | - | 2.971580e-03 | + |
| R4_0111100111000000 | 0.2 | 0.12 | 0.18 | grid | 0 | ---- | yes | 123 0123 | yes | neg | K{1,2,3}M{} | -2.418756e-02 | - |
| R4_0111100111000000 | 0.2 | 0.12 | 0.26 | grid | 1 | ++-+ | yes | 0 1 3 01 02 03 012 013 | no | neg | K{0}M{} | -3.733778e-02 | - |
| R4_0111100111000000 | 0.2 | 0.12 | 0.34 | grid | 1 | +--- | yes | 0 01 03 | no | neg | K{0}M{} | -1.756069e-02 | - |
| R4_0111100111000000 | 0.2 | 0.12 | 0.42 | grid | 1 | +--- | yes | 0 01 | no | neg | K{0}M{} | -6.435371e-03 | - |
| R4_0111100111000000 | 0.33 | 0.36 | 0.03 | grid | 0 | ---- | yes | - | no | pos | - | 6.902744e-04 | + |
| R4_0111100111000000 | 0.33 | 0.36 | 0.1 | grid | 0 | ---- | yes | - | no | pos | - | 1.572999e-03 | + |
| R4_0111100111000000 | 0.33 | 0.36 | 0.18 | grid | 0 | ---- | yes | 123 0123 | yes | neg | K{1,2,3}M{} | -3.876409e-03 | - |
| R4_0111100111000000 | 0.33 | 0.36 | 0.26 | grid | 1 | ++-+ | yes | 0 1 3 01 02 03 012 013 | no | neg | K{0}M{} | -6.027726e-03 | - |
| R4_0111100111000000 | 0.33 | 0.36 | 0.34 | grid | 1 | +--- | yes | 0 01 03 | no | neg | K{0}M{} | -2.807579e-03 | - |
| R4_0111100111000000 | 0.33 | 0.36 | 0.42 | grid | 1 | +--- | yes | 0 01 | no | neg | K{0}M{} | -1.023565e-03 | - |
| R4_1001011100011000 | 0.05 | 0.3 | 0.03 | grid | 1 | ---- | yes | - | no | pos | - | 1.767260e-03 | + |
| R4_1001011100011000 | 0.05 | 0.3 | 0.1 | grid | 1 | ---- | yes | - | no | pos | - | 3.604520e-03 | + |
| R4_1001011100011000 | 0.05 | 0.3 | 0.18 | grid | 1 | ---- | yes | 012 | yes | neg | K{0,1,2}M{} | -2.683908e-03 | - |
| R4_1001011100011000 | 0.05 | 0.3 | 0.26 | grid | 1 | --+- | yes | 2 01 02 12 012 | no | neg | K{0,1,2}M{} | -1.590328e-02 | - |
| R4_1001011100011000 | 0.05 | 0.3 | 0.34 | grid | 0 | ---+ | yes | 3 03 13 23 013 023 123 0123 | no | neg | K{3}M{} | -1.584847e-02 | - |
| R4_1001011100011000 | 0.05 | 0.3 | 0.42 | grid | 0 | ---+ | yes | 3 03 13 23 013 023 123 | no | neg | K{3}M{} | -8.120255e-03 | - |
| R4_1001011100011000 | 0.2 | 0.12 | 0.03 | grid | 1 | ---- | yes | - | no | pos | - | 1.258324e-03 | + |
| R4_1001011100011000 | 0.2 | 0.12 | 0.1 | grid | 1 | ---- | yes | - | no | pos | - | 2.561982e-03 | + |
| R4_1001011100011000 | 0.2 | 0.12 | 0.18 | grid | 1 | ---- | yes | 012 | yes | neg | K{0,1,2}M{} | -4.479051e-03 | - |
| R4_1001011100011000 | 0.2 | 0.12 | 0.26 | grid | 1 | --+- | yes | 2 01 02 12 012 | no | neg | K{0,1,2}M{} | -2.691537e-02 | - |
| R4_1001011100011000 | 0.2 | 0.12 | 0.34 | grid | 0 | ---+ | yes | 3 03 13 23 013 023 123 0123 | no | neg | K{3}M{} | -2.672780e-02 | - |
| R4_1001011100011000 | 0.2 | 0.12 | 0.42 | grid | 0 | ---+ | yes | 3 03 13 23 013 023 123 | no | neg | K{3}M{} | -1.360888e-02 | - |
| R4_1001011100011000 | 0.33 | 0.36 | 0.03 | grid | 1 | ---- | yes | - | no | pos | - | 6.675432e-04 | + |
| R4_1001011100011000 | 0.33 | 0.36 | 0.1 | grid | 1 | ---- | yes | - | no | pos | - | 1.356446e-03 | + |
| R4_1001011100011000 | 0.33 | 0.36 | 0.18 | grid | 1 | ---- | yes | 012 | yes | neg | K{0,1,2}M{} | -7.115285e-04 | - |
| R4_1001011100011000 | 0.33 | 0.36 | 0.26 | grid | 1 | --+- | yes | 2 01 02 12 012 | no | neg | K{0,1,2}M{} | -4.327234e-03 | - |
| R4_1001011100011000 | 0.33 | 0.36 | 0.34 | grid | 0 | ---+ | yes | 3 03 13 23 013 023 123 0123 | no | neg | K{3}M{} | -4.288157e-03 | - |
| R4_1001011100011000 | 0.33 | 0.36 | 0.42 | grid | 0 | ---+ | yes | 3 03 13 23 013 023 123 | no | neg | K{3}M{} | -2.170518e-03 | - |
| R4_0011011101010000 | 0.05 | 0.3 | 0.03 | grid | 0 | ---+ | yes | 3 23 | no | neg | K{3}M{} | -2.596805e-04 | - |
| R4_0011011101010000 | 0.05 | 0.3 | 0.1 | grid | 0 | ---+ | yes | 3 23 | no | neg | K{3}M{} | -2.359873e-03 | - |
| R4_0011011101010000 | 0.05 | 0.3 | 0.18 | grid | 0 | ---+ | yes | 3 23 | no | neg | K{3}M{} | -5.819047e-03 | - |
| R4_0011011101010000 | 0.05 | 0.3 | 0.26 | grid | 0 | ---+ | yes | 3 23 | no | neg | K{3}M{} | -8.644407e-03 | - |
| R4_0011011101010000 | 0.05 | 0.3 | 0.34 | grid | 0 | ---+ | yes | 3 23 | no | neg | K{3}M{} | -9.369124e-03 | - |
| R4_0011011101010000 | 0.05 | 0.3 | 0.42 | grid | 0 | --++ | yes | 2 3 23 | no | neg | K{3}M{} | -6.834610e-03 | - |
| R4_0011011101010000 | 0.2 | 0.12 | 0.03 | grid | 0 | ---+ | yes | 3 23 | no | neg | K{3}M{} | -4.324383e-04 | - |
| R4_0011011101010000 | 0.2 | 0.12 | 0.1 | grid | 0 | ---+ | yes | 3 23 | no | neg | K{3}M{} | -3.933034e-03 | - |
| R4_0011011101010000 | 0.2 | 0.12 | 0.18 | grid | 0 | ---+ | yes | 3 23 | no | neg | K{3}M{} | -9.715047e-03 | - |
| R4_0011011101010000 | 0.2 | 0.12 | 0.26 | grid | 0 | ---+ | yes | 3 23 | no | neg | K{3}M{} | -1.446142e-02 | - |
| R4_0011011101010000 | 0.2 | 0.12 | 0.34 | grid | 0 | ---+ | yes | 3 23 | no | neg | K{3}M{} | -1.569429e-02 | - |
| R4_0011011101010000 | 0.2 | 0.12 | 0.42 | grid | 0 | --++ | yes | 2 3 23 | no | neg | K{3}M{} | -1.143765e-02 | - |
| R4_0011011101010000 | 0.33 | 0.36 | 0.03 | grid | 0 | ---+ | yes | 3 23 | no | neg | K{3}M{} | -6.856251e-05 | - |
| R4_0011011101010000 | 0.33 | 0.36 | 0.1 | grid | 0 | ---+ | yes | 3 23 | no | neg | K{3}M{} | -6.241699e-04 | - |
| R4_0011011101010000 | 0.33 | 0.36 | 0.18 | grid | 0 | ---+ | yes | 3 23 | no | neg | K{3}M{} | -1.544689e-03 | - |
| R4_0011011101010000 | 0.33 | 0.36 | 0.26 | grid | 0 | ---+ | yes | 3 23 | no | neg | K{3}M{} | -2.303991e-03 | - |
| R4_0011011101010000 | 0.33 | 0.36 | 0.34 | grid | 0 | ---+ | yes | 3 23 | no | neg | K{3}M{} | -2.503080e-03 | - |
| R4_0011011101010000 | 0.33 | 0.36 | 0.42 | grid | 0 | --++ | yes | 2 3 23 | no | neg | K{3}M{} | -1.821982e-03 | - |
| R4_0010100101000000 | 0.05 | 0.3 | 0.03 | grid | 0 | +--+ | yes | 0 3 | no | neg | K{3}M{} | -4.112624e-03 | - |
| R4_0010100101000000 | 0.05 | 0.3 | 0.1 | grid | 0 | +--+ | yes | 0 3 | no | neg | K{3}M{} | -1.004369e-02 | - |
| R4_0010100101000000 | 0.05 | 0.3 | 0.18 | grid | 0 | +--+ | yes | 0 3 | no | neg | K{3}M{} | -1.235643e-02 | - |
| R4_0010100101000000 | 0.05 | 0.3 | 0.26 | grid | 0 | +--+ | yes | 0 3 03 13 23 013 023 123 0123 | no | neg | K{3}M{} | -1.168765e-02 | - |
| R4_0010100101000000 | 0.05 | 0.3 | 0.34 | grid | 0 | +--+ | yes | 0 3 03 13 23 013 023 123 0123 | no | neg | K{3}M{} | -9.173586e-03 | - |
| R4_0010100101000000 | 0.05 | 0.3 | 0.42 | grid | 0 | +--+ | yes | 0 3 03 13 23 013 023 123 0123 | no | neg | K{3}M{} | -5.313726e-03 | - |
| R4_0010100101000000 | 0.2 | 0.12 | 0.03 | grid | 0 | +--+ | yes | 0 3 | no | neg | K{3}M{} | -6.857837e-03 | - |
| R4_0010100101000000 | 0.2 | 0.12 | 0.1 | grid | 0 | +--+ | yes | 0 3 | no | neg | K{3}M{} | -1.679406e-02 | - |
| R4_0010100101000000 | 0.2 | 0.12 | 0.18 | grid | 0 | +--+ | yes | 0 3 | no | neg | K{3}M{} | -2.069710e-02 | - |
| R4_0010100101000000 | 0.2 | 0.12 | 0.26 | grid | 0 | +--+ | yes | 0 3 03 13 23 013 023 123 0123 | no | neg | K{3}M{} | -1.957939e-02 | - |
| R4_0010100101000000 | 0.2 | 0.12 | 0.34 | grid | 0 | +--+ | yes | 0 3 03 13 23 013 023 123 0123 | no | neg | K{3}M{} | -1.534977e-02 | - |
| R4_0010100101000000 | 0.2 | 0.12 | 0.42 | grid | 0 | +--+ | yes | 0 3 03 13 23 013 023 123 0123 | no | neg | K{3}M{} | -8.872807e-03 | - |
| R4_0010100101000000 | 0.33 | 0.36 | 0.03 | grid | 0 | +--+ | yes | 0 3 | no | neg | K{3}M{} | -1.089055e-03 | - |
| R4_0010100101000000 | 0.33 | 0.36 | 0.1 | grid | 0 | +--+ | yes | 0 3 | no | neg | K{3}M{} | -2.675186e-03 | - |
| R4_0010100101000000 | 0.33 | 0.36 | 0.18 | grid | 0 | +--+ | yes | 0 3 | no | neg | K{3}M{} | -3.302628e-03 | - |
| R4_0010100101000000 | 0.33 | 0.36 | 0.26 | grid | 0 | +--+ | yes | 0 3 03 13 23 013 023 123 0123 | no | neg | K{3}M{} | -3.124237e-03 | - |
| R4_0010100101000000 | 0.33 | 0.36 | 0.34 | grid | 0 | +--+ | yes | 0 3 03 13 23 013 023 123 0123 | no | neg | K{3}M{} | -2.446113e-03 | - |
| R4_0010100101000000 | 0.33 | 0.36 | 0.42 | grid | 0 | +--+ | yes | 0 3 03 13 23 013 023 123 0123 | no | neg | K{3}M{} | -1.410830e-03 | - |
| R4_0000011100110100 | 0.05 | 0.3 | 0.03 | grid | 0 | ---- | yes | - | no | pos | - | 1.709528e-03 | + |
| R4_0000011100110100 | 0.05 | 0.3 | 0.1 | grid | 0 | ---- | yes | - | no | pos | - | 4.166548e-03 | + |
| R4_0000011100110100 | 0.05 | 0.3 | 0.18 | grid | 0 | ---- | yes | - | no | pos | - | 4.816360e-03 | + |
| R4_0000011100110100 | 0.05 | 0.3 | 0.26 | grid | 0 | ---- | yes | - | no | pos | - | 3.903832e-03 | + |
| R4_0000011100110100 | 0.05 | 0.3 | 0.34 | grid | 0 | ---- | yes | - | no | pos | - | 2.254985e-03 | + |
| R4_0000011100110100 | 0.05 | 0.3 | 0.42 | grid | 0 | ---- | yes | - | no | pos | - | 6.915199e-04 | + |
| R4_0000011100110100 | 0.2 | 0.12 | 0.03 | grid | 0 | ---- | yes | - | no | pos | - | 1.252872e-03 | + |
| R4_0000011100110100 | 0.2 | 0.12 | 0.1 | grid | 0 | ---- | yes | - | no | pos | - | 3.047279e-03 | + |
| R4_0000011100110100 | 0.2 | 0.12 | 0.18 | grid | 0 | ---- | yes | - | no | pos | - | 3.519292e-03 | + |
| R4_0000011100110100 | 0.2 | 0.12 | 0.26 | grid | 0 | ---- | yes | - | no | pos | - | 2.853443e-03 | + |
| R4_0000011100110100 | 0.2 | 0.12 | 0.34 | grid | 0 | ---- | yes | - | no | pos | - | 1.650373e-03 | + |
| R4_0000011100110100 | 0.2 | 0.12 | 0.42 | grid | 0 | ---- | yes | - | no | pos | - | 5.069755e-04 | + |
| R4_0000011100110100 | 0.33 | 0.36 | 0.03 | grid | 0 | ---- | yes | - | no | pos | - | 6.831405e-04 | + |
| R4_0000011100110100 | 0.33 | 0.36 | 0.1 | grid | 0 | ---- | yes | - | no | pos | - | 1.657473e-03 | + |
| R4_0000011100110100 | 0.33 | 0.36 | 0.18 | grid | 0 | ---- | yes | - | no | pos | - | 1.912349e-03 | + |
| R4_0000011100110100 | 0.33 | 0.36 | 0.26 | grid | 0 | ---- | yes | - | no | pos | - | 1.551385e-03 | + |
| R4_0000011100110100 | 0.33 | 0.36 | 0.34 | grid | 0 | ---- | yes | - | no | pos | - | 8.987208e-04 | + |
| R4_0000011100110100 | 0.33 | 0.36 | 0.42 | grid | 0 | ---- | yes | - | no | pos | - | 2.766039e-04 | + |
| R4_0001010110010101 | 0.05 | 0.3 | 0.03 | grid | 0 | ---- | yes | - | no | pos | - | 8.778225e-05 | + |
| R4_0001010110010101 | 0.05 | 0.3 | 0.1 | grid | 0 | ---- | yes | - | no | pos | - | 7.926298e-04 | + |
| R4_0001010110010101 | 0.05 | 0.3 | 0.18 | grid | 0 | ---- | yes | - | no | pos | - | 1.946343e-03 | + |
| R4_0001010110010101 | 0.05 | 0.3 | 0.26 | grid | 0 | ---- | yes | - | no | pos | - | 2.874072e-03 | + |
| R4_0001010110010101 | 0.05 | 0.3 | 0.34 | grid | 0 | ---- | yes | - | no | pos | - | 3.071202e-03 | + |
| R4_0001010110010101 | 0.05 | 0.3 | 0.42 | grid | 0 | ---- | yes | - | no | pos | - | 2.174886e-03 | + |
| R4_0001010110010101 | 0.2 | 0.12 | 0.03 | grid | 0 | ---- | yes | - | no | pos | - | 6.258042e-05 | + |
| R4_0001010110010101 | 0.2 | 0.12 | 0.1 | grid | 0 | ---- | yes | - | no | pos | - | 5.647375e-04 | + |
| R4_0001010110010101 | 0.2 | 0.12 | 0.18 | grid | 0 | ---- | yes | - | no | pos | - | 1.385120e-03 | + |
| R4_0001010110010101 | 0.2 | 0.12 | 0.26 | grid | 0 | ---- | yes | - | no | pos | - | 2.042778e-03 | + |
| R4_0001010110010101 | 0.2 | 0.12 | 0.34 | grid | 0 | ---- | yes | - | no | pos | - | 2.181301e-03 | + |
| R4_0001010110010101 | 0.2 | 0.12 | 0.42 | grid | 0 | ---- | yes | - | no | pos | - | 1.545662e-03 | + |
| R4_0001010110010101 | 0.33 | 0.36 | 0.03 | grid | 0 | ---- | yes | - | no | pos | - | 3.324891e-05 | + |
| R4_0001010110010101 | 0.33 | 0.36 | 0.1 | grid | 0 | ---- | yes | - | no | pos | - | 2.998377e-04 | + |
| R4_0001010110010101 | 0.33 | 0.36 | 0.18 | grid | 0 | ---- | yes | - | no | pos | - | 7.344530e-04 | + |
| R4_0001010110010101 | 0.33 | 0.36 | 0.26 | grid | 0 | ---- | yes | - | no | pos | - | 1.081786e-03 | + |
| R4_0001010110010101 | 0.33 | 0.36 | 0.34 | grid | 0 | ---- | yes | - | no | pos | - | 1.154443e-03 | + |
| R4_0001010110010101 | 0.33 | 0.36 | 0.42 | grid | 0 | ---- | yes | - | no | pos | - | 8.187029e-04 | + |
| R4_1111000000000001 | 0.05 | 0.3 | 0.03 | grid | 1 | ++-- | yes | 0 1 01 | no | neg | K{0,1}M{} | -6.988381e-05 | - |
| R4_1111000000000001 | 0.05 | 0.3 | 0.1 | grid | 1 | ++-- | yes | 0 1 01 | no | neg | K{0,1}M{} | -7.471695e-04 | - |
| R4_1111000000000001 | 0.05 | 0.3 | 0.18 | grid | 1 | ++-- | yes | 0 1 01 | no | neg | K{0,1}M{} | -2.187366e-03 | - |
| R4_1111000000000001 | 0.05 | 0.3 | 0.26 | grid | 1 | ++-- | yes | 0 1 01 | no | neg | K{0,1}M{} | -3.805501e-03 | - |
| R4_1111000000000001 | 0.05 | 0.3 | 0.34 | grid | 1 | ++-- | yes | 0 1 01 | no | neg | K{0,1}M{} | -4.770496e-03 | - |
| R4_1111000000000001 | 0.05 | 0.3 | 0.42 | grid | 0 | --++ | no | 2 3 02 03 12 13 23 012 013 023 123 0123 | no | neg | K{0,1,2,3}M{} | -1.650040e-02 | - |
| R4_1111000000000001 | 0.2 | 0.12 | 0.03 | grid | 1 | ++-- | yes | 0 1 01 | no | neg | K{0,1}M{} | -1.163683e-04 | - |
| R4_1111000000000001 | 0.2 | 0.12 | 0.1 | grid | 1 | ++-- | yes | 0 1 01 | no | neg | K{0,1}M{} | -1.244550e-03 | - |
| R4_1111000000000001 | 0.2 | 0.12 | 0.18 | grid | 1 | ++-- | yes | 0 1 01 | no | neg | K{0,1}M{} | -3.647071e-03 | - |
| R4_1111000000000001 | 0.2 | 0.12 | 0.26 | grid | 1 | ++-- | yes | 0 1 01 | no | neg | K{0,1}M{} | -6.356554e-03 | - |
| R4_1111000000000001 | 0.2 | 0.12 | 0.34 | grid | 1 | ++-- | yes | 0 1 01 | no | neg | K{0,1}M{} | -7.986128e-03 | - |
| R4_1111000000000001 | 0.2 | 0.12 | 0.42 | grid | 0 | --++ | no | 2 3 02 03 12 13 23 012 013 023 123 0123 | no | neg | K{0,1,2,3}M{} | -2.777585e-02 | - |
| R4_1111000000000001 | 0.33 | 0.36 | 0.03 | grid | 1 | ++-- | yes | 0 1 01 | no | neg | K{0,1}M{} | -1.844863e-05 | - |
| R4_1111000000000001 | 0.33 | 0.36 | 0.1 | grid | 1 | ++-- | yes | 0 1 01 | no | neg | K{0,1}M{} | -1.973750e-04 | - |
| R4_1111000000000001 | 0.33 | 0.36 | 0.18 | grid | 1 | ++-- | yes | 0 1 01 | no | neg | K{0,1}M{} | -5.789589e-04 | - |
| R4_1111000000000001 | 0.33 | 0.36 | 0.26 | grid | 1 | ++-- | yes | 0 1 01 | no | neg | K{0,1}M{} | -1.010631e-03 | - |
| R4_1111000000000001 | 0.33 | 0.36 | 0.34 | grid | 1 | ++-- | yes | 0 1 01 | no | neg | K{0,1}M{} | -1.271641e-03 | - |
| R4_1111000000000001 | 0.33 | 0.36 | 0.42 | grid | 0 | --++ | no | 2 3 02 03 12 13 23 012 013 023 123 0123 | no | neg | K{0,1,2,3}M{} | -4.451659e-03 | - |
| R4_1111000100000001 | 0.05 | 0.3 | 0.03 | grid | 1 | ++-- | yes | 0 1 01 | no | neg | K{0,1}M{} | -2.321030e-03 | - |
| R4_1111000100000001 | 0.05 | 0.3 | 0.1 | grid | 1 | ++-- | yes | 0 1 01 | no | neg | K{0,1}M{} | -7.380311e-03 | - |
| R4_1111000100000001 | 0.05 | 0.3 | 0.18 | grid | 1 | ++-- | yes | 0 1 01 | no | neg | K{0,1}M{} | -1.189596e-02 | - |
| R4_1111000100000001 | 0.05 | 0.3 | 0.26 | grid | 1 | ++-- | yes | 0 1 01 | no | neg | K{0,1}M{} | -1.424697e-02 | - |
| R4_1111000100000001 | 0.05 | 0.3 | 0.34 | grid | 1 | ++-- | yes | 0 1 01 | no | neg | K{0,1}M{} | -1.366533e-02 | - |
| R4_1111000100000001 | 0.05 | 0.3 | 0.42 | grid | 0 | --++ | no | 2 3 02 03 12 13 23 013 023 123 0123 | no | neg | K{2,3}M{} | -2.136027e-02 | - |
| R4_1111000100000001 | 0.2 | 0.12 | 0.03 | grid | 1 | ++-- | yes | 0 1 01 | no | neg | K{0,1}M{} | -3.867952e-03 | - |
| R4_1111000100000001 | 0.2 | 0.12 | 0.1 | grid | 1 | ++-- | yes | 0 1 01 | no | neg | K{0,1}M{} | -1.232971e-02 | - |
| R4_1111000100000001 | 0.2 | 0.12 | 0.18 | grid | 1 | ++-- | yes | 0 1 01 | no | neg | K{0,1}M{} | -1.994860e-02 | - |
| R4_1111000100000001 | 0.2 | 0.12 | 0.26 | grid | 1 | ++-- | yes | 0 1 01 | no | neg | K{0,1}M{} | -2.399042e-02 | - |
| R4_1111000100000001 | 0.2 | 0.12 | 0.34 | grid | 1 | ++-- | yes | 0 1 01 | no | neg | K{0,1}M{} | -2.307477e-02 | - |
| R4_1111000100000001 | 0.2 | 0.12 | 0.42 | grid | 0 | --++ | no | 2 3 02 03 12 13 23 013 023 123 0123 | no | neg | K{2,3}M{} | -3.612797e-02 | - |
| R4_1111000100000001 | 0.33 | 0.36 | 0.03 | grid | 1 | ++-- | yes | 0 1 01 | no | neg | K{0,1}M{} | -6.137914e-04 | - |
| R4_1111000100000001 | 0.33 | 0.36 | 0.1 | grid | 1 | ++-- | yes | 0 1 01 | no | neg | K{0,1}M{} | -1.961895e-03 | - |
| R4_1111000100000001 | 0.33 | 0.36 | 0.18 | grid | 1 | ++-- | yes | 0 1 01 | no | neg | K{0,1}M{} | -3.185640e-03 | - |
| R4_1111000100000001 | 0.33 | 0.36 | 0.26 | grid | 1 | ++-- | yes | 0 1 01 | no | neg | K{0,1}M{} | -3.843712e-03 | - |
| R4_1111000100000001 | 0.33 | 0.36 | 0.34 | grid | 1 | ++-- | yes | 0 1 01 | no | neg | K{0,1}M{} | -3.702335e-03 | - |
| R4_1111000100000001 | 0.33 | 0.36 | 0.42 | grid | 0 | --++ | no | 2 3 02 03 12 13 23 013 023 123 0123 | no | neg | K{2,3}M{} | -5.815231e-03 | - |
| R4_0101011001100000 | 0.05 | 0.3 | 0.110862638 | 23:+0.0002 | 0 | ---- | yes | 23 | yes | neg | K{2,3}M{} | -6.926992e-05 | - |
| R4_0101011001100000 | 0.05 | 0.3 | 0.109926128 | 23:+5e-05 | 0 | ---- | yes | 23 | yes | neg | K{2,3}M{} | -1.731903e-05 | - |
| R4_0101011001100000 | 0.05 | 0.3 | 0.109296357 | 23:-5e-05 | 0 | ---- | yes | - | no | pos | - | 1.732005e-05 | + |
| R4_0101011001100000 | 0.05 | 0.3 | 0.108343206 | 23:-0.0002 | 0 | ---- | yes | - | no | pos | - | 6.928648e-05 | + |
| R4_0101011001100000 | 0.2 | 0.12 | 0.111481737 | 23:+0.0002 | 0 | ---- | yes | 23 | yes | neg | K{2,3}M{} | -1.730116e-04 | - |
| R4_0101011001100000 | 0.2 | 0.12 | 0.110082883 | 23:+5e-05 | 0 | ---- | yes | 23 | yes | neg | K{2,3}M{} | -4.325735e-05 | - |
| R4_0101011001100000 | 0.2 | 0.12 | 0.109138215 | 23:-5e-05 | 0 | ---- | yes | - | no | pos | - | 4.326039e-05 | + |
| R4_0101011001100000 | 0.2 | 0.12 | 0.107701896 | 23:-0.0002 | 0 | ---- | yes | - | no | pos | - | 1.730593e-04 | + |
| R4_0101011001100000 | 0.33 | 0.36 | 0.112886917 | 23:+0.0002 | 0 | ---- | yes | 23 | yes | neg | K{2,3}M{} | -4.840108e-05 | - |
| R4_0101011001100000 | 0.33 | 0.36 | 0.110441478 | 23:+5e-05 | 0 | ---- | yes | 23 | yes | neg | K{2,3}M{} | -1.210172e-05 | - |
| R4_0101011001100000 | 0.33 | 0.36 | 0.108774344 | 23:-5e-05 | 0 | ---- | yes | - | no | pos | - | 1.210269e-05 | + |
| R4_0101011001100000 | 0.33 | 0.36 | 0.10621194 | 23:-0.0002 | 0 | ---- | yes | - | no | pos | - | 4.841651e-05 | + |
| R4_1001011101010000 | 0.05 | 0.3 | 0.204888076 | 01:+0.0002 | 1 | ---- | yes | 01 012 | yes | neg | K{0,1,2}M{} | -8.716780e-03 | - |
| R4_1001011101010000 | 0.05 | 0.3 | 0.204721736 | 01:+5e-05 | 1 | ---- | yes | 01 012 | yes | neg | K{0,1,2}M{} | -8.683046e-03 | - |
| R4_1001011101010000 | 0.05 | 0.3 | 0.204611006 | 01:-5e-05 | 1 | ---- | yes | 012 | yes | neg | K{0,1,2}M{} | -8.660543e-03 | - |
| R4_1001011101010000 | 0.05 | 0.3 | 0.204445157 | 01:-0.0002 | 1 | ---- | yes | 012 | yes | neg | K{0,1,2}M{} | -8.626770e-03 | - |
| R4_1001011101010000 | 0.2 | 0.12 | 0.204999135 | 01:+0.0002 | 1 | ---- | yes | 01 012 | yes | neg | K{0,1,2}M{} | -1.466687e-02 | - |
| R4_1001011101010000 | 0.2 | 0.12 | 0.204749439 | 01:+5e-05 | 1 | ---- | yes | 01 012 | yes | neg | K{0,1,2}M{} | -1.458122e-02 | - |
| R4_1001011101010000 | 0.2 | 0.12 | 0.204583344 | 01:-5e-05 | 1 | ---- | yes | 012 | yes | neg | K{0,1,2}M{} | -1.452408e-02 | - |
| R4_1001011101010000 | 0.2 | 0.12 | 0.204334754 | 01:-0.0002 | 1 | ---- | yes | 012 | yes | neg | K{0,1,2}M{} | -1.443831e-02 | - |
| R4_1001011101010000 | 0.33 | 0.36 | 0.205254417 | 01:+0.0002 | 1 | ---- | yes | 01 012 | yes | neg | K{0,1,2}M{} | -2.355651e-03 | - |
| R4_1001011101010000 | 0.33 | 0.36 | 0.204813023 | 01:+5e-05 | 1 | ---- | yes | 01 012 | yes | neg | K{0,1,2}M{} | -2.331352e-03 | - |
| R4_1001011101010000 | 0.33 | 0.36 | 0.204519915 | 01:-5e-05 | 1 | ---- | yes | 012 | yes | neg | K{0,1,2}M{} | -2.315133e-03 | - |
| R4_1001011101010000 | 0.33 | 0.36 | 0.204081966 | 01:-0.0002 | 1 | ---- | yes | 012 | yes | neg | K{0,1,2}M{} | -2.290775e-03 | - |
| R4_0100011101110000 | 0.05 | 0.3 | 0.220973344 | 23:+0.0002 | 0 | ---- | yes | 23 | yes | neg | K{2,3}M{} | -6.926876e-05 | - |
| R4_0100011101110000 | 0.05 | 0.3 | 0.219661306 | 23:+5e-05 | 0 | ---- | yes | 23 | yes | neg | K{2,3}M{} | -1.731897e-05 | - |
| R4_0100011101110000 | 0.05 | 0.3 | 0.218785684 | 23:-5e-05 | 0 | ---- | yes | - | no | pos | - | 1.732014e-05 | + |
| R4_0100011101110000 | 0.05 | 0.3 | 0.217470683 | 23:-0.0002 | 0 | ---- | yes | - | no | pos | - | 6.928763e-05 | + |
| R4_0100011101110000 | 0.2 | 0.12 | 0.221847208 | 23:+0.0002 | 0 | ---- | yes | 23 | yes | neg | K{2,3}M{} | -1.730091e-04 | - |
| R4_0100011101110000 | 0.2 | 0.12 | 0.219880091 | 23:+5e-05 | 0 | ---- | yes | 23 | yes | neg | K{2,3}M{} | -4.325726e-05 | - |
| R4_0100011101110000 | 0.2 | 0.12 | 0.218566652 | 23:-5e-05 | 0 | ---- | yes | - | no | pos | - | 4.326055e-05 | + |
| R4_0100011101110000 | 0.2 | 0.12 | 0.216592868 | 23:-0.0002 | 0 | ---- | yes | - | no | pos | - | 1.730618e-04 | + |
| R4_0100011101110000 | 0.33 | 0.36 | 0.223849855 | 23:+0.0002 | 0 | ---- | yes | 23 | yes | neg | K{2,3}M{} | -4.840057e-05 | - |
| R4_0100011101110000 | 0.33 | 0.36 | 0.220381836 | 23:+5e-05 | 0 | ---- | yes | 23 | yes | neg | K{2,3}M{} | -1.210169e-05 | - |
| R4_0100011101110000 | 0.33 | 0.36 | 0.218063968 | 23:-5e-05 | 0 | ---- | yes | - | no | pos | - | 1.210271e-05 | + |
| R4_0100011101110000 | 0.33 | 0.36 | 0.214575153 | 23:-0.0002 | 0 | ---- | yes | - | no | pos | - | 4.841701e-05 | + |
| R4_1001011100011000 | 0.05 | 0.3 | 0.243724958 | 01:+0.0002 | 1 | ---- | yes | 01 02 12 012 | yes | neg | K{0,1,2}M{} | -1.452991e-02 | - |
| R4_1001011100011000 | 0.05 | 0.3 | 0.243453094 | 01:+5e-05 | 1 | ---- | yes | 01 02 12 012 | yes | neg | K{0,1,2}M{} | -1.450215e-02 | - |
| R4_1001011100011000 | 0.05 | 0.3 | 0.243272387 | 01:-5e-05 | 1 | ---- | yes | 012 | yes | neg | K{0,1,2}M{} | -1.448361e-02 | - |
| R4_1001011100011000 | 0.05 | 0.3 | 0.243002122 | 01:-0.0002 | 1 | ---- | yes | 012 | yes | neg | K{0,1,2}M{} | -1.445574e-02 | - |
| R4_1001011100011000 | 0.2 | 0.12 | 0.24390674 | 01:+0.0002 | 1 | ---- | yes | 01 02 12 012 | yes | neg | K{0,1,2}M{} | -2.457670e-02 | - |
| R4_1001011100011000 | 0.2 | 0.12 | 0.243498338 | 01:+5e-05 | 1 | ---- | yes | 01 02 12 012 | yes | neg | K{0,1,2}M{} | -2.450512e-02 | - |
| R4_1001011100011000 | 0.2 | 0.12 | 0.243227277 | 01:-5e-05 | 1 | ---- | yes | 012 | yes | neg | K{0,1,2}M{} | -2.445726e-02 | - |
| R4_1001011100011000 | 0.2 | 0.12 | 0.242822473 | 01:-0.0002 | 1 | ---- | yes | 012 | yes | neg | K{0,1,2}M{} | -2.438528e-02 | - |
