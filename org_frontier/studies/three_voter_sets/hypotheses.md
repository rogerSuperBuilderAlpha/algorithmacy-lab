# three_voter_sets — can a voter set move the hub's reading toward σ when no single voter does, with three voters?

**Pre-registration.** Committed before any study code on this branch and before any PyPhi evaluation of the grid below. Branch `study/dec13-triples`, base `contrib`. Follows #1533 (`set_flips`, BACKLOG items 1–3).

## What I did before registering (disclosure)

- Model, notation and formulas are those of #1517–#1533: hub S (node 0) reads n voters through table t with input noise η, voters copy S with flip probability q, S's output is flipped with probability p, state 0…0, σ = 1 iff P1 > θ (#1526). G_K = s (T_K(0) − T(0)) is the gain of cutting the voters in K, and Φ < 0 iff G_K > 0 for some K (#1524, #1530, #1533). A point is **set-only** if no single G_j > 0 and some G_K > 0 with |K| ≥ 2.
- **Formula-only work, no PyPhi, no PyPhi result of any study used.**
  1. *All-voter cut.* Cutting every voter gives T_all(0) = p + (1 − 2p) f = F. So G_all = s (F − P1). With σ = 1, P1 > θ > F and G_all < 0; with σ = 0, G_all > 0 iff P1 > F. So **the all-voter cut moves the reading toward σ iff F < P1 < θ.**
  2. *Three voters, all 256 tables, both signs s.* With the expansion of #1533, every G_K is a polynomial in η of degree at most 3. I found all real roots in (0, ½) and tested the signs between them in exact rational arithmetic (script in `study.py --formulas`). Result: set-only windows exist for **8 of the 256 tables**, in two classes up to relabelling and complement. With f < ½ they are: **X** = 01101000 (ones at the three inputs with exactly one voter reading 1), σ = 0, η in ((3 − √5)/4, 1/3] = (0.190983, 0.333333]; and **Y** = 10010001 (ones at 000, 110, 111 in voter order 0, 1, 2) and its two relabellings 10000101 and 10000011, σ = 1, η in ((7 − √33)/4, (3 − √5)/2] = (0.313859, 0.381966]. The other four are the complements (10010111 with s = +1 on X's window; 01101110, 01111010, 01111100 with s = −1 on Y's window). No other table and no other η has one.
  3. *All-away points* (every single strictly away from σ and every s Δ_S ≤ 0, |S| ≥ 2): over the 256 three-voter tables only AND (00000001, σ = 0) and its complement (11111110, σ = 1), for all η in (0, ½). Over the 65,536 four-voter tables on the η grid 0.01, 0.02, …, 0.49: only AND and its complement.
  4. *Triples.* With A = −s (Δ_j + Δ_k + Δ_l), B = s (Δ_jk + Δ_jl + Δ_kl), c = s Δ_jkl and u = ½ − η: G_jkl = (1 − 2p) u (u² c + u B − A). So **a triple moves the reading toward σ iff u² c + u B > A.** On the 65,536 four-voter tables, both signs, η = 0.01, 0.02, …, 0.49 (6,422,528 points): 28,680 points are pair-set-only, 7,188 need a triple, 770 need all four voters; in the 8,552 (point, triple) cases where a triple flips and no single and no pair flips, B > 0 in all 8,552 and c < 0 in 8,512 of them.
- **Grid selection.** n = 3: all 26 classes with f < ½ and no dummy input (all of them; only 26 exist, so they overlap earlier studies; the (p, q, η) points are new). n = 4: 6 fresh classes (none used in #1512, #1517, #1520, #1524, #1526, #1530 or #1533) chosen by a scratch script (seed 20261250, not committed) from the unused classes: five with at least 4 of 50 candidate points (5 cells × 10 η) that are triple-only by the formulas, and one with at least 2 that need all four voters, with σ margin |P1 − θ| > 0.01 and every gain at least 1e-6 from zero; and the 4-voter AND table (the only class with all-away points; used before, new points). No fresh class has an all-away point.
- **Boundary points.** For each window end of X and Y I solved G = +2e-4, +5e-5, −5e-5, −2e-4 for η by bisection (η rounded to 9 decimals; |G − target| < 2e-8), in the (p, q) cells below, requiring |P1 − θ| > 1e-3 and σ unchanged from the window. X lower end: the all-voter gain; X upper end: a single voter's gain; Y lower end: the gain of the pair {0, 1}; Y upper end: a single voter's gain. 44 points (one Y upper-end cell was dropped because |P1 − θ| < 1e-3 there).
- **What the prediction table shows before any run:** 81 of 1,171 points are set-only: 29 on three-voter tables (X 15, Y 14) and 52 on four-voter tables; the smallest flipping set is a pair at 26, a triple at 50 (15 of them on X) and all four voters at 5. F < P1 < θ holds at 164 points. 94 points have no interaction toward σ: 80 are all-away (AND, 3 and 4 voters, all positive), 14 have a single voter pushing toward σ (three-voter tables 10000001 and 11000001, all negative).
- PyPhi pinned at `b78d0e342`, `/workspace/obgs-venv/bin/python`; `graphillion` there is a one-file import stub (system φ does not use it).

## The statements

Notation as in #1533: s = +1 if σ = 1 and −1 if σ = 0; u = ½ − η; Δ_S is the mixed difference of the table over the voter set S, the other voters read from 0 through noise η; G_K = s (1 − 2p) Σ_{∅≠S⊆K} u^|S| Δ_S.

- **S1 (all voters).** The class (all voters, ∅) has negative effect φ iff F < P1 < θ.
- **S2 (three voters).** A three-voter table has a set-only point iff it is X, Y or one of their six relabellings and complements (the 8 tables above), with the windows above and σ as stated. Both are realised: X with σ = 0 at p = 0.05, q = 0.05 (and 0.1/0.2, 0.25/0.1); Y with σ = 1 at p = 0.01–0.05, q = 0.45–0.49 (the cells below). In Y the flipping set is the pair {0, 1}, in X it is all three voters (a pair joins it for η above 0.271286).
- **S3 (triples).** u² c + u B > A is exact for every triple; when no single and no pair flips, a flipping triple has B > 0.
- **S4 (positive side of the screen).** The screen of #1533 (no interaction toward σ ⇒ the single-voter rule is exact) applies to all-away points, and there Φ > 0 and every class value is positive. All-away points exist only for AND and its complement; for every other table of three or four voters, at every η tested, some interaction or some single voter points toward σ.

## Grid

26 three-voter tables (24 controls: 10 η × 3 (p, q) cells each; X and Y: windows grids), 6 four-voter tables and the four-voter AND (10 η × 5 cells each), 44 boundary points; 1,171 points. Cells: three-voter controls (0.05, 0.3), (0.2, 0.12), (0.33, 0.36), η in {0.04, 0.1, 0.16, 0.2, 0.24, 0.28, 0.32, 0.36, 0.4, 0.44}; X: (0.05, 0.05), (0.1, 0.2), (0.25, 0.1), η in {0.15, 0.19, 0.2, 0.22, 0.24, 0.26, 0.28, 0.3, 0.32, 0.34, 0.36}; Y: (0.01, 0.49), (0.03, 0.47), (0.05, 0.45), η in {0.3, 0.31, 0.32, 0.34, 0.36, 0.375, 0.39, 0.41}; four-voter tables (0.05, 0.3), (0.2, 0.12), (0.33, 0.36), (0.02, 0.46), (0.12, 0.2), η in {0.04, 0.08, …, 0.4}. Groups: W = X and Y, C3 = the other 24 three-voter classes, T4 = six four-voter tables, P4 = four-voter AND.

## Hypotheses

Tolerances: agreement of two numbers means |a − b| ≤ 1e-9 + 1e-6 |b|; a class value is negative if below −1e-9; Φ (all cuts) is m_tie, the smallest φ/E among cuts (ties within relative 1e-9 broken by the larger φ), negative if m_tie < −1e-9, positive if m_tie > 1e-9. Every hypothesis is scored over all points where it applies; one failure refutes it. "Class" = (K, ∅), K a non-empty voter set cut from the hub, as stored by PyPhi in the SET_UNI/BI partition list. Measured set-only: Φ negative, no single class negative, some class of two or more voters negative.

- **H1.** The prediction table below equals what `--table` prints from the table, p, q, η alone, at all 1,171 points (the Φ_sa column to 2e-6 relative, every other column exactly).
- **H2.** G_K from T equals the expansion in the Δ_S for every non-empty K at every point, and for every triple equals (1 − 2p) u (u² c + u B − A) (decimal arithmetic, difference ≤ 1e-40).
- **H3.** At every point, for every class (K, ∅): the effect value φ_e(K, ∅) is negative iff G_K > 1e-9.
- **H4.** (Formulas, no PyPhi.) `study.py --formulas` reproduces: exactly 8 (table, s) pairs with a set-only window among the 256 three-voter tables, with the 8 tables, signs and windows above (endpoints to 2e-6); exactly AND (s = −1) and its complement (s = +1) with all-away windows, both (0, ½); and on the four-voter scan: 28,680 pair-set-only, 7,188 triple-only, 770 four-voter-only points, 8,552 flipping (point, triple) cases with no flipping single or pair, B ≤ 1e-12 in 0 and c < 0 in 8,512 of them, and all-away points only for AND (s = −1) and its complement (s = +1).
- **H5.** At each of the 29 three-voter points predicted set-only, the measured point is set-only.
- **H6.** At each of the other 792 three-voter points, the measured point is not set-only, and Φ is negative iff some single class is negative.
- **H7.** At every point, the class (all voters, ∅) has negative φ_e iff F < P1 < θ (the 164 predicted points), computed from the table, p, q, η.
- **H8.** At every four-voter point where measured Φ is negative with no single and no pair class negative and a triple class negative (35 predicted), every negative triple class has B > 0 and is in the predicted triple set (u² c + u B > A).
- **H9.** (Screen, both sides.) (a) At every point with no interaction toward σ (94 predicted), Φ is negative iff some single class is negative, and iff the formulas say a single voter pushes toward σ. (b) At every all-away point (80 predicted: AND with 3 and 4 voters) Φ is positive and every class value φ_e(K, ∅) is above 1e-9.
- **H10.** H3 and "Φ negative iff some G_K > 1e-9" hold at the 44 boundary points.
- **H11.** The effect state is σ followed by zeros and the cause part φ_c of every partition is ≥ −1e-12, at every point.

Not tested: the `sia` early stop (reported next to the true minimum, not studied), reliability ε vectors, dummy tables, six voters, κ and the fifth-voter threshold. Sign-level results for tables of five or more voters are not claimed.

## Prediction table

Columns: σ; whether F < P1 < θ; singles toward σ ("+" if voter j's push points toward σ, one character per voter); some interaction toward σ (is s Δ_S > 0 for some |S| ≥ 2); voter sets that move the reading toward σ (G_K > 1e-9); smallest such set; set-only; sign of Φ from voter sets; the triples that the three-number test u² c + u B > A predicts; Φ_sa (the sign-aware winner of #1520 by the formulas); its sign.

| rule | p | q | eta | kind | sigma | F < P1 < theta | singles toward sigma | some interaction toward sigma | voter sets that move the reading toward sigma | smallest set | set-only | sign (voter sets) | triples (A, B, c test) | Phi_sa | sign |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R3_10000000 | 0.05 | 0.3 | 0.04 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.322708e-04 | + |
| R3_10000000 | 0.05 | 0.3 | 0.1 | grid | 1 | no | --- | yes | - | - | no | pos | - | 7.199786e-04 | + |
| R3_10000000 | 0.05 | 0.3 | 0.16 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.570208e-03 | + |
| R3_10000000 | 0.05 | 0.3 | 0.2 | grid | 1 | no | --- | yes | - | - | no | pos | - | 2.168280e-03 | + |
| R3_10000000 | 0.05 | 0.3 | 0.24 | grid | 1 | no | --- | yes | - | - | no | pos | - | 2.710011e-03 | + |
| R3_10000000 | 0.05 | 0.3 | 0.28 | grid | 1 | no | --- | yes | - | - | no | pos | - | 3.124801e-03 | + |
| R3_10000000 | 0.05 | 0.3 | 0.32 | grid | 1 | no | --- | yes | - | - | no | pos | - | 3.341566e-03 | + |
| R3_10000000 | 0.05 | 0.3 | 0.36 | grid | 1 | no | --- | yes | - | - | no | pos | - | 3.289292e-03 | + |
| R3_10000000 | 0.05 | 0.3 | 0.4 | grid | 0 | yes | +++ | yes | 0 1 2 01 02 12 012 | 1 | no | neg | 012 | -3.847818e-02 | - |
| R3_10000000 | 0.05 | 0.3 | 0.44 | grid | 0 | yes | +++ | yes | 0 1 2 01 02 12 012 | 1 | no | neg | 012 | -2.191784e-02 | - |
| R3_10000000 | 0.2 | 0.12 | 0.04 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.095962e-04 | + |
| R3_10000000 | 0.2 | 0.12 | 0.1 | grid | 1 | no | --- | yes | - | - | no | pos | - | 5.963630e-04 | + |
| R3_10000000 | 0.2 | 0.12 | 0.16 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.299998e-03 | + |
| R3_10000000 | 0.2 | 0.12 | 0.2 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.794539e-03 | + |
| R3_10000000 | 0.2 | 0.12 | 0.24 | grid | 1 | no | --- | yes | - | - | no | pos | - | 2.242178e-03 | + |
| R3_10000000 | 0.2 | 0.12 | 0.28 | grid | 1 | no | --- | yes | - | - | no | pos | - | 2.584690e-03 | + |
| R3_10000000 | 0.2 | 0.12 | 0.32 | grid | 1 | no | --- | yes | - | - | no | pos | - | 2.763543e-03 | + |
| R3_10000000 | 0.2 | 0.12 | 0.36 | grid | 0 | yes | +++ | yes | 0 1 2 01 02 12 012 | 1 | no | neg | 012 | -7.612508e-02 | - |
| R3_10000000 | 0.2 | 0.12 | 0.4 | grid | 0 | yes | +++ | yes | 0 1 2 01 02 12 012 | 1 | no | neg | 012 | -5.160625e-02 | - |
| R3_10000000 | 0.2 | 0.12 | 0.44 | grid | 0 | yes | +++ | yes | 0 1 2 01 02 12 012 | 1 | no | neg | 012 | -2.922378e-02 | - |
| R3_10000000 | 0.33 | 0.36 | 0.04 | grid | 1 | no | --- | yes | - | - | no | pos | - | 6.106204e-05 | + |
| R3_10000000 | 0.33 | 0.36 | 0.1 | grid | 1 | no | --- | yes | - | - | no | pos | - | 3.321343e-04 | + |
| R3_10000000 | 0.33 | 0.36 | 0.16 | grid | 1 | no | --- | yes | - | - | no | pos | - | 7.235927e-04 | + |
| R3_10000000 | 0.33 | 0.36 | 0.2 | grid | 1 | no | --- | yes | - | - | no | pos | - | 9.984463e-04 | + |
| R3_10000000 | 0.33 | 0.36 | 0.24 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.247026e-03 | + |
| R3_10000000 | 0.33 | 0.36 | 0.28 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.437078e-03 | + |
| R3_10000000 | 0.33 | 0.36 | 0.32 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.536238e-03 | + |
| R3_10000000 | 0.33 | 0.36 | 0.36 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.512173e-03 | + |
| R3_10000000 | 0.33 | 0.36 | 0.4 | grid | 0 | yes | +++ | yes | 0 1 2 01 02 12 012 | 1 | no | neg | 012 | -1.140798e-02 | - |
| R3_10000000 | 0.33 | 0.36 | 0.44 | grid | 0 | yes | +++ | yes | 0 1 2 01 02 12 012 | 1 | no | neg | 012 | -6.418428e-03 | - |
| R3_01000000 | 0.05 | 0.3 | 0.04 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -1.180912e-02 | - |
| R3_01000000 | 0.05 | 0.3 | 0.1 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -2.424992e-02 | - |
| R3_01000000 | 0.05 | 0.3 | 0.16 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -3.127088e-02 | - |
| R3_01000000 | 0.05 | 0.3 | 0.2 | grid | 0 | yes | -++ | yes | 1 2 12 012 | 1 | no | neg | 012 | -3.335452e-02 | - |
| R3_01000000 | 0.05 | 0.3 | 0.24 | grid | 0 | yes | -++ | yes | 1 2 12 012 | 1 | no | neg | 012 | -3.359538e-02 | - |
| R3_01000000 | 0.05 | 0.3 | 0.28 | grid | 0 | yes | -++ | yes | 1 2 12 012 | 1 | no | neg | 012 | -3.215987e-02 | - |
| R3_01000000 | 0.05 | 0.3 | 0.32 | grid | 0 | yes | -++ | yes | 1 2 12 012 | 1 | no | neg | 012 | -2.919037e-02 | - |
| R3_01000000 | 0.05 | 0.3 | 0.36 | grid | 0 | yes | -++ | yes | 1 2 12 012 | 1 | no | neg | 012 | -2.481170e-02 | - |
| R3_01000000 | 0.05 | 0.3 | 0.4 | grid | 0 | yes | -++ | yes | 1 2 12 012 | 1 | no | neg | 012 | -1.913759e-02 | - |
| R3_01000000 | 0.05 | 0.3 | 0.44 | grid | 0 | yes | -++ | yes | 1 2 12 012 | 1 | no | neg | 012 | -1.227668e-02 | - |
| R3_01000000 | 0.2 | 0.12 | 0.04 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -1.568496e-02 | - |
| R3_01000000 | 0.2 | 0.12 | 0.1 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -3.231677e-02 | - |
| R3_01000000 | 0.2 | 0.12 | 0.16 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -4.176564e-02 | - |
| R3_01000000 | 0.2 | 0.12 | 0.2 | grid | 0 | yes | -++ | yes | 1 2 12 012 | 1 | no | neg | 012 | -4.458421e-02 | - |
| R3_01000000 | 0.2 | 0.12 | 0.24 | grid | 0 | yes | -++ | yes | 1 2 12 012 | 1 | no | neg | 012 | -4.491749e-02 | - |
| R3_01000000 | 0.2 | 0.12 | 0.28 | grid | 0 | yes | -++ | yes | 1 2 12 012 | 1 | no | neg | 012 | -4.298616e-02 | - |
| R3_01000000 | 0.2 | 0.12 | 0.32 | grid | 0 | yes | -++ | yes | 1 2 12 012 | 1 | no | neg | 012 | -3.898655e-02 | - |
| R3_01000000 | 0.2 | 0.12 | 0.36 | grid | 0 | yes | -++ | yes | 1 2 12 012 | 1 | no | neg | 012 | -3.309747e-02 | - |
| R3_01000000 | 0.2 | 0.12 | 0.4 | grid | 0 | yes | -++ | yes | 1 2 12 012 | 1 | no | neg | 012 | -2.548673e-02 | - |
| R3_01000000 | 0.2 | 0.12 | 0.44 | grid | 0 | yes | -++ | yes | 1 2 12 012 | 1 | no | neg | 012 | -1.631732e-02 | - |
| R3_01000000 | 0.33 | 0.36 | 0.04 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -3.430557e-03 | - |
| R3_01000000 | 0.33 | 0.36 | 0.1 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -7.096171e-03 | - |
| R3_01000000 | 0.33 | 0.36 | 0.16 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -9.194166e-03 | - |
| R3_01000000 | 0.33 | 0.36 | 0.2 | grid | 0 | yes | -++ | yes | 1 2 12 012 | 1 | no | neg | 012 | -9.823220e-03 | - |
| R3_01000000 | 0.33 | 0.36 | 0.24 | grid | 0 | yes | -++ | yes | 1 2 12 012 | 1 | no | neg | 012 | -9.899004e-03 | - |
| R3_01000000 | 0.33 | 0.36 | 0.28 | grid | 0 | yes | -++ | yes | 1 2 12 012 | 1 | no | neg | 012 | -9.469865e-03 | - |
| R3_01000000 | 0.33 | 0.36 | 0.32 | grid | 0 | yes | -++ | yes | 1 2 12 012 | 1 | no | neg | 012 | -8.580710e-03 | - |
| R3_01000000 | 0.33 | 0.36 | 0.36 | grid | 0 | yes | -++ | yes | 1 2 12 012 | 1 | no | neg | 012 | -7.274005e-03 | - |
| R3_01000000 | 0.33 | 0.36 | 0.4 | grid | 0 | yes | -++ | yes | 1 2 12 012 | 1 | no | neg | 012 | -5.590711e-03 | - |
| R3_01000000 | 0.33 | 0.36 | 0.44 | grid | 0 | yes | -++ | yes | 1 2 12 012 | 1 | no | neg | 012 | -3.571151e-03 | - |
| R3_01100000 | 0.05 | 0.3 | 0.04 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -1.545723e-02 | - |
| R3_01100000 | 0.05 | 0.3 | 0.1 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -3.083949e-02 | - |
| R3_01100000 | 0.05 | 0.3 | 0.16 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -3.861291e-02 | - |
| R3_01100000 | 0.05 | 0.3 | 0.2 | grid | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -4.037642e-02 | - |
| R3_01100000 | 0.05 | 0.3 | 0.24 | grid | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -3.985932e-02 | - |
| R3_01100000 | 0.05 | 0.3 | 0.28 | grid | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -3.737844e-02 | - |
| R3_01100000 | 0.05 | 0.3 | 0.32 | grid | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -3.320365e-02 | - |
| R3_01100000 | 0.05 | 0.3 | 0.36 | grid | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -2.757747e-02 | - |
| R3_01100000 | 0.05 | 0.3 | 0.4 | grid | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -2.073547e-02 | - |
| R3_01100000 | 0.05 | 0.3 | 0.44 | grid | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -1.292482e-02 | - |
| R3_01100000 | 0.2 | 0.12 | 0.04 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -2.055287e-02 | - |
| R3_01100000 | 0.2 | 0.12 | 0.1 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -4.121814e-02 | - |
| R3_01100000 | 0.2 | 0.12 | 0.16 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -5.180250e-02 | - |
| R3_01100000 | 0.2 | 0.12 | 0.2 | grid | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -5.424723e-02 | - |
| R3_01100000 | 0.2 | 0.12 | 0.24 | grid | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -5.357875e-02 | - |
| R3_01100000 | 0.2 | 0.12 | 0.28 | grid | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -5.021953e-02 | - |
| R3_01100000 | 0.2 | 0.12 | 0.32 | grid | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -4.454835e-02 | - |
| R3_01100000 | 0.2 | 0.12 | 0.36 | grid | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -3.691992e-02 | - |
| R3_01100000 | 0.2 | 0.12 | 0.4 | grid | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -2.768405e-02 | - |
| R3_01100000 | 0.2 | 0.12 | 0.44 | grid | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -1.720256e-02 | - |
| R3_01100000 | 0.33 | 0.36 | 0.04 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -4.500898e-03 | - |
| R3_01100000 | 0.33 | 0.36 | 0.1 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -9.078650e-03 | - |
| R3_01100000 | 0.33 | 0.36 | 0.16 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -1.145429e-02 | - |
| R3_01100000 | 0.33 | 0.36 | 0.2 | grid | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -1.201105e-02 | - |
| R3_01100000 | 0.33 | 0.36 | 0.24 | grid | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -1.186679e-02 | - |
| R3_01100000 | 0.33 | 0.36 | 0.28 | grid | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -1.111521e-02 | - |
| R3_01100000 | 0.33 | 0.36 | 0.32 | grid | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -9.844412e-03 | - |
| R3_01100000 | 0.33 | 0.36 | 0.36 | grid | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -8.139636e-03 | - |
| R3_01100000 | 0.33 | 0.36 | 0.4 | grid | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -6.085725e-03 | - |
| R3_01100000 | 0.33 | 0.36 | 0.44 | grid | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -3.769240e-03 | - |
| R3_11100000 | 0.05 | 0.3 | 0.04 | grid | 1 | no | --- | yes | - | - | no | pos | - | 6.684775e-03 | + |
| R3_11100000 | 0.05 | 0.3 | 0.1 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.414183e-02 | + |
| R3_11100000 | 0.05 | 0.3 | 0.16 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.858694e-02 | + |
| R3_11100000 | 0.05 | 0.3 | 0.2 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.996302e-02 | + |
| R3_11100000 | 0.05 | 0.3 | 0.24 | grid | 1 | no | --- | yes | - | - | no | pos | - | 2.015616e-02 | + |
| R3_11100000 | 0.05 | 0.3 | 0.28 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.925806e-02 | + |
| R3_11100000 | 0.05 | 0.3 | 0.32 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.737338e-02 | + |
| R3_11100000 | 0.05 | 0.3 | 0.36 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.461796e-02 | + |
| R3_11100000 | 0.05 | 0.3 | 0.4 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.111730e-02 | + |
| R3_11100000 | 0.05 | 0.3 | 0.44 | grid | 1 | no | --- | yes | - | - | no | pos | - | 7.005110e-03 | + |
| R3_11100000 | 0.2 | 0.12 | 0.04 | grid | 1 | no | --- | yes | - | - | no | pos | - | 5.094031e-03 | + |
| R3_11100000 | 0.2 | 0.12 | 0.1 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.074179e-02 | + |
| R3_11100000 | 0.2 | 0.12 | 0.16 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.408573e-02 | + |
| R3_11100000 | 0.2 | 0.12 | 0.2 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.511299e-02 | + |
| R3_11100000 | 0.2 | 0.12 | 0.24 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.524983e-02 | + |
| R3_11100000 | 0.2 | 0.12 | 0.28 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.456783e-02 | + |
| R3_11100000 | 0.2 | 0.12 | 0.32 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.314628e-02 | + |
| R3_11100000 | 0.2 | 0.12 | 0.36 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.107084e-02 | + |
| R3_11100000 | 0.2 | 0.12 | 0.4 | grid | 1 | no | --- | yes | - | - | no | pos | - | 8.432263e-03 | + |
| R3_11100000 | 0.2 | 0.12 | 0.44 | grid | 1 | no | --- | yes | - | - | no | pos | - | 5.325222e-03 | + |
| R3_11100000 | 0.33 | 0.36 | 0.04 | grid | 1 | no | --- | yes | - | - | no | pos | - | 2.595249e-03 | + |
| R3_11100000 | 0.33 | 0.36 | 0.1 | grid | 1 | no | --- | yes | - | - | no | pos | - | 5.451564e-03 | + |
| R3_11100000 | 0.33 | 0.36 | 0.16 | grid | 1 | no | --- | yes | - | - | no | pos | - | 7.130048e-03 | + |
| R3_11100000 | 0.33 | 0.36 | 0.2 | grid | 1 | no | --- | yes | - | - | no | pos | - | 7.641852e-03 | + |
| R3_11100000 | 0.33 | 0.36 | 0.24 | grid | 1 | no | --- | yes | - | - | no | pos | - | 7.706896e-03 | + |
| R3_11100000 | 0.33 | 0.36 | 0.28 | grid | 1 | no | --- | yes | - | - | no | pos | - | 7.362274e-03 | + |
| R3_11100000 | 0.33 | 0.36 | 0.32 | grid | 1 | no | --- | yes | - | - | no | pos | - | 6.647665e-03 | + |
| R3_11100000 | 0.33 | 0.36 | 0.36 | grid | 1 | no | --- | yes | - | - | no | pos | - | 5.604761e-03 | + |
| R3_11100000 | 0.33 | 0.36 | 0.4 | grid | 1 | no | --- | yes | - | - | no | pos | - | 4.276732e-03 | + |
| R3_11100000 | 0.33 | 0.36 | 0.44 | grid | 1 | no | --- | yes | - | - | no | pos | - | 2.707720e-03 | + |
| R3_00010000 | 0.05 | 0.3 | 0.04 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -3.276705e-04 | - |
| R3_00010000 | 0.05 | 0.3 | 0.1 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -1.778044e-03 | - |
| R3_00010000 | 0.05 | 0.3 | 0.16 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -3.860189e-03 | - |
| R3_00010000 | 0.05 | 0.3 | 0.2 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -5.313234e-03 | - |
| R3_00010000 | 0.05 | 0.3 | 0.24 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -6.620831e-03 | - |
| R3_00010000 | 0.05 | 0.3 | 0.28 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -7.616017e-03 | - |
| R3_00010000 | 0.05 | 0.3 | 0.32 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -8.133085e-03 | - |
| R3_00010000 | 0.05 | 0.3 | 0.36 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -8.006164e-03 | - |
| R3_00010000 | 0.05 | 0.3 | 0.4 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -7.067003e-03 | - |
| R3_00010000 | 0.05 | 0.3 | 0.44 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -5.141835e-03 | - |
| R3_00010000 | 0.2 | 0.12 | 0.04 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -4.340419e-04 | - |
| R3_00010000 | 0.2 | 0.12 | 0.1 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -2.356019e-03 | - |
| R3_00010000 | 0.2 | 0.12 | 0.16 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -5.117477e-03 | - |
| R3_00010000 | 0.2 | 0.12 | 0.2 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -7.046287e-03 | - |
| R3_00010000 | 0.2 | 0.12 | 0.24 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -8.783345e-03 | - |
| R3_00010000 | 0.2 | 0.12 | 0.28 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -1.010638e-02 | - |
| R3_00010000 | 0.2 | 0.12 | 0.32 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -1.079439e-02 | - |
| R3_00010000 | 0.2 | 0.12 | 0.36 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -1.062612e-02 | - |
| R3_00010000 | 0.2 | 0.12 | 0.4 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -9.377798e-03 | - |
| R3_00010000 | 0.2 | 0.12 | 0.44 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -6.819920e-03 | - |
| R3_00010000 | 0.33 | 0.36 | 0.04 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -9.462155e-05 | - |
| R3_00010000 | 0.33 | 0.36 | 0.1 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -5.138199e-04 | - |
| R3_00010000 | 0.33 | 0.36 | 0.16 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -1.116720e-03 | - |
| R3_00010000 | 0.33 | 0.36 | 0.2 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -1.538275e-03 | - |
| R3_00010000 | 0.33 | 0.36 | 0.24 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -1.918257e-03 | - |
| R3_00010000 | 0.33 | 0.36 | 0.28 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -2.207917e-03 | - |
| R3_00010000 | 0.33 | 0.36 | 0.32 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -2.358679e-03 | - |
| R3_00010000 | 0.33 | 0.36 | 0.36 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -2.321921e-03 | - |
| R3_00010000 | 0.33 | 0.36 | 0.4 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -2.048644e-03 | - |
| R3_00010000 | 0.33 | 0.36 | 0.44 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -1.489015e-03 | - |
| R3_10010000 | 0.05 | 0.3 | 0.04 | grid | 1 | no | --- | yes | - | - | no | pos | - | 3.541631e-03 | + |
| R3_10010000 | 0.05 | 0.3 | 0.1 | grid | 1 | no | --- | yes | - | - | no | pos | - | 6.745534e-03 | + |
| R3_10010000 | 0.05 | 0.3 | 0.16 | grid | 1 | no | --- | yes | - | - | no | pos | - | 7.820705e-03 | + |
| R3_10010000 | 0.05 | 0.3 | 0.2 | grid | 1 | no | --- | yes | - | - | no | pos | - | 7.610089e-03 | + |
| R3_10010000 | 0.05 | 0.3 | 0.24 | grid | 1 | no | --- | yes | - | - | no | pos | - | 6.849392e-03 | + |
| R3_10010000 | 0.05 | 0.3 | 0.28 | grid | 1 | no | --- | yes | - | - | no | pos | - | 5.707350e-03 | + |
| R3_10010000 | 0.05 | 0.3 | 0.32 | grid | 1 | no | --- | yes | - | - | no | pos | - | 4.352788e-03 | + |
| R3_10010000 | 0.05 | 0.3 | 0.36 | grid | 1 | no | --- | yes | - | - | no | pos | - | 2.952143e-03 | + |
| R3_10010000 | 0.05 | 0.3 | 0.4 | grid | 0 | yes | +++ | yes | 0 1 2 01 02 12 012 | 1 | no | neg | 012 | -2.652136e-02 | - |
| R3_10010000 | 0.05 | 0.3 | 0.44 | grid | 0 | yes | +++ | yes | 0 1 2 01 02 12 012 | 1 | no | neg | 012 | -1.483173e-02 | - |
| R3_10010000 | 0.2 | 0.12 | 0.04 | grid | 1 | no | --- | yes | - | - | no | pos | - | 2.828826e-03 | + |
| R3_10010000 | 0.2 | 0.12 | 0.1 | grid | 1 | no | --- | yes | - | - | no | pos | - | 5.379102e-03 | + |
| R3_10010000 | 0.2 | 0.12 | 0.16 | grid | 1 | no | --- | yes | - | - | no | pos | - | 6.232057e-03 | + |
| R3_10010000 | 0.2 | 0.12 | 0.2 | grid | 1 | no | --- | yes | - | - | no | pos | - | 6.063980e-03 | + |
| R3_10010000 | 0.2 | 0.12 | 0.24 | grid | 1 | no | --- | yes | - | - | no | pos | - | 5.459197e-03 | + |
| R3_10010000 | 0.2 | 0.12 | 0.28 | grid | 1 | no | --- | yes | - | - | no | pos | - | 4.551177e-03 | + |
| R3_10010000 | 0.2 | 0.12 | 0.32 | grid | 1 | no | --- | yes | - | - | no | pos | - | 3.473330e-03 | + |
| R3_10010000 | 0.2 | 0.12 | 0.36 | grid | 0 | yes | +++ | yes | 0 1 2 01 02 12 012 | 1 | no | neg | 012 | -5.355477e-02 | - |
| R3_10010000 | 0.2 | 0.12 | 0.4 | grid | 0 | yes | +++ | yes | 0 1 2 01 02 12 012 | 1 | no | neg | 012 | -3.550629e-02 | - |
| R3_10010000 | 0.2 | 0.12 | 0.44 | grid | 0 | yes | +++ | yes | 0 1 2 01 02 12 012 | 1 | no | neg | 012 | -1.975659e-02 | - |
| R3_10010000 | 0.33 | 0.36 | 0.04 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.512693e-03 | + |
| R3_10010000 | 0.33 | 0.36 | 0.1 | grid | 1 | no | --- | yes | - | - | no | pos | - | 2.870804e-03 | + |
| R3_10010000 | 0.33 | 0.36 | 0.16 | grid | 1 | no | --- | yes | - | - | no | pos | - | 3.323372e-03 | + |
| R3_10010000 | 0.33 | 0.36 | 0.2 | grid | 1 | no | --- | yes | - | - | no | pos | - | 3.233743e-03 | + |
| R3_10010000 | 0.33 | 0.36 | 0.24 | grid | 1 | no | --- | yes | - | - | no | pos | - | 2.912240e-03 | + |
| R3_10010000 | 0.33 | 0.36 | 0.28 | grid | 1 | no | --- | yes | - | - | no | pos | - | 2.429357e-03 | + |
| R3_10010000 | 0.33 | 0.36 | 0.32 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.855520e-03 | + |
| R3_10010000 | 0.33 | 0.36 | 0.36 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.260557e-03 | + |
| R3_10010000 | 0.33 | 0.36 | 0.4 | grid | 0 | yes | +++ | yes | 0 1 2 01 02 12 012 | 1 | no | neg | 012 | -7.826931e-03 | - |
| R3_10010000 | 0.33 | 0.36 | 0.44 | grid | 0 | yes | +++ | yes | 0 1 2 01 02 12 012 | 1 | no | neg | 012 | -4.332470e-03 | - |
| R3_11010000 | 0.05 | 0.3 | 0.04 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -7.796688e-03 | - |
| R3_11010000 | 0.05 | 0.3 | 0.1 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -1.571176e-02 | - |
| R3_11010000 | 0.05 | 0.3 | 0.16 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -1.977922e-02 | - |
| R3_11010000 | 0.05 | 0.3 | 0.2 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -2.070166e-02 | - |
| R3_11010000 | 0.05 | 0.3 | 0.24 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -2.041375e-02 | - |
| R3_11010000 | 0.05 | 0.3 | 0.28 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -1.908872e-02 | - |
| R3_11010000 | 0.05 | 0.3 | 0.32 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -1.688707e-02 | - |
| R3_11010000 | 0.05 | 0.3 | 0.36 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -1.395871e-02 | - |
| R3_11010000 | 0.05 | 0.3 | 0.4 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -1.044548e-02 | - |
| R3_11010000 | 0.05 | 0.3 | 0.44 | grid | 0 | yes | -++ | yes | 1 2 01 02 12 012 | 1 | no | neg | 012 | -2.019850e-02 | - |
| R3_11010000 | 0.2 | 0.12 | 0.04 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -1.034732e-02 | - |
| R3_11010000 | 0.2 | 0.12 | 0.1 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -2.091121e-02 | - |
| R3_11010000 | 0.2 | 0.12 | 0.16 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -2.639116e-02 | - |
| R3_11010000 | 0.2 | 0.12 | 0.2 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -2.765972e-02 | - |
| R3_11010000 | 0.2 | 0.12 | 0.24 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -2.730249e-02 | - |
| R3_11010000 | 0.2 | 0.12 | 0.28 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -2.554419e-02 | - |
| R3_11010000 | 0.2 | 0.12 | 0.32 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -2.259733e-02 | - |
| R3_11010000 | 0.2 | 0.12 | 0.36 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -1.866544e-02 | - |
| R3_11010000 | 0.2 | 0.12 | 0.4 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -1.394648e-02 | - |
| R3_11010000 | 0.2 | 0.12 | 0.44 | grid | 0 | yes | -++ | yes | 1 2 01 02 12 012 | 1 | no | neg | 012 | -2.704271e-02 | - |
| R3_11010000 | 0.33 | 0.36 | 0.04 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -2.260814e-03 | - |
| R3_11010000 | 0.33 | 0.36 | 0.1 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -4.583148e-03 | - |
| R3_11010000 | 0.33 | 0.36 | 0.16 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -5.798174e-03 | - |
| R3_11010000 | 0.33 | 0.36 | 0.2 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -6.083661e-03 | - |
| R3_11010000 | 0.33 | 0.36 | 0.24 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -6.008993e-03 | - |
| R3_11010000 | 0.33 | 0.36 | 0.28 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -5.622740e-03 | - |
| R3_11010000 | 0.33 | 0.36 | 0.32 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -4.971930e-03 | - |
| R3_11010000 | 0.33 | 0.36 | 0.36 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -4.102609e-03 | - |
| R3_11010000 | 0.33 | 0.36 | 0.4 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -3.060390e-03 | - |
| R3_11010000 | 0.33 | 0.36 | 0.44 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -1.890994e-03 | - |
| R3_01110000 | 0.05 | 0.3 | 0.04 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -1.577307e-02 | - |
| R3_01110000 | 0.05 | 0.3 | 0.1 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -3.247156e-02 | - |
| R3_01110000 | 0.05 | 0.3 | 0.16 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -4.202703e-02 | - |
| R3_01110000 | 0.05 | 0.3 | 0.2 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -4.500227e-02 | - |
| R3_01110000 | 0.05 | 0.3 | 0.24 | grid | 0 | no | --+ | yes | 2 02 12 | 1 | no | neg | - | -4.558266e-02 | - |
| R3_01110000 | 0.05 | 0.3 | 0.28 | grid | 0 | no | --+ | yes | 2 02 12 | 1 | no | neg | - | -4.397628e-02 | - |
| R3_01110000 | 0.05 | 0.3 | 0.32 | grid | 0 | no | --+ | yes | 2 02 12 | 1 | no | neg | - | -4.033035e-02 | - |
| R3_01110000 | 0.05 | 0.3 | 0.36 | grid | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -3.473411e-02 | - |
| R3_01110000 | 0.05 | 0.3 | 0.4 | grid | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -2.722541e-02 | - |
| R3_01110000 | 0.05 | 0.3 | 0.44 | grid | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -1.780098e-02 | - |
| R3_01110000 | 0.2 | 0.12 | 0.04 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -2.097471e-02 | - |
| R3_01110000 | 0.2 | 0.12 | 0.1 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -4.342715e-02 | - |
| R3_01110000 | 0.2 | 0.12 | 0.16 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -5.648141e-02 | - |
| R3_01110000 | 0.2 | 0.12 | 0.2 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -6.062791e-02 | - |
| R3_01110000 | 0.2 | 0.12 | 0.24 | grid | 0 | no | --+ | yes | 2 02 12 | 1 | no | neg | - | -6.150544e-02 | - |
| R3_01110000 | 0.2 | 0.12 | 0.28 | grid | 0 | no | --+ | yes | 2 02 12 | 1 | no | neg | - | -5.936682e-02 | - |
| R3_01110000 | 0.2 | 0.12 | 0.32 | grid | 0 | no | --+ | yes | 2 02 12 | 1 | no | neg | - | -5.440598e-02 | - |
| R3_01110000 | 0.2 | 0.12 | 0.36 | grid | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -4.676353e-02 | - |
| R3_01110000 | 0.2 | 0.12 | 0.4 | grid | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -3.653507e-02 | - |
| R3_01110000 | 0.2 | 0.12 | 0.44 | grid | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -2.378178e-02 | - |
| R3_01110000 | 0.33 | 0.36 | 0.04 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -4.593755e-03 | - |
| R3_01110000 | 0.33 | 0.36 | 0.1 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -9.571805e-03 | - |
| R3_01110000 | 0.33 | 0.36 | 0.16 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -1.251101e-02 | - |
| R3_01110000 | 0.33 | 0.36 | 0.2 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -1.345979e-02 | - |
| R3_01110000 | 0.33 | 0.36 | 0.24 | grid | 0 | no | --+ | yes | 2 02 12 | 1 | no | neg | - | -1.367160e-02 | - |
| R3_01110000 | 0.33 | 0.36 | 0.28 | grid | 0 | no | --+ | yes | 2 02 12 | 1 | no | neg | - | -1.319790e-02 | - |
| R3_01110000 | 0.33 | 0.36 | 0.32 | grid | 0 | no | --+ | yes | 2 02 12 | 1 | no | neg | - | -1.208233e-02 | - |
| R3_01110000 | 0.33 | 0.36 | 0.36 | grid | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -1.036180e-02 | - |
| R3_01110000 | 0.33 | 0.36 | 0.4 | grid | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -8.067850e-03 | - |
| R3_01110000 | 0.33 | 0.36 | 0.44 | grid | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -5.228101e-03 | - |
| R3_01101000 | 0.05 | 0.05 | 0.15 | grid | 0 | no | --- | yes | - | - | no | pos | - | 5.750928e-02 | + |
| R3_01101000 | 0.05 | 0.05 | 0.19 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.139698e-03 | + |
| R3_01101000 | 0.05 | 0.05 | 0.2 | grid | 0 | yes | --- | yes | 012 | 3 | yes | neg | 012 | -9.952595e-03 | - |
| R3_01101000 | 0.05 | 0.05 | 0.22 | grid | 0 | yes | --- | yes | 012 | 3 | yes | neg | 012 | -2.896587e-02 | - |
| R3_01101000 | 0.05 | 0.05 | 0.24 | grid | 0 | yes | --- | yes | 012 | 3 | yes | neg | 012 | -4.410574e-02 | - |
| R3_01101000 | 0.05 | 0.05 | 0.26 | grid | 1 | no | +++ | yes | 0 1 2 01 02 12 | 1 | no | neg | - | -4.182554e-02 | - |
| R3_01101000 | 0.05 | 0.05 | 0.28 | grid | 1 | no | +++ | yes | 0 1 2 | 1 | no | neg | - | -2.750988e-02 | - |
| R3_01101000 | 0.05 | 0.05 | 0.3 | grid | 1 | no | +++ | yes | 0 1 2 | 1 | no | neg | - | -1.536966e-02 | - |
| R3_01101000 | 0.05 | 0.05 | 0.32 | grid | 1 | no | +++ | yes | 0 1 2 | 1 | no | neg | - | -5.423870e-03 | - |
| R3_01101000 | 0.05 | 0.05 | 0.34 | grid | 1 | no | --- | yes | - | - | no | pos | - | 2.356139e-03 | + |
| R3_01101000 | 0.05 | 0.05 | 0.36 | grid | 1 | no | --- | yes | - | - | no | pos | - | 8.037681e-03 | + |
| R3_01101000 | 0.1 | 0.2 | 0.15 | grid | 0 | no | --- | yes | - | - | no | pos | - | 3.043146e-02 | + |
| R3_01101000 | 0.1 | 0.2 | 0.19 | grid | 0 | no | --- | yes | - | - | no | pos | - | 6.049313e-04 | + |
| R3_01101000 | 0.1 | 0.2 | 0.2 | grid | 0 | yes | --- | yes | 012 | 3 | yes | neg | 012 | -5.286312e-03 | - |
| R3_01101000 | 0.1 | 0.2 | 0.22 | grid | 0 | yes | --- | yes | 012 | 3 | yes | neg | 012 | -1.540468e-02 | - |
| R3_01101000 | 0.1 | 0.2 | 0.24 | grid | 0 | yes | --- | yes | 012 | 3 | yes | neg | 012 | -2.348201e-02 | - |
| R3_01101000 | 0.1 | 0.2 | 0.26 | grid | 1 | no | +++ | yes | 0 1 2 01 02 12 | 1 | no | neg | - | -2.230839e-02 | - |
| R3_01101000 | 0.1 | 0.2 | 0.28 | grid | 1 | no | +++ | yes | 0 1 2 | 1 | no | neg | - | -1.464773e-02 | - |
| R3_01101000 | 0.1 | 0.2 | 0.3 | grid | 1 | no | +++ | yes | 0 1 2 | 1 | no | neg | - | -8.172331e-03 | - |
| R3_01101000 | 0.1 | 0.2 | 0.32 | grid | 1 | no | +++ | yes | 0 1 2 | 1 | no | neg | - | -2.880805e-03 | - |
| R3_01101000 | 0.1 | 0.2 | 0.34 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.250360e-03 | + |
| R3_01101000 | 0.1 | 0.2 | 0.36 | grid | 1 | no | --- | yes | - | - | no | pos | - | 4.262756e-03 | + |
| R3_01101000 | 0.25 | 0.1 | 0.15 | grid | 0 | no | --- | yes | - | - | no | pos | - | 2.680035e-02 | + |
| R3_01101000 | 0.25 | 0.1 | 0.19 | grid | 0 | no | --- | yes | - | - | no | pos | - | 5.382017e-04 | + |
| R3_01101000 | 0.25 | 0.1 | 0.2 | grid | 0 | yes | --- | yes | 012 | 3 | yes | neg | 012 | -4.713779e-03 | - |
| R3_01101000 | 0.25 | 0.1 | 0.22 | grid | 0 | yes | --- | yes | 012 | 3 | yes | neg | 012 | -1.379251e-02 | - |
| R3_01101000 | 0.25 | 0.1 | 0.24 | grid | 0 | yes | --- | yes | 012 | 3 | yes | neg | 012 | -2.109780e-02 | - |
| R3_01101000 | 0.25 | 0.1 | 0.26 | grid | 1 | no | +++ | yes | 0 1 2 01 02 12 | 1 | no | neg | - | -2.012534e-02 | - |
| R3_01101000 | 0.25 | 0.1 | 0.28 | grid | 1 | no | +++ | yes | 0 1 2 | 1 | no | neg | - | -1.315011e-02 | - |
| R3_01101000 | 0.25 | 0.1 | 0.3 | grid | 1 | no | +++ | yes | 0 1 2 | 1 | no | neg | - | -7.307844e-03 | - |
| R3_01101000 | 0.25 | 0.1 | 0.32 | grid | 1 | no | +++ | yes | 0 1 2 | 1 | no | neg | - | -2.567968e-03 | - |
| R3_01101000 | 0.25 | 0.1 | 0.34 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.111865e-03 | + |
| R3_01101000 | 0.25 | 0.1 | 0.36 | grid | 1 | no | --- | yes | - | - | no | pos | - | 3.783790e-03 | + |
| R3_00011000 | 0.05 | 0.3 | 0.04 | grid | 0 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_00011000 | 0.05 | 0.3 | 0.1 | grid | 0 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_00011000 | 0.05 | 0.3 | 0.16 | grid | 0 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_00011000 | 0.05 | 0.3 | 0.2 | grid | 0 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_00011000 | 0.05 | 0.3 | 0.24 | grid | 0 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_00011000 | 0.05 | 0.3 | 0.28 | grid | 0 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_00011000 | 0.05 | 0.3 | 0.32 | grid | 0 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_00011000 | 0.05 | 0.3 | 0.36 | grid | 0 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_00011000 | 0.05 | 0.3 | 0.4 | grid | 0 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_00011000 | 0.05 | 0.3 | 0.44 | grid | 0 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_00011000 | 0.2 | 0.12 | 0.04 | grid | 0 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_00011000 | 0.2 | 0.12 | 0.1 | grid | 0 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_00011000 | 0.2 | 0.12 | 0.16 | grid | 0 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_00011000 | 0.2 | 0.12 | 0.2 | grid | 0 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_00011000 | 0.2 | 0.12 | 0.24 | grid | 0 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_00011000 | 0.2 | 0.12 | 0.28 | grid | 0 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_00011000 | 0.2 | 0.12 | 0.32 | grid | 0 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_00011000 | 0.2 | 0.12 | 0.36 | grid | 0 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_00011000 | 0.2 | 0.12 | 0.4 | grid | 0 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_00011000 | 0.2 | 0.12 | 0.44 | grid | 0 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_00011000 | 0.33 | 0.36 | 0.04 | grid | 0 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_00011000 | 0.33 | 0.36 | 0.1 | grid | 0 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_00011000 | 0.33 | 0.36 | 0.16 | grid | 0 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_00011000 | 0.33 | 0.36 | 0.2 | grid | 0 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_00011000 | 0.33 | 0.36 | 0.24 | grid | 0 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_00011000 | 0.33 | 0.36 | 0.28 | grid | 0 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_00011000 | 0.33 | 0.36 | 0.32 | grid | 0 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_00011000 | 0.33 | 0.36 | 0.36 | grid | 0 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_00011000 | 0.33 | 0.36 | 0.4 | grid | 0 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_00011000 | 0.33 | 0.36 | 0.44 | grid | 0 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_10011000 | 0.05 | 0.3 | 0.04 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.808624e-04 | + |
| R3_10011000 | 0.05 | 0.3 | 0.1 | grid | 1 | no | --- | yes | - | - | no | pos | - | 9.846353e-04 | + |
| R3_10011000 | 0.05 | 0.3 | 0.16 | grid | 1 | no | --- | yes | - | - | no | pos | - | 2.148332e-03 | + |
| R3_10011000 | 0.05 | 0.3 | 0.2 | grid | 1 | no | --- | yes | - | - | no | pos | - | 2.967886e-03 | + |
| R3_10011000 | 0.05 | 0.3 | 0.24 | grid | 1 | no | --- | yes | - | - | no | pos | - | 3.711259e-03 | + |
| R3_10011000 | 0.05 | 0.3 | 0.28 | grid | 1 | no | --- | yes | - | - | no | pos | - | 4.281472e-03 | + |
| R3_10011000 | 0.05 | 0.3 | 0.32 | grid | 1 | no | --- | yes | - | - | no | pos | - | 4.580414e-03 | + |
| R3_10011000 | 0.05 | 0.3 | 0.36 | grid | 1 | no | --- | yes | - | - | no | pos | - | 4.509799e-03 | + |
| R3_10011000 | 0.05 | 0.3 | 0.4 | grid | 1 | no | --- | yes | - | - | no | pos | - | 3.972810e-03 | + |
| R3_10011000 | 0.05 | 0.3 | 0.44 | grid | 0 | yes | +++ | yes | 0 1 2 01 02 12 012 | 1 | no | neg | 012 | -2.019850e-02 | - |
| R3_10011000 | 0.2 | 0.12 | 0.04 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.381877e-04 | + |
| R3_10011000 | 0.2 | 0.12 | 0.1 | grid | 1 | no | --- | yes | - | - | no | pos | - | 7.520179e-04 | + |
| R3_10011000 | 0.2 | 0.12 | 0.16 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.639735e-03 | + |
| R3_10011000 | 0.2 | 0.12 | 0.2 | grid | 1 | no | --- | yes | - | - | no | pos | - | 2.264097e-03 | + |
| R3_10011000 | 0.2 | 0.12 | 0.24 | grid | 1 | no | --- | yes | - | - | no | pos | - | 2.829695e-03 | + |
| R3_10011000 | 0.2 | 0.12 | 0.28 | grid | 1 | no | --- | yes | - | - | no | pos | - | 3.262900e-03 | + |
| R3_10011000 | 0.2 | 0.12 | 0.32 | grid | 1 | no | --- | yes | - | - | no | pos | - | 3.489497e-03 | + |
| R3_10011000 | 0.2 | 0.12 | 0.36 | grid | 1 | no | --- | yes | - | - | no | pos | - | 3.435248e-03 | + |
| R3_10011000 | 0.2 | 0.12 | 0.4 | grid | 1 | no | --- | yes | - | - | no | pos | - | 3.026812e-03 | + |
| R3_10011000 | 0.2 | 0.12 | 0.44 | grid | 0 | yes | +++ | yes | 0 1 2 01 02 12 012 | 1 | no | neg | 012 | -2.704271e-02 | - |
| R3_10011000 | 0.33 | 0.36 | 0.04 | grid | 1 | no | --- | yes | - | - | no | pos | - | 7.062963e-05 | + |
| R3_10011000 | 0.33 | 0.36 | 0.1 | grid | 1 | no | --- | yes | - | - | no | pos | - | 3.841925e-04 | + |
| R3_10011000 | 0.33 | 0.36 | 0.16 | grid | 1 | no | --- | yes | - | - | no | pos | - | 8.371030e-04 | + |
| R3_10011000 | 0.33 | 0.36 | 0.2 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.155200e-03 | + |
| R3_10011000 | 0.33 | 0.36 | 0.24 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.442984e-03 | + |
| R3_10011000 | 0.33 | 0.36 | 0.28 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.663098e-03 | + |
| R3_10011000 | 0.33 | 0.36 | 0.32 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.778017e-03 | + |
| R3_10011000 | 0.33 | 0.36 | 0.36 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.750235e-03 | + |
| R3_10011000 | 0.33 | 0.36 | 0.4 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.542551e-03 | + |
| R3_10011000 | 0.33 | 0.36 | 0.44 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.118476e-03 | + |
| R3_01011000 | 0.05 | 0.3 | 0.04 | grid | 0 | no | -+- | yes | 1 | 1 | no | neg | - | -7.796802e-03 | - |
| R3_01011000 | 0.05 | 0.3 | 0.1 | grid | 0 | no | -+- | yes | 1 | 1 | no | neg | - | -1.571529e-02 | - |
| R3_01011000 | 0.05 | 0.3 | 0.16 | grid | 0 | no | -+- | yes | 1 | 1 | no | neg | - | -1.979668e-02 | - |
| R3_01011000 | 0.05 | 0.3 | 0.2 | grid | 0 | no | -+- | yes | 1 | 1 | no | neg | - | -2.073547e-02 | - |
| R3_01011000 | 0.05 | 0.3 | 0.24 | grid | 0 | no | -+- | yes | 1 12 | 1 | no | neg | - | -2.046693e-02 | - |
| R3_01011000 | 0.05 | 0.3 | 0.28 | grid | 0 | no | -+- | yes | 1 12 | 1 | no | neg | - | -1.915924e-02 | - |
| R3_01011000 | 0.05 | 0.3 | 0.32 | grid | 0 | no | -+- | yes | 1 12 | 1 | no | neg | - | -1.696672e-02 | - |
| R3_01011000 | 0.05 | 0.3 | 0.36 | grid | 0 | yes | -+- | yes | 1 12 012 | 1 | no | neg | 012 | -1.403413e-02 | - |
| R3_01011000 | 0.05 | 0.3 | 0.4 | grid | 0 | yes | -++ | yes | 1 2 12 012 | 1 | no | neg | 012 | -1.477139e-02 | - |
| R3_01011000 | 0.05 | 0.3 | 0.44 | grid | 0 | yes | -++ | yes | 1 2 12 012 | 1 | no | neg | 012 | -1.066704e-02 | - |
| R3_01011000 | 0.2 | 0.12 | 0.04 | grid | 0 | no | -+- | yes | 1 | 1 | no | neg | - | -1.034741e-02 | - |
| R3_01011000 | 0.2 | 0.12 | 0.1 | grid | 0 | no | -+- | yes | 1 | 1 | no | neg | - | -2.091395e-02 | - |
| R3_01011000 | 0.2 | 0.12 | 0.16 | grid | 0 | no | -+- | yes | 1 | 1 | no | neg | - | -2.640411e-02 | - |
| R3_01011000 | 0.2 | 0.12 | 0.2 | grid | 0 | no | -+- | yes | 1 | 1 | no | neg | - | -2.768405e-02 | - |
| R3_01011000 | 0.2 | 0.12 | 0.24 | grid | 0 | no | -+- | yes | 1 12 | 1 | no | neg | - | -2.733961e-02 | - |
| R3_01011000 | 0.2 | 0.12 | 0.28 | grid | 0 | no | -+- | yes | 1 12 | 1 | no | neg | - | -2.559194e-02 | - |
| R3_01011000 | 0.2 | 0.12 | 0.32 | grid | 0 | no | -+- | yes | 1 12 | 1 | no | neg | - | -2.264964e-02 | - |
| R3_01011000 | 0.2 | 0.12 | 0.36 | grid | 0 | yes | -+- | yes | 1 12 012 | 1 | no | neg | 012 | -1.871349e-02 | - |
| R3_01011000 | 0.2 | 0.12 | 0.4 | grid | 0 | yes | -++ | yes | 1 2 12 012 | 1 | no | neg | 012 | -1.970558e-02 | - |
| R3_01011000 | 0.2 | 0.12 | 0.44 | grid | 0 | yes | -++ | yes | 1 2 12 012 | 1 | no | neg | 012 | -1.420227e-02 | - |
| R3_01011000 | 0.33 | 0.36 | 0.04 | grid | 0 | no | -+- | yes | 1 | 1 | no | neg | - | -2.260823e-03 | - |
| R3_01011000 | 0.33 | 0.36 | 0.1 | grid | 0 | no | -+- | yes | 1 | 1 | no | neg | - | -4.583400e-03 | - |
| R3_01011000 | 0.33 | 0.36 | 0.16 | grid | 0 | no | -+- | yes | 1 | 1 | no | neg | - | -5.799308e-03 | - |
| R3_01011000 | 0.33 | 0.36 | 0.2 | grid | 0 | no | -+- | yes | 1 | 1 | no | neg | - | -6.085725e-03 | - |
| R3_01011000 | 0.33 | 0.36 | 0.24 | grid | 0 | no | -+- | yes | 1 12 | 1 | no | neg | - | -6.012045e-03 | - |
| R3_01011000 | 0.33 | 0.36 | 0.28 | grid | 0 | no | -+- | yes | 1 12 | 1 | no | neg | - | -5.626548e-03 | - |
| R3_01011000 | 0.33 | 0.36 | 0.32 | grid | 0 | no | -+- | yes | 1 12 | 1 | no | neg | - | -4.975981e-03 | - |
| R3_01011000 | 0.33 | 0.36 | 0.36 | grid | 0 | yes | -+- | yes | 1 12 012 | 1 | no | neg | 012 | -4.106226e-03 | - |
| R3_01011000 | 0.33 | 0.36 | 0.4 | grid | 0 | yes | -++ | yes | 1 2 12 012 | 1 | no | neg | 012 | -4.325735e-03 | - |
| R3_01011000 | 0.33 | 0.36 | 0.44 | grid | 0 | yes | -++ | yes | 1 2 12 012 | 1 | no | neg | 012 | -3.111583e-03 | - |
| R3_00010100 | 0.05 | 0.3 | 0.04 | grid | 0 | no | --- | yes | - | - | no | pos | - | 3.541631e-03 | + |
| R3_00010100 | 0.05 | 0.3 | 0.1 | grid | 0 | no | --- | yes | - | - | no | pos | - | 6.745534e-03 | + |
| R3_00010100 | 0.05 | 0.3 | 0.16 | grid | 0 | no | --- | yes | - | - | no | pos | - | 7.820705e-03 | + |
| R3_00010100 | 0.05 | 0.3 | 0.2 | grid | 0 | no | --- | yes | - | - | no | pos | - | 7.610089e-03 | + |
| R3_00010100 | 0.05 | 0.3 | 0.24 | grid | 0 | no | --- | yes | - | - | no | pos | - | 6.849392e-03 | + |
| R3_00010100 | 0.05 | 0.3 | 0.28 | grid | 0 | no | --- | yes | - | - | no | pos | - | 5.707350e-03 | + |
| R3_00010100 | 0.05 | 0.3 | 0.32 | grid | 0 | no | --- | yes | - | - | no | pos | - | 4.352788e-03 | + |
| R3_00010100 | 0.05 | 0.3 | 0.36 | grid | 0 | no | --- | yes | - | - | no | pos | - | 2.952143e-03 | + |
| R3_00010100 | 0.05 | 0.3 | 0.4 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.667980e-03 | + |
| R3_00010100 | 0.05 | 0.3 | 0.44 | grid | 0 | no | --- | yes | - | - | no | pos | - | 6.587007e-04 | + |
| R3_00010100 | 0.2 | 0.12 | 0.04 | grid | 0 | no | --- | yes | - | - | no | pos | - | 2.828826e-03 | + |
| R3_00010100 | 0.2 | 0.12 | 0.1 | grid | 0 | no | --- | yes | - | - | no | pos | - | 5.379102e-03 | + |
| R3_00010100 | 0.2 | 0.12 | 0.16 | grid | 0 | no | --- | yes | - | - | no | pos | - | 6.232057e-03 | + |
| R3_00010100 | 0.2 | 0.12 | 0.2 | grid | 0 | no | --- | yes | - | - | no | pos | - | 6.063980e-03 | + |
| R3_00010100 | 0.2 | 0.12 | 0.24 | grid | 0 | no | --- | yes | - | - | no | pos | - | 5.459197e-03 | + |
| R3_00010100 | 0.2 | 0.12 | 0.28 | grid | 0 | no | --- | yes | - | - | no | pos | - | 4.551177e-03 | + |
| R3_00010100 | 0.2 | 0.12 | 0.32 | grid | 0 | no | --- | yes | - | - | no | pos | - | 3.473330e-03 | + |
| R3_00010100 | 0.2 | 0.12 | 0.36 | grid | 0 | no | --- | yes | - | - | no | pos | - | 2.357487e-03 | + |
| R3_00010100 | 0.2 | 0.12 | 0.4 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.333028e-03 | + |
| R3_00010100 | 0.2 | 0.12 | 0.44 | grid | 0 | no | --- | yes | - | - | no | pos | - | 5.267744e-04 | + |
| R3_00010100 | 0.33 | 0.36 | 0.04 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.512693e-03 | + |
| R3_00010100 | 0.33 | 0.36 | 0.1 | grid | 0 | no | --- | yes | - | - | no | pos | - | 2.870804e-03 | + |
| R3_00010100 | 0.33 | 0.36 | 0.16 | grid | 0 | no | --- | yes | - | - | no | pos | - | 3.323372e-03 | + |
| R3_00010100 | 0.33 | 0.36 | 0.2 | grid | 0 | no | --- | yes | - | - | no | pos | - | 3.233743e-03 | + |
| R3_00010100 | 0.33 | 0.36 | 0.24 | grid | 0 | no | --- | yes | - | - | no | pos | - | 2.912240e-03 | + |
| R3_00010100 | 0.33 | 0.36 | 0.28 | grid | 0 | no | --- | yes | - | - | no | pos | - | 2.429357e-03 | + |
| R3_00010100 | 0.33 | 0.36 | 0.32 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.855520e-03 | + |
| R3_00010100 | 0.33 | 0.36 | 0.36 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.260557e-03 | + |
| R3_00010100 | 0.33 | 0.36 | 0.4 | grid | 0 | no | --- | yes | - | - | no | pos | - | 7.134093e-04 | + |
| R3_00010100 | 0.33 | 0.36 | 0.44 | grid | 0 | no | --- | yes | - | - | no | pos | - | 2.821291e-04 | + |
| R3_10010100 | 0.05 | 0.3 | 0.04 | grid | 1 | no | --- | yes | - | - | no | pos | - | 8.640452e-03 | + |
| R3_10010100 | 0.05 | 0.3 | 0.1 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.728185e-02 | + |
| R3_10010100 | 0.05 | 0.3 | 0.16 | grid | 1 | no | --- | yes | - | - | no | pos | - | 2.120982e-02 | + |
| R3_10010100 | 0.05 | 0.3 | 0.2 | grid | 1 | no | --- | yes | - | - | no | pos | - | 2.159404e-02 | + |
| R3_10010100 | 0.05 | 0.3 | 0.24 | grid | 1 | no | --- | yes | - | - | no | pos | - | 2.052045e-02 | + |
| R3_10010100 | 0.05 | 0.3 | 0.28 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.155978e-02 | + |
| R3_10010100 | 0.05 | 0.3 | 0.32 | grid | 1 | no | --- | yes | - | - | no | pos | - | 2.191032e-03 | + |
| R3_10010100 | 0.05 | 0.3 | 0.36 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -3.168912e-03 | - |
| R3_10010100 | 0.05 | 0.3 | 0.4 | grid | 0 | yes | -++ | yes | 1 2 01 02 12 012 | 1 | no | neg | 012 | -2.473882e-02 | - |
| R3_10010100 | 0.05 | 0.3 | 0.44 | grid | 0 | yes | -++ | yes | 1 2 01 02 12 012 | 1 | no | neg | 012 | -1.410860e-02 | - |
| R3_10010100 | 0.2 | 0.12 | 0.04 | grid | 1 | no | --- | yes | - | - | no | pos | - | 6.578991e-03 | + |
| R3_10010100 | 0.2 | 0.12 | 0.1 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.310791e-02 | + |
| R3_10010100 | 0.2 | 0.12 | 0.16 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.604951e-02 | + |
| R3_10010100 | 0.2 | 0.12 | 0.2 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.632766e-02 | + |
| R3_10010100 | 0.2 | 0.12 | 0.24 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.551344e-02 | + |
| R3_10010100 | 0.2 | 0.12 | 0.28 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.384176e-02 | + |
| R3_10010100 | 0.2 | 0.12 | 0.32 | grid | 1 | no | --- | yes | - | - | no | pos | - | 2.897141e-03 | + |
| R3_10010100 | 0.2 | 0.12 | 0.36 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -4.208578e-03 | - |
| R3_10010100 | 0.2 | 0.12 | 0.4 | grid | 0 | yes | -++ | yes | 1 2 01 02 12 012 | 1 | no | neg | 012 | -3.318438e-02 | - |
| R3_10010100 | 0.2 | 0.12 | 0.44 | grid | 0 | yes | -++ | yes | 1 2 01 02 12 012 | 1 | no | neg | 012 | -1.881822e-02 | - |
| R3_10010100 | 0.33 | 0.36 | 0.04 | grid | 1 | no | --- | yes | - | - | no | pos | - | 3.348506e-03 | + |
| R3_10010100 | 0.33 | 0.36 | 0.1 | grid | 1 | no | --- | yes | - | - | no | pos | - | 6.641187e-03 | + |
| R3_10010100 | 0.33 | 0.36 | 0.16 | grid | 1 | no | --- | yes | - | - | no | pos | - | 8.110802e-03 | + |
| R3_10010100 | 0.33 | 0.36 | 0.2 | grid | 1 | no | --- | yes | - | - | no | pos | - | 8.245608e-03 | + |
| R3_10010100 | 0.33 | 0.36 | 0.24 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.146076e-02 | + |
| R3_10010100 | 0.33 | 0.36 | 0.28 | grid | 1 | no | --- | yes | - | - | no | pos | - | 3.287563e-03 | + |
| R3_10010100 | 0.33 | 0.36 | 0.32 | grid | 1 | no | --- | yes | - | - | no | pos | - | 6.306412e-04 | + |
| R3_10010100 | 0.33 | 0.36 | 0.36 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -9.193499e-04 | - |
| R3_10010100 | 0.33 | 0.36 | 0.4 | grid | 0 | yes | -++ | yes | 1 2 01 02 12 012 | 1 | no | neg | 012 | -7.322903e-03 | - |
| R3_10010100 | 0.33 | 0.36 | 0.44 | grid | 0 | yes | -++ | yes | 1 2 01 02 12 012 | 1 | no | neg | 012 | -4.130041e-03 | - |
| R3_01010100 | 0.05 | 0.3 | 0.04 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -4.403591e-03 | - |
| R3_01010100 | 0.05 | 0.3 | 0.1 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -1.055675e-02 | - |
| R3_01010100 | 0.05 | 0.3 | 0.16 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -1.567937e-02 | - |
| R3_01010100 | 0.05 | 0.3 | 0.2 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -1.826448e-02 | - |
| R3_01010100 | 0.05 | 0.3 | 0.24 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -2.001286e-02 | - |
| R3_01010100 | 0.05 | 0.3 | 0.28 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -2.077882e-02 | - |
| R3_01010100 | 0.05 | 0.3 | 0.32 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -2.041401e-02 | - |
| R3_01010100 | 0.05 | 0.3 | 0.36 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -1.876106e-02 | - |
| R3_01010100 | 0.05 | 0.3 | 0.4 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -1.564478e-02 | - |
| R3_01010100 | 0.05 | 0.3 | 0.44 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -1.086085e-02 | - |
| R3_01010100 | 0.2 | 0.12 | 0.04 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -5.838786e-03 | - |
| R3_01010100 | 0.2 | 0.12 | 0.1 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -1.402157e-02 | - |
| R3_01010100 | 0.2 | 0.12 | 0.16 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -2.086304e-02 | - |
| R3_01010100 | 0.2 | 0.12 | 0.2 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -2.433056e-02 | - |
| R3_01010100 | 0.2 | 0.12 | 0.24 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -2.668623e-02 | - |
| R3_01010100 | 0.2 | 0.12 | 0.28 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -2.772823e-02 | - |
| R3_01010100 | 0.2 | 0.12 | 0.32 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -2.725119e-02 | - |
| R3_01010100 | 0.2 | 0.12 | 0.36 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -2.504001e-02 | - |
| R3_01010100 | 0.2 | 0.12 | 0.4 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -2.086188e-02 | - |
| R3_01010100 | 0.2 | 0.12 | 0.44 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -1.445626e-02 | - |
| R3_01010100 | 0.33 | 0.36 | 0.04 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -1.274353e-03 | - |
| R3_01010100 | 0.33 | 0.36 | 0.1 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -3.066443e-03 | - |
| R3_01010100 | 0.33 | 0.36 | 0.16 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -4.571670e-03 | - |
| R3_01010100 | 0.33 | 0.36 | 0.2 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -5.337829e-03 | - |
| R3_01010100 | 0.33 | 0.36 | 0.24 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -5.860356e-03 | - |
| R3_01010100 | 0.33 | 0.36 | 0.28 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -6.093213e-03 | - |
| R3_01010100 | 0.33 | 0.36 | 0.32 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -5.989727e-03 | - |
| R3_01010100 | 0.33 | 0.36 | 0.36 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -5.501790e-03 | - |
| R3_01010100 | 0.33 | 0.36 | 0.4 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -4.578854e-03 | - |
| R3_01010100 | 0.33 | 0.36 | 0.44 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -3.166731e-03 | - |
| R3_00110100 | 0.05 | 0.3 | 0.04 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -3.276662e-04 | - |
| R3_00110100 | 0.05 | 0.3 | 0.1 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -1.777725e-03 | - |
| R3_00110100 | 0.05 | 0.3 | 0.16 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -3.857781e-03 | - |
| R3_00110100 | 0.05 | 0.3 | 0.2 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -5.307528e-03 | - |
| R3_00110100 | 0.05 | 0.3 | 0.24 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -6.610209e-03 | - |
| R3_00110100 | 0.05 | 0.3 | 0.28 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -7.599681e-03 | - |
| R3_00110100 | 0.05 | 0.3 | 0.32 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -8.111957e-03 | - |
| R3_00110100 | 0.05 | 0.3 | 0.36 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -7.983423e-03 | - |
| R3_00110100 | 0.05 | 0.3 | 0.4 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -7.047691e-03 | - |
| R3_00110100 | 0.05 | 0.3 | 0.44 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -5.130891e-03 | - |
| R3_00110100 | 0.2 | 0.12 | 0.04 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -4.340383e-04 | - |
| R3_00110100 | 0.2 | 0.12 | 0.1 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -2.355760e-03 | - |
| R3_00110100 | 0.2 | 0.12 | 0.16 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -5.115551e-03 | - |
| R3_00110100 | 0.2 | 0.12 | 0.2 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -7.041771e-03 | - |
| R3_00110100 | 0.2 | 0.12 | 0.24 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -8.775034e-03 | - |
| R3_00110100 | 0.2 | 0.12 | 0.28 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -1.009375e-02 | - |
| R3_00110100 | 0.2 | 0.12 | 0.32 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -1.077824e-02 | - |
| R3_00110100 | 0.2 | 0.12 | 0.36 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -1.060895e-02 | - |
| R3_00110100 | 0.2 | 0.12 | 0.4 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -9.363392e-03 | - |
| R3_00110100 | 0.2 | 0.12 | 0.44 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -6.811854e-03 | - |
| R3_00110100 | 0.33 | 0.36 | 0.04 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -9.462119e-05 | - |
| R3_00110100 | 0.33 | 0.36 | 0.1 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -5.137948e-04 | - |
| R3_00110100 | 0.33 | 0.36 | 0.16 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -1.116536e-03 | - |
| R3_00110100 | 0.33 | 0.36 | 0.2 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -1.537849e-03 | - |
| R3_00110100 | 0.33 | 0.36 | 0.24 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -1.917483e-03 | - |
| R3_00110100 | 0.33 | 0.36 | 0.28 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -2.206756e-03 | - |
| R3_00110100 | 0.33 | 0.36 | 0.32 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -2.357214e-03 | - |
| R3_00110100 | 0.33 | 0.36 | 0.36 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -2.320384e-03 | - |
| R3_00110100 | 0.33 | 0.36 | 0.4 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -2.047371e-03 | - |
| R3_00110100 | 0.33 | 0.36 | 0.44 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -1.488310e-03 | - |
| R3_00010110 | 0.05 | 0.3 | 0.04 | grid | 0 | no | --- | yes | - | - | no | pos | - | 8.640452e-03 | + |
| R3_00010110 | 0.05 | 0.3 | 0.1 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.728185e-02 | + |
| R3_00010110 | 0.05 | 0.3 | 0.16 | grid | 0 | no | --- | yes | - | - | no | pos | - | 2.120982e-02 | + |
| R3_00010110 | 0.05 | 0.3 | 0.2 | grid | 0 | no | --- | yes | - | - | no | pos | - | 2.159404e-02 | + |
| R3_00010110 | 0.05 | 0.3 | 0.24 | grid | 0 | no | --- | yes | - | - | no | pos | - | 2.052045e-02 | + |
| R3_00010110 | 0.05 | 0.3 | 0.28 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.830119e-02 | + |
| R3_00010110 | 0.05 | 0.3 | 0.32 | grid | 0 | no | --- | yes | - | - | no | pos | - | 4.542065e-02 | + |
| R3_00010110 | 0.05 | 0.3 | 0.36 | grid | 0 | no | --- | yes | - | - | no | pos | - | 3.370310e-02 | + |
| R3_00010110 | 0.05 | 0.3 | 0.4 | grid | 0 | no | --- | yes | - | - | no | pos | - | 2.268265e-02 | + |
| R3_00010110 | 0.05 | 0.3 | 0.44 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.265770e-02 | + |
| R3_00010110 | 0.2 | 0.12 | 0.04 | grid | 0 | no | --- | yes | - | - | no | pos | - | 6.578991e-03 | + |
| R3_00010110 | 0.2 | 0.12 | 0.1 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.310791e-02 | + |
| R3_00010110 | 0.2 | 0.12 | 0.16 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.604951e-02 | + |
| R3_00010110 | 0.2 | 0.12 | 0.2 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.632766e-02 | + |
| R3_00010110 | 0.2 | 0.12 | 0.24 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.551344e-02 | + |
| R3_00010110 | 0.2 | 0.12 | 0.28 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.384176e-02 | + |
| R3_00010110 | 0.2 | 0.12 | 0.32 | grid | 0 | no | --- | yes | - | - | no | pos | - | 3.373613e-02 | + |
| R3_00010110 | 0.2 | 0.12 | 0.36 | grid | 0 | no | --- | yes | - | - | no | pos | - | 2.517661e-02 | + |
| R3_00010110 | 0.2 | 0.12 | 0.4 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.704982e-02 | + |
| R3_00010110 | 0.2 | 0.12 | 0.44 | grid | 0 | no | --- | yes | - | - | no | pos | - | 9.576849e-03 | + |
| R3_00010110 | 0.33 | 0.36 | 0.04 | grid | 0 | no | --- | yes | - | - | no | pos | - | 3.348506e-03 | + |
| R3_00010110 | 0.33 | 0.36 | 0.1 | grid | 0 | no | --- | yes | - | - | no | pos | - | 6.641187e-03 | + |
| R3_00010110 | 0.33 | 0.36 | 0.16 | grid | 0 | no | --- | yes | - | - | no | pos | - | 8.110802e-03 | + |
| R3_00010110 | 0.33 | 0.36 | 0.2 | grid | 0 | no | --- | yes | - | - | no | pos | - | 8.245608e-03 | + |
| R3_00010110 | 0.33 | 0.36 | 0.24 | grid | 0 | no | --- | yes | - | - | no | pos | - | 7.834765e-03 | + |
| R3_00010110 | 0.33 | 0.36 | 0.28 | grid | 0 | no | --- | yes | - | - | no | pos | - | 2.095211e-02 | + |
| R3_00010110 | 0.33 | 0.36 | 0.32 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.673916e-02 | + |
| R3_00010110 | 0.33 | 0.36 | 0.36 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.257176e-02 | + |
| R3_00010110 | 0.33 | 0.36 | 0.4 | grid | 0 | no | --- | yes | - | - | no | pos | - | 8.570835e-03 | + |
| R3_00010110 | 0.33 | 0.36 | 0.44 | grid | 0 | no | --- | yes | - | - | no | pos | - | 4.847159e-03 | + |
| R3_00000001 | 0.05 | 0.3 | 0.04 | grid | 0 | no | --- | no | - | - | no | pos | - | 1.322708e-04 | + |
| R3_00000001 | 0.05 | 0.3 | 0.1 | grid | 0 | no | --- | no | - | - | no | pos | - | 7.199786e-04 | + |
| R3_00000001 | 0.05 | 0.3 | 0.16 | grid | 0 | no | --- | no | - | - | no | pos | - | 1.570208e-03 | + |
| R3_00000001 | 0.05 | 0.3 | 0.2 | grid | 0 | no | --- | no | - | - | no | pos | - | 2.168280e-03 | + |
| R3_00000001 | 0.05 | 0.3 | 0.24 | grid | 0 | no | --- | no | - | - | no | pos | - | 2.710011e-03 | + |
| R3_00000001 | 0.05 | 0.3 | 0.28 | grid | 0 | no | --- | no | - | - | no | pos | - | 3.124801e-03 | + |
| R3_00000001 | 0.05 | 0.3 | 0.32 | grid | 0 | no | --- | no | - | - | no | pos | - | 3.341566e-03 | + |
| R3_00000001 | 0.05 | 0.3 | 0.36 | grid | 0 | no | --- | no | - | - | no | pos | - | 3.289292e-03 | + |
| R3_00000001 | 0.05 | 0.3 | 0.4 | grid | 0 | no | --- | no | - | - | no | pos | - | 2.897893e-03 | + |
| R3_00000001 | 0.05 | 0.3 | 0.44 | grid | 0 | no | --- | no | - | - | no | pos | - | 2.099441e-03 | + |
| R3_00000001 | 0.2 | 0.12 | 0.04 | grid | 0 | no | --- | no | - | - | no | pos | - | 1.095962e-04 | + |
| R3_00000001 | 0.2 | 0.12 | 0.1 | grid | 0 | no | --- | no | - | - | no | pos | - | 5.963630e-04 | + |
| R3_00000001 | 0.2 | 0.12 | 0.16 | grid | 0 | no | --- | no | - | - | no | pos | - | 1.299998e-03 | + |
| R3_00000001 | 0.2 | 0.12 | 0.2 | grid | 0 | no | --- | no | - | - | no | pos | - | 1.794539e-03 | + |
| R3_00000001 | 0.2 | 0.12 | 0.24 | grid | 0 | no | --- | no | - | - | no | pos | - | 2.242178e-03 | + |
| R3_00000001 | 0.2 | 0.12 | 0.28 | grid | 0 | no | --- | no | - | - | no | pos | - | 2.584690e-03 | + |
| R3_00000001 | 0.2 | 0.12 | 0.32 | grid | 0 | no | --- | no | - | - | no | pos | - | 2.763543e-03 | + |
| R3_00000001 | 0.2 | 0.12 | 0.36 | grid | 0 | no | --- | no | - | - | no | pos | - | 2.720265e-03 | + |
| R3_00000001 | 0.2 | 0.12 | 0.4 | grid | 0 | no | --- | no | - | - | no | pos | - | 2.397008e-03 | + |
| R3_00000001 | 0.2 | 0.12 | 0.44 | grid | 0 | no | --- | no | - | - | no | pos | - | 1.737334e-03 | + |
| R3_00000001 | 0.33 | 0.36 | 0.04 | grid | 0 | no | --- | no | - | - | no | pos | - | 6.106204e-05 | + |
| R3_00000001 | 0.33 | 0.36 | 0.1 | grid | 0 | no | --- | no | - | - | no | pos | - | 3.321343e-04 | + |
| R3_00000001 | 0.33 | 0.36 | 0.16 | grid | 0 | no | --- | no | - | - | no | pos | - | 7.235927e-04 | + |
| R3_00000001 | 0.33 | 0.36 | 0.2 | grid | 0 | no | --- | no | - | - | no | pos | - | 9.984463e-04 | + |
| R3_00000001 | 0.33 | 0.36 | 0.24 | grid | 0 | no | --- | no | - | - | no | pos | - | 1.247026e-03 | + |
| R3_00000001 | 0.33 | 0.36 | 0.28 | grid | 0 | no | --- | no | - | - | no | pos | - | 1.437078e-03 | + |
| R3_00000001 | 0.33 | 0.36 | 0.32 | grid | 0 | no | --- | no | - | - | no | pos | - | 1.536238e-03 | + |
| R3_00000001 | 0.33 | 0.36 | 0.36 | grid | 0 | no | --- | no | - | - | no | pos | - | 1.512173e-03 | + |
| R3_00000001 | 0.33 | 0.36 | 0.4 | grid | 0 | no | --- | no | - | - | no | pos | - | 1.332788e-03 | + |
| R3_00000001 | 0.33 | 0.36 | 0.44 | grid | 0 | no | --- | no | - | - | no | pos | - | 9.665187e-04 | + |
| R3_10000001 | 0.05 | 0.3 | 0.04 | grid | 1 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_10000001 | 0.05 | 0.3 | 0.1 | grid | 1 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_10000001 | 0.05 | 0.3 | 0.16 | grid | 1 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_10000001 | 0.05 | 0.3 | 0.2 | grid | 1 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_10000001 | 0.05 | 0.3 | 0.24 | grid | 1 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_10000001 | 0.05 | 0.3 | 0.28 | grid | 1 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_10000001 | 0.05 | 0.3 | 0.32 | grid | 1 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_10000001 | 0.05 | 0.3 | 0.36 | grid | 0 | yes | +++ | no | 0 1 2 01 02 12 012 | 1 | no | neg | 012 | -2.520728e-02 | - |
| R3_10000001 | 0.05 | 0.3 | 0.4 | grid | 0 | yes | +++ | no | 0 1 2 01 02 12 012 | 1 | no | neg | 012 | -1.310886e-02 | - |
| R3_10000001 | 0.05 | 0.3 | 0.44 | grid | 0 | yes | +++ | no | 0 1 2 01 02 12 012 | 1 | no | neg | 012 | -4.777500e-03 | - |
| R3_10000001 | 0.2 | 0.12 | 0.04 | grid | 1 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_10000001 | 0.2 | 0.12 | 0.1 | grid | 1 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_10000001 | 0.2 | 0.12 | 0.16 | grid | 1 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_10000001 | 0.2 | 0.12 | 0.2 | grid | 1 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_10000001 | 0.2 | 0.12 | 0.24 | grid | 1 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_10000001 | 0.2 | 0.12 | 0.28 | grid | 1 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_10000001 | 0.2 | 0.12 | 0.32 | grid | 0 | yes | +++ | no | 0 1 2 01 02 12 012 | 1 | no | neg | 012 | -5.468484e-02 | - |
| R3_10000001 | 0.2 | 0.12 | 0.36 | grid | 0 | yes | +++ | no | 0 1 2 01 02 12 012 | 1 | no | neg | 012 | -3.372693e-02 | - |
| R3_10000001 | 0.2 | 0.12 | 0.4 | grid | 0 | yes | +++ | no | 0 1 2 01 02 12 012 | 1 | no | neg | 012 | -1.744949e-02 | - |
| R3_10000001 | 0.2 | 0.12 | 0.44 | grid | 0 | yes | +++ | no | 0 1 2 01 02 12 012 | 1 | no | neg | 012 | -6.338990e-03 | - |
| R3_10000001 | 0.33 | 0.36 | 0.04 | grid | 1 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_10000001 | 0.33 | 0.36 | 0.1 | grid | 1 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_10000001 | 0.33 | 0.36 | 0.16 | grid | 1 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_10000001 | 0.33 | 0.36 | 0.2 | grid | 1 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_10000001 | 0.33 | 0.36 | 0.24 | grid | 1 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_10000001 | 0.33 | 0.36 | 0.28 | grid | 1 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_10000001 | 0.33 | 0.36 | 0.32 | grid | 1 | no | --- | yes | - | - | no | pos | - | 0.000000e+00 | + |
| R3_10000001 | 0.33 | 0.36 | 0.36 | grid | 0 | yes | +++ | no | 0 1 2 01 02 12 012 | 1 | no | neg | 012 | -7.430160e-03 | - |
| R3_10000001 | 0.33 | 0.36 | 0.4 | grid | 0 | yes | +++ | no | 0 1 2 01 02 12 012 | 1 | no | neg | 012 | -3.823750e-03 | - |
| R3_10000001 | 0.33 | 0.36 | 0.44 | grid | 0 | yes | +++ | no | 0 1 2 01 02 12 012 | 1 | no | neg | 012 | -1.384360e-03 | - |
| R3_01000001 | 0.05 | 0.3 | 0.04 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -7.477095e-03 | - |
| R3_01000001 | 0.05 | 0.3 | 0.1 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -1.402231e-02 | - |
| R3_01000001 | 0.05 | 0.3 | 0.16 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -1.615838e-02 | - |
| R3_01000001 | 0.05 | 0.3 | 0.2 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -1.572708e-02 | - |
| R3_01000001 | 0.05 | 0.3 | 0.24 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -1.419749e-02 | - |
| R3_01000001 | 0.05 | 0.3 | 0.28 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -1.189057e-02 | - |
| R3_01000001 | 0.05 | 0.3 | 0.32 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -9.127234e-03 | - |
| R3_01000001 | 0.05 | 0.3 | 0.36 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -6.233996e-03 | - |
| R3_01000001 | 0.05 | 0.3 | 0.4 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -3.546170e-03 | - |
| R3_01000001 | 0.05 | 0.3 | 0.44 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -1.408222e-03 | - |
| R3_01000001 | 0.2 | 0.12 | 0.04 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -9.921089e-03 | - |
| R3_01000001 | 0.2 | 0.12 | 0.1 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -1.863927e-02 | - |
| R3_01000001 | 0.2 | 0.12 | 0.16 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -2.149611e-02 | - |
| R3_01000001 | 0.2 | 0.12 | 0.2 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -2.092318e-02 | - |
| R3_01000001 | 0.2 | 0.12 | 0.24 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -1.888262e-02 | - |
| R3_01000001 | 0.2 | 0.12 | 0.28 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -1.580552e-02 | - |
| R3_01000001 | 0.2 | 0.12 | 0.32 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -1.212331e-02 | - |
| R3_01000001 | 0.2 | 0.12 | 0.36 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -8.273443e-03 | - |
| R3_01000001 | 0.2 | 0.12 | 0.4 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -4.702455e-03 | - |
| R3_01000001 | 0.2 | 0.12 | 0.44 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -1.866122e-03 | - |
| R3_01000001 | 0.33 | 0.36 | 0.04 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -2.167230e-03 | - |
| R3_01000001 | 0.33 | 0.36 | 0.1 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -4.080278e-03 | - |
| R3_01000001 | 0.33 | 0.36 | 0.16 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -4.709808e-03 | - |
| R3_01000001 | 0.33 | 0.36 | 0.2 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -4.584260e-03 | - |
| R3_01000001 | 0.33 | 0.36 | 0.24 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -4.135561e-03 | - |
| R3_01000001 | 0.33 | 0.36 | 0.28 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -3.459263e-03 | - |
| R3_01000001 | 0.33 | 0.36 | 0.32 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -2.651030e-03 | - |
| R3_01000001 | 0.33 | 0.36 | 0.36 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -1.807435e-03 | - |
| R3_01000001 | 0.33 | 0.36 | 0.4 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -1.026360e-03 | - |
| R3_01000001 | 0.33 | 0.36 | 0.44 | grid | 0 | no | -++ | yes | 1 2 12 | 1 | no | neg | - | -4.069913e-04 | - |
| R3_11000001 | 0.05 | 0.3 | 0.04 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -3.276616e-04 | - |
| R3_11000001 | 0.05 | 0.3 | 0.1 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -1.777341e-03 | - |
| R3_11000001 | 0.05 | 0.3 | 0.16 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -3.854534e-03 | - |
| R3_11000001 | 0.05 | 0.3 | 0.2 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -5.299254e-03 | - |
| R3_11000001 | 0.05 | 0.3 | 0.24 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -6.593688e-03 | - |
| R3_11000001 | 0.05 | 0.3 | 0.28 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -7.572500e-03 | - |
| R3_11000001 | 0.05 | 0.3 | 0.32 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -8.074495e-03 | - |
| R3_11000001 | 0.05 | 0.3 | 0.36 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -7.940678e-03 | - |
| R3_11000001 | 0.05 | 0.3 | 0.4 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -7.009466e-03 | - |
| R3_11000001 | 0.05 | 0.3 | 0.44 | grid | 0 | yes | -++ | no | 1 2 01 02 12 012 | 1 | no | neg | 012 | -1.678207e-02 | - |
| R3_11000001 | 0.2 | 0.12 | 0.04 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -4.340346e-04 | - |
| R3_11000001 | 0.2 | 0.12 | 0.1 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -2.355461e-03 | - |
| R3_11000001 | 0.2 | 0.12 | 0.16 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -5.113131e-03 | - |
| R3_11000001 | 0.2 | 0.12 | 0.2 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -7.035795e-03 | - |
| R3_11000001 | 0.2 | 0.12 | 0.24 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -8.763479e-03 | - |
| R3_11000001 | 0.2 | 0.12 | 0.28 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -1.007536e-02 | - |
| R3_11000001 | 0.2 | 0.12 | 0.32 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -1.075374e-02 | - |
| R3_11000001 | 0.2 | 0.12 | 0.36 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -1.058191e-02 | - |
| R3_11000001 | 0.2 | 0.12 | 0.4 | grid | 0 | yes | -++ | no | 1 2 01 02 12 012 | 1 | no | neg | 012 | -4.196681e-02 | - |
| R3_11000001 | 0.2 | 0.12 | 0.44 | grid | 0 | yes | -++ | no | 1 2 01 02 12 012 | 1 | no | neg | 012 | -2.241645e-02 | - |
| R3_11000001 | 0.33 | 0.36 | 0.04 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -9.462083e-05 | - |
| R3_11000001 | 0.33 | 0.36 | 0.1 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -5.137671e-04 | - |
| R3_11000001 | 0.33 | 0.36 | 0.16 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -1.116323e-03 | - |
| R3_11000001 | 0.33 | 0.36 | 0.2 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -1.537339e-03 | - |
| R3_11000001 | 0.33 | 0.36 | 0.24 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -1.916530e-03 | - |
| R3_11000001 | 0.33 | 0.36 | 0.28 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -2.205286e-03 | - |
| R3_11000001 | 0.33 | 0.36 | 0.32 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -2.355317e-03 | - |
| R3_11000001 | 0.33 | 0.36 | 0.36 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -2.318353e-03 | - |
| R3_11000001 | 0.33 | 0.36 | 0.4 | grid | 1 | no | +-- | yes | 0 | 1 | no | neg | - | -2.045662e-03 | - |
| R3_11000001 | 0.33 | 0.36 | 0.44 | grid | 0 | yes | -++ | no | 1 2 01 02 12 012 | 1 | no | neg | 012 | -4.926542e-03 | - |
| R3_01100001 | 0.05 | 0.3 | 0.04 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -1.514069e-02 | - |
| R3_01100001 | 0.05 | 0.3 | 0.1 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -2.918629e-02 | - |
| R3_01100001 | 0.05 | 0.3 | 0.16 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -3.509647e-02 | - |
| R3_01100001 | 0.05 | 0.3 | 0.2 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -3.555537e-02 | - |
| R3_01100001 | 0.05 | 0.3 | 0.24 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -3.383362e-02 | - |
| R3_01100001 | 0.05 | 0.3 | 0.28 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -3.038545e-02 | - |
| R3_01100001 | 0.05 | 0.3 | 0.32 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -2.563637e-02 | - |
| R3_01100001 | 0.05 | 0.3 | 0.36 | grid | 0 | no | --+ | yes | 2 02 12 | 1 | no | neg | - | -2.000759e-02 | - |
| R3_01100001 | 0.05 | 0.3 | 0.4 | grid | 0 | no | --+ | yes | 2 02 12 | 1 | no | neg | - | -1.393692e-02 | - |
| R3_01100001 | 0.05 | 0.3 | 0.44 | grid | 0 | no | --+ | yes | 2 02 12 | 1 | no | neg | - | -7.893503e-03 | - |
| R3_01100001 | 0.2 | 0.12 | 0.04 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -2.013042e-02 | - |
| R3_01100001 | 0.2 | 0.12 | 0.1 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -3.899070e-02 | - |
| R3_01100001 | 0.2 | 0.12 | 0.16 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -4.703601e-02 | - |
| R3_01100001 | 0.2 | 0.12 | 0.2 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -4.770114e-02 | - |
| R3_01100001 | 0.2 | 0.12 | 0.24 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -4.539790e-02 | - |
| R3_01100001 | 0.2 | 0.12 | 0.28 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -4.074194e-02 | - |
| R3_01100001 | 0.2 | 0.12 | 0.32 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -3.432355e-02 | - |
| R3_01100001 | 0.2 | 0.12 | 0.36 | grid | 0 | no | --+ | yes | 2 02 12 | 1 | no | neg | - | -2.673205e-02 | - |
| R3_01100001 | 0.2 | 0.12 | 0.4 | grid | 0 | no | --+ | yes | 2 02 12 | 1 | no | neg | - | -1.857536e-02 | - |
| R3_01100001 | 0.2 | 0.12 | 0.44 | grid | 0 | no | --+ | yes | 2 02 12 | 1 | no | neg | - | -1.049319e-02 | - |
| R3_01100001 | 0.33 | 0.36 | 0.04 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -4.407971e-03 | - |
| R3_01100001 | 0.33 | 0.36 | 0.1 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -8.583385e-03 | - |
| R3_01100001 | 0.33 | 0.36 | 0.16 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -1.038770e-02 | - |
| R3_01100001 | 0.33 | 0.36 | 0.2 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -1.054381e-02 | - |
| R3_01100001 | 0.33 | 0.36 | 0.24 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -1.003368e-02 | - |
| R3_01100001 | 0.33 | 0.36 | 0.28 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -8.995787e-03 | - |
| R3_01100001 | 0.33 | 0.36 | 0.32 | grid | 0 | no | --+ | yes | 2 | 1 | no | neg | - | -7.565619e-03 | - |
| R3_01100001 | 0.33 | 0.36 | 0.36 | grid | 0 | no | --+ | yes | 2 02 12 | 1 | no | neg | - | -5.878994e-03 | - |
| R3_01100001 | 0.33 | 0.36 | 0.4 | grid | 0 | no | --+ | yes | 2 02 12 | 1 | no | neg | - | -4.074602e-03 | - |
| R3_01100001 | 0.33 | 0.36 | 0.44 | grid | 0 | no | --+ | yes | 2 02 12 | 1 | no | neg | - | -2.295595e-03 | - |
| R3_10010001 | 0.01 | 0.49 | 0.3 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.514086e-03 | + |
| R3_10010001 | 0.01 | 0.49 | 0.31 | grid | 1 | no | --- | yes | - | - | no | pos | - | 3.964999e-04 | + |
| R3_10010001 | 0.01 | 0.49 | 0.32 | grid | 1 | no | --- | yes | 01 | 2 | yes | neg | - | -5.919573e-04 | - |
| R3_10010001 | 0.01 | 0.49 | 0.34 | grid | 1 | no | --- | yes | 01 | 2 | yes | neg | - | -2.201018e-03 | - |
| R3_10010001 | 0.01 | 0.49 | 0.36 | grid | 1 | no | --- | yes | 01 | 2 | yes | neg | - | -3.348389e-03 | - |
| R3_10010001 | 0.01 | 0.49 | 0.375 | grid | 1 | no | --- | yes | 01 | 2 | yes | neg | - | -3.923570e-03 | - |
| R3_10010001 | 0.01 | 0.49 | 0.39 | grid | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -7.437842e-03 | - |
| R3_10010001 | 0.01 | 0.49 | 0.41 | grid | 0 | no | --+ | yes | 2 02 12 | 1 | no | neg | - | -5.735696e-03 | - |
| R3_10010001 | 0.03 | 0.47 | 0.3 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.629235e-03 | + |
| R3_10010001 | 0.03 | 0.47 | 0.31 | grid | 1 | no | --- | yes | - | - | no | pos | - | 4.267875e-04 | + |
| R3_10010001 | 0.03 | 0.47 | 0.32 | grid | 1 | no | --- | yes | 01 | 2 | yes | neg | - | -6.373628e-04 | - |
| R3_10010001 | 0.03 | 0.47 | 0.34 | grid | 1 | no | --- | yes | 01 | 2 | yes | neg | - | -2.371086e-03 | - |
| R3_10010001 | 0.03 | 0.47 | 0.36 | grid | 0 | yes | +++ | yes | 0 1 2 02 12 012 | 1 | no | neg | 012 | -1.108807e-02 | - |
| R3_10010001 | 0.03 | 0.47 | 0.375 | grid | 0 | yes | +++ | yes | 0 1 2 02 12 012 | 1 | no | neg | 012 | -9.504056e-03 | - |
| R3_10010001 | 0.03 | 0.47 | 0.39 | grid | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -8.015131e-03 | - |
| R3_10010001 | 0.03 | 0.47 | 0.41 | grid | 0 | no | --+ | yes | 2 02 12 | 1 | no | neg | - | -6.179362e-03 | - |
| R3_10010001 | 0.05 | 0.45 | 0.3 | grid | 1 | no | --- | yes | - | - | no | pos | - | 1.742510e-03 | + |
| R3_10010001 | 0.05 | 0.45 | 0.31 | grid | 1 | no | --- | yes | - | - | no | pos | - | 4.566014e-04 | + |
| R3_10010001 | 0.05 | 0.45 | 0.32 | grid | 1 | no | --- | yes | 01 | 2 | yes | neg | - | -6.820843e-04 | - |
| R3_10010001 | 0.05 | 0.45 | 0.34 | grid | 1 | no | --- | yes | 01 | 2 | yes | neg | - | -2.538763e-03 | - |
| R3_10010001 | 0.05 | 0.45 | 0.36 | grid | 0 | yes | +++ | yes | 0 1 2 02 12 012 | 1 | no | neg | 012 | -1.188165e-02 | - |
| R3_10010001 | 0.05 | 0.45 | 0.375 | grid | 0 | yes | +++ | yes | 0 1 2 02 12 012 | 1 | no | neg | 012 | -1.018188e-02 | - |
| R3_10010001 | 0.05 | 0.45 | 0.39 | grid | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -8.584962e-03 | - |
| R3_10010001 | 0.05 | 0.45 | 0.41 | grid | 0 | no | --+ | yes | 2 02 12 | 1 | no | neg | - | -6.617036e-03 | - |
| R3_01010001 | 0.05 | 0.3 | 0.04 | grid | 0 | no | --+ | yes | 2 12 | 1 | no | neg | - | -7.799307e-03 | - |
| R3_01010001 | 0.05 | 0.3 | 0.1 | grid | 0 | no | --+ | yes | 2 12 | 1 | no | neg | - | -1.574100e-02 | - |
| R3_01010001 | 0.05 | 0.3 | 0.16 | grid | 0 | no | --+ | yes | 2 12 | 1 | no | neg | - | -1.986037e-02 | - |
| R3_01010001 | 0.05 | 0.3 | 0.2 | grid | 0 | no | --+ | yes | 2 12 | 1 | no | neg | - | -2.081926e-02 | - |
| R3_01010001 | 0.05 | 0.3 | 0.24 | grid | 0 | no | --+ | yes | 2 12 | 1 | no | neg | - | -2.055855e-02 | - |
| R3_01010001 | 0.05 | 0.3 | 0.28 | grid | 0 | no | --+ | yes | 2 12 | 1 | no | neg | - | -1.924412e-02 | - |
| R3_01010001 | 0.05 | 0.3 | 0.32 | grid | 0 | no | --+ | yes | 2 12 | 1 | no | neg | - | -1.703286e-02 | - |
| R3_01010001 | 0.05 | 0.3 | 0.36 | grid | 0 | no | --+ | yes | 2 12 | 1 | no | neg | - | -1.407590e-02 | - |
| R3_01010001 | 0.05 | 0.3 | 0.4 | grid | 0 | no | --+ | yes | 2 12 | 1 | no | neg | - | -1.052152e-02 | - |
| R3_01010001 | 0.05 | 0.3 | 0.44 | grid | 0 | no | --+ | yes | 2 12 | 1 | no | neg | - | -6.517876e-03 | - |
| R3_01010001 | 0.2 | 0.12 | 0.04 | grid | 0 | no | --+ | yes | 2 12 | 1 | no | neg | - | -1.034945e-02 | - |
| R3_01010001 | 0.2 | 0.12 | 0.1 | grid | 0 | no | --+ | yes | 2 12 | 1 | no | neg | - | -2.093431e-02 | - |
| R3_01010001 | 0.2 | 0.12 | 0.16 | grid | 0 | no | --+ | yes | 2 12 | 1 | no | neg | - | -2.645311e-02 | - |
| R3_01010001 | 0.2 | 0.12 | 0.2 | grid | 0 | no | --+ | yes | 2 12 | 1 | no | neg | - | -2.774729e-02 | - |
| R3_01010001 | 0.2 | 0.12 | 0.24 | grid | 0 | no | --+ | yes | 2 12 | 1 | no | neg | - | -2.740749e-02 | - |
| R3_01010001 | 0.2 | 0.12 | 0.28 | grid | 0 | no | --+ | yes | 2 12 | 1 | no | neg | - | -2.565370e-02 | - |
| R3_01010001 | 0.2 | 0.12 | 0.32 | grid | 0 | no | --+ | yes | 2 12 | 1 | no | neg | - | -2.269695e-02 | - |
| R3_01010001 | 0.2 | 0.12 | 0.36 | grid | 0 | no | --+ | yes | 2 12 | 1 | no | neg | - | -1.874287e-02 | - |
| R3_01010001 | 0.2 | 0.12 | 0.4 | grid | 0 | no | --+ | yes | 2 12 | 1 | no | neg | - | -1.399492e-02 | - |
| R3_01010001 | 0.2 | 0.12 | 0.44 | grid | 0 | no | --+ | yes | 2 12 | 1 | no | neg | - | -8.657263e-03 | - |
| R3_01010001 | 0.33 | 0.36 | 0.04 | grid | 0 | no | --+ | yes | 2 12 | 1 | no | neg | - | -2.261022e-03 | - |
| R3_01010001 | 0.33 | 0.36 | 0.1 | grid | 0 | no | --+ | yes | 2 12 | 1 | no | neg | - | -4.585320e-03 | - |
| R3_01010001 | 0.33 | 0.36 | 0.16 | grid | 0 | no | --+ | yes | 2 12 | 1 | no | neg | - | -5.803780e-03 | - |
| R3_01010001 | 0.33 | 0.36 | 0.2 | grid | 0 | no | --+ | yes | 2 12 | 1 | no | neg | - | -6.091377e-03 | - |
| R3_01010001 | 0.33 | 0.36 | 0.24 | grid | 0 | no | --+ | yes | 2 12 | 1 | no | neg | - | -6.017989e-03 | - |
| R3_01010001 | 0.33 | 0.36 | 0.28 | grid | 0 | no | --+ | yes | 2 12 | 1 | no | neg | - | -5.631853e-03 | - |
| R3_01010001 | 0.33 | 0.36 | 0.32 | grid | 0 | no | --+ | yes | 2 12 | 1 | no | neg | - | -4.979971e-03 | - |
| R3_01010001 | 0.33 | 0.36 | 0.36 | grid | 0 | no | --+ | yes | 2 12 | 1 | no | neg | - | -4.108662e-03 | - |
| R3_01010001 | 0.33 | 0.36 | 0.4 | grid | 0 | no | --+ | yes | 2 12 | 1 | no | neg | - | -3.064052e-03 | - |
| R3_01010001 | 0.33 | 0.36 | 0.44 | grid | 0 | no | --+ | yes | 2 12 | 1 | no | neg | - | -1.892492e-03 | - |
| R3_00011001 | 0.05 | 0.3 | 0.04 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.808624e-04 | + |
| R3_00011001 | 0.05 | 0.3 | 0.1 | grid | 0 | no | --- | yes | - | - | no | pos | - | 9.846353e-04 | + |
| R3_00011001 | 0.05 | 0.3 | 0.16 | grid | 0 | no | --- | yes | - | - | no | pos | - | 2.148332e-03 | + |
| R3_00011001 | 0.05 | 0.3 | 0.2 | grid | 0 | no | --- | yes | - | - | no | pos | - | 2.967886e-03 | + |
| R3_00011001 | 0.05 | 0.3 | 0.24 | grid | 0 | no | --- | yes | - | - | no | pos | - | 3.711259e-03 | + |
| R3_00011001 | 0.05 | 0.3 | 0.28 | grid | 0 | no | --- | yes | - | - | no | pos | - | 4.281472e-03 | + |
| R3_00011001 | 0.05 | 0.3 | 0.32 | grid | 0 | no | --- | yes | - | - | no | pos | - | 4.580414e-03 | + |
| R3_00011001 | 0.05 | 0.3 | 0.36 | grid | 0 | no | --- | yes | - | - | no | pos | - | 4.509799e-03 | + |
| R3_00011001 | 0.05 | 0.3 | 0.4 | grid | 0 | no | --- | yes | - | - | no | pos | - | 3.972810e-03 | + |
| R3_00011001 | 0.05 | 0.3 | 0.44 | grid | 0 | no | --- | yes | - | - | no | pos | - | 2.876587e-03 | + |
| R3_00011001 | 0.2 | 0.12 | 0.04 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.381877e-04 | + |
| R3_00011001 | 0.2 | 0.12 | 0.1 | grid | 0 | no | --- | yes | - | - | no | pos | - | 7.520179e-04 | + |
| R3_00011001 | 0.2 | 0.12 | 0.16 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.639735e-03 | + |
| R3_00011001 | 0.2 | 0.12 | 0.2 | grid | 0 | no | --- | yes | - | - | no | pos | - | 2.264097e-03 | + |
| R3_00011001 | 0.2 | 0.12 | 0.24 | grid | 0 | no | --- | yes | - | - | no | pos | - | 2.829695e-03 | + |
| R3_00011001 | 0.2 | 0.12 | 0.28 | grid | 0 | no | --- | yes | - | - | no | pos | - | 3.262900e-03 | + |
| R3_00011001 | 0.2 | 0.12 | 0.32 | grid | 0 | no | --- | yes | - | - | no | pos | - | 3.489497e-03 | + |
| R3_00011001 | 0.2 | 0.12 | 0.36 | grid | 0 | no | --- | yes | - | - | no | pos | - | 3.435248e-03 | + |
| R3_00011001 | 0.2 | 0.12 | 0.4 | grid | 0 | no | --- | yes | - | - | no | pos | - | 3.026812e-03 | + |
| R3_00011001 | 0.2 | 0.12 | 0.44 | grid | 0 | no | --- | yes | - | - | no | pos | - | 2.193082e-03 | + |
| R3_00011001 | 0.33 | 0.36 | 0.04 | grid | 0 | no | --- | yes | - | - | no | pos | - | 7.062963e-05 | + |
| R3_00011001 | 0.33 | 0.36 | 0.1 | grid | 0 | no | --- | yes | - | - | no | pos | - | 3.841925e-04 | + |
| R3_00011001 | 0.33 | 0.36 | 0.16 | grid | 0 | no | --- | yes | - | - | no | pos | - | 8.371030e-04 | + |
| R3_00011001 | 0.33 | 0.36 | 0.2 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.155200e-03 | + |
| R3_00011001 | 0.33 | 0.36 | 0.24 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.442984e-03 | + |
| R3_00011001 | 0.33 | 0.36 | 0.28 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.663098e-03 | + |
| R3_00011001 | 0.33 | 0.36 | 0.32 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.778017e-03 | + |
| R3_00011001 | 0.33 | 0.36 | 0.36 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.750235e-03 | + |
| R3_00011001 | 0.33 | 0.36 | 0.4 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.542551e-03 | + |
| R3_00011001 | 0.33 | 0.36 | 0.44 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.118476e-03 | + |
| R3_00010101 | 0.05 | 0.3 | 0.04 | grid | 0 | no | --- | yes | - | - | no | pos | - | 6.684775e-03 | + |
| R3_00010101 | 0.05 | 0.3 | 0.1 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.414183e-02 | + |
| R3_00010101 | 0.05 | 0.3 | 0.16 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.858694e-02 | + |
| R3_00010101 | 0.05 | 0.3 | 0.2 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.996302e-02 | + |
| R3_00010101 | 0.05 | 0.3 | 0.24 | grid | 0 | no | --- | yes | - | - | no | pos | - | 2.015616e-02 | + |
| R3_00010101 | 0.05 | 0.3 | 0.28 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.925806e-02 | + |
| R3_00010101 | 0.05 | 0.3 | 0.32 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.737338e-02 | + |
| R3_00010101 | 0.05 | 0.3 | 0.36 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.461796e-02 | + |
| R3_00010101 | 0.05 | 0.3 | 0.4 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.111730e-02 | + |
| R3_00010101 | 0.05 | 0.3 | 0.44 | grid | 0 | no | --- | yes | - | - | no | pos | - | 7.005110e-03 | + |
| R3_00010101 | 0.2 | 0.12 | 0.04 | grid | 0 | no | --- | yes | - | - | no | pos | - | 5.094031e-03 | + |
| R3_00010101 | 0.2 | 0.12 | 0.1 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.074179e-02 | + |
| R3_00010101 | 0.2 | 0.12 | 0.16 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.408573e-02 | + |
| R3_00010101 | 0.2 | 0.12 | 0.2 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.511299e-02 | + |
| R3_00010101 | 0.2 | 0.12 | 0.24 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.524983e-02 | + |
| R3_00010101 | 0.2 | 0.12 | 0.28 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.456783e-02 | + |
| R3_00010101 | 0.2 | 0.12 | 0.32 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.314628e-02 | + |
| R3_00010101 | 0.2 | 0.12 | 0.36 | grid | 0 | no | --- | yes | - | - | no | pos | - | 1.107084e-02 | + |
| R3_00010101 | 0.2 | 0.12 | 0.4 | grid | 0 | no | --- | yes | - | - | no | pos | - | 8.432263e-03 | + |
| R3_00010101 | 0.2 | 0.12 | 0.44 | grid | 0 | no | --- | yes | - | - | no | pos | - | 5.325222e-03 | + |
| R3_00010101 | 0.33 | 0.36 | 0.04 | grid | 0 | no | --- | yes | - | - | no | pos | - | 2.595249e-03 | + |
| R3_00010101 | 0.33 | 0.36 | 0.1 | grid | 0 | no | --- | yes | - | - | no | pos | - | 5.451564e-03 | + |
| R3_00010101 | 0.33 | 0.36 | 0.16 | grid | 0 | no | --- | yes | - | - | no | pos | - | 7.130048e-03 | + |
| R3_00010101 | 0.33 | 0.36 | 0.2 | grid | 0 | no | --- | yes | - | - | no | pos | - | 7.641852e-03 | + |
| R3_00010101 | 0.33 | 0.36 | 0.24 | grid | 0 | no | --- | yes | - | - | no | pos | - | 7.706896e-03 | + |
| R3_00010101 | 0.33 | 0.36 | 0.28 | grid | 0 | no | --- | yes | - | - | no | pos | - | 7.362274e-03 | + |
| R3_00010101 | 0.33 | 0.36 | 0.32 | grid | 0 | no | --- | yes | - | - | no | pos | - | 6.647665e-03 | + |
| R3_00010101 | 0.33 | 0.36 | 0.36 | grid | 0 | no | --- | yes | - | - | no | pos | - | 5.604761e-03 | + |
| R3_00010101 | 0.33 | 0.36 | 0.4 | grid | 0 | no | --- | yes | - | - | no | pos | - | 4.276732e-03 | + |
| R3_00010101 | 0.33 | 0.36 | 0.44 | grid | 0 | no | --- | yes | - | - | no | pos | - | 2.707720e-03 | + |
| R4_0011110011000100 | 0.05 | 0.3 | 0.04 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 2.203539e-04 | + |
| R4_0011110011000100 | 0.05 | 0.3 | 0.08 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 7.720712e-04 | + |
| R4_0011110011000100 | 0.05 | 0.3 | 0.12 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 1.505880e-03 | + |
| R4_0011110011000100 | 0.05 | 0.3 | 0.16 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 2.291091e-03 | + |
| R4_0011110011000100 | 0.05 | 0.3 | 0.2 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 3.014626e-03 | + |
| R4_0011110011000100 | 0.05 | 0.3 | 0.24 | grid | 0 | no | ---- | yes | 123 | 3 | yes | neg | 123 | -6.553983e-03 | - |
| R4_0011110011000100 | 0.05 | 0.3 | 0.28 | grid | 0 | yes | ---- | yes | 12 13 123 0123 | 2 | yes | neg | 123 | -1.244320e-02 | - |
| R4_0011110011000100 | 0.05 | 0.3 | 0.32 | grid | 1 | no | +-++ | yes | 0 2 3 01 02 03 23 023 | 1 | no | neg | 023 | -1.167133e-02 | - |
| R4_0011110011000100 | 0.05 | 0.3 | 0.36 | grid | 1 | no | +-++ | yes | 0 2 3 02 03 023 | 1 | no | neg | 023 | -6.291575e-03 | - |
| R4_0011110011000100 | 0.05 | 0.3 | 0.4 | grid | 1 | no | +--- | yes | 0 02 03 023 | 1 | no | neg | 023 | -2.965834e-03 | - |
| R4_0011110011000100 | 0.2 | 0.12 | 0.04 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 3.668859e-04 | + |
| R4_0011110011000100 | 0.2 | 0.12 | 0.08 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 1.285137e-03 | + |
| R4_0011110011000100 | 0.2 | 0.12 | 0.12 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 2.505418e-03 | + |
| R4_0011110011000100 | 0.2 | 0.12 | 0.16 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 3.809442e-03 | + |
| R4_0011110011000100 | 0.2 | 0.12 | 0.2 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 5.008964e-03 | + |
| R4_0011110011000100 | 0.2 | 0.12 | 0.24 | grid | 0 | no | ---- | yes | 123 | 3 | yes | neg | 123 | -1.096881e-02 | - |
| R4_0011110011000100 | 0.2 | 0.12 | 0.28 | grid | 0 | yes | ---- | yes | 12 13 123 0123 | 2 | yes | neg | 123 | -2.093321e-02 | - |
| R4_0011110011000100 | 0.2 | 0.12 | 0.32 | grid | 1 | no | +-++ | yes | 0 2 3 01 02 03 23 023 | 1 | no | neg | 023 | -1.967468e-02 | - |
| R4_0011110011000100 | 0.2 | 0.12 | 0.36 | grid | 1 | no | +-++ | yes | 0 2 3 02 03 023 | 1 | no | neg | 023 | -1.054506e-02 | - |
| R4_0011110011000100 | 0.2 | 0.12 | 0.4 | grid | 1 | no | +--- | yes | 0 02 03 023 | 1 | no | neg | 023 | -4.953896e-03 | - |
| R4_0011110011000100 | 0.33 | 0.36 | 0.04 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 5.815739e-05 | + |
| R4_0011110011000100 | 0.33 | 0.36 | 0.08 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 2.036547e-04 | + |
| R4_0011110011000100 | 0.33 | 0.36 | 0.12 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 3.968455e-04 | + |
| R4_0011110011000100 | 0.33 | 0.36 | 0.16 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 6.030430e-04 | + |
| R4_0011110011000100 | 0.33 | 0.36 | 0.2 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 7.924414e-04 | + |
| R4_0011110011000100 | 0.33 | 0.36 | 0.24 | grid | 0 | no | ---- | yes | 123 | 3 | yes | neg | 123 | -1.747255e-03 | - |
| R4_0011110011000100 | 0.33 | 0.36 | 0.28 | grid | 0 | yes | ---- | yes | 12 13 123 0123 | 2 | yes | neg | 123 | -3.350319e-03 | - |
| R4_0011110011000100 | 0.33 | 0.36 | 0.32 | grid | 1 | no | +-++ | yes | 0 2 3 01 02 03 23 023 | 1 | no | neg | 023 | -3.151795e-03 | - |
| R4_0011110011000100 | 0.33 | 0.36 | 0.36 | grid | 1 | no | +-++ | yes | 0 2 3 02 03 023 | 1 | no | neg | 023 | -1.681029e-03 | - |
| R4_0011110011000100 | 0.33 | 0.36 | 0.4 | grid | 1 | no | +--- | yes | 0 02 03 023 | 1 | no | neg | 023 | -7.874118e-04 | - |
| R4_0011110011000100 | 0.02 | 0.46 | 0.04 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 8.324123e-05 | + |
| R4_0011110011000100 | 0.02 | 0.46 | 0.08 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 2.916727e-04 | + |
| R4_0011110011000100 | 0.02 | 0.46 | 0.12 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 5.689386e-04 | + |
| R4_0011110011000100 | 0.02 | 0.46 | 0.16 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 8.657027e-04 | + |
| R4_0011110011000100 | 0.02 | 0.46 | 0.2 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 1.139252e-03 | + |
| R4_0011110011000100 | 0.02 | 0.46 | 0.24 | grid | 0 | no | ---- | yes | 123 | 3 | yes | neg | 123 | -2.473421e-03 | - |
| R4_0011110011000100 | 0.02 | 0.46 | 0.28 | grid | 1 | no | ++++ | yes | 0 1 2 3 01 02 03 23 012 013 023 | 1 | no | neg | 012 013 023 | -7.557355e-03 | - |
| R4_0011110011000100 | 0.02 | 0.46 | 0.32 | grid | 1 | no | +-++ | yes | 0 2 3 01 02 03 23 023 | 1 | no | neg | 023 | -4.397940e-03 | - |
| R4_0011110011000100 | 0.02 | 0.46 | 0.36 | grid | 1 | no | +-++ | yes | 0 2 3 02 03 023 | 1 | no | neg | 023 | -2.373528e-03 | - |
| R4_0011110011000100 | 0.02 | 0.46 | 0.4 | grid | 1 | no | +--- | yes | 0 02 03 023 | 1 | no | neg | 023 | -1.119651e-03 | - |
| R4_0011110011000100 | 0.12 | 0.2 | 0.04 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 3.174269e-04 | + |
| R4_0011110011000100 | 0.12 | 0.2 | 0.08 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 1.112061e-03 | + |
| R4_0011110011000100 | 0.12 | 0.2 | 0.12 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 2.168558e-03 | + |
| R4_0011110011000100 | 0.12 | 0.2 | 0.16 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 3.298373e-03 | + |
| R4_0011110011000100 | 0.12 | 0.2 | 0.2 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 4.338601e-03 | + |
| R4_0011110011000100 | 0.12 | 0.2 | 0.24 | grid | 0 | no | ---- | yes | 123 | 3 | yes | neg | 123 | -9.463460e-03 | - |
| R4_0011110011000100 | 0.12 | 0.2 | 0.28 | grid | 0 | yes | ---- | yes | 12 13 123 0123 | 2 | yes | neg | 123 | -1.800989e-02 | - |
| R4_0011110011000100 | 0.12 | 0.2 | 0.32 | grid | 1 | no | +-++ | yes | 0 2 3 01 02 03 23 023 | 1 | no | neg | 023 | -1.691088e-02 | - |
| R4_0011110011000100 | 0.12 | 0.2 | 0.36 | grid | 1 | no | +-++ | yes | 0 2 3 02 03 023 | 1 | no | neg | 023 | -9.091450e-03 | - |
| R4_0011110011000100 | 0.12 | 0.2 | 0.4 | grid | 1 | no | +--- | yes | 0 02 03 023 | 1 | no | neg | 023 | -4.278804e-03 | - |
| R4_1000001000101110 | 0.05 | 0.3 | 0.04 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 3.302147e-03 | + |
| R4_1000001000101110 | 0.05 | 0.3 | 0.08 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 5.597344e-03 | + |
| R4_1000001000101110 | 0.05 | 0.3 | 0.12 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 7.016189e-03 | + |
| R4_1000001000101110 | 0.05 | 0.3 | 0.16 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 4.396741e-03 | + |
| R4_1000001000101110 | 0.05 | 0.3 | 0.2 | grid | 1 | no | ---- | yes | 123 | 3 | yes | neg | 123 | -7.861772e-03 | - |
| R4_1000001000101110 | 0.05 | 0.3 | 0.24 | grid | 1 | no | ---- | yes | 23 123 | 2 | yes | neg | 123 | -1.502795e-02 | - |
| R4_1000001000101110 | 0.05 | 0.3 | 0.28 | grid | 0 | yes | ++++ | yes | 0 1 2 3 01 02 03 012 013 023 0123 | 1 | no | neg | 012 013 023 | -3.209235e-02 | - |
| R4_1000001000101110 | 0.05 | 0.3 | 0.32 | grid | 0 | yes | ++-- | yes | 0 1 01 02 03 012 013 023 0123 | 1 | no | neg | 012 013 023 | -2.562162e-02 | - |
| R4_1000001000101110 | 0.05 | 0.3 | 0.36 | grid | 0 | yes | ++-- | yes | 0 1 01 02 03 012 013 023 0123 | 1 | no | neg | 012 013 023 | -1.975205e-02 | - |
| R4_1000001000101110 | 0.05 | 0.3 | 0.4 | grid | 0 | yes | +--- | yes | 0 01 02 03 012 013 023 0123 | 1 | no | neg | 012 013 023 | -1.422396e-02 | - |
| R4_1000001000101110 | 0.2 | 0.12 | 0.04 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 2.417037e-03 | + |
| R4_1000001000101110 | 0.2 | 0.12 | 0.08 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 4.089223e-03 | + |
| R4_1000001000101110 | 0.2 | 0.12 | 0.12 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 5.118885e-03 | + |
| R4_1000001000101110 | 0.2 | 0.12 | 0.16 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 7.294901e-03 | + |
| R4_1000001000101110 | 0.2 | 0.12 | 0.2 | grid | 1 | no | ---- | yes | 123 | 3 | yes | neg | 123 | -1.318962e-02 | - |
| R4_1000001000101110 | 0.2 | 0.12 | 0.24 | grid | 1 | no | ---- | yes | 23 123 | 2 | yes | neg | 123 | -2.543645e-02 | - |
| R4_1000001000101110 | 0.2 | 0.12 | 0.28 | grid | 0 | yes | ++++ | yes | 0 1 2 3 01 02 03 012 013 023 0123 | 1 | no | neg | 012 013 023 | -5.473333e-02 | - |
| R4_1000001000101110 | 0.2 | 0.12 | 0.32 | grid | 0 | yes | ++-- | yes | 0 1 01 02 03 012 013 023 0123 | 1 | no | neg | 012 013 023 | -4.344632e-02 | - |
| R4_1000001000101110 | 0.2 | 0.12 | 0.36 | grid | 0 | yes | ++-- | yes | 0 1 01 02 03 012 013 023 0123 | 1 | no | neg | 012 013 023 | -3.334078e-02 | - |
| R4_1000001000101110 | 0.2 | 0.12 | 0.4 | grid | 0 | yes | +--- | yes | 0 01 02 03 012 013 023 0123 | 1 | no | neg | 012 013 023 | -2.391506e-02 | - |
| R4_1000001000101110 | 0.33 | 0.36 | 0.04 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 1.315908e-03 | + |
| R4_1000001000101110 | 0.33 | 0.36 | 0.08 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 2.221232e-03 | + |
| R4_1000001000101110 | 0.33 | 0.36 | 0.12 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 2.776233e-03 | + |
| R4_1000001000101110 | 0.33 | 0.36 | 0.16 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 1.152678e-03 | + |
| R4_1000001000101110 | 0.33 | 0.36 | 0.2 | grid | 1 | no | ---- | yes | 123 | 3 | yes | neg | 123 | -2.104791e-03 | - |
| R4_1000001000101110 | 0.33 | 0.36 | 0.24 | grid | 1 | no | ---- | yes | 23 123 | 2 | yes | neg | 123 | -4.088442e-03 | - |
| R4_1000001000101110 | 0.33 | 0.36 | 0.28 | grid | 1 | no | ---- | yes | 12 13 23 123 | 2 | yes | neg | 123 | -5.048932e-03 | - |
| R4_1000001000101110 | 0.33 | 0.36 | 0.32 | grid | 0 | yes | ++-- | yes | 0 1 01 02 03 012 013 023 0123 | 1 | no | neg | 012 013 023 | -7.012279e-03 | - |
| R4_1000001000101110 | 0.33 | 0.36 | 0.36 | grid | 0 | yes | ++-- | yes | 0 1 01 02 03 012 013 023 0123 | 1 | no | neg | 012 013 023 | -5.357396e-03 | - |
| R4_1000001000101110 | 0.33 | 0.36 | 0.4 | grid | 0 | yes | +--- | yes | 0 01 02 03 012 013 023 0123 | 1 | no | neg | 012 013 023 | -3.827834e-03 | - |
| R4_1000001000101110 | 0.02 | 0.46 | 0.04 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 2.357305e-03 | + |
| R4_1000001000101110 | 0.02 | 0.46 | 0.08 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 3.997041e-03 | + |
| R4_1000001000101110 | 0.02 | 0.46 | 0.12 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 5.011372e-03 | + |
| R4_1000001000101110 | 0.02 | 0.46 | 0.16 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 1.662048e-03 | + |
| R4_1000001000101110 | 0.02 | 0.46 | 0.2 | grid | 1 | no | ---- | yes | 123 | 3 | yes | neg | 123 | -2.965403e-03 | - |
| R4_1000001000101110 | 0.02 | 0.46 | 0.24 | grid | 1 | no | ---- | yes | 23 123 | 2 | yes | neg | 123 | -5.657988e-03 | - |
| R4_1000001000101110 | 0.02 | 0.46 | 0.28 | grid | 1 | no | ---- | yes | 12 13 23 123 | 2 | yes | neg | 123 | -6.908471e-03 | - |
| R4_1000001000101110 | 0.02 | 0.46 | 0.32 | grid | 0 | yes | ++-- | yes | 0 1 01 02 03 012 013 023 0123 | 1 | no | neg | 012 013 023 | -9.646269e-03 | - |
| R4_1000001000101110 | 0.02 | 0.46 | 0.36 | grid | 0 | yes | ++-- | yes | 0 1 01 02 03 012 013 023 0123 | 1 | no | neg | 012 013 023 | -7.442766e-03 | - |
| R4_1000001000101110 | 0.02 | 0.46 | 0.4 | grid | 0 | yes | +--- | yes | 0 01 02 03 012 013 023 0123 | 1 | no | neg | 012 013 023 | -5.363620e-03 | - |
| R4_1000001000101110 | 0.12 | 0.2 | 0.04 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 2.952550e-03 | + |
| R4_1000001000101110 | 0.12 | 0.2 | 0.08 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 5.000679e-03 | + |
| R4_1000001000101110 | 0.12 | 0.2 | 0.12 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 6.264637e-03 | + |
| R4_1000001000101110 | 0.12 | 0.2 | 0.16 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 6.323446e-03 | + |
| R4_1000001000101110 | 0.12 | 0.2 | 0.2 | grid | 1 | no | ---- | yes | 123 | 3 | yes | neg | 123 | -1.136523e-02 | - |
| R4_1000001000101110 | 0.12 | 0.2 | 0.24 | grid | 1 | no | ---- | yes | 23 123 | 2 | yes | neg | 123 | -2.181647e-02 | - |
| R4_1000001000101110 | 0.12 | 0.2 | 0.28 | grid | 0 | yes | ++++ | yes | 0 1 2 3 01 02 03 012 013 023 0123 | 1 | no | neg | 012 013 023 | -4.673440e-02 | - |
| R4_1000001000101110 | 0.12 | 0.2 | 0.32 | grid | 0 | yes | ++-- | yes | 0 1 01 02 03 012 013 023 0123 | 1 | no | neg | 012 013 023 | -3.721349e-02 | - |
| R4_1000001000101110 | 0.12 | 0.2 | 0.36 | grid | 0 | yes | ++-- | yes | 0 1 01 02 03 012 013 023 0123 | 1 | no | neg | 012 013 023 | -2.862926e-02 | - |
| R4_1000001000101110 | 0.12 | 0.2 | 0.4 | grid | 0 | yes | +--- | yes | 0 01 02 03 012 013 023 0123 | 1 | no | neg | 012 013 023 | -2.058016e-02 | - |
| R4_0110100010011001 | 0.05 | 0.3 | 0.04 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 2.316272e-03 | + |
| R4_0110100010011001 | 0.05 | 0.3 | 0.08 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 3.745648e-03 | + |
| R4_0110100010011001 | 0.05 | 0.3 | 0.12 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 4.472275e-03 | + |
| R4_0110100010011001 | 0.05 | 0.3 | 0.16 | grid | 0 | no | ---- | yes | 012 | 3 | yes | neg | 012 | -2.013274e-03 | - |
| R4_0110100010011001 | 0.05 | 0.3 | 0.2 | grid | 0 | yes | ---- | yes | 012 0123 | 3 | yes | neg | 012 | -1.301385e-02 | - |
| R4_0110100010011001 | 0.05 | 0.3 | 0.24 | grid | 1 | no | ++++ | yes | 0 1 2 3 03 13 23 013 023 123 | 1 | no | neg | 013 023 123 | -1.687541e-02 | - |
| R4_0110100010011001 | 0.05 | 0.3 | 0.28 | grid | 1 | no | --++ | yes | 2 3 23 | 1 | no | neg | - | -1.071497e-02 | - |
| R4_0110100010011001 | 0.05 | 0.3 | 0.32 | grid | 1 | no | --++ | yes | 2 3 23 | 1 | no | neg | - | -6.650545e-03 | - |
| R4_0110100010011001 | 0.05 | 0.3 | 0.36 | grid | 1 | no | ---+ | yes | 3 23 | 1 | no | neg | - | -4.173387e-03 | - |
| R4_0110100010011001 | 0.05 | 0.3 | 0.4 | grid | 1 | no | ---+ | yes | 3 23 | 1 | no | neg | - | -2.720582e-03 | - |
| R4_0110100010011001 | 0.2 | 0.12 | 0.04 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 1.648507e-03 | + |
| R4_0110100010011001 | 0.2 | 0.12 | 0.08 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 2.662306e-03 | + |
| R4_0110100010011001 | 0.2 | 0.12 | 0.12 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 3.175882e-03 | + |
| R4_0110100010011001 | 0.2 | 0.12 | 0.16 | grid | 0 | no | ---- | yes | 012 | 3 | yes | neg | 012 | -3.357282e-03 | - |
| R4_0110100010011001 | 0.2 | 0.12 | 0.2 | grid | 0 | yes | ---- | yes | 012 0123 | 3 | yes | neg | 012 | -2.189822e-02 | - |
| R4_0110100010011001 | 0.2 | 0.12 | 0.24 | grid | 1 | no | ++++ | yes | 0 1 2 3 03 13 23 013 023 123 | 1 | no | neg | 013 023 123 | -2.859696e-02 | - |
| R4_0110100010011001 | 0.2 | 0.12 | 0.28 | grid | 1 | no | --++ | yes | 2 3 23 | 1 | no | neg | - | -1.803559e-02 | - |
| R4_0110100010011001 | 0.2 | 0.12 | 0.32 | grid | 1 | no | --++ | yes | 2 3 23 | 1 | no | neg | - | -1.114841e-02 | - |
| R4_0110100010011001 | 0.2 | 0.12 | 0.36 | grid | 1 | no | ---+ | yes | 3 23 | 1 | no | neg | - | -6.979057e-03 | - |
| R4_0110100010011001 | 0.2 | 0.12 | 0.4 | grid | 1 | no | ---+ | yes | 3 23 | 1 | no | neg | - | -4.543212e-03 | - |
| R4_0110100010011001 | 0.33 | 0.36 | 0.04 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 8.740817e-04 | + |
| R4_0110100010011001 | 0.33 | 0.36 | 0.08 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 1.409516e-03 | + |
| R4_0110100010011001 | 0.33 | 0.36 | 0.12 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 4.180351e-03 | + |
| R4_0110100010011001 | 0.33 | 0.36 | 0.16 | grid | 0 | no | ---- | yes | 012 | 3 | yes | neg | 012 | -5.329864e-04 | - |
| R4_0110100010011001 | 0.33 | 0.36 | 0.2 | grid | 0 | yes | ---- | yes | 012 0123 | 3 | yes | neg | 012 | -3.505795e-03 | - |
| R4_0110100010011001 | 0.33 | 0.36 | 0.24 | grid | 1 | no | ++++ | yes | 0 1 2 3 03 13 23 013 023 123 | 1 | no | neg | 013 023 123 | -4.602300e-03 | - |
| R4_0110100010011001 | 0.33 | 0.36 | 0.28 | grid | 1 | no | --++ | yes | 2 3 23 | 1 | no | neg | - | -2.885964e-03 | - |
| R4_0110100010011001 | 0.33 | 0.36 | 0.32 | grid | 1 | no | --++ | yes | 2 3 23 | 1 | no | neg | - | -1.777568e-03 | - |
| R4_0110100010011001 | 0.33 | 0.36 | 0.36 | grid | 1 | no | ---+ | yes | 3 23 | 1 | no | neg | - | -1.110440e-03 | - |
| R4_0110100010011001 | 0.33 | 0.36 | 0.4 | grid | 1 | no | ---+ | yes | 3 23 | 1 | no | neg | - | -7.219886e-04 | - |
| R4_0110100010011001 | 0.02 | 0.46 | 0.04 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 1.662335e-03 | + |
| R4_0110100010011001 | 0.02 | 0.46 | 0.08 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 2.688764e-03 | + |
| R4_0110100010011001 | 0.02 | 0.46 | 0.12 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 6.117519e-03 | + |
| R4_0110100010011001 | 0.02 | 0.46 | 0.16 | grid | 0 | no | ---- | yes | 012 | 3 | yes | neg | 012 | -7.603168e-04 | - |
| R4_0110100010011001 | 0.02 | 0.46 | 0.2 | grid | 0 | yes | ---- | yes | 012 0123 | 3 | yes | neg | 012 | -4.906243e-03 | - |
| R4_0110100010011001 | 0.02 | 0.46 | 0.24 | grid | 1 | no | ++++ | yes | 0 1 2 3 03 13 23 013 023 123 | 1 | no | neg | 013 023 123 | -6.352320e-03 | - |
| R4_0110100010011001 | 0.02 | 0.46 | 0.28 | grid | 1 | no | --++ | yes | 2 3 23 | 1 | no | neg | - | -4.038878e-03 | - |
| R4_0110100010011001 | 0.02 | 0.46 | 0.32 | grid | 1 | no | --++ | yes | 2 3 23 | 1 | no | neg | - | -2.508901e-03 | - |
| R4_0110100010011001 | 0.02 | 0.46 | 0.36 | grid | 1 | no | ---+ | yes | 3 23 | 1 | no | neg | - | -1.575155e-03 | - |
| R4_0110100010011001 | 0.02 | 0.46 | 0.4 | grid | 1 | no | ---+ | yes | 3 23 | 1 | no | neg | - | -1.027110e-03 | - |
| R4_0110100010011001 | 0.12 | 0.2 | 0.04 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 2.044746e-03 | + |
| R4_0110100010011001 | 0.12 | 0.2 | 0.08 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 3.304685e-03 | + |
| R4_0110100010011001 | 0.12 | 0.2 | 0.12 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 3.944185e-03 | + |
| R4_0110100010011001 | 0.12 | 0.2 | 0.16 | grid | 0 | no | ---- | yes | 012 | 3 | yes | neg | 012 | -2.902224e-03 | - |
| R4_0110100010011001 | 0.12 | 0.2 | 0.2 | grid | 0 | yes | ---- | yes | 012 0123 | 3 | yes | neg | 012 | -1.883759e-02 | - |
| R4_0110100010011001 | 0.12 | 0.2 | 0.24 | grid | 1 | no | ++++ | yes | 0 1 2 3 03 13 23 013 023 123 | 1 | no | neg | 013 023 123 | -2.451087e-02 | - |
| R4_0110100010011001 | 0.12 | 0.2 | 0.28 | grid | 1 | no | --++ | yes | 2 3 23 | 1 | no | neg | - | -1.551397e-02 | - |
| R4_0110100010011001 | 0.12 | 0.2 | 0.32 | grid | 1 | no | --++ | yes | 2 3 23 | 1 | no | neg | - | -9.610745e-03 | - |
| R4_0110100010011001 | 0.12 | 0.2 | 0.36 | grid | 1 | no | ---+ | yes | 3 23 | 1 | no | neg | - | -6.024219e-03 | - |
| R4_0110100010011001 | 0.12 | 0.2 | 0.4 | grid | 1 | no | ---+ | yes | 3 23 | 1 | no | neg | - | -3.924565e-03 | - |
| R4_0110100011101000 | 0.05 | 0.3 | 0.04 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 4.154907e-06 | + |
| R4_0110100011101000 | 0.05 | 0.3 | 0.08 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 3.035161e-05 | + |
| R4_0110100011101000 | 0.05 | 0.3 | 0.12 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 9.270111e-05 | + |
| R4_0110100011101000 | 0.05 | 0.3 | 0.16 | grid | 0 | no | ---- | yes | 012 | 3 | yes | neg | 012 | -1.165172e-02 | - |
| R4_0110100011101000 | 0.05 | 0.3 | 0.2 | grid | 1 | no | ++++ | yes | 0 1 2 3 01 02 03 12 13 23 013 023 123 | 1 | no | neg | 013 023 123 | -4.215899e-02 | - |
| R4_0110100011101000 | 0.05 | 0.3 | 0.24 | grid | 1 | no | ++++ | yes | 0 1 2 3 03 13 23 013 023 123 | 1 | no | neg | 013 023 123 | -3.246586e-02 | - |
| R4_0110100011101000 | 0.05 | 0.3 | 0.28 | grid | 1 | no | ---+ | yes | 3 03 13 23 | 1 | no | neg | - | -2.398159e-02 | - |
| R4_0110100011101000 | 0.05 | 0.3 | 0.32 | grid | 1 | no | ---+ | yes | 3 03 13 23 | 1 | no | neg | - | -1.686125e-02 | - |
| R4_0110100011101000 | 0.05 | 0.3 | 0.36 | grid | 1 | no | ---+ | yes | 3 03 13 23 | 1 | no | neg | - | -1.110087e-02 | - |
| R4_0110100011101000 | 0.05 | 0.3 | 0.4 | grid | 1 | no | ---+ | yes | 3 | 1 | no | neg | - | -6.610225e-03 | - |
| R4_0110100011101000 | 0.2 | 0.12 | 0.04 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 2.962237e-06 | + |
| R4_0110100011101000 | 0.2 | 0.12 | 0.08 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 2.163874e-05 | + |
| R4_0110100011101000 | 0.2 | 0.12 | 0.12 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 6.608679e-05 | + |
| R4_0110100011101000 | 0.2 | 0.12 | 0.16 | grid | 0 | no | ---- | yes | 012 | 3 | yes | neg | 012 | -1.958013e-02 | - |
| R4_0110100011101000 | 0.2 | 0.12 | 0.2 | grid | 1 | no | ++++ | yes | 0 1 2 3 01 02 03 12 13 23 013 023 123 | 1 | no | neg | 013 023 123 | -7.308354e-02 | - |
| R4_0110100011101000 | 0.2 | 0.12 | 0.24 | grid | 1 | no | ++++ | yes | 0 1 2 3 03 13 23 013 023 123 | 1 | no | neg | 013 023 123 | -5.561146e-02 | - |
| R4_0110100011101000 | 0.2 | 0.12 | 0.28 | grid | 1 | no | ---+ | yes | 3 03 13 23 | 1 | no | neg | - | -4.073956e-02 | - |
| R4_0110100011101000 | 0.2 | 0.12 | 0.32 | grid | 1 | no | ---+ | yes | 3 03 13 23 | 1 | no | neg | - | -2.847199e-02 | - |
| R4_0110100011101000 | 0.2 | 0.12 | 0.36 | grid | 1 | no | ---+ | yes | 3 03 13 23 | 1 | no | neg | - | -1.866045e-02 | - |
| R4_0110100011101000 | 0.2 | 0.12 | 0.4 | grid | 1 | no | ---+ | yes | 3 | 1 | no | neg | - | -1.107288e-02 | - |
| R4_0110100011101000 | 0.33 | 0.36 | 0.04 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 1.573951e-06 | + |
| R4_0110100011101000 | 0.33 | 0.36 | 0.08 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 1.149723e-05 | + |
| R4_0110100011101000 | 0.33 | 0.36 | 0.12 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 3.511165e-05 | + |
| R4_0110100011101000 | 0.33 | 0.36 | 0.16 | grid | 0 | no | ---- | yes | 012 | 3 | yes | neg | 012 | -3.130984e-03 | - |
| R4_0110100011101000 | 0.33 | 0.36 | 0.2 | grid | 1 | no | ++++ | yes | 0 1 2 3 01 02 03 12 13 23 013 023 123 | 1 | no | neg | 013 023 123 | -1.201762e-02 | - |
| R4_0110100011101000 | 0.33 | 0.36 | 0.24 | grid | 1 | no | ++++ | yes | 0 1 2 3 03 13 23 013 023 123 | 1 | no | neg | 013 023 123 | -9.050671e-03 | - |
| R4_0110100011101000 | 0.33 | 0.36 | 0.28 | grid | 1 | no | ---+ | yes | 3 03 13 23 | 1 | no | neg | - | -6.580339e-03 | - |
| R4_0110100011101000 | 0.33 | 0.36 | 0.32 | grid | 1 | no | ---+ | yes | 3 03 13 23 | 1 | no | neg | - | -4.572824e-03 | - |
| R4_0110100011101000 | 0.33 | 0.36 | 0.36 | grid | 1 | no | ---+ | yes | 3 03 13 23 | 1 | no | neg | - | -2.984057e-03 | - |
| R4_0110100011101000 | 0.33 | 0.36 | 0.4 | grid | 1 | no | ---+ | yes | 3 | 1 | no | neg | - | -1.764802e-03 | - |
| R4_0110100011101000 | 0.02 | 0.46 | 0.04 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 2.981021e-06 | + |
| R4_0110100011101000 | 0.02 | 0.46 | 0.08 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 2.177644e-05 | + |
| R4_0110100011101000 | 0.02 | 0.46 | 0.12 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 6.651100e-05 | + |
| R4_0110100011101000 | 0.02 | 0.46 | 0.16 | grid | 0 | no | ---- | yes | 012 | 3 | yes | neg | 012 | -4.393864e-03 | - |
| R4_0110100011101000 | 0.02 | 0.46 | 0.2 | grid | 1 | no | ++++ | yes | 0 1 2 3 01 02 03 12 13 23 013 023 123 | 1 | no | neg | 013 023 123 | -1.580172e-02 | - |
| R4_0110100011101000 | 0.02 | 0.46 | 0.24 | grid | 1 | no | ++++ | yes | 0 1 2 3 03 13 23 013 023 123 | 1 | no | neg | 013 023 123 | -1.219782e-02 | - |
| R4_0110100011101000 | 0.02 | 0.46 | 0.28 | grid | 1 | no | ---+ | yes | 3 03 13 23 | 1 | no | neg | - | -9.024652e-03 | - |
| R4_0110100011101000 | 0.02 | 0.46 | 0.32 | grid | 1 | no | ---+ | yes | 3 03 13 23 | 1 | no | neg | - | -6.352392e-03 | - |
| R4_0110100011101000 | 0.02 | 0.46 | 0.36 | grid | 1 | no | ---+ | yes | 3 03 13 23 | 1 | no | neg | - | -4.185748e-03 | - |
| R4_0110100011101000 | 0.02 | 0.46 | 0.4 | grid | 1 | no | ---+ | yes | 3 | 1 | no | neg | - | -2.494124e-03 | - |
| R4_0110100011101000 | 0.12 | 0.2 | 0.04 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 3.670576e-06 | + |
| R4_0110100011101000 | 0.12 | 0.2 | 0.08 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 2.681335e-05 | + |
| R4_0110100011101000 | 0.12 | 0.2 | 0.12 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 8.189277e-05 | + |
| R4_0110100011101000 | 0.12 | 0.2 | 0.16 | grid | 0 | no | ---- | yes | 012 | 3 | yes | neg | 012 | -1.685552e-02 | - |
| R4_0110100011101000 | 0.12 | 0.2 | 0.2 | grid | 1 | no | ++++ | yes | 0 1 2 3 01 02 03 12 13 23 013 023 123 | 1 | no | neg | 013 023 123 | -6.187024e-02 | - |
| R4_0110100011101000 | 0.12 | 0.2 | 0.24 | grid | 1 | no | ++++ | yes | 0 1 2 3 03 13 23 013 023 123 | 1 | no | neg | 013 023 123 | -4.737976e-02 | - |
| R4_0110100011101000 | 0.12 | 0.2 | 0.28 | grid | 1 | no | ---+ | yes | 3 03 13 23 | 1 | no | neg | - | -3.486489e-02 | - |
| R4_0110100011101000 | 0.12 | 0.2 | 0.32 | grid | 1 | no | ---+ | yes | 3 03 13 23 | 1 | no | neg | - | -2.444618e-02 | - |
| R4_0110100011101000 | 0.12 | 0.2 | 0.36 | grid | 1 | no | ---+ | yes | 3 03 13 23 | 1 | no | neg | - | -1.606158e-02 | - |
| R4_0110100011101000 | 0.12 | 0.2 | 0.4 | grid | 1 | no | ---+ | yes | 3 | 1 | no | neg | - | -9.548980e-03 | - |
| R4_1000001000101111 | 0.05 | 0.3 | 0.04 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 2.210168e-03 | + |
| R4_1000001000101111 | 0.05 | 0.3 | 0.08 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 3.353857e-03 | + |
| R4_1000001000101111 | 0.05 | 0.3 | 0.12 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 3.671459e-03 | + |
| R4_1000001000101111 | 0.05 | 0.3 | 0.16 | grid | 1 | no | ---- | yes | 123 | 3 | yes | neg | 123 | -1.676708e-03 | - |
| R4_1000001000101111 | 0.05 | 0.3 | 0.2 | grid | 1 | no | ---- | yes | 123 | 3 | yes | neg | 123 | -1.469750e-02 | - |
| R4_1000001000101111 | 0.05 | 0.3 | 0.24 | grid | 0 | yes | ++++ | yes | 0 1 2 3 01 02 03 12 13 012 013 023 0123 | 1 | no | neg | 012 013 023 | -3.842892e-02 | - |
| R4_1000001000101111 | 0.05 | 0.3 | 0.28 | grid | 0 | no | ++++ | yes | 0 1 2 3 01 02 03 012 013 023 | 1 | no | neg | 012 013 023 | -3.078612e-02 | - |
| R4_1000001000101111 | 0.05 | 0.3 | 0.32 | grid | 0 | no | ++-- | yes | 0 1 01 02 03 012 013 | 1 | no | neg | 012 013 | -2.397112e-02 | - |
| R4_1000001000101111 | 0.05 | 0.3 | 0.36 | grid | 0 | no | +--- | yes | 0 01 02 03 012 013 | 1 | no | neg | 012 013 | -1.787232e-02 | - |
| R4_1000001000101111 | 0.05 | 0.3 | 0.4 | grid | 0 | no | +--- | yes | 0 01 02 03 012 013 | 1 | no | neg | 012 013 | -1.233667e-02 | - |
| R4_1000001000101111 | 0.2 | 0.12 | 0.04 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 1.573274e-03 | + |
| R4_1000001000101111 | 0.2 | 0.12 | 0.08 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 2.385281e-03 | + |
| R4_1000001000101111 | 0.2 | 0.12 | 0.12 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 2.610234e-03 | + |
| R4_1000001000101111 | 0.2 | 0.12 | 0.16 | grid | 1 | no | ---- | yes | 123 | 3 | yes | neg | 123 | -2.795724e-03 | - |
| R4_1000001000101111 | 0.2 | 0.12 | 0.2 | grid | 1 | no | ---- | yes | 123 | 3 | yes | neg | 123 | -2.481519e-02 | - |
| R4_1000001000101111 | 0.2 | 0.12 | 0.24 | grid | 0 | yes | ++++ | yes | 0 1 2 3 01 02 03 12 13 012 013 023 0123 | 1 | no | neg | 012 013 023 | -6.602745e-02 | - |
| R4_1000001000101111 | 0.2 | 0.12 | 0.28 | grid | 0 | no | ++++ | yes | 0 1 2 3 01 02 03 012 013 023 | 1 | no | neg | 012 013 023 | -5.247596e-02 | - |
| R4_1000001000101111 | 0.2 | 0.12 | 0.32 | grid | 0 | no | ++-- | yes | 0 1 01 02 03 012 013 | 1 | no | neg | 012 013 | -4.062027e-02 | - |
| R4_1000001000101111 | 0.2 | 0.12 | 0.36 | grid | 0 | no | +--- | yes | 0 01 02 03 012 013 | 1 | no | neg | 012 013 | -3.014586e-02 | - |
| R4_1000001000101111 | 0.2 | 0.12 | 0.4 | grid | 0 | no | +--- | yes | 0 01 02 03 012 013 | 1 | no | neg | 012 013 | -2.072743e-02 | - |
| R4_1000001000101111 | 0.33 | 0.36 | 0.04 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 8.343451e-04 | + |
| R4_1000001000101111 | 0.33 | 0.36 | 0.08 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 1.263639e-03 | + |
| R4_1000001000101111 | 0.33 | 0.36 | 0.12 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 1.382275e-03 | + |
| R4_1000001000101111 | 0.33 | 0.36 | 0.16 | grid | 1 | no | ---- | yes | 123 | 3 | yes | neg | 123 | -4.437681e-04 | - |
| R4_1000001000101111 | 0.33 | 0.36 | 0.2 | grid | 1 | no | ---- | yes | 123 | 3 | yes | neg | 123 | -3.982692e-03 | - |
| R4_1000001000101111 | 0.33 | 0.36 | 0.24 | grid | 0 | yes | ++++ | yes | 0 1 2 3 01 02 03 12 13 012 013 023 0123 | 1 | no | neg | 012 013 023 | -1.078503e-02 | - |
| R4_1000001000101111 | 0.33 | 0.36 | 0.28 | grid | 0 | no | ++++ | yes | 0 1 2 3 01 02 03 012 013 023 | 1 | no | neg | 012 013 023 | -8.509800e-03 | - |
| R4_1000001000101111 | 0.33 | 0.36 | 0.32 | grid | 0 | no | ++-- | yes | 0 1 01 02 03 012 013 | 1 | no | neg | 012 013 | -6.550605e-03 | - |
| R4_1000001000101111 | 0.33 | 0.36 | 0.36 | grid | 0 | no | +--- | yes | 0 01 02 03 012 013 | 1 | no | neg | 012 013 | -4.839530e-03 | - |
| R4_1000001000101111 | 0.33 | 0.36 | 0.4 | grid | 0 | no | +--- | yes | 0 01 02 03 012 013 | 1 | no | neg | 012 013 | -3.314635e-03 | - |
| R4_1000001000101111 | 0.02 | 0.46 | 0.04 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 1.586135e-03 | + |
| R4_1000001000101111 | 0.02 | 0.46 | 0.08 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 2.407261e-03 | + |
| R4_1000001000101111 | 0.02 | 0.46 | 0.12 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 6.944191e-03 | + |
| R4_1000001000101111 | 0.02 | 0.46 | 0.16 | grid | 1 | no | ---- | yes | 123 | 3 | yes | neg | 123 | -6.332217e-04 | - |
| R4_1000001000101111 | 0.02 | 0.46 | 0.2 | grid | 1 | no | ---- | yes | 123 | 3 | yes | neg | 123 | -5.536903e-03 | - |
| R4_1000001000101111 | 0.02 | 0.46 | 0.24 | grid | 1 | no | ---- | yes | 23 123 | 2 | yes | neg | 123 | -8.432619e-03 | - |
| R4_1000001000101111 | 0.02 | 0.46 | 0.28 | grid | 0 | no | ++++ | yes | 0 1 2 3 01 02 03 012 013 023 | 1 | no | neg | 012 013 023 | -1.157898e-02 | - |
| R4_1000001000101111 | 0.02 | 0.46 | 0.32 | grid | 0 | no | ++-- | yes | 0 1 01 02 03 012 013 | 1 | no | neg | 012 013 | -9.025809e-03 | - |
| R4_1000001000101111 | 0.02 | 0.46 | 0.36 | grid | 0 | no | +--- | yes | 0 01 02 03 012 013 | 1 | no | neg | 012 013 | -6.735213e-03 | - |
| R4_1000001000101111 | 0.02 | 0.46 | 0.4 | grid | 0 | no | +--- | yes | 0 01 02 03 012 013 | 1 | no | neg | 012 013 | -4.652443e-03 | - |
| R4_1000001000101111 | 0.12 | 0.2 | 0.04 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 1.951235e-03 | + |
| R4_1000001000101111 | 0.12 | 0.2 | 0.08 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 2.959815e-03 | + |
| R4_1000001000101111 | 0.12 | 0.2 | 0.12 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 3.239600e-03 | + |
| R4_1000001000101111 | 0.12 | 0.2 | 0.16 | grid | 1 | no | ---- | yes | 123 | 3 | yes | neg | 123 | -2.416943e-03 | - |
| R4_1000001000101111 | 0.12 | 0.2 | 0.2 | grid | 1 | no | ---- | yes | 123 | 3 | yes | neg | 123 | -2.130969e-02 | - |
| R4_1000001000101111 | 0.12 | 0.2 | 0.24 | grid | 0 | yes | ++++ | yes | 0 1 2 3 01 02 03 12 13 012 013 023 0123 | 1 | no | neg | 012 013 023 | -5.615464e-02 | - |
| R4_1000001000101111 | 0.12 | 0.2 | 0.28 | grid | 0 | no | ++++ | yes | 0 1 2 3 01 02 03 012 013 023 | 1 | no | neg | 012 013 023 | -4.482168e-02 | - |
| R4_1000001000101111 | 0.12 | 0.2 | 0.32 | grid | 0 | no | ++-- | yes | 0 1 01 02 03 012 013 | 1 | no | neg | 012 013 | -3.480655e-02 | - |
| R4_1000001000101111 | 0.12 | 0.2 | 0.36 | grid | 0 | no | +--- | yes | 0 01 02 03 012 013 | 1 | no | neg | 012 013 | -2.589690e-02 | - |
| R4_1000001000101111 | 0.12 | 0.2 | 0.4 | grid | 0 | no | +--- | yes | 0 01 02 03 012 013 | 1 | no | neg | 012 013 | -1.784437e-02 | - |
| R4_0110100110011000 | 0.05 | 0.3 | 0.04 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 2.113751e-03 | + |
| R4_0110100110011000 | 0.05 | 0.3 | 0.08 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 3.030337e-03 | + |
| R4_0110100110011000 | 0.05 | 0.3 | 0.12 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 3.073739e-03 | + |
| R4_0110100110011000 | 0.05 | 0.3 | 0.16 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 2.544389e-03 | + |
| R4_0110100110011000 | 0.05 | 0.3 | 0.2 | grid | 0 | yes | ---- | yes | 0123 | 4 | yes | neg | - | -3.245431e-03 | - |
| R4_0110100110011000 | 0.05 | 0.3 | 0.24 | grid | 1 | no | ++++ | yes | 0 1 2 3 01 02 03 12 13 23 | 1 | no | neg | - | -2.255329e-02 | - |
| R4_0110100110011000 | 0.05 | 0.3 | 0.28 | grid | 1 | no | --++ | yes | 2 3 23 | 1 | no | neg | - | -7.869855e-03 | - |
| R4_0110100110011000 | 0.05 | 0.3 | 0.32 | grid | 1 | no | --++ | yes | 2 3 23 | 1 | no | neg | - | -3.078737e-03 | - |
| R4_0110100110011000 | 0.05 | 0.3 | 0.36 | grid | 1 | no | --++ | yes | 2 3 | 1 | no | neg | - | -1.535621e-04 | - |
| R4_0110100110011000 | 0.05 | 0.3 | 0.4 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 1.135814e-03 | + |
| R4_0110100110011000 | 0.2 | 0.12 | 0.04 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 1.504596e-03 | + |
| R4_0110100110011000 | 0.2 | 0.12 | 0.08 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 2.155099e-03 | + |
| R4_0110100110011000 | 0.2 | 0.12 | 0.12 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 2.185359e-03 | + |
| R4_0110100110011000 | 0.2 | 0.12 | 0.16 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 1.809458e-03 | + |
| R4_0110100110011000 | 0.2 | 0.12 | 0.2 | grid | 0 | yes | ---- | yes | 0123 | 4 | yes | neg | - | -5.418550e-03 | - |
| R4_0110100110011000 | 0.2 | 0.12 | 0.24 | grid | 1 | no | ++++ | yes | 0 1 2 3 01 02 03 12 13 23 | 1 | no | neg | - | -3.841906e-02 | - |
| R4_0110100110011000 | 0.2 | 0.12 | 0.28 | grid | 1 | no | --++ | yes | 2 3 23 | 1 | no | neg | - | -1.320598e-02 | - |
| R4_0110100110011000 | 0.2 | 0.12 | 0.32 | grid | 1 | no | --++ | yes | 2 3 23 | 1 | no | neg | - | -5.141903e-03 | - |
| R4_0110100110011000 | 0.2 | 0.12 | 0.36 | grid | 1 | no | --++ | yes | 2 3 | 1 | no | neg | - | -2.557392e-04 | - |
| R4_0110100110011000 | 0.2 | 0.12 | 0.4 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 8.083576e-04 | + |
| R4_0110100110011000 | 0.33 | 0.36 | 0.04 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 7.979200e-04 | + |
| R4_0110100110011000 | 0.33 | 0.36 | 0.08 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 1.141746e-03 | + |
| R4_0110100110011000 | 0.33 | 0.36 | 0.12 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 1.157496e-03 | + |
| R4_0110100110011000 | 0.33 | 0.36 | 0.16 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 2.763650e-03 | + |
| R4_0110100110011000 | 0.33 | 0.36 | 0.2 | grid | 0 | yes | ---- | yes | 0123 | 4 | yes | neg | - | -8.611315e-04 | - |
| R4_0110100110011000 | 0.33 | 0.36 | 0.24 | grid | 1 | no | ++++ | yes | 0 1 2 3 01 02 03 12 13 23 | 1 | no | neg | - | -6.212912e-03 | - |
| R4_0110100110011000 | 0.33 | 0.36 | 0.28 | grid | 1 | no | --++ | yes | 2 3 23 | 1 | no | neg | - | -2.107656e-03 | - |
| R4_0110100110011000 | 0.33 | 0.36 | 0.32 | grid | 1 | no | --++ | yes | 2 3 23 | 1 | no | neg | - | -8.172766e-04 | - |
| R4_0110100110011000 | 0.33 | 0.36 | 0.36 | grid | 1 | no | --++ | yes | 2 3 | 1 | no | neg | - | -4.054813e-05 | - |
| R4_0110100110011000 | 0.33 | 0.36 | 0.4 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 3.296346e-04 | + |
| R4_0110100110011000 | 0.02 | 0.46 | 0.04 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 1.516953e-03 | + |
| R4_0110100110011000 | 0.02 | 0.46 | 0.08 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 2.175083e-03 | + |
| R4_0110100110011000 | 0.02 | 0.46 | 0.12 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 2.206352e-03 | + |
| R4_0110100110011000 | 0.02 | 0.46 | 0.16 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 4.022132e-03 | + |
| R4_0110100110011000 | 0.02 | 0.46 | 0.2 | grid | 0 | yes | ---- | yes | 0123 | 4 | yes | neg | - | -1.225349e-03 | - |
| R4_0110100110011000 | 0.02 | 0.46 | 0.24 | grid | 1 | no | ++++ | yes | 0 1 2 3 01 02 03 12 13 23 | 1 | no | neg | - | -8.481091e-03 | - |
| R4_0110100110011000 | 0.02 | 0.46 | 0.28 | grid | 1 | no | --++ | yes | 2 3 23 | 1 | no | neg | - | -2.968297e-03 | - |
| R4_0110100110011000 | 0.02 | 0.46 | 0.32 | grid | 1 | no | --++ | yes | 2 3 23 | 1 | no | neg | - | -1.162313e-03 | - |
| R4_0110100110011000 | 0.02 | 0.46 | 0.36 | grid | 1 | no | --++ | yes | 2 3 | 1 | no | neg | - | -5.800724e-05 | - |
| R4_0110100110011000 | 0.02 | 0.46 | 0.4 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 4.729562e-04 | + |
| R4_0110100110011000 | 0.12 | 0.2 | 0.04 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 1.866085e-03 | + |
| R4_0110100110011000 | 0.12 | 0.2 | 0.08 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 2.674232e-03 | + |
| R4_0110100110011000 | 0.12 | 0.2 | 0.12 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 2.712189e-03 | + |
| R4_0110100110011000 | 0.12 | 0.2 | 0.16 | grid | 0 | no | ---- | yes | - | - | no | pos | - | 2.245331e-03 | + |
| R4_0110100110011000 | 0.12 | 0.2 | 0.2 | grid | 0 | yes | ---- | yes | 0123 | 4 | yes | neg | - | -4.681071e-03 | - |
| R4_0110100110011000 | 0.12 | 0.2 | 0.24 | grid | 1 | no | ++++ | yes | 0 1 2 3 01 02 03 12 13 23 | 1 | no | neg | - | -3.283637e-02 | - |
| R4_0110100110011000 | 0.12 | 0.2 | 0.28 | grid | 1 | no | --++ | yes | 2 3 23 | 1 | no | neg | - | -1.137815e-02 | - |
| R4_0110100110011000 | 0.12 | 0.2 | 0.32 | grid | 1 | no | --++ | yes | 2 3 23 | 1 | no | neg | - | -4.441404e-03 | - |
| R4_0110100110011000 | 0.12 | 0.2 | 0.36 | grid | 1 | no | --++ | yes | 2 3 | 1 | no | neg | - | -2.212350e-04 | - |
| R4_0110100110011000 | 0.12 | 0.2 | 0.4 | grid | 1 | no | ---- | yes | - | - | no | pos | - | 1.002618e-03 | + |
| R4_0000000000000001 | 0.05 | 0.3 | 0.04 | grid | 0 | no | ---- | no | - | - | no | pos | - | 2.585921e-06 | + |
| R4_0000000000000001 | 0.05 | 0.3 | 0.08 | grid | 0 | no | ---- | no | - | - | no | pos | - | 1.889013e-05 | + |
| R4_0000000000000001 | 0.05 | 0.3 | 0.12 | grid | 0 | no | ---- | no | - | - | no | pos | - | 5.769443e-05 | + |
| R4_0000000000000001 | 0.05 | 0.3 | 0.16 | grid | 0 | no | ---- | no | - | - | no | pos | - | 1.224044e-04 | + |
| R4_0000000000000001 | 0.05 | 0.3 | 0.2 | grid | 0 | no | ---- | no | - | - | no | pos | - | 2.110462e-04 | + |
| R4_0000000000000001 | 0.05 | 0.3 | 0.24 | grid | 0 | no | ---- | no | - | - | no | pos | - | 3.162432e-04 | + |
| R4_0000000000000001 | 0.05 | 0.3 | 0.28 | grid | 0 | no | ---- | no | - | - | no | pos | - | 4.251767e-04 | + |
| R4_0000000000000001 | 0.05 | 0.3 | 0.32 | grid | 0 | no | ---- | no | - | - | no | pos | - | 5.195439e-04 | + |
| R4_0000000000000001 | 0.05 | 0.3 | 0.36 | grid | 0 | no | ---- | no | - | - | no | pos | - | 5.755406e-04 | + |
| R4_0000000000000001 | 0.05 | 0.3 | 0.4 | grid | 0 | no | ---- | no | - | - | no | pos | - | 5.639027e-04 | + |
| R4_0000000000000001 | 0.2 | 0.12 | 0.04 | grid | 0 | no | ---- | no | - | - | no | pos | - | 2.088134e-06 | + |
| R4_0000000000000001 | 0.2 | 0.12 | 0.08 | grid | 0 | no | ---- | no | - | - | no | pos | - | 1.525352e-05 | + |
| R4_0000000000000001 | 0.2 | 0.12 | 0.12 | grid | 0 | no | ---- | no | - | - | no | pos | - | 4.658543e-05 | + |
| R4_0000000000000001 | 0.2 | 0.12 | 0.16 | grid | 0 | no | ---- | no | - | - | no | pos | - | 9.882838e-05 | + |
| R4_0000000000000001 | 0.2 | 0.12 | 0.2 | grid | 0 | no | ---- | no | - | - | no | pos | - | 1.703800e-04 | + |
| R4_0000000000000001 | 0.2 | 0.12 | 0.24 | grid | 0 | no | ---- | no | - | - | no | pos | - | 2.552762e-04 | + |
| R4_0000000000000001 | 0.2 | 0.12 | 0.28 | grid | 0 | no | ---- | no | - | - | no | pos | - | 3.431658e-04 | + |
| R4_0000000000000001 | 0.2 | 0.12 | 0.32 | grid | 0 | no | ---- | no | - | - | no | pos | - | 4.192840e-04 | + |
| R4_0000000000000001 | 0.2 | 0.12 | 0.36 | grid | 0 | no | ---- | no | - | - | no | pos | - | 4.644414e-04 | + |
| R4_0000000000000001 | 0.2 | 0.12 | 0.4 | grid | 0 | no | ---- | no | - | - | no | pos | - | 4.550516e-04 | + |
| R4_0000000000000001 | 0.33 | 0.36 | 0.04 | grid | 0 | no | ---- | no | - | - | no | pos | - | 1.264620e-06 | + |
| R4_0000000000000001 | 0.33 | 0.36 | 0.08 | grid | 0 | no | ---- | no | - | - | no | pos | - | 9.237656e-06 | + |
| R4_0000000000000001 | 0.33 | 0.36 | 0.12 | grid | 0 | no | ---- | no | - | - | no | pos | - | 2.821100e-05 | + |
| R4_0000000000000001 | 0.33 | 0.36 | 0.16 | grid | 0 | no | ---- | no | - | - | no | pos | - | 5.984271e-05 | + |
| R4_0000000000000001 | 0.33 | 0.36 | 0.2 | grid | 0 | no | ---- | no | - | - | no | pos | - | 1.031561e-04 | + |
| R4_0000000000000001 | 0.33 | 0.36 | 0.24 | grid | 0 | no | ---- | no | - | - | no | pos | - | 1.545336e-04 | + |
| R4_0000000000000001 | 0.33 | 0.36 | 0.28 | grid | 0 | no | ---- | no | - | - | no | pos | - | 2.077065e-04 | + |
| R4_0000000000000001 | 0.33 | 0.36 | 0.32 | grid | 0 | no | ---- | no | - | - | no | pos | - | 2.537439e-04 | + |
| R4_0000000000000001 | 0.33 | 0.36 | 0.36 | grid | 0 | no | ---- | no | - | - | no | pos | - | 2.810485e-04 | + |
| R4_0000000000000001 | 0.33 | 0.36 | 0.4 | grid | 0 | no | ---- | no | - | - | no | pos | - | 2.753685e-04 | + |
| R4_0000000000000001 | 0.02 | 0.46 | 0.04 | grid | 0 | no | ---- | no | - | - | no | pos | - | 1.814535e-06 | + |
| R4_0000000000000001 | 0.02 | 0.46 | 0.08 | grid | 0 | no | ---- | no | - | - | no | pos | - | 1.325520e-05 | + |
| R4_0000000000000001 | 0.02 | 0.46 | 0.12 | grid | 0 | no | ---- | no | - | - | no | pos | - | 4.048445e-05 | + |
| R4_0000000000000001 | 0.02 | 0.46 | 0.16 | grid | 0 | no | ---- | no | - | - | no | pos | - | 8.589278e-05 | + |
| R4_0000000000000001 | 0.02 | 0.46 | 0.2 | grid | 0 | no | ---- | no | - | - | no | pos | - | 1.480963e-04 | + |
| R4_0000000000000001 | 0.02 | 0.46 | 0.24 | grid | 0 | no | ---- | no | - | - | no | pos | - | 2.219200e-04 | + |
| R4_0000000000000001 | 0.02 | 0.46 | 0.28 | grid | 0 | no | ---- | no | - | - | no | pos | - | 2.983689e-04 | + |
| R4_0000000000000001 | 0.02 | 0.46 | 0.32 | grid | 0 | no | ---- | no | - | - | no | pos | - | 3.645981e-04 | + |
| R4_0000000000000001 | 0.02 | 0.46 | 0.36 | grid | 0 | no | ---- | no | - | - | no | pos | - | 4.038994e-04 | + |
| R4_0000000000000001 | 0.02 | 0.46 | 0.4 | grid | 0 | no | ---- | no | - | - | no | pos | - | 3.957321e-04 | + |
| R4_0000000000000001 | 0.12 | 0.2 | 0.04 | grid | 0 | no | ---- | no | - | - | no | pos | - | 2.413982e-06 | + |
| R4_0000000000000001 | 0.12 | 0.2 | 0.08 | grid | 0 | no | ---- | no | - | - | no | pos | - | 1.763398e-05 | + |
| R4_0000000000000001 | 0.12 | 0.2 | 0.12 | grid | 0 | no | ---- | no | - | - | no | pos | - | 5.385689e-05 | + |
| R4_0000000000000001 | 0.12 | 0.2 | 0.16 | grid | 0 | no | ---- | no | - | - | no | pos | - | 1.142592e-04 | + |
| R4_0000000000000001 | 0.12 | 0.2 | 0.2 | grid | 0 | no | ---- | no | - | - | no | pos | - | 1.969940e-04 | + |
| R4_0000000000000001 | 0.12 | 0.2 | 0.24 | grid | 0 | no | ---- | no | - | - | no | pos | - | 2.951717e-04 | + |
| R4_0000000000000001 | 0.12 | 0.2 | 0.28 | grid | 0 | no | ---- | no | - | - | no | pos | - | 3.968256e-04 | + |
| R4_0000000000000001 | 0.12 | 0.2 | 0.32 | grid | 0 | no | ---- | no | - | - | no | pos | - | 4.848773e-04 | + |
| R4_0000000000000001 | 0.12 | 0.2 | 0.36 | grid | 0 | no | ---- | no | - | - | no | pos | - | 5.371211e-04 | + |
| R4_0000000000000001 | 0.12 | 0.2 | 0.4 | grid | 0 | no | ---- | no | - | - | no | pos | - | 5.262608e-04 | + |
| R3_01101000 | 0.05 | 0.05 | 0.191197598 | lo-all:+0.0002 | 0 | yes | --- | yes | 012 | 3 | yes | neg | 012 | -2.473459e-04 | - |
| R3_01101000 | 0.05 | 0.05 | 0.191036618 | lo-all:+5e-05 | 0 | yes | --- | yes | 012 | 3 | yes | neg | 012 | -6.184401e-05 | - |
| R3_01101000 | 0.05 | 0.05 | 0.190929417 | lo-all:-5e-05 | 0 | no | --- | yes | - | - | no | pos | - | 6.184904e-05 | + |
| R3_01101000 | 0.05 | 0.05 | 0.190768793 | lo-all:-0.0002 | 0 | no | --- | yes | - | - | no | pos | - | 2.474267e-04 | + |
| R3_01101000 | 0.05 | 0.05 | 0.33266997 | hi-single:+0.0002 | 1 | no | +++ | yes | 0 1 2 | 1 | no | neg | - | -2.473311e-04 | - |
| R3_01101000 | 0.05 | 0.05 | 0.333166875 | hi-single:+5e-05 | 1 | no | +++ | yes | 0 1 2 | 1 | no | neg | - | -6.184292e-05 | - |
| R3_01101000 | 0.05 | 0.05 | 0.333500209 | hi-single:-5e-05 | 1 | no | --- | yes | - | - | no | pos | - | 6.185004e-05 | + |
| R3_01101000 | 0.05 | 0.05 | 0.334003364 | hi-single:-0.0002 | 1 | no | --- | yes | - | - | no | pos | - | 2.474410e-04 | + |
| R3_01101000 | 0.1 | 0.2 | 0.191224449 | lo-all:+0.0002 | 0 | yes | --- | yes | 012 | 3 | yes | neg | 012 | -1.477076e-04 | - |
| R3_01101000 | 0.1 | 0.2 | 0.191043321 | lo-all:+5e-05 | 0 | yes | --- | yes | 012 | 3 | yes | neg | 012 | -3.693132e-05 | - |
| R3_01101000 | 0.1 | 0.2 | 0.19092272 | lo-all:-5e-05 | 0 | no | --- | yes | - | - | no | pos | - | 3.693458e-05 | + |
| R3_01101000 | 0.1 | 0.2 | 0.190742043 | lo-all:-0.0002 | 0 | no | --- | yes | - | - | no | pos | - | 1.477567e-04 | + |
| R3_01101000 | 0.1 | 0.2 | 0.332587509 | hi-single:+0.0002 | 1 | no | +++ | yes | 0 1 2 | 1 | no | neg | - | -1.476995e-04 | - |
| R3_01101000 | 0.1 | 0.2 | 0.333146096 | hi-single:+5e-05 | 1 | no | +++ | yes | 0 1 2 | 1 | no | neg | - | -3.693103e-05 | - |
| R3_01101000 | 0.1 | 0.2 | 0.333521098 | hi-single:-5e-05 | 1 | no | --- | yes | - | - | no | pos | - | 3.693508e-05 | + |
| R3_01101000 | 0.1 | 0.2 | 0.334087596 | hi-single:-0.0002 | 1 | no | --- | yes | - | - | no | pos | - | 1.477643e-04 | + |
| R3_01101000 | 0.25 | 0.1 | 0.191369546 | lo-all:+0.0002 | 0 | yes | --- | yes | 012 | 3 | yes | neg | 012 | -2.103074e-04 | - |
| R3_01101000 | 0.25 | 0.1 | 0.191079525 | lo-all:+5e-05 | 0 | yes | --- | yes | 012 | 3 | yes | neg | 012 | -5.258389e-05 | - |
| R3_01101000 | 0.25 | 0.1 | 0.190886563 | lo-all:-5e-05 | 0 | no | --- | yes | - | - | no | pos | - | 5.258865e-05 | + |
| R3_01101000 | 0.25 | 0.1 | 0.190597695 | lo-all:-0.0002 | 0 | no | --- | yes | - | - | no | pos | - | 2.103825e-04 | + |
| R3_01101000 | 0.25 | 0.1 | 0.332143958 | hi-single:+0.0002 | 1 | no | +++ | yes | 0 1 2 | 1 | no | neg | - | -2.103004e-04 | - |
| R3_01101000 | 0.25 | 0.1 | 0.333034006 | hi-single:+5e-05 | 1 | no | +++ | yes | 0 1 2 | 1 | no | neg | - | -5.258337e-05 | - |
| R3_01101000 | 0.25 | 0.1 | 0.333634011 | hi-single:-5e-05 | 1 | no | --- | yes | - | - | no | pos | - | 5.258899e-05 | + |
| R3_01101000 | 0.25 | 0.1 | 0.334544316 | hi-single:-0.0002 | 1 | no | --- | yes | - | - | no | pos | - | 2.103895e-04 | + |
| R3_10010001 | 0.01 | 0.49 | 0.314241887 | lo-pair:+0.0002 | 1 | no | --- | yes | 01 | 2 | yes | neg | - | -3.826591e-05 | - |
| R3_10010001 | 0.01 | 0.49 | 0.313954818 | lo-pair:+5e-05 | 1 | no | --- | yes | 01 | 2 | yes | neg | - | -9.568133e-06 | - |
| R3_10010001 | 0.01 | 0.49 | 0.313763962 | lo-pair:-5e-05 | 1 | no | --- | yes | - | - | no | pos | - | 9.569355e-06 | + |
| R3_10010001 | 0.01 | 0.49 | 0.313478456 | lo-pair:-0.0002 | 1 | no | --- | yes | - | - | no | pos | - | 3.828408e-05 | + |
| R3_10010001 | 0.03 | 0.47 | 0.314258203 | lo-pair:+0.0002 | 1 | no | --- | yes | 01 | 2 | yes | neg | - | -4.294671e-05 | - |
| R3_10010001 | 0.03 | 0.47 | 0.313958884 | lo-pair:+5e-05 | 1 | no | --- | yes | 01 | 2 | yes | neg | - | -1.073860e-05 | - |
| R3_10010001 | 0.03 | 0.47 | 0.313759906 | lo-pair:-5e-05 | 1 | no | --- | yes | - | - | no | pos | - | 1.073986e-05 | + |
| R3_10010001 | 0.03 | 0.47 | 0.313462285 | lo-pair:-0.0002 | 1 | no | --- | yes | - | - | no | pos | - | 4.296694e-05 | + |
| R3_10010001 | 0.03 | 0.47 | 0.381165588 | hi-single:+0.0002 | 0 | yes | +++ | yes | 0 1 2 02 12 012 | 1 | no | neg | 012 | -8.880468e-03 | - |
| R3_10010001 | 0.03 | 0.47 | 0.381764837 | hi-single:+5e-05 | 0 | yes | +++ | yes | 0 1 2 02 12 012 | 1 | no | neg | 012 | -8.820720e-03 | - |
| R3_10010001 | 0.03 | 0.47 | 0.38216791 | hi-single:-5e-05 | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -8.780618e-03 | - |
| R3_10010001 | 0.03 | 0.47 | 0.38277803 | hi-single:-0.0002 | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -8.720048e-03 | - |
| R3_10010001 | 0.05 | 0.45 | 0.314275973 | lo-pair:+0.0002 | 1 | no | --- | yes | 01 | 2 | yes | neg | - | -4.799449e-05 | - |
| R3_10010001 | 0.05 | 0.45 | 0.313963311 | lo-pair:+5e-05 | 1 | no | --- | yes | 01 | 2 | yes | neg | - | -1.200076e-05 | - |
| R3_10010001 | 0.05 | 0.45 | 0.31375549 | lo-pair:-5e-05 | 1 | no | --- | yes | - | - | no | pos | - | 1.200207e-05 | + |
| R3_10010001 | 0.05 | 0.45 | 0.31344468 | lo-pair:-0.0002 | 1 | no | --- | yes | - | - | no | pos | - | 4.801688e-05 | + |
| R3_10010001 | 0.05 | 0.45 | 0.381130276 | hi-single:+0.0002 | 0 | yes | +++ | yes | 0 1 2 02 12 012 | 1 | no | neg | 012 | -9.516753e-03 | - |
| R3_10010001 | 0.05 | 0.45 | 0.381755913 | hi-single:+5e-05 | 0 | yes | +++ | yes | 0 1 2 02 12 012 | 1 | no | neg | 012 | -9.449842e-03 | - |
| R3_10010001 | 0.05 | 0.45 | 0.3821769 | hi-single:-5e-05 | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -9.404919e-03 | - |
| R3_10010001 | 0.05 | 0.45 | 0.382814396 | hi-single:-0.0002 | 0 | yes | --+ | yes | 2 02 12 012 | 1 | no | neg | 012 | -9.337048e-03 | - |
