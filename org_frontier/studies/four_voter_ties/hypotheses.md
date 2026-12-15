# four_voter_ties: why 20 four-voter classes tie only at η = 1/4 or 2/5

Registered 2026-12-14, before any PyPhi run for this study. Pinned PyPhi b78d0e342, run with `/workspace/obgs-venv/bin/python`, `--jobs 2`, stub graphillion (the real graphillion is not installed).

## Background

Same model as #1517–#1554: a hub S reads four voters through a table t with input noise η; the voters copy S, flipped with probability q; S's output flips with probability p; the state is 0000. T(x) is the chance the hub reads 1 when the voters are in state x, σ the hub's effect state, s = +1 if σ = 1 and −1 if σ = 0, and G_K = s (T_K(0) − T(0)) the gain of cutting the voters in K. From #1550–#1554 (all open): Φ = 0 iff no gain is positive and (some gain is exactly 0 or some voter is flat at the cause state); a gain or a flatness condition is zero exactly when a polynomial in η vanishes. #1554 split the 62 classes that can give Φ = 0 into 33 structural, 9 η-limited and 20 accidental. The 20 accidental classes (203 labelled tables) have no structural tie, and their zeros sit only at η = 0.25 (155 tables, 15 classes) and η = 0.40 (48 tables, 5 classes). #1554 located them but did not explain them. This study explains them.

## The explanation (found with formula code before registering; no PyPhi)

**Rule.** Every tie is a value of η where an integer polynomial in η vanishes: the gain of a voter set (15 sets) or the difference of T between two neighbouring states. The coefficients are small integers (the table is 0/1 with at most 7 ones; at most 4 voters), so by the rational-root theorem the polynomials that do not vanish identically have only a few rational roots in (0, ½). An *isolated* tie (a tie with no structural tie) can therefore only happen at η values from a short fixed list, and this list does not depend on the 0.01 grid.

Findings, all by exact arithmetic over the 25,988 tables with f < ½ and no dummy voter:
1. **The list.** There are 3,186 distinct integer polynomials (every voter-set gain and every neighbouring-state difference of T, over all the tables), 1 identically 0. Their rational roots in (0, ½) are exactly **1/6, 1/5, 1/4, 1/3, 3/8, 2/5, 5/12**. Of these, 1/5, 1/4 and 2/5 are on the 0.01 grid.
2. **Which of them give a zero candidate.** An exact integer scan at all 244 rationals a/b < ½ with b ≤ 40 finds isolated zero candidates (no positive gain, a zero gain or a flat voter, no structural tie) **only at 1/6, 1/4, 1/3 and 2/5**: 24 tables in 2 classes at 1/6; 155 tables in 15 classes at 1/4; 774 tables in 53 classes at 1/3; 48 tables in 5 classes at 2/5. At 1/5, 3/8 and 5/12 a zero gain or a flat voter occurs (48, 24 and 36 tables) but always together with a positive gain somewhere, so Φ < 0 there, never 0.
3. **The 20 accidental classes are exactly the isolated classes at 1/4 (15) and 2/5 (5).** The 203 accidental tables are the 155 + 48.
4. **The grid hid 55 more classes.** 1/6 (2 classes) and 1/3 (53 classes) are not on the 0.01 grid. Isolated ties reach **75 classes in all; 55 of them are not among the 62**, none overlaps the structural or η-limited classes.

So the 62 of #1552 and #1554 are the classes that can give Φ = 0 at some η = k/100; the rule says there are 55 more at η = 1/6 and 1/3, and nowhere else among rationals with denominator ≤ 40 (and, by the rational-root list, nowhere else among all rationals).

## What is tested with PyPhi

175 points, one (p, q) cell each (the first of twelve cells that gives the wanted σ; entries where no cell gives it were dropped: 4 root-only entries; one class has a symmetric table with no distinct relabelling, so 19 relabelled copies, not 20). η is given as an exact fraction; PyPhi receives the nearest float. The groups:
- **tie-grid (20):** one labelled representative of each of the 20 accidental classes, at its tie (1/4 or 2/5). Predicted Φ = 0.
- **tie-relabel (19):** a random relabelling of each of those representatives, at the same η. Predicted Φ = 0.
- **tie-new (55):** one representative of each of the 55 new classes, at its tie (1/6 or 1/3). Predicted Φ = 0.
- **near-off (75):** each of the 75 representatives (20 + 55) at a nearby η (0.17, 0.26, 0.34 or 0.41), same p, q, σ cell choice. Predicted: not zero (from the exact gains; 42 negative and 33 positive).
- **root-only (6):** tables with a zero gain or a flat voter at η = 1/5, 3/8 or 5/12 where a gain is positive. Predicted negative.

Predicted: 94 zero, 48 negative, 33 positive. The `predicted` column below is the exact-gain prediction (as in #1552 and #1554).

## Hypotheses

- **H1.** The study code reproduces the prediction table below (rule, p, q, η, σ, sets with zero effect gain, sets with zero cause gain, predicted sign, group) at all 175 points.
- **H2.** Per cut, at every point: (a) every partition's value equals min(φ_c, φ_e) to 1e-12; (b) for the classes (K, ∅), φ_c ≥ −1e-12 and |φ_c| < 1e-12 iff K is flat at xs; (c) φ_e < −1e-9 iff G_K > 1e-9, and |φ_e| < 1e-12 iff G_K = 0 exactly; (d) at every point where Φ is not negative, no partition cutting voters in the other direction has a value ≤ 1e-12.
- **H3.** PyPhi's cause state is the hub at 0 and the voters at the lowest-numbered state that minimises T, at every point. (#1554 refuted this at 2 of 216 points, both exact ties between two lowest states; it is tested again here.)
- **H4.** The sign of the all-cuts minimum (smallest Φ/E, ties to the larger Φ) is negative / zero (within 1e-9) / positive exactly as predicted, at all 175 points (94 zero, 48 negative, 33 positive).
- **H5.** The exact calculations return the numbers above: 3,186 polynomials with 1 identically 0, rational roots exactly 1/6, 1/5, 1/4, 1/3, 3/8, 2/5, 5/12; the scan at 244 rationals finds isolated candidates only at 1/6, 1/4, 1/3, 2/5 with the table and class counts above; the 20 accidental classes are covered; 75 classes in all, 55 not among the 62; 48 / 24 / 36 root-only tables at 1/5, 3/8, 5/12.
- **H6.** In the PyPhi runs, Φ is zero at exactly the points of the groups tie-grid, tie-relabel and tie-new (94), and at no point of the groups near-off and root-only.
- **H7.** The effect state is (σ, 0000) at every point and no cause value is below −1e-12.
- Report only: sia versus the true minimum.

## Disclosure and limits

- The polynomials, the scan, the class counts and the point list were made with formula code only. No PyPhi was run for this study before this commit. No timing run is planned.
- Only rational η are covered. A polynomial can also have irrational roots in (0, ½); a tie there is possible in principle but would not show up in exact integer arithmetic, and is not tested.
- The scan covers all rationals a/b < ½ with b ≤ 40 (244 values); the rational-root argument says no other rational can give a tie, but the rule is checked, not proved, for every table.
- PyPhi points are a sample (175), not all 75 + 3 classes at every η; η = 1/3 and 1/6 are passed as floats, so the ties are exact only to float rounding (about 1e-16), well inside the 1e-9 and 1e-12 tolerances.
- Four voters only. Five and six voters are not tested; the other overlap items (ε vectors, dummy tables, κ, the fifth-voter threshold, the 770-point σ check, the four-voter η windows) are not touched.

## Prediction table

| rule | p | q | eta | sigma | sets with zero effect gain | sets with zero cause gain | predicted | group |
|---|---|---|---|---|---|---|---|---|
| R4_0100011001100000 | 0.05 | 0.3 | 1/6 | 0 | 23 | - | zero | tie-new |
| R4_0100011001100000 | 0.05 | 0.3 | 0.17 | 0 | - | - | neg | near-off |
| R4_1111100100010000 | 0.05 | 0.3 | 1/6 | 1 | 01 | - | zero | tie-new |
| R4_1111100100010000 | 0.05 | 0.3 | 0.17 | 1 | - | - | neg | near-off |
| R4_0110100010000000 | 0.05 | 0.3 | 1/4 | 1 | 0 1 2 3 | - | zero | tie-grid |
| R4_0110100010000000 | 0.05 | 0.3 | 0.26 | 1 | - | - | pos | near-off |
| R4_1110100110000000 | 0.05 | 0.3 | 1/4 | 1 | - | 2 | zero | tie-grid |
| R4_1110100110000000 | 0.05 | 0.3 | 0.26 | 1 | - | - | pos | near-off |
| R4_1110100010000010 | 0.05 | 0.3 | 1/4 | 1 | - | 3 | zero | tie-relabel |
| R4_1001010001000000 | 0.05 | 0.3 | 1/4 | 1 | 0 | - | zero | tie-grid |
| R4_1001010001000000 | 0.05 | 0.3 | 0.26 | 1 | - | - | neg | near-off |
| R4_1000000001101000 | 0.05 | 0.3 | 1/4 | 1 | 3 | - | zero | tie-relabel |
| R4_0001011001000000 | 0.05 | 0.3 | 1/4 | 0 | 3 | - | zero | tie-grid |
| R4_0001011001000000 | 0.05 | 0.3 | 0.26 | 0 | - | - | neg | near-off |
| R4_0001011000001000 | 0.05 | 0.3 | 1/4 | 0 | 3 | - | zero | tie-relabel |
| R4_1001011011000000 | 0.05 | 0.3 | 1/4 | 1 | 3 | - | zero | tie-grid |
| R4_1001011011000000 | 0.05 | 0.3 | 0.26 | 1 | - | - | pos | near-off |
| R4_1101001000101000 | 0.05 | 0.3 | 1/4 | 1 | 0 | - | zero | tie-relabel |
| R4_0001111001100000 | 0.05 | 0.3 | 1/4 | 0 | 3 | - | zero | tie-grid |
| R4_0001111001100000 | 0.05 | 0.3 | 0.26 | 0 | - | - | neg | near-off |
| R4_0100011001101000 | 0.05 | 0.3 | 1/4 | 0 | 1 | - | zero | tie-relabel |
| R4_1001010101100000 | 0.05 | 0.3 | 1/4 | 1 | 0 01 | - | zero | tie-grid |
| R4_1001010101100000 | 0.05 | 0.3 | 0.26 | 1 | - | - | neg | near-off |
| R4_1000011100101000 | 0.05 | 0.3 | 1/4 | 1 | 2 12 | - | zero | tie-relabel |
| R4_1001000100010000 | 0.05 | 0.3 | 1/4 | 1 | 01 | - | zero | tie-grid |
| R4_1001000100010000 | 0.05 | 0.3 | 0.26 | 1 | - | - | neg | near-off |
| R4_1000010100000100 | 0.05 | 0.3 | 1/4 | 1 | 02 | - | zero | tie-relabel |
| R4_1110000100010100 | 0.05 | 0.3 | 1/4 | 1 | 0 | - | zero | tie-grid |
| R4_1110000100010100 | 0.05 | 0.3 | 0.26 | 1 | - | - | neg | near-off |
| R4_1110000100010010 | 0.05 | 0.3 | 1/4 | 1 | 1 | - | zero | tie-relabel |
| R4_1001001101000001 | 0.05 | 0.3 | 1/4 | 1 | 01 012 | - | zero | tie-grid |
| R4_1001001101000001 | 0.05 | 0.3 | 0.26 | 1 | - | - | neg | near-off |
| R4_1001000000111001 | 0.05 | 0.3 | 1/4 | 1 | 13 013 | - | zero | tie-relabel |
| R4_0001011101000001 | 0.05 | 0.3 | 1/4 | 0 | 3 | 3 | zero | tie-grid |
| R4_0001011101000001 | 0.05 | 0.3 | 0.26 | 0 | - | - | neg | near-off |
| R4_0001011100001001 | 0.05 | 0.3 | 1/4 | 0 | 3 | 3 | zero | tie-relabel |
| R4_0100011001100001 | 0.05 | 0.3 | 1/4 | 0 | 23 | - | zero | tie-grid |
| R4_0100011001100001 | 0.05 | 0.3 | 0.26 | 0 | - | - | neg | near-off |
| R4_0001001011001001 | 0.05 | 0.3 | 1/4 | 0 | 02 | - | zero | tie-relabel |
| R4_1001000101100001 | 0.05 | 0.3 | 1/4 | 1 | 01 013 | - | zero | tie-grid |
| R4_1001000101100001 | 0.05 | 0.3 | 0.26 | 1 | - | - | neg | near-off |
| R4_1000010101001001 | 0.05 | 0.3 | 1/4 | 1 | 02 023 | - | zero | tie-relabel |
| R4_1000000101101001 | 0.05 | 0.3 | 1/4 | 1 | 3 | - | zero | tie-grid |
| R4_1000000101101001 | 0.05 | 0.3 | 0.26 | 1 | - | - | neg | near-off |
| R4_1000011000011001 | 0.05 | 0.3 | 1/4 | 1 | 2 | - | zero | tie-relabel |
| R4_0100000100010111 | 0.05 | 0.3 | 1/4 | 0 | 1 2 3 | 1 2 3 | zero | tie-grid |
| R4_0100000100010111 | 0.05 | 0.3 | 0.26 | 0 | - | - | pos | near-off |
| R4_0010000100010111 | 0.05 | 0.3 | 1/4 | 0 | 0 2 3 | 0 2 3 | zero | tie-relabel |
| R4_0110100000000000 | 0.02 | 0.46 | 1/3 | 1 | 0 1 2 | - | zero | tie-new |
| R4_0110100000000000 | 0.02 | 0.46 | 0.34 | 1 | - | - | pos | near-off |
| R4_1001010000000000 | 0.02 | 0.46 | 1/3 | 1 | 0 | - | zero | tie-new |
| R4_1001010000000000 | 0.02 | 0.46 | 0.34 | 1 | - | - | neg | near-off |
| R4_1110100100000000 | 0.05 | 0.3 | 1/3 | 1 | - | 2 | zero | tie-new |
| R4_1110100100000000 | 0.05 | 0.3 | 0.34 | 1 | - | - | pos | near-off |
| R4_0111100010000000 | 0.05 | 0.3 | 1/3 | 1 | 0 1 01 | - | zero | tie-new |
| R4_0111100010000000 | 0.05 | 0.3 | 0.34 | 1 | - | - | pos | near-off |
| R4_1110000110000000 | 0.05 | 0.3 | 1/3 | 1 | - | 1 | zero | tie-new |
| R4_1110000110000000 | 0.05 | 0.3 | 0.34 | 1 | - | - | pos | near-off |
| R4_1111100110000000 | 0.05 | 0.3 | 1/3 | 1 | - | 1 | zero | tie-new |
| R4_1111100110000000 | 0.05 | 0.3 | 0.34 | 1 | - | - | pos | near-off |
| R4_1011010001000000 | 0.05 | 0.3 | 1/3 | 1 | 0 1 01 | - | zero | tie-new |
| R4_1011010001000000 | 0.05 | 0.3 | 0.34 | 1 | - | - | neg | near-off |
| R4_1001101001000000 | 0.05 | 0.3 | 1/3 | 1 | 2 | - | zero | tie-new |
| R4_1001101001000000 | 0.05 | 0.3 | 0.34 | 1 | - | - | pos | near-off |
| R4_1011111001000000 | 0.05 | 0.3 | 1/3 | 1 | 1 2 | - | zero | tie-new |
| R4_1011111001000000 | 0.05 | 0.3 | 0.34 | 1 | - | - | pos | near-off |
| R4_1011011011000000 | 0.05 | 0.3 | 1/3 | 1 | 1 | - | zero | tie-new |
| R4_1011011011000000 | 0.05 | 0.3 | 0.34 | 1 | - | - | pos | near-off |
| R4_1110100111000000 | 0.05 | 0.3 | 1/3 | 1 | - | 0 | zero | tie-new |
| R4_1110100111000000 | 0.05 | 0.3 | 0.34 | 1 | - | - | pos | near-off |
| R4_1001011111000000 | 0.05 | 0.3 | 1/3 | 1 | 0 | - | zero | tie-new |
| R4_1001011111000000 | 0.05 | 0.3 | 0.34 | 1 | - | - | neg | near-off |
| R4_1110011001100000 | 0.05 | 0.3 | 1/3 | 1 | 0 1 | - | zero | tie-new |
| R4_1110011001100000 | 0.05 | 0.3 | 0.34 | 1 | - | - | pos | near-off |
| R4_1001011001100000 | 0.05 | 0.3 | 1/3 | 1 | 0 1 01 | - | zero | tie-new |
| R4_1001011001100000 | 0.05 | 0.3 | 0.34 | 1 | - | - | neg | near-off |
| R4_1100111001100000 | 0.05 | 0.3 | 1/3 | 1 | 0 2 | - | zero | tie-new |
| R4_1100111001100000 | 0.05 | 0.3 | 0.34 | 1 | - | - | pos | near-off |
| R4_1000010101100000 | 0.02 | 0.46 | 1/3 | 1 | 0 | 1 | zero | tie-new |
| R4_1000010101100000 | 0.02 | 0.46 | 0.34 | 1 | - | - | neg | near-off |
| R4_0001010101100000 | 0.05 | 0.3 | 1/3 | 0 | 2 23 | - | zero | tie-new |
| R4_0001010101100000 | 0.05 | 0.3 | 0.34 | 0 | - | - | neg | near-off |
| R4_0001011111100000 | 0.05 | 0.3 | 1/3 | 0 | 2 | - | zero | tie-new |
| R4_0001011111100000 | 0.05 | 0.3 | 0.34 | 0 | - | - | neg | near-off |
| R4_1110000100010000 | 0.05 | 0.3 | 1/3 | 1 | 0 1 01 | - | zero | tie-new |
| R4_1110000100010000 | 0.05 | 0.3 | 0.34 | 1 | - | - | neg | near-off |
| R4_1100100100010000 | 0.05 | 0.3 | 1/3 | 1 | 0 | - | zero | tie-new |
| R4_1100100100010000 | 0.05 | 0.3 | 0.34 | 1 | - | - | neg | near-off |
| R4_1110110100010000 | 0.05 | 0.3 | 1/3 | 1 | 0 | - | zero | tie-new |
| R4_1110110100010000 | 0.05 | 0.3 | 0.34 | 1 | - | - | neg | near-off |
| R4_0110100110010000 | 0.05 | 0.3 | 1/3 | 1 | 0 1 01 | - | zero | tie-new |
| R4_0110100110010000 | 0.05 | 0.3 | 0.34 | 1 | - | - | pos | near-off |
| R4_1101100110010000 | 0.05 | 0.3 | 1/3 | 1 | 0 | - | zero | tie-new |
| R4_1101100110010000 | 0.05 | 0.3 | 0.34 | 1 | - | - | neg | near-off |
| R4_1110010110010000 | 0.05 | 0.3 | 1/3 | 1 | 0 | - | zero | tie-new |
| R4_1110010110010000 | 0.05 | 0.3 | 0.34 | 1 | - | - | neg | near-off |
| R4_1001010110010000 | 0.05 | 0.3 | 1/3 | 1 | 0 01 | - | zero | tie-new |
| R4_1001010110010000 | 0.05 | 0.3 | 0.34 | 1 | - | - | neg | near-off |
| R4_1100110110010000 | 0.05 | 0.3 | 1/3 | 1 | 0 | - | zero | tie-new |
| R4_1100110110010000 | 0.05 | 0.3 | 0.34 | 1 | - | - | neg | near-off |
| R4_0001000101101000 | 0.05 | 0.3 | 1/3 | 0 | 2 | 2 | zero | tie-new |
| R4_0001000101101000 | 0.05 | 0.3 | 0.34 | 0 | - | - | neg | near-off |
| R4_1001100101101000 | 0.05 | 0.3 | 1/3 | 1 | 2 | - | zero | tie-new |
| R4_1001100101101000 | 0.05 | 0.3 | 0.34 | 1 | - | - | pos | near-off |
| R4_0011010101101000 | 0.05 | 0.3 | 1/3 | 0 | 2 | 2 | zero | tie-new |
| R4_0011010101101000 | 0.05 | 0.3 | 0.34 | 0 | - | - | neg | near-off |
| R4_1110100100011000 | 0.05 | 0.3 | 1/3 | 1 | - | 1 | zero | tie-new |
| R4_1110100100011000 | 0.05 | 0.3 | 0.34 | 1 | - | - | pos | near-off |
| R4_1100100110011000 | 0.05 | 0.3 | 1/3 | 1 | - | 0 | zero | tie-new |
| R4_1100100110011000 | 0.05 | 0.3 | 0.34 | 1 | - | - | pos | near-off |
| R4_0000001110010100 | 0.05 | 0.3 | 1/3 | 0 | 0 | 0 | zero | tie-new |
| R4_0000001110010100 | 0.05 | 0.3 | 0.34 | 0 | - | - | pos | near-off |
| R4_1100001110010100 | 0.05 | 0.3 | 1/3 | 1 | 0 | - | zero | tie-new |
| R4_1100001110010100 | 0.05 | 0.3 | 0.34 | 1 | - | - | neg | near-off |
| R4_0001101110010100 | 0.05 | 0.3 | 1/3 | 0 | 0 | 0 | zero | tie-new |
| R4_0001101110010100 | 0.05 | 0.3 | 0.34 | 0 | - | - | pos | near-off |
| R4_1001010010000001 | 0.05 | 0.3 | 1/3 | 1 | - | 3 | zero | tie-new |
| R4_1001010010000001 | 0.05 | 0.3 | 0.34 | 1 | - | - | pos | near-off |
| R4_0001010101000001 | 0.05 | 0.3 | 1/3 | 0 | 3 | 3 | zero | tie-new |
| R4_0001010101000001 | 0.05 | 0.3 | 0.34 | 0 | - | - | neg | near-off |
| R4_1000001101000001 | 0.01 | 0.49 | 1/3 | 1 | 12 012 | - | zero | tie-new |
| R4_1000001101000001 | 0.01 | 0.49 | 0.34 | 1 | - | - | neg | near-off |
| R4_0001001101000001 | 0.05 | 0.3 | 1/3 | 0 | 3 | 3 | zero | tie-new |
| R4_0001001101000001 | 0.05 | 0.3 | 0.34 | 0 | - | - | neg | near-off |
| R4_1001101011000001 | 0.05 | 0.3 | 1/3 | 1 | - | 3 | zero | tie-new |
| R4_1001101011000001 | 0.05 | 0.3 | 0.34 | 1 | - | - | pos | near-off |
| R4_1001001111000001 | 0.05 | 0.3 | 1/3 | 1 | 3 | - | zero | tie-new |
| R4_1001001111000001 | 0.05 | 0.3 | 0.34 | 1 | - | - | pos | near-off |
| R4_1000000101100001 | 0.01 | 0.49 | 1/3 | 1 | 3 03 13 013 | 3 | zero | tie-new |
| R4_1000000101100001 | 0.01 | 0.49 | 0.34 | 1 | - | - | neg | near-off |
| R4_0001110101100001 | 0.05 | 0.3 | 1/3 | 0 | 3 | 3 | zero | tie-new |
| R4_0001110101100001 | 0.05 | 0.3 | 0.34 | 0 | - | - | neg | near-off |
| R4_0100011101100001 | 0.05 | 0.3 | 1/3 | 0 | 3 23 | - | zero | tie-new |
| R4_0100011101100001 | 0.05 | 0.3 | 0.34 | 0 | - | - | neg | near-off |
| R4_0000111101100001 | 0.05 | 0.3 | 1/3 | 0 | 3 | 3 | zero | tie-new |
| R4_0000111101100001 | 0.05 | 0.3 | 0.34 | 0 | - | - | neg | near-off |
| R4_0001011101010001 | 0.05 | 0.3 | 1/3 | 0 | 3 | 3 | zero | tie-new |
| R4_0001011101010001 | 0.05 | 0.3 | 0.34 | 0 | - | - | neg | near-off |
| R4_0001011100011001 | 0.05 | 0.3 | 1/3 | 0 | 3 | 3 | zero | tie-new |
| R4_0001011100011001 | 0.05 | 0.3 | 0.34 | 0 | - | - | neg | near-off |
| R4_0100000100010101 | 0.05 | 0.3 | 1/3 | 0 | 1 2 3 | 1 2 3 | zero | tie-new |
| R4_0100000100010101 | 0.05 | 0.3 | 0.34 | 0 | - | - | pos | near-off |
| R4_0010000100010101 | 0.05 | 0.3 | 1/3 | 0 | 2 3 | 2 3 | zero | tie-new |
| R4_0010000100010101 | 0.05 | 0.3 | 0.34 | 0 | - | - | pos | near-off |
| R4_1010100100010101 | 0.05 | 0.3 | 1/3 | 1 | 1 2 | - | zero | tie-new |
| R4_1010100100010101 | 0.05 | 0.3 | 0.34 | 1 | - | - | neg | near-off |
| R4_0001100110010101 | 0.05 | 0.3 | 1/3 | 0 | 1 | 1 | zero | tie-new |
| R4_0001100110010101 | 0.05 | 0.3 | 0.34 | 0 | - | - | pos | near-off |
| R4_0100001110010101 | 0.05 | 0.3 | 1/3 | 0 | 1 2 | 1 2 | zero | tie-new |
| R4_0100001110010101 | 0.05 | 0.3 | 0.34 | 0 | - | - | pos | near-off |
| R4_0101000100010111 | 0.05 | 0.3 | 1/3 | 0 | 2 3 | 2 3 | zero | tie-new |
| R4_0101000100010111 | 0.05 | 0.3 | 0.34 | 0 | - | - | pos | near-off |
| R4_0001100100010111 | 0.05 | 0.3 | 1/3 | 0 | 3 | 3 | zero | tie-new |
| R4_0001100100010111 | 0.05 | 0.3 | 0.34 | 0 | - | - | pos | near-off |
| R4_1001111001100000 | 0.05 | 0.3 | 2/5 | 1 | 2 | - | zero | tie-grid |
| R4_1001111001100000 | 0.05 | 0.3 | 0.41 | 1 | - | - | pos | near-off |
| R4_1101011000101000 | 0.05 | 0.3 | 2/5 | 1 | 0 | - | zero | tie-relabel |
| R4_1110100110010000 | 0.05 | 0.3 | 2/5 | 1 | - | 1 | zero | tie-grid |
| R4_1110100110010000 | 0.05 | 0.3 | 0.41 | 1 | - | - | pos | near-off |
| R4_1110100110000100 | 0.05 | 0.3 | 2/5 | 1 | - | 2 | zero | tie-relabel |
| R4_1110100100010100 | 0.05 | 0.3 | 2/5 | 1 | 0 | - | zero | tie-grid |
| R4_1110100100010100 | 0.05 | 0.3 | 0.41 | 1 | - | - | neg | near-off |
| R4_1110000110010010 | 0.05 | 0.3 | 2/5 | 1 | 1 | - | zero | tie-relabel |
| R4_0001011101100001 | 0.05 | 0.3 | 2/5 | 0 | 3 | 3 | zero | tie-grid |
| R4_0001011101100001 | 0.05 | 0.3 | 0.41 | 0 | - | - | neg | near-off |
| R4_0000011001101101 | 0.05 | 0.3 | 2/5 | 0 | 1 | 1 | zero | tie-relabel |
| R4_0110000100010111 | 0.05 | 0.3 | 2/5 | 0 | 2 3 | 2 3 | zero | tie-grid |
| R4_0110000100010111 | 0.05 | 0.3 | 0.41 | 0 | - | - | pos | near-off |
| R4_0010100100010111 | 0.05 | 0.3 | 2/5 | 0 | 0 3 | 0 3 | zero | tie-relabel |
| R4_0011000101000000 | 0.05 | 0.3 | 0.2 | 0 | 02 | - | neg | root-only |
| R4_0100100110010000 | 0.05 | 0.3 | 0.2 | 0 | 01 | - | neg | root-only |
| R4_1101011001100000 | 0.05 | 0.3 | 0.2 | 1 | 01 | - | neg | root-only |
| R4_0011000101000000 | 0.05 | 0.3 | 3/8 | 0 | 02 | - | neg | root-only |
| R4_0011000101000000 | 0.05 | 0.3 | 5/12 | 0 | 02 | - | neg | root-only |
| R4_1100000100000001 | 0.01 | 0.49 | 5/12 | 1 | 012 | - | neg | root-only |
