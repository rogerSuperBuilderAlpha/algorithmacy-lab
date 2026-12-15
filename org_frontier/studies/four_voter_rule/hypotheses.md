# four_voter_rules: a structural rule for which four-voter tables can give Φ = 0

Registered 2026-12-14, before any PyPhi run for this study. Pinned PyPhi b78d0e342, run with `/workspace/obgs-venv/bin/python`, `--jobs 2`, stub graphillion (the real graphillion is not installed).

## Background

Same model as #1517–#1552: a hub S reads four voters through a table t with input noise η; the voters copy S, flipped with probability q; S's output flips with probability p; the state is 0000. T(x) is the chance the hub reads 1 when the voters are in state x (voter i is bit i of x), f the share of ones in t (f < ½, no dummy voter), σ the hub's effect state, s = +1 if σ = 1 and −1 if σ = 0, and G_K = s (T_K(0) − T(0)) the gain of cutting the voters in K. From #1550 and #1552 (both open): a cut's value is min(φ_c, φ_e); φ_e = 0 iff G_K = 0 and φ_e < 0 iff G_K > 0; φ_c = 0 iff K is flat at the cause state xs (the hub at 0, the voters at the lowest-numbered state that minimises T); Φ < 0 iff some gain is positive; Φ = 0 iff no gain is positive and (some gain is exactly 0 or some set is flat). #1552 found that 62 classes of four-voter tables (under relabelling the voters) can give Φ = 0: 28 with both ties, 22 effect side only, 12 cause side only. This study asks why those 62 and not others.

## The rule (found by formula code before registering; no PyPhi)

Two table properties:
- **Balanced voter.** Voter j is balanced if, for each count w = 0, 1, 2, 3 of ones among the other three voters' inputs, the number of ones of t with y_j = 1 equals the number with y_j = 0.
- **Profile-flat.** The profile of a state x is the vector (number of ones of t at Hamming distance d from x, d = 0…4). Take the lowest-numbered state xs0 with the lexicographically smallest profile. The table is profile-flat if some neighbour of xs0 (one voter flipped) has the same profile.

Registered rule, per sign s:
1. **Effect side.** The largest signed gain is exactly 0 at every η iff some voter is balanced and no voter set has a positive gain at any η.
2. **Cause side.** A flat voter set exists at every η iff the table is profile-flat. (A balanced voter has push Δ_j(η) = 0 at every η, which is why the gain is 0; the profile rule says the cause state xs is tied with a neighbour.)
3. **Class level.** Φ = 0 is possible at every η for sign s iff no gain is positive at any η and (a balanced voter exists or the table is profile-flat). Such classes are called *structural*. A class with a structural tie, but a positive gain at some η, can give Φ = 0 only at the η where no gain is positive (*η-limited*). Every other class that can give Φ = 0 does so by an isolated tie (*accidental*).
4. **Points.** At a given (table, η, s): Φ < 0 if some gain is positive; else Φ = 0 if the table has a structural tie; else Φ > 0, except at the accidental η described under H5.

## The exact scan (formula code only, all 65,536 tables, done before registering)

25,988 of 65,536 labelled tables have f < ½ and no dummy voter. With exact integer arithmetic at η = k/100 (k = 1…49) the scan gives (also printed by `--formulas`):
- 1,440 tables have a balanced voter; the effect rule holds exactly: 288 tables for σ = 1 and 288 for σ = 0 have a largest gain of exactly 0 at every η, and these are exactly the tables with a balanced voter and no positive gain at any η.
- 1,688 tables have a flat set at every η, exactly the profile-flat tables. (A further 160 tables have a flat set at some single η only.)
- Structural zero candidates at every η: 346 tables for σ = 1 and 288 for σ = 0, equal to the rule (no positive gain at any η, and a balanced voter or profile-flat).
- Of the 62 classes: **33 structural** (every labelling agrees; 20 with both ties, 7 effect only, 6 cause only; σ = 1 in 19, σ = 0 in 14), **9 η-limited**, **20 accidental**.
- Of all (table, η, sign) zero candidates, 35,422 are explained by the rule with 0 predicted but missing. 203 are accidental, at 203 tables (the 20 accidental classes), at η = 0.25 (155) and η = 0.40 (48) only.

## What is tested with PyPhi

216 points, one (p, q) cell each, from a fixed list of (p, q) cells chosen so the hub's effect state is the wanted σ (the first cell of six that gives it). For 23 of the random outside tables the wanted σ could not be set in any cell, so the cell for the other sign was used (the σ choice only selects (p, q); no prediction depends on it); one η-limited-out entry could not be given the wanted σ in any cell and was dropped. The groups:
- **struct-off (66):** the 33 structural classes, one labelled representative each, at two η that are not on the 0.01 grid (e.g. 0.137, 0.263), the sign s of the class. Predicted Φ = 0.
- **relabel (33):** a random relabelling of each structural representative, at an η off the grid. Predicted Φ = 0 (same as the representative).
- **limited-in (9):** each η-limited class at an η where no gain is positive. Predicted Φ = 0.
- **limited-out (8):** the same classes at an η where a gain is positive. Predicted Φ < 0.
- **accidental-tie (20):** each accidental class at an η (0.25 or 0.40) where the scan found its tie. Predicted Φ = 0 (from the exact gains; the structural rule makes no claim here).
- **accidental-off (20):** each accidental class at a neighbouring η where the scan found no tie. Predicted not zero (negative or positive, from the exact gains).
- **outside (60):** random tables outside the 62 classes (f < ½, no dummy voter), at random η. Predicted never zero.

Predicted: 128 zero, 67 negative, 21 positive. The `predicted` column below is the exact-gain prediction (as in #1552); `structural rule` is the rule above, applied except at η = 0.25 and 0.4 where it makes no claim.

## Hypotheses

- **H1.** The study code reproduces the prediction table below (rule, p, q, η, σ, sets with zero effect gain, sets with zero cause gain, predicted sign, group, structural rule) at all 216 points.
- **H2.** Per cut, at every point: (a) every partition's value equals min(φ_c, φ_e) to 1e-12; (b) for the classes (K, ∅), φ_c ≥ −1e-12 and |φ_c| < 1e-12 iff K is flat at xs; (c) φ_e < −1e-9 iff G_K > 1e-9, and |φ_e| < 1e-12 iff G_K = 0 exactly; (d) at every point where Φ is not negative, no partition cutting voters in the other direction has a value ≤ 1e-12.
- **H3.** PyPhi's cause state is the hub at 0 and the voters at the lowest-numbered state that minimises T, at every point.
- **H4.** The sign of the all-cuts minimum (smallest Φ/E, ties to the larger Φ) is negative / zero (within 1e-9) / positive exactly as predicted in the `predicted` column, at all 216 points (128 zero, 67 negative, 21 positive).
- **H5.** The exact scan returns the numbers above: 1,440 tables with a balanced voter; 288 + 288 tables with the effect rule, equal as sets; 1,688 profile-flat tables equal to the tables with a flat set at every η; 346 + 288 structural zero tables equal to the rule; 33 / 9 / 20 classes (20 both, 7 effect only, 6 cause only; 19 with σ = 1 and 14 with σ = 0); 35,422 explained points with 0 missing; 203 accidental points at η = 0.25 and 0.40 only; every labelling of a structural class agrees.
- **H6.** In the PyPhi runs, the structural rule matches the measured sign at every point where it makes a claim, and the measured zero points are exactly the points in the groups struct-off, relabel, limited-in and accidental-tie (none in the other groups).
- **H7.** The effect state is (σ, 0…0) at every point and no cause value is below −1e-12.
- Report only: sia versus the true minimum.

## Disclosure and limits

- The scan, the rule, the class split and the point list were made with formula code only. No PyPhi was run for this study before this commit. No timing run is planned.
- The rule is an exact description of the 65,536-table scan at η = k/100, not a proof for all η or all n. The PyPhi points are off the grid to test that, but they are a sample (216 points), not a proof.
- The accidental ties (η = 0.25 and 0.40) are not explained; the study only locates them. Five and six voters are not tested.
- Cells where σ could not be set: 23 outside points used the other sign's cell, and one limited-out entry was dropped.
- Out of scope (other studies own them): reliability vectors ε, dummy tables, six voters, κ, the fifth-voter threshold, the σ check at #1538's 770 four-voter-only points, and the exact η windows of the four-voter classes.

## Prediction table

| rule | p | q | eta | sigma | sets with zero effect gain | sets with zero cause gain | predicted | group | structural rule |
|---|---|---|---|---|---|---|---|---|---|
| R4_1101100000000000 | 0.05 | 0.3 | 0.137 | 1 | 0 | 0 | zero | struct-off | zero |
| R4_1101100000000000 | 0.05 | 0.3 | 0.263 | 1 | 0 | 0 | zero | struct-off | zero |
| R4_1000100011000000 | 0.05 | 0.3 | 0.19 | 1 | 3 | 3 | zero | relabel | zero |
| R4_1000000100000000 | 0.05 | 0.3 | 0.137 | 1 | - | 1 2 | zero | struct-off | zero |
| R4_1000000100000000 | 0.05 | 0.3 | 0.263 | 1 | - | 1 2 | zero | struct-off | zero |
| R4_1000000000010000 | 0.05 | 0.3 | 0.19 | 1 | - | 1 3 | zero | relabel | zero |
| R4_1011110100000000 | 0.05 | 0.3 | 0.137 | 1 | 1 2 | - | zero | struct-off | zero |
| R4_1011110100000000 | 0.05 | 0.3 | 0.263 | 1 | 1 2 | - | zero | struct-off | zero |
| R4_1101000010110000 | 0.05 | 0.3 | 0.19 | 1 | 0 3 | - | zero | relabel | zero |
| R4_1111010010000000 | 0.05 | 0.3 | 0.137 | 1 | 0 | 0 | zero | struct-off | zero |
| R4_1111010010000000 | 0.05 | 0.3 | 0.263 | 1 | 0 | 0 | zero | struct-off | zero |
| R4_1101110010000000 | 0.05 | 0.3 | 0.19 | 1 | 0 | 0 | zero | relabel | zero |
| R4_1011010110000000 | 0.05 | 0.3 | 0.137 | 1 | 1 | - | zero | struct-off | zero |
| R4_1011010110000000 | 0.05 | 0.3 | 0.263 | 1 | 1 | - | zero | struct-off | zero |
| R4_1001101110000000 | 0.05 | 0.3 | 0.19 | 1 | 2 | - | zero | relabel | zero |
| R4_0000000101000000 | 0.05 | 0.3 | 0.137 | 0 | 1 2 | 1 2 | zero | struct-off | zero |
| R4_0000000101000000 | 0.05 | 0.3 | 0.263 | 0 | 1 2 | 1 2 | zero | struct-off | zero |
| R4_0000010000000010 | 0.05 | 0.3 | 0.19 | 0 | 1 3 | 1 3 | zero | relabel | zero |
| R4_1010000101000000 | 0.05 | 0.3 | 0.137 | 1 | 1 | 1 | zero | struct-off | zero |
| R4_1010000101000000 | 0.05 | 0.3 | 0.263 | 1 | 1 | 1 | zero | struct-off | zero |
| R4_1001100000000100 | 0.05 | 0.3 | 0.19 | 1 | 2 | 2 | zero | relabel | zero |
| R4_1011100101000000 | 0.05 | 0.3 | 0.137 | 1 | 1 | - | zero | struct-off | zero |
| R4_1011100101000000 | 0.05 | 0.3 | 0.263 | 1 | 1 | - | zero | struct-off | zero |
| R4_1100001010001100 | 0.05 | 0.3 | 0.19 | 1 | 3 | - | zero | relabel | zero |
| R4_1110001101000000 | 0.05 | 0.3 | 0.137 | 1 | 0 1 | - | zero | struct-off | zero |
| R4_1110001101000000 | 0.05 | 0.3 | 0.263 | 1 | 0 1 | - | zero | struct-off | zero |
| R4_1000110010100010 | 0.05 | 0.3 | 0.19 | 1 | 2 3 | - | zero | relabel | zero |
| R4_1011000111000000 | 0.05 | 0.3 | 0.137 | 1 | 1 | - | zero | struct-off | zero |
| R4_1011000111000000 | 0.05 | 0.3 | 0.263 | 1 | 1 | - | zero | struct-off | zero |
| R4_1110000001100010 | 0.05 | 0.3 | 0.19 | 1 | 1 | - | zero | relabel | zero |
| R4_1010001111000000 | 0.05 | 0.3 | 0.137 | 1 | 1 | 1 | zero | struct-off | zero |
| R4_1010001111000000 | 0.05 | 0.3 | 0.263 | 1 | 1 | 1 | zero | struct-off | zero |
| R4_1011100000011000 | 0.05 | 0.3 | 0.19 | 1 | 1 | 1 | zero | relabel | zero |
| R4_1110000101100000 | 0.05 | 0.3 | 0.137 | 1 | 0 1 | - | zero | struct-off | zero |
| R4_1110000101100000 | 0.05 | 0.3 | 0.263 | 1 | 0 1 | - | zero | struct-off | zero |
| R4_1100010010011000 | 0.05 | 0.3 | 0.19 | 1 | 0 3 | - | zero | relabel | zero |
| R4_0000100101100000 | 0.05 | 0.3 | 0.137 | 0 | 0 1 01 | 0 1 01 | zero | struct-off | zero |
| R4_0000100101100000 | 0.05 | 0.3 | 0.263 | 0 | 0 1 01 | 0 1 01 | zero | struct-off | zero |
| R4_0001100001000010 | 0.05 | 0.3 | 0.19 | 0 | 1 3 13 | 1 3 13 | zero | relabel | zero |
| R4_1100100101100000 | 0.05 | 0.3 | 0.137 | 1 | 0 | 0 | zero | struct-off | zero |
| R4_1100100101100000 | 0.05 | 0.3 | 0.263 | 1 | 0 | 0 | zero | struct-off | zero |
| R4_1100101000100100 | 0.05 | 0.3 | 0.19 | 1 | 2 | 2 | zero | relabel | zero |
| R4_1000011110010000 | 0.05 | 0.3 | 0.137 | 1 | - | 0 1 | zero | struct-off | zero |
| R4_1000011110010000 | 0.05 | 0.3 | 0.263 | 1 | - | 0 1 | zero | struct-off | zero |
| R4_1001100000110100 | 0.05 | 0.3 | 0.19 | 1 | - | 0 3 | zero | relabel | zero |
| R4_0000011111010000 | 0.05 | 0.3 | 0.137 | 0 | 1 | 1 | zero | struct-off | zero |
| R4_0000011111010000 | 0.05 | 0.3 | 0.263 | 0 | 1 | 1 | zero | struct-off | zero |
| R4_0001110000110100 | 0.05 | 0.3 | 0.19 | 0 | 3 | 3 | zero | relabel | zero |
| R4_1000000100011000 | 0.05 | 0.3 | 0.137 | 1 | - | 2 3 23 | zero | struct-off | zero |
| R4_1000000100011000 | 0.05 | 0.3 | 0.263 | 1 | - | 2 3 23 | zero | struct-off | zero |
| R4_1000000100100100 | 0.05 | 0.3 | 0.19 | 1 | - | 1 3 13 | zero | relabel | zero |
| R4_0000010100011000 | 0.05 | 0.3 | 0.137 | 0 | 1 | 1 | zero | struct-off | zero |
| R4_0000010100011000 | 0.05 | 0.3 | 0.263 | 0 | 1 | 1 | zero | struct-off | zero |
| R4_0001000000100110 | 0.05 | 0.3 | 0.19 | 0 | 2 | 2 | zero | relabel | zero |
| R4_1010010100011000 | 0.05 | 0.3 | 0.137 | 1 | 1 | - | zero | struct-off | zero |
| R4_1010010100011000 | 0.05 | 0.3 | 0.263 | 1 | 1 | - | zero | struct-off | zero |
| R4_1100001000110100 | 0.05 | 0.3 | 0.19 | 1 | 0 | - | zero | relabel | zero |
| R4_0001010110011000 | 0.05 | 0.3 | 0.137 | 0 | 1 | 1 | zero | struct-off | zero |
| R4_0001010110011000 | 0.05 | 0.3 | 0.263 | 0 | 1 | 1 | zero | struct-off | zero |
| R4_0000011110100100 | 0.05 | 0.3 | 0.19 | 0 | 0 | 0 | zero | relabel | zero |
| R4_0000011110011000 | 0.05 | 0.3 | 0.137 | 0 | 0 1 | 0 1 | zero | struct-off | zero |
| R4_0000011110011000 | 0.05 | 0.3 | 0.263 | 0 | 0 1 | 0 1 | zero | struct-off | zero |
| R4_0001010111000010 | 0.05 | 0.3 | 0.19 | 0 | 1 2 | 1 2 | zero | relabel | zero |
| R4_0100001101011000 | 0.05 | 0.3 | 0.137 | 0 | 1 | 1 | zero | struct-off | zero |
| R4_0100001101011000 | 0.05 | 0.3 | 0.263 | 0 | 1 | 1 | zero | struct-off | zero |
| R4_0100001101100100 | 0.05 | 0.3 | 0.19 | 0 | 2 | 2 | zero | relabel | zero |
| R4_0000101101011000 | 0.05 | 0.3 | 0.137 | 0 | 0 1 | 0 1 | zero | struct-off | zero |
| R4_0000101101011000 | 0.05 | 0.3 | 0.263 | 0 | 0 1 | 0 1 | zero | struct-off | zero |
| R4_0010001101100100 | 0.05 | 0.3 | 0.19 | 0 | 0 2 | 0 2 | zero | relabel | zero |
| R4_1111100000000001 | 0.05 | 0.3 | 0.137 | 1 | - | 0 1 | zero | struct-off | zero |
| R4_1111100000000001 | 0.05 | 0.3 | 0.263 | 1 | - | 0 1 | zero | struct-off | zero |
| R4_1100110010000001 | 0.05 | 0.3 | 0.19 | 1 | - | 0 2 | zero | relabel | zero |
| R4_1001100110000001 | 0.05 | 0.3 | 0.137 | 1 | - | 2 | zero | struct-off | zero |
| R4_1001100110000001 | 0.05 | 0.3 | 0.263 | 1 | - | 2 | zero | struct-off | zero |
| R4_1010100001010001 | 0.05 | 0.3 | 0.19 | 1 | - | 1 | zero | relabel | zero |
| R4_1010100101000001 | 0.05 | 0.3 | 0.137 | 1 | - | 2 | zero | struct-off | zero |
| R4_1010100101000001 | 0.05 | 0.3 | 0.263 | 1 | - | 2 | zero | struct-off | zero |
| R4_1100100000100101 | 0.05 | 0.3 | 0.19 | 1 | - | 2 | zero | relabel | zero |
| R4_1010000111000001 | 0.05 | 0.3 | 0.137 | 1 | 3 | 0 3 | zero | struct-off | zero |
| R4_1010000111000001 | 0.05 | 0.3 | 0.263 | 1 | 3 | 0 3 | zero | struct-off | zero |
| R4_1010000110001001 | 0.05 | 0.3 | 0.19 | 1 | 3 | 2 3 | zero | relabel | zero |
| R4_0000010100010001 | 0.05 | 0.3 | 0.137 | 0 | 3 | 3 | zero | struct-off | zero |
| R4_0000010100010001 | 0.05 | 0.3 | 0.263 | 0 | 3 | 3 | zero | struct-off | zero |
| R4_0000010100000011 | 0.05 | 0.3 | 0.19 | 0 | 3 | 3 | zero | relabel | zero |
| R4_0001010110010001 | 0.05 | 0.3 | 0.137 | 0 | 2 | 2 | zero | struct-off | zero |
| R4_0001010110010001 | 0.05 | 0.3 | 0.263 | 0 | 2 | 2 | zero | struct-off | zero |
| R4_0010010101000101 | 0.05 | 0.3 | 0.19 | 0 | 3 | 3 | zero | relabel | zero |
| R4_0000101101010001 | 0.05 | 0.3 | 0.137 | 0 | 3 | 3 | zero | struct-off | zero |
| R4_0000101101010001 | 0.05 | 0.3 | 0.263 | 0 | 3 | 3 | zero | struct-off | zero |
| R4_0001000110001011 | 0.05 | 0.3 | 0.19 | 0 | 0 | 0 | zero | relabel | zero |
| R4_0101000100011001 | 0.05 | 0.3 | 0.137 | 0 | 2 3 | 2 3 | zero | struct-off | zero |
| R4_0101000100011001 | 0.05 | 0.3 | 0.263 | 0 | 2 3 | 2 3 | zero | struct-off | zero |
| R4_0000010010110011 | 0.05 | 0.3 | 0.19 | 0 | 0 2 | 0 2 | zero | relabel | zero |
| R4_0010010100011001 | 0.05 | 0.3 | 0.137 | 0 | 3 | 3 | zero | struct-off | zero |
| R4_0010010100011001 | 0.05 | 0.3 | 0.263 | 0 | 3 | 3 | zero | struct-off | zero |
| R4_0010000101001011 | 0.05 | 0.3 | 0.19 | 0 | 0 | 0 | zero | relabel | zero |
| R4_0001001100010101 | 0.05 | 0.3 | 0.137 | 0 | 3 | 3 | zero | struct-off | zero |
| R4_0001001100010101 | 0.05 | 0.3 | 0.263 | 0 | 3 | 3 | zero | struct-off | zero |
| R4_0001000001010111 | 0.05 | 0.3 | 0.19 | 0 | 2 | 2 | zero | relabel | zero |
| R4_0001010110000000 | 0.05 | 0.3 | 0.13 | 0 | 1 2 12 | - | zero | limited-in | zero |
| R4_0001010110000000 | 0.05 | 0.3 | 0.26 | 0 | 1 2 12 | - | neg | limited-out | neg |
| R4_0101011110000000 | 0.05 | 0.3 | 0.11 | 0 | 1 2 | 2 | zero | limited-in | zero |
| R4_0101011110000000 | 0.05 | 0.3 | 0.22 | 0 | 1 2 | 2 | neg | limited-out | neg |
| R4_0001101111000000 | 0.05 | 0.3 | 0.15 | 0 | 0 1 | 2 | zero | limited-in | zero |
| R4_0001101111000000 | 0.05 | 0.3 | 0.30 | 0 | 0 1 | 2 | neg | limited-out | neg |
| R4_0001100111100000 | 0.05 | 0.3 | 0.15 | 0 | 0 1 | 1 | zero | limited-in | zero |
| R4_0001100111100000 | 0.05 | 0.3 | 0.30 | 0 | 0 1 | 1 | neg | limited-out | neg |
| R4_1000010100010000 | 0.05 | 0.3 | 0.16 | 1 | - | 1 | zero | limited-in | zero |
| R4_1000010100010000 | 0.02 | 0.46 | 0.31 | 1 | - | 1 | neg | limited-out | neg |
| R4_1001001100010100 | 0.05 | 0.3 | 0.12 | 1 | - | 2 | zero | limited-in | zero |
| R4_1001001100010100 | 0.05 | 0.3 | 0.23 | 1 | - | 2 | neg | limited-out | neg |
| R4_1000001101010100 | 0.05 | 0.3 | 0.14 | 1 | - | 2 | zero | limited-in | zero |
| R4_1000001101010100 | 0.01 | 0.49 | 0.28 | 1 | - | 2 | neg | limited-out | neg |
| R4_1000010110010001 | 0.05 | 0.3 | 0.20 | 1 | 3 | 2 | zero | limited-in | zero |
| R4_1001000100010101 | 0.05 | 0.3 | 0.12 | 1 | - | 3 | zero | limited-in | zero |
| R4_1001000100010101 | 0.02 | 0.46 | 0.24 | 1 | - | 3 | neg | limited-out | neg |
| R4_0110100010000000 | 0.05 | 0.3 | 0.25 | 1 | 0 1 2 3 | - | zero | accidental-tie | - |
| R4_0110100010000000 | 0.05 | 0.3 | 0.26 | 1 | - | - | pos | accidental-off | pos |
| R4_1110100110000000 | 0.05 | 0.3 | 0.25 | 1 | - | 2 | zero | accidental-tie | - |
| R4_1110100110000000 | 0.05 | 0.3 | 0.26 | 1 | - | - | pos | accidental-off | pos |
| R4_1001010001000000 | 0.05 | 0.3 | 0.25 | 1 | 0 | - | zero | accidental-tie | - |
| R4_1001010001000000 | 0.05 | 0.3 | 0.26 | 1 | - | - | neg | accidental-off | neg |
| R4_0001011001000000 | 0.05 | 0.3 | 0.25 | 0 | 3 | - | zero | accidental-tie | - |
| R4_0001011001000000 | 0.05 | 0.3 | 0.26 | 0 | - | - | neg | accidental-off | neg |
| R4_1001011011000000 | 0.05 | 0.3 | 0.25 | 1 | 3 | - | zero | accidental-tie | - |
| R4_1001011011000000 | 0.05 | 0.3 | 0.26 | 1 | - | - | pos | accidental-off | pos |
| R4_0001111001100000 | 0.05 | 0.3 | 0.25 | 0 | 3 | - | zero | accidental-tie | - |
| R4_0001111001100000 | 0.05 | 0.3 | 0.26 | 0 | - | - | neg | accidental-off | neg |
| R4_1001111001100000 | 0.05 | 0.3 | 0.40 | 1 | 2 | - | zero | accidental-tie | - |
| R4_1001111001100000 | 0.05 | 0.3 | 0.41 | 1 | - | - | pos | accidental-off | pos |
| R4_1001010101100000 | 0.05 | 0.3 | 0.25 | 1 | 0 01 | - | zero | accidental-tie | - |
| R4_1001010101100000 | 0.05 | 0.3 | 0.26 | 1 | - | - | neg | accidental-off | neg |
| R4_1001000100010000 | 0.05 | 0.3 | 0.25 | 1 | 01 | - | zero | accidental-tie | - |
| R4_1001000100010000 | 0.05 | 0.3 | 0.26 | 1 | - | - | neg | accidental-off | neg |
| R4_1110100110010000 | 0.05 | 0.3 | 0.40 | 1 | - | 1 | zero | accidental-tie | - |
| R4_1110100110010000 | 0.05 | 0.3 | 0.41 | 1 | - | - | pos | accidental-off | pos |
| R4_1110000100010100 | 0.05 | 0.3 | 0.25 | 1 | 0 | - | zero | accidental-tie | - |
| R4_1110000100010100 | 0.05 | 0.3 | 0.26 | 1 | - | - | neg | accidental-off | neg |
| R4_1110100100010100 | 0.05 | 0.3 | 0.40 | 1 | 0 | - | zero | accidental-tie | - |
| R4_1110100100010100 | 0.05 | 0.3 | 0.41 | 1 | - | - | neg | accidental-off | neg |
| R4_1001001101000001 | 0.05 | 0.3 | 0.25 | 1 | 01 012 | - | zero | accidental-tie | - |
| R4_1001001101000001 | 0.05 | 0.3 | 0.26 | 1 | - | - | neg | accidental-off | neg |
| R4_0001011101000001 | 0.05 | 0.3 | 0.25 | 0 | 3 | 3 | zero | accidental-tie | - |
| R4_0001011101000001 | 0.05 | 0.3 | 0.26 | 0 | - | - | neg | accidental-off | neg |
| R4_0100011001100001 | 0.05 | 0.3 | 0.25 | 0 | 23 | - | zero | accidental-tie | - |
| R4_0100011001100001 | 0.05 | 0.3 | 0.26 | 0 | - | - | neg | accidental-off | neg |
| R4_1001000101100001 | 0.05 | 0.3 | 0.25 | 1 | 01 013 | - | zero | accidental-tie | - |
| R4_1001000101100001 | 0.05 | 0.3 | 0.26 | 1 | - | - | neg | accidental-off | neg |
| R4_0001011101100001 | 0.05 | 0.3 | 0.40 | 0 | 3 | 3 | zero | accidental-tie | - |
| R4_0001011101100001 | 0.05 | 0.3 | 0.41 | 0 | - | - | neg | accidental-off | neg |
| R4_1000000101101001 | 0.05 | 0.3 | 0.25 | 1 | 3 | - | zero | accidental-tie | - |
| R4_1000000101101001 | 0.05 | 0.3 | 0.26 | 1 | - | - | neg | accidental-off | neg |
| R4_0100000100010111 | 0.05 | 0.3 | 0.25 | 0 | 1 2 3 | 1 2 3 | zero | accidental-tie | - |
| R4_0100000100010111 | 0.05 | 0.3 | 0.26 | 0 | - | - | pos | accidental-off | pos |
| R4_0110000100010111 | 0.05 | 0.3 | 0.40 | 0 | 2 3 | 2 3 | zero | accidental-tie | - |
| R4_0110000100010111 | 0.05 | 0.3 | 0.41 | 0 | - | - | pos | accidental-off | pos |
| R4_1010110100100010 | 0.05 | 0.3 | 0.19 | 1 | - | - | neg | outside | neg |
| R4_0100001111000000 | 0.05 | 0.3 | 0.31 | 0 | - | - | neg | outside | neg |
| R4_0100100000000000 | 0.01 | 0.49 | 0.37 | 1 | - | - | neg | outside | neg |
| R4_0110000101011001 | 0.05 | 0.3 | 0.07 | 0 | - | - | neg | outside | neg |
| R4_0011011010100001 | 0.05 | 0.3 | 0.19 | 0 | - | - | neg | outside | neg |
| R4_0001010001111100 | 0.05 | 0.3 | 0.37 | 0 | - | - | pos | outside | pos |
| R4_0101001100010001 | 0.05 | 0.3 | 0.31 | 0 | 2 | 2 | neg | outside | neg |
| R4_1000101000001010 | 0.05 | 0.3 | 0.31 | 1 | - | - | neg | outside | neg |
| R4_1011000101001100 | 0.05 | 0.3 | 0.07 | 1 | - | - | neg | outside | neg |
| R4_0011110011001000 | 0.05 | 0.3 | 0.13 | 0 | - | - | neg | outside | neg |
| R4_0010001010100000 | 0.05 | 0.3 | 0.07 | 0 | - | 3 | neg | outside | neg |
| R4_0100000001011000 | 0.05 | 0.3 | 0.19 | 0 | 13 | - | neg | outside | neg |
| R4_1000010110100100 | 0.33 | 0.36 | 0.37 | 1 | - | 3 | neg | outside | neg |
| R4_0011001000000000 | 0.05 | 0.3 | 0.31 | 0 | - | - | neg | outside | neg |
| R4_0011010100110100 | 0.05 | 0.3 | 0.31 | 0 | - | - | neg | outside | neg |
| R4_0011001001001100 | 0.05 | 0.3 | 0.07 | 0 | - | - | pos | outside | pos |
| R4_0111011000100001 | 0.05 | 0.3 | 0.07 | 0 | - | - | neg | outside | neg |
| R4_0011001001101100 | 0.05 | 0.3 | 0.07 | 0 | - | - | pos | outside | pos |
| R4_0011100101000100 | 0.05 | 0.3 | 0.07 | 0 | - | - | neg | outside | neg |
| R4_0110000001001100 | 0.05 | 0.3 | 0.13 | 0 | - | - | neg | outside | neg |
| R4_0011000000010100 | 0.05 | 0.3 | 0.07 | 0 | - | - | neg | outside | neg |
| R4_0000000001000101 | 0.05 | 0.3 | 0.07 | 0 | - | - | neg | outside | neg |
| R4_0000010111000011 | 0.05 | 0.3 | 0.31 | 0 | - | - | neg | outside | neg |
| R4_1010011100010010 | 0.05 | 0.3 | 0.07 | 1 | - | - | neg | outside | neg |
| R4_0111100010000010 | 0.05 | 0.3 | 0.31 | 1 | - | - | neg | outside | neg |
| R4_0010000100101011 | 0.05 | 0.3 | 0.37 | 0 | - | - | neg | outside | neg |
| R4_0010001000011111 | 0.05 | 0.3 | 0.19 | 0 | - | - | neg | outside | neg |
| R4_0010001001001010 | 0.05 | 0.3 | 0.19 | 0 | - | - | neg | outside | neg |
| R4_1011110100100000 | 0.05 | 0.3 | 0.19 | 1 | - | - | neg | outside | neg |
| R4_0101100101001001 | 0.05 | 0.3 | 0.37 | 0 | - | - | neg | outside | neg |
| R4_0110011000000101 | 0.05 | 0.3 | 0.07 | 0 | - | - | neg | outside | neg |
| R4_0010010101000111 | 0.05 | 0.3 | 0.07 | 0 | - | - | pos | outside | pos |
| R4_0100100010001111 | 0.05 | 0.3 | 0.31 | 0 | - | - | neg | outside | neg |
| R4_1100000010111000 | 0.05 | 0.3 | 0.31 | 1 | - | - | neg | outside | neg |
| R4_0010001110100001 | 0.05 | 0.3 | 0.19 | 0 | - | - | neg | outside | neg |
| R4_1010010010001101 | 0.05 | 0.3 | 0.07 | 1 | - | - | neg | outside | neg |
| R4_0011001010100100 | 0.05 | 0.3 | 0.13 | 0 | - | - | neg | outside | neg |
| R4_0110001110001010 | 0.05 | 0.3 | 0.37 | 0 | - | - | neg | outside | neg |
| R4_0010100101000001 | 0.05 | 0.3 | 0.13 | 0 | - | - | neg | outside | neg |
| R4_0100001101101010 | 0.05 | 0.3 | 0.07 | 0 | - | - | pos | outside | pos |
| R4_1001010010001100 | 0.05 | 0.3 | 0.31 | 1 | - | - | neg | outside | neg |
| R4_0010111000011010 | 0.05 | 0.3 | 0.37 | 0 | - | - | neg | outside | neg |
| R4_0100000111110001 | 0.05 | 0.3 | 0.37 | 0 | - | - | neg | outside | neg |
| R4_1100010010001001 | 0.05 | 0.3 | 0.19 | 1 | - | - | pos | outside | pos |
| R4_1100100010100010 | 0.05 | 0.3 | 0.13 | 1 | - | - | pos | outside | pos |
| R4_1000001001000001 | 0.02 | 0.46 | 0.31 | 1 | - | - | pos | outside | pos |
| R4_1011010000100101 | 0.05 | 0.3 | 0.13 | 1 | - | - | neg | outside | neg |
| R4_0011100110001100 | 0.05 | 0.3 | 0.37 | 0 | - | - | neg | outside | neg |
| R4_0001001100001101 | 0.05 | 0.3 | 0.13 | 0 | - | - | pos | outside | pos |
| R4_1000011001100110 | 0.05 | 0.3 | 0.13 | 1 | - | - | pos | outside | pos |
| R4_0000100110011110 | 0.05 | 0.3 | 0.07 | 0 | - | - | neg | outside | neg |
| R4_0000011001010010 | 0.05 | 0.3 | 0.07 | 0 | - | - | pos | outside | pos |
| R4_1000001101110000 | 0.05 | 0.3 | 0.37 | 0 | - | - | neg | outside | neg |
| R4_0001010110101100 | 0.05 | 0.3 | 0.07 | 0 | - | - | pos | outside | pos |
| R4_1100000110001000 | 0.05 | 0.3 | 0.37 | 1 | - | - | pos | outside | pos |
| R4_1100101001101000 | 0.05 | 0.3 | 0.31 | 1 | - | - | neg | outside | neg |
| R4_0010100001100100 | 0.05 | 0.3 | 0.13 | 0 | - | - | neg | outside | neg |
| R4_1100100100010000 | 0.05 | 0.3 | 0.07 | 1 | - | - | pos | outside | pos |
| R4_1101000000010011 | 0.05 | 0.3 | 0.19 | 1 | - | 3 | neg | outside | neg |
| R4_0000101100011000 | 0.05 | 0.3 | 0.13 | 0 | - | - | neg | outside | neg |
