# crossover_forms — hypotheses (committed before any code of this study)

PyPhi pin b78d0e342 (1.2.1.dev1470+gb78d0e342), exact IIT 4.0, built with a **stub graphillion** module (the SET_UNI/BI partitions and every quantity used here do not call it). --jobs 2 at most, no other run of this study at the same time.

## What this study tests

#1537 predicted the crossover η_c of G_B = G_A (adding a voter stops raising ε_∞ and starts lowering it) with three forms: the Padé [4/4] of the order-9 series of G_B − G_A, and the logarithm of G replaced by its Padé [2/2] or [1/1] with everything else exact (the "log-[2/2]" and "log-[1/1]" forms). On the 10 fresh crossovers of #1537 all three were within 0.002 of the exact η_c; on #1534's 76 crossovers the Padé [4/4] missed one (w4443 → w44433q7, d = voter 1, hub 0: exact η_c 0.2827, predicted 0.2935). This study (a) tests the log-[2/2] form on many more fresh rules and pairs, including pairs with tied P_d, and (b) finds out why [4/4] missed and tests the explanation on fresh pairs.

## Disclosure

- I wrote #1518, #1523, #1525, #1528, #1531, #1534 and #1537 (all unmerged, not edited here). The code of this study is a copy of #1537's modules (cuts, derive, expand, lib, nhl) with the module path renamed, plus **rules.py** and **pairs.py** (new: rules as truth tables) and study.py.
- **Feasibility checks run before this file.** None of them evaluated a log-[2/2], log-[1/1], Padé [4/4] or [5/3] prediction on a pair of the fresh sets below; they counted sets, found exact crossovers (closed form of G only), and diagnosed the one old miss.
  1. *The weighted-threshold universe is exhausted.* The monotone rules on n voters with f > ½ and no dummy voter, up to renaming voters, number 2 (n = 3), 9 (n = 4) and 84 (n = 5); an LP finds weights and a quota for 2, 8 and 44 of them. All 54 threshold rules are among the rules of #1531, #1534 and #1537 (55 distinct functions used there, the 55th is the n = 2 rule 1of2). Every pair "B on n + 1 voters, A = B with voter j removed (fixed at 0)" with B a threshold rule has therefore been run already (#1534: its 113 pairs, B among the n = 5 rules of #1531 and #1534, which contain #1531's 8; #1537: the 9 new rules, and the 3 → 4 pairs of the n = 4 rules). **Fresh pairs can only come from rules that are not weighted threshold rules, or from pairs that are not "B minus a voter".**
  2. *Fresh nested pairs.* B a non-threshold rule (40 of the 84 classes at n = 5, 1 of the 9 at n = 4), A = B with voter j fixed at 0 (one j per symmetry class of B), A with f > ½ and no dummy, d one voter per symmetry class of A: 83 pairs, 79 hub-pairs with an exact crossover in [0.20, 0.495] (71 below 0.40), none with tied P_d, none with two sign changes. Fixing j at 1 instead gives 391 pairs and 1 crossover (tied): not used.
  3. *Unnested pairs.* A on n voters and B on n + 1 voters from the universes above (A a rule of 4 voters and B of 5, or 3 and 4; no condition that A is B minus a voter), d one voter per symmetry class in each. 4579 pairs (4 → 5) and 39 (3 → 4) once the nested pairs (A is B with some voter fixed at 0) are removed; P_d(A) = P_d(B) (tied, the pivot counts as in #1534) at 546 and 11 of them; exact crossovers: 143 hub-pairs at tied 4 → 5 pairs (89 below 0.40, 59 in [0.30, 0.40)), none at tied 3 → 4 pairs. In a systematic sample of 180 untied 4 → 5 pairs (every 25th, drawn before the nested pairs were removed) there were 47 crossovers (39 below 0.40). I did not compute the rest.
  4. *The one [4/4] miss.* The numerator of the Padé [4/4] of the series difference has real roots at δ = 0.4129 and 0.4469 and the denominator a real root at δ = 0.4202 between them; the exact δ_c is 0.4346. Padé [5/3] and [3/5] of the same nine coefficients give η_c = 0.28267 and 0.28357 (exact 0.2827). Over the 76 crossovers of #1534 (the #1534 pairs, exact crossovers searched to η = 0.20), the [4/4] denominator has a real root in (0, 0.8] at 6 pairs; at exactly one of them is the root within 0.03 in δ of the predicted root or of the exact δ_c: the miss. **The tolerance 0.03 below was set from this one case.**
  5. *PyPhi on rules that are not threshold rules.* On one pair that is not in the scored sets (nested, B a threshold rule: A = n3[3+12], B = n4[4+13+23], d = voter 3, tied P_d, hub 0; η_c 0.3058) I ran the TPM control, the root of A − K and every partition for A and B at η = 0.30 and 0.32 (12 cut points): per-partition φ equals the derived value within 1e-15, branch A below e* and B above, classes [A], [A, B], [B], and the sign of e*_B − e*_A flips between 0.30 and 0.32. The code works for truth-table rules.
- Constants and tolerances below were set knowing 1–5. The scored sets are fresh to everything above except as stated: the 76 + 10 old crossovers are the feasibility set and are only reported.

## Definitions (as #1537 unless stated)

State: voter d at 0 against the other n − 1 voters at 1; a = 1 (rows with a ≠ 1 are skipped). δ := 1 − 2η. G_n as #1528/#1531 from the closed form; both hubs s0 ∈ {0, 1}. A rule is a truth table; a **threshold rule** is one with weights and a quota; the code writes a truth-table rule as weights 2^(n−1), …, 1 and a set of true points (rules.py).
- **Crossover.** For A (n voters) and B (n + 1), voter d_A in A and d_B in B: η_c = first sign change of G_B − G_A as η decreases from 0.495 to 0.20 on the grid 0.495, 0.490, …, 0.200 (a = 1 at both members), by bisection; its δ_c = 1 − 2η_c. **Tied pair**: P_d(A) = P_d(B), the numbers of patterns of the other voters in which d is pivotal.
- **Predictions.** (R22) smallest root in δ ∈ (0, 0.62] of G_B^{[2/2]} − G_A^{[2/2]} (scan 0.0005, bisection), where G^{[2/2]} replaces ln(1 + z) by z(6 + z)/(6 + 4z) and everything else is the exact polynomial form; (R11) the same with 2z/(2 + z); (T44) smallest root in (0.002, 0.7] of the numerator of the Padé [4/4] of (g^B − g^A)(δ)/δ from the order-9 series; (T53) the same with Padé [5/3] (same nine coefficients). η^{pred} = (1 − δ^{pred})/2. A **[4/4] miss**: no root, or |η_c^{T44} − η_c| > 0.002. A **pole of [4/4]**: a real root of its denominator in (0, 0.8].

## Test sets (fixed here)

- **Set N (nested, fresh).** B a non-threshold rule of the universe on 5 voters (and the one on 4), A = B with voter j fixed at 0 (one j per symmetry class of B), A with f > ½ and no dummy, d one voter per symmetry class of A; both hubs.
- **Set U (unnested).** A in the universe on 4 voters and B in the universe on 5 (or A on 3 and B on 4), d_A one voter per symmetry class of A, d_B one per class of B, such that there is **no** voter j with B|_{y_j = 0} equal to A up to renaming voters (every nested pair with a threshold B was run before); both hubs. **U-tied**: P_d(A) = P_d(B); **U-untied**: the rest. Order of every list: (A name, B name, d_A, d_B, hub).
- **Crossover sets.** A (pair, hub) belongs to the scored crossover set of its set if the exact crossover exists in [0.20, 0.495].
- **Quick (CI) subset:** set N whole; every 6th pair of the sorted U-tied list; every 60th pair of the sorted U-untied list; PyPhi only at the first tied 4 → 5 crossover of the quick subset with η_c ∈ [0.20, 0.40) (4 roots). **QUICK PASS requires every hypothesis below (except the sets' size remarks) to hold on the quick subset and every set to be non-empty.**
- **PyPhi roots (dissenter = voter 1, others 1e-6; the rule re-ordered so that d is voter 1):** the crossovers, in list order, of (i) the first 2 tied 4 → 5 crossovers with η_c ∈ [0.20, 0.40), (ii) the first 2 crossovers of set N on 5 voters with η_c ∈ [0.30, 0.40), (iii) the first untied unnested 4 → 5 crossover with η_c ∈ [0.30, 0.40) (20 roots at most); both members at η = round(η_c^{R22}, 2) − 0.01 and + 0.01 (4 roots each). A family without a unique root is reported and not scored; at least 4 roots must be found.

## Hypotheses (SUPPORTED only if it holds at every point of its set)

- **H1 (log-[2/2], nested fresh pairs).** |η_c^{R22} − η_c| ≤ 0.002 at every crossover of set N.
- **H2 (log-[2/2], unnested untied pairs).** The same at every crossover of U-untied.
- **H3 (log-[2/2], tied pairs).** The same at every crossover of U-tied (the leading terms of G_A and G_B are equal there).
- **H4 (size).** The largest |η_c^{R22} − η_c| over all crossovers of all sets is ≤ 0.001.
- **H5 (log-[1/1]).** |η_c^{R11} − η_c| ≤ 0.005 at every crossover of all sets.
- **H6 (no extra or missing sign change).** At every grid point (η = 0.200, 0.205, …, 0.495) of every (pair, hub) of all sets (not only those with a crossover) at which a = 1 for both members and |G_B − G_A| > 1e-6: sign(G_B^{[2/2]} − G_A^{[2/2]}) = sign(G_B − G_A).
- **H7 (why [4/4] misses: a pole).** At every crossover of all sets with no pole of [4/4] within 0.03 (in δ) of the exact δ_c, [4/4] has a root and is within 0.002. (Equivalently: every [4/4] miss has a pole within 0.03 of δ_c.)
- **H8 (the pole can be seen without the exact answer).** Every [4/4] miss that has a predicted root has a pole of [4/4] within 0.03 (in δ) of that root. Misses without a root are listed and not scored here.
- **H9 (the other split of the same coefficients repairs it).** At every [4/4] miss, T53 exists and is within 0.002 of η_c.
- **H10 (PyPhi at the crossovers).** At every root found: weakest cut branch A at e* − 1e-6 and branch B (cut out({1}), voter 1's input only) at e* + 1e-6, both at e*; per-partition φ as derived (≤ 1e-9); |e* − ε_∞(G)| ≤ 1e-4; and for each pair, sign(e*_B − e*_A) = −sign(G_B − G_A) at both η, with the sign differing between η^{R22} − 0.01 and + 0.01.
- **H11 (sia, descriptive).** sia equals the list-order scan that stops at the first non-positive partition at every cut point; I report the true minimum next to sia (sia − true minimum). Not studied.

H7–H9 are reported as **not scored (N)** if the sets contain no [4/4] miss.

## Controls (a failure stops the run)

- **C1** TPM builder equals input_tpm at ε = 0 for the PyPhi rules; f > ½, no dummy voter and monotone for every rule used.
- **C2** The derived ordered partition list equals PyPhi's as a sequence (N = 4, 5, 6).
- **C3** At every exact crossover the exact polynomial form (exact logarithm) equals the closed-form G within 1e-9 relative for A and for B.
- **C4** The threshold classes of the universes (found by LP) are 44, 8, 2 for n = 5, 4, 3 and every one is the function of a rule of #1531, #1534 or #1537.
- **C5** No scored pair (A up to renaming voters, B up to renaming voters) is a pair of #1531, #1534 or #1537.

## What would change my mind

- If H1–H3 fail where #1537's set passed, the log-[2/2] form was tuned to threshold rules or to untied pairs; the failures would be listed by rule class.
- If H3 fails but H1 and H2 hold, ties (equal leading terms) are the weak spot of the form.
- If H7 fails (a [4/4] miss with no pole near), the pole is not the explanation; H8 and H9 say nothing then.
- If H6 fails, the [2/2] form creates or removes a sign change: it is then unsafe as a predictor of the sign.

## Amendment 1 (after the first quick run, before the full run and before any full-run result)

The first quick run (the code of this study before this amendment; it printed QUICK FAIL) gave, on the quick subset (set N: 79 crossovers; U-tied: 28; U-untied: 11): H1, H2, H3, H4, H6, H9, H10 and H11 hold; **H5 is refuted** (log-[1/1] within 0.005 at 116 of 118, largest error 0.0069), **H7 is refuted** (the [4/4] misses 6 of 118 crossovers and all 6 have no pole within 0.03 of the exact δ_c) and **H8 is refuted** (3 of the 6 misses have a pole within 0.03 of the predicted root). **No hypothesis, tolerance or set is changed**; the verdicts of the full run stand as printed. Three of the 6 misses are at tied pairs with exact η_c = 0.4482 where [4/4] returns η = 0.485 (numerator and denominator both have a root at δ = 0.03); the other 3 have no real pole in (0, 0.8] and errors of 0.0023 to 0.0081.

Two changes, both to reporting and neither to a hypothesis:

1. **The quick verdict.** "QUICK PASS requires every hypothesis to hold" is replaced: the quick run prints the verdicts of H1–H11 in the tally line, and prints `QUICK RUN COMPLETE` when the controls pass, every set is non-empty and at least 4 PyPhi roots are found. The CI check pins the printed verdicts (refutations included), so it fails if a verdict changes.
2. **A descriptive line D4 is added**, written after seeing the misses: each [4/4] miss is classified as *doublet* (a numerator root and a denominator root within 1e-4 and the prediction is that root), *near-pole* (a pole within 0.03 of the exact δ_c), *no pole* (no real denominator root in (0, 0.8]) or *other*; with the [5/3] error. Not scored.

## Amendment 2 (after the first full run; no hypothesis, tolerance or set changed)

The first full run (code of the commit that follows this file's Amendment 1, run on 23:34 ET) gave: 79 crossovers in set N, 143 in U-tied, 951 in U-untied (1173; 1022 below 0.40; 3 at 3 → 4 voters). **H1–H4 hold** (log-[2/2] within 0.002 at 79/79, 951/951, 143/143; largest error 0.00083). **H5 is refuted** (log-[1/1] within 0.005 at 1158 of 1173; largest 0.0093). **H6 is refuted** (the sign of the [2/2] difference equals the exact sign at 548,496 of 548,498 grid points; the two misses are the same grid point, η = 0.26, of two pairs). **H7 is refuted** (1103 of 1169 crossovers without a pole near δ_c are within 0.002; the [4/4] misses 70 of 1173, 66 of them with no pole within 0.03 of δ_c). **H8 is refuted** (33 of 65 misses with a root have a pole within 0.03 of it). **H9 is refuted** (Padé [5/3] within 0.002 at 69 of the 70 misses). **H10 and H11 hold** (20 PyPhi roots). The tally line printed: `H1 S, H2 S, H3 S, H4 S, H5 R, H6 R, H7 R, H8 R, H9 R, H10 S, H11 S`.

Two changes, both to the printed output only: (1) the H6 miss line now shows the grid point, the exact difference and the form difference; (2) the lists of [4/4] misses (H7 and D4) are grouped by (hub, η_c, T44, poles), because the same pair of functions appears under several (A, B, d) names (the first run printed one line per name). The verdict lines and numbers are unchanged by both; I re-run the full run with the changed output and report that run.
