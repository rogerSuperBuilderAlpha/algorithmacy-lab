# tie_followup — hypotheses

Follow-up to #1513 (tie_rule_rescore). Two questions: (1) do #1500's dummy sets R and F, and the five-voter other states of #1495, show the tie issue (plain-float all-cuts minimum different from the all-cuts minimum under PyPhi's comparison: normalized φ within 1e-13 is a tie, the larger φ is preferred)? (2) which cuts tie on the minimum normalized φ, and why? The true minimum over all cuts is reported next to `sia`; the early stop of `sia` is not analysed.
Committed before any code of this study and before any new Φ was computed.

**What was read before this commit (disclosed).** The stored files of #1500 (`fresh_sets.json`: the table lists of sets R and F) and #1495 (`results/results.json`: the five-voter points, which have no stored `sia` value), and the code of #1513. No PyPhi run was made for this study. Copies are in `src/`.

## Definitions

Every cut of PyPhi's `SET_UNI/BI` list is evaluated. **Φ_sia**: Φ returned by `sia`. **Φ_plain**: φ of the cut with the smallest plain tuple (normalized φ, −φ). **Φ_key**: the same with PyPhi's comparison (`PyPhiFloat`, tolerance 1e-13; ties go to the larger φ; first in list order). **Tie issue**: |Φ_plain − Φ_key| ≥ 1e-9. **Tie set**: the cuts whose normalized φ equals the minimum within 1e-13.
Cut shapes, from the cut matrix (rows = sources, columns = targets, node 0 = hub S):
- **single-voter cut**: all ones are in one row i ≥ 1 (one voter is the source of every severed connection);
- **voters → S**: ones exactly at rows 1…n, column 0;
- **zero cut**: φ = 0 (only relevant for dummy tables).

## Sets

1. **R — #1500 set R:** the 11 dummy tables of #1493 (3–4 voters), state 0…0, η = 0.35, 0.40, 0.49: 33 dummy tables T (connectivity short circuit forced off, as in #1500) and 33 dummy-deleted tables R: 66 systems.
2. **F — #1500 set F:** the 8 five-voter dummy tables, state 0…0, η = 0.45: 8 T and 8 dummy-deleted tables: 16 systems.
3. **O5 — five-voter other states of #1495:** rules 1of5, 2of5, w21111q2, w21111q3, w22111q2; states A = 1…1, B = (1, 0…0), C = (0, 1…1); η = η\*−5e-6, η\*+5e-6, 0.15, 0.25, 0.45 (the η values stored by #1495): 75 systems.

157 systems in all, `--jobs 2`.

## Hypotheses

PyPhi `1.2.1.dev1470+gb78d0e342`, `/workspace/obgs-venv`, stub `graphillion` (disclosed in FINDINGS), tolerance 1e-9.

- **H1 (R, dummy tables).** (a) Φ_key = Φ_plain in 66 of 66. (b) min over all cuts of T = min(0, min over all cuts of R) under the PyPhi key in 33 of 33 (table, η) pairs. *Predicted: both.*
- **H2 (F, five-voter dummy tables).** (a) Φ_key = Φ_plain in 16 of 16. (b) the same relation in 8 of 8 pairs. *Predicted: both.*
- **H3 (O5, five-voter other states).** (a) The tie issue occurs at no more than 10% of the 75 systems, and only where Φ_key > 0. (b) Where Φ_sia > 0, Φ_key = Φ_sia. *Predicted: both.*
- **H4 (which cuts tie, positive minimum).** In every system with Φ_key > 0 whose tie set has more than one cut: every cut of the tie set is a single-voter cut, or every cut of the tie set has the same φ (so the tie cannot change the chosen φ). *Predicted: holds for D-type systems of R and F and for O5.*
- **H5 (which cuts tie, negative minimum).** In every system with Φ_key < 0, the tie set has exactly one cut, and it is voters → S (dummy tables: all voters, dummies included, → S). *Predicted: holds.*
- **H6 (reporting).** Φ_key and Φ_sia are reported for every system, with the count of systems where they differ, per set, without analysis.
- **Overall:** SUPPORTED if H1–H5 hold.

## Where the predictions might fail (noted in advance)

1. Dummy tables have zero-φ cuts; ties between a zero cut and others could make Φ_plain differ from Φ_key, or put a non-single-voter cut in the tie set.
2. Five-voter tables have 7896 cuts; ties among cuts that are not single-voter cuts are possible.
3. Negative minima: #1500 found the attaining cut in dummy tables to be the dummy-deleted table's cut with the dummy added, which need not be voters → S for non-monotone tables; sets R and F are weighted thresholds, so voters → S is expected.
4. Some reduced tables of set R have one voter.

Venv `/workspace/obgs-venv/bin/python`, `--jobs 2`, every scan cached.
