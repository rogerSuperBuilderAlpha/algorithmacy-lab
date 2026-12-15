# tie_followup — findings

Exact IIT 4.0, PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), `/workspace/obgs-venv`, **`graphillion` is a one-file stub** (system Φ does not use it), `--jobs 2`, every scan cached.
Hypotheses committed first (`ddf4dd0f`); `study.py` committed before the full run (`ac485bab`). Follow-up to #1513; no earlier study was edited.

## Answer

**The tie issue of #1510 does occur outside #1510, in 5 systems of #1500's dummy set R, and always in the same place: the dummy-deleted table is an OR rule (table [0, 1, 1, 1] or [0, 1, 1, 1, 1, 1, 1, 1]) below its onset.** In those systems the cuts that tie on the minimum normalized φ have different φ: the single-voter cuts and the cuts that isolate two or more voters each as its own part. PyPhi's rule prefers the larger φ, so it returns the cut that isolates all voters; the plain-float scan returns a single-voter cut with half or a third of that φ.
It does not occur in set F (16 of 16 systems agree), in the five-voter other states (75 of 75), or in any dummy table T.

**Scores: H1 REFUTED, H2 SUPPORTED, H3 SUPPORTED, H4 REFUTED, H5 SUPPORTED. 3 of 5.**

## What was run

157 systems, every cut of the `SET_UNI/BI` list evaluated: **R** 11 dummy tables of #1500 at η = 0.35, 0.40, 0.49, state 0…0, dummy table T (connectivity short circuit forced off) and dummy-deleted table, 66 systems; **F** 8 five-voter dummy tables at η = 0.45, 16 systems; **O5** five-voter other states of #1495 (5 rules, states A, B, C, 5 η values), 75 systems.
Φ_sia: `sia`. Φ_plain: smallest plain tuple (normalized φ, −φ). Φ_key: the same with PyPhi's comparison (`PyPhiFloat`, 1e-13; ties go to the larger φ). Tie set: cuts whose normalized φ equals the minimum within 1e-13.

## Results

| set | systems | Φ_key = Φ_plain | Φ_key ≠ Φ_sia |
|---|---:|---:|---:|
| R (dummy tables, 3–4 voters) | 66 | 61 | 0 |
| F (dummy tables, 5 voters) | 16 | 16 | 0 |
| O5 (five-voter other states) | 75 | 75 | 0 |

- **H1 (R): REFUTED.** Φ_key = Φ_plain in 61 of 66, not 66. The 5 differences are dummy-deleted tables: n4_w1133q3 at η = 0.35 and 0.40, n4_w1222q2 at η = 0.35, n3_w122q2 at η = 0.35 and 0.40. (b) holds: min over all cuts of T = min(0, min over all cuts of the dummy-deleted table) in 33 of 33 pairs, with the PyPhi key and with the plain rule.
- **H2 (F): SUPPORTED.** Φ_key = Φ_plain in 16 of 16; the relation holds in 8 of 8 pairs.
- **H3 (O5): SUPPORTED.** The tie issue occurs at 0 of 75 systems. Φ_sia > 0 at 66 systems, and Φ_key = Φ_sia at 66 of 66.
- **H4 (which cuts tie, positive minimum): REFUTED.** 88 systems have Φ_key > 0 and more than one tied cut; in 83 every tied cut is a single-voter cut or all tied cuts have the same φ. The 5 misses are the same 5 systems as H1: the tie set has single-voter cuts and cuts with other shapes, and the tied cuts have different φ.
- **H5 (negative minimum): SUPPORTED.** 21 systems have Φ_key < 0 (R 10, F 2, O5 9); in all 21 the tie set has exactly one cut and it is voters → S.

## The 5 systems with the tie issue (post hoc listing, `exploratory_ties.py`)

| system | reduced table | tied cuts | single-voter cuts (φ) | winner under PyPhi's rule (φ) | plain-float pick (φ) |
|---|---|---:|---|---|---|
| n4_w1133q3, η = 0.35 | [0, 1, 1, 1] (OR of 2) | 3 | 2 cuts, 0.159921161 | index 12, all voters isolated, 0.319842322 | 0.159921161 |
| n4_w1133q3, η = 0.40 | [0, 1, 1, 1] | 3 | 2 cuts, 0.094692386 | index 12, 0.189384772 | 0.094692386 |
| n3_w122q2, η = 0.35 | [0, 1, 1, 1] | 3 | 2 cuts, 0.159921161 | index 12, 0.319842322 | 0.159921161 |
| n3_w122q2, η = 0.40 | [0, 1, 1, 1] | 3 | 2 cuts, 0.094692386 | index 12, 0.189384772 | 0.094692386 |
| n4_w1222q2, η = 0.35 | [0, 1, 1, 1, 1, 1, 1, 1] (OR of 3) | 7 | 3 cuts, 0.103948755 | index 109, all voters isolated, 0.311846264 | 0.103948755 |

**Why these cuts tie.** For an OR rule the loss caused by isolating a set M of voters, each as its own part, is proportional to |M|, and the number of severed connections counted is |M|·n, so the normalized φ is the same for every non-empty M. This is the tie structure derived in #1490 (there: 2ⁿ − 1 tied cuts for OR rules; here 3 = 2² − 1 and 7 = 2³ − 1). The φ of such a cut is proportional to |M|, so the tied cuts have different φ, and PyPhi's tie rule (larger φ) returns the cut with the largest M, all voters isolated. The plain-float comparison follows tiny numerical differences and returns a single-voter cut.
The OR reduced tables with one voter (n3_w113q3, n4_w1114q4) have one tied cut; the OR reduced table n4_w1222q2 at η = 0.40 and 0.49 and the others at 0.49 are above the onset (negative minimum, one tied cut, voters → S).
This matters for any script that reports the Φ of the minimum cut by plain comparison: for OR rules below the onset it can report a smaller φ than `sia`, although `sia` itself is right. In this study `sia` equals the PyPhi-key all-cuts minimum in all 157 systems.

## The true minimum next to sia (reported, not analysed)

The true minimum over all cuts under PyPhi's key equals Φ_sia in 157 of 157 systems (R 66, F 16, O5 75). 35 systems have a PyPhi-key minimum of 0, all dummy tables T (R 28, F 7).

## Limits

- Dummy sets R and F at state 0…0 only; five-voter other states at A, B, C. Dummy set E was covered by #1513.
- The listing of tied cuts is post hoc.
- The comparison rule is a property of the pinned PyPhi commit.

## Process, disclosed

- Before the hypotheses commit: read the stored table lists of #1500 and the stored points of #1495 and the code of #1513; no PyPhi run.
- While testing `--quick`, two systems were scanned (R_n3_w122q2_T_0.4 and O5_1of5_A_0.25); they are re-computed and scored in the full run.
- The hypotheses said H4 is predicted for "D-type systems of R and F and for O5"; D is the set E of #1513 and is not part of this study. H4 was scored over R, F and O5.

Reproduce: `python -m org_frontier.studies.tie_followup.study --quick` (set sizes and two scans; seconds); `--compute --jobs 2` for all of it (cached); `python -m org_frontier.studies.tie_followup.exploratory_ties` for the post hoc listing.
