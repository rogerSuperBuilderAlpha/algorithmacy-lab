# dummy_min_cut (FS-53) — hypotheses

Why does the minimum over cuts of a dummy-voter table (PyPhi's connectivity short circuit switched off) equal min(0, Φ of the dummy-deleted table), and which cut attains the negative value? (Backlog item 1 of #1493.)
Committed before any study code. Stay at the four states used before; this study tests state 0…0 for the value predictions and all four states for H4.

**Disclosure of what was done before this commit.** (a) Read PyPhi's `new_big_phi` source: `phi = min(cause φ, effect φ)` per cut; the winner minimises (`normalized_phi`, −φ); `normalized_phi = φ · normalization_factor`; scheme `SET_UNI/BI`.
(b) One exploratory PyPhi run on a table already in set R, n3_w122q2 at η = 0.45 with the short circuit off, to learn the API: Φ = −0.073026422, cause φ = +0.041594816, effect φ = −0.073026422, normalized φ = −0.024342141, cut matrix ones at rows 1,2,3 column 0 (all voters → S), one winner, no ties.
That table and η are not used for scoring (R is scored at η = 0.35, 0.40, 0.49). (c) A no-PyPhi enumeration and the prediction computation (`pre_enum.py`); no PyPhi run on any table below.

## Facts used (from the code and the earlier studies)

- A cut c is a partition with a cut matrix of 0/1 entries; φ(c) = min(φ_cause(c), φ_effect(c)); the reported Φ is φ of the cut with the smallest (φ·norm, then largest φ). For 2-part cuts norm = 1/(number of ones in the cut matrix) = 1/(|from|·|to|), counted nominally, whether or not the edge exists.
- Input-noise hub: S reads voters through noise; every voter copies S. Existing edges: S → every voter; voter → S for every non-dummy voter; nothing leaves a dummy voter.
- #1476 / #1486: for a table with no dummy and η above its onset η\*, the winner is the cut voters → S, with φ = effect φ = p1·log2(p1/f) < 0 and cause φ > 0.

## Derivation to be tested

Let T be a table with n voters of which D are dummies, R the table with the dummies deleted (m = n − |D| ≥ 2 voters), p1 and f computed from R (they are equal for T and R).

1. **Zero cuts.** A cut whose cut matrix has no 1 on an existing edge leaves the TPM unchanged (for example any cut whose source set lies inside D, since dummies have no outgoing edge): φ = 0 and normalized φ = 0. So the winner's normalized φ is ≤ 0, hence Φ(T) ≤ 0.
2. **A cut that does not sever S → dummy acts as in R.** Dummy next states copy S, exactly like the voters, so the joint unconstrained probability that all copies are 0 is still 1/2 and the specified effect state is unchanged; the intact and cut repertoires are those of R times the same dummy factor. Hence φ_cause and φ_effect of the cut equal those of the induced cut of R.
   (A cut that severs S → d for k dummies replaces d's copy of S by an independent fair coin: the partitioned probability drops by 2^−k and φ_effect rises by k·p, where p is the intact probability of the specified state; such cuts are no better than the induced R-cut.)
3. **Hence Φ(T) = min(0, Φ(R)) at the same state and η, and the value is exact.** If R has no negative cut, every normalized φ ≥ 0 and the winner is a zero cut of step 1. If R's winner is the cut voters → S with φ = p1·log2(p1/f) < 0, the same cut in T (dummies counted among the sources: the same TPM, same φ) is available.
4. **The attaining cut and why it is exactly this one.** The cuts of T with the same φ are F ∪ D′ → rest, with F = the non-dummy voters and D′ any subset of dummies; their cut matrix has |F ∪ D′|·(n + 1 − |F ∪ D′|) ones. This is smallest (= n) for D′ = all dummies, i.e. source = all n voters, target = {S}, because k(n + 1 − k) > n for 2 ≤ k ≤ n − 1.
   Because φ < 0, the smallest count gives the largest |norm| and the most negative normalized φ. So **the winner is the cut from all voters (dummies included) to S**: cut matrix ones exactly at rows 1…n, column 0, normalized φ = Φ/n, cause φ > 0, effect φ = Φ. With m ≥ 2 it is the unique minimiser of that family.
5. **When the result is 0.** Φ(T) = 0 exactly when R's onset has not been passed at that η and state (including f_R ≤ 1/2, where there is no onset): Φ(R) ≥ 0, every cut has normalized φ ≥ 0, and the winner is a zero cut: its cut matrix has no 1 on any existing connection.
   **When the result is negative:** η > η\*_R and p1 < f, value p1·log2(p1/f) (formula of #1476 with the R table), i.e. the same onset equation applies to T once the short circuit is off.

## Table sets and predictions (state 0…0; Φ to 9 decimals, tolerance 1e-9)

Predicted Φ = p1(η)·log2(p1(η)/f) if η > η\*_R and p1 < f, else 0. (η\*_R = onset of the dummy-deleted table by the "+1" equation, 9 decimals; none = no onset.)

**Set E — 12 random non-threshold 3-voter tables with t(000) = 0 and exactly one dummy voter added (4 voters, 5 nodes)**; seed 53, six with f_R > 1/2 (all that exist beyond 6 were not drawn) and six with f_R ≤ 1/2; name rt3_<hex of the 8-bit table>_d<position of the dummy>. η = 0.30, 0.40, 0.45, 0.49 (48 predictions).
Includes tables that are not monotone, which the earlier studies did not cover; and rt3_3e_d3, where the predicted value is negative at 0.40 and 0 again at 0.45 and 0.49 (p1 rises above f).

| name | voters | reduced voters | f_R | η\*_R | Φ at 0.30 | Φ at 0.40 | Φ at 0.45 | Φ at 0.49 |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| rt3_bc_d2 | 4 | 3 | 5/8 | 0.435375486 | +0.000000000 | +0.000000000 | -0.054303201 | -0.010827716 |
| rt3_ea_d1 | 4 | 3 | 5/8 | 0.459929629 | +0.000000000 | +0.000000000 | +0.000000000 | -0.017921398 |
| rt3_be_d0 | 4 | 3 | 3/4 | 0.355453192 | +0.000000000 | -0.085643637 | -0.039284836 | -0.007335537 |
| rt3_ae_d3 | 4 | 3 | 5/8 | 0.435375486 | +0.000000000 | +0.000000000 | -0.054303201 | -0.010827716 |
| rt3_fe_d3 | 4 | 3 | 7/8 | 0.357989281 | +0.000000000 | -0.124208620 | -0.058257444 | -0.010989660 |
| rt3_3e_d3 | 4 | 3 | 5/8 | 0.308502347 | +0.000000000 | -0.001441540 | +0.000000000 | +0.000000000 |
| rt3_18_d1 | 4 | 3 | 1/4 | none | +0.000000000 | +0.000000000 | +0.000000000 | +0.000000000 |
| rt3_1a_d1 | 4 | 3 | 3/8 | none | +0.000000000 | +0.000000000 | +0.000000000 | +0.000000000 |
| rt3_1e_d0 | 4 | 3 | 1/2 | 0.292893219 | +0.000000000 | +0.000000000 | +0.000000000 | +0.000000000 |
| rt3_02_d3 | 4 | 3 | 1/8 | none | +0.000000000 | +0.000000000 | +0.000000000 | +0.000000000 |
| rt3_86_d3 | 4 | 3 | 3/8 | none | +0.000000000 | +0.000000000 | +0.000000000 | +0.000000000 |
| rt3_8a_d1 | 4 | 3 | 3/8 | none | +0.000000000 | +0.000000000 | +0.000000000 | +0.000000000 |

**Set R — the 11 dummy tables of #1493 with 3 or 4 voters, at fresh η = 0.35, 0.40, 0.49** (#1493 used 0.30 and 0.45 for these; 33 predictions):

| name | voters | reduced voters | f_R | η\*_R | Φ at 0.35 | Φ at 0.40 | Φ at 0.49 |
|---|---:|---:|---|---:|---:|---:|---:|
| n4_w1224q4 | 4 | 3 | 5/8 | 0.459929629 | +0.000000000 | +0.000000000 | -0.017921398 |
| n4_w1133q3 | 4 | 2 | 3/4 | 0.409062235 | +0.000000000 | +0.000000000 | -0.014472664 |
| n4_w1222q2 | 4 | 3 | 7/8 | 0.357989281 | +0.000000000 | -0.124208620 | -0.010989660 |
| n3_w113q3 | 3 | 1 | 1/2 | none | +0.000000000 | +0.000000000 | +0.000000000 |
| n3_w122q2 | 3 | 2 | 3/4 | 0.409062235 | +0.000000000 | +0.000000000 | -0.014472664 |
| n3_w122q4 | 3 | 2 | 1/4 | none | +0.000000000 | +0.000000000 | +0.000000000 |
| n4_w1114q4 | 4 | 1 | 1/2 | none | +0.000000000 | +0.000000000 | +0.000000000 |
| n4_w1133q6 | 4 | 2 | 1/4 | none | +0.000000000 | +0.000000000 | +0.000000000 |
| n4_w1222q4 | 4 | 3 | 1/2 | none | +0.000000000 | +0.000000000 | +0.000000000 |
| n4_w1222q6 | 4 | 3 | 1/8 | none | +0.000000000 | +0.000000000 | +0.000000000 |
| n4_w1224q6 | 4 | 3 | 3/8 | none | +0.000000000 | +0.000000000 | +0.000000000 |

**Set F — the 8 fresh 5-voter dummy tables with weights 1…6 and at least 2 non-dummy voters not used in #1489 or #1493**, η = 0.45 only. Run last, in this order, with a time cap: no new table is started after 12 minutes; tables not reached are reported as not run.

| name | voters | reduced voters | f_R | η\*_R | Φ at 0.45 |
|---|---:|---:|---|---:|---:|
| n5_w11336q6 | 5 | 3 | 5/8 | 0.459929629 | +0.000000000 |
| n5_w11336q9 | 5 | 3 | 3/8 | none | +0.000000000 |
| n5_w12226q6 | 5 | 4 | 9/16 | 0.479557807 | +0.000000000 |
| n5_w12226q8 | 5 | 4 | 7/16 | none | +0.000000000 |
| n5_w12246q10 | 5 | 4 | 5/16 | none | +0.000000000 |
| n5_w12246q6 | 5 | 4 | 11/16 | 0.442093477 | -0.089024891 |
| n5_w12446q10 | 5 | 4 | 7/16 | none | +0.000000000 |
| n5_w12446q8 | 5 | 4 | 9/16 | 0.483059540 | +0.000000000 |

## Hypotheses

PyPhi `1.2.1.dev1470+gb78d0e342`, exact, `connectivity.is_strong` forced to True for the dummy tables only (the reduced tables are evaluated unmodified).

- **H1 (exact values).** For every evaluation in E, R and the F tables that were run: |Φ(T) − predicted| < 1e-9. *Predicted: SUPPORTED.*
- **H2 (the attaining cut and its ingredients).** In every evaluation with predicted Φ < 0: the winner's cut matrix has ones exactly at rows 1…n of column 0; normalized φ = Φ/n within 1e-12; effect φ = Φ within 1e-9; cause φ > 0. *Predicted: SUPPORTED.*
- **H3 (when 0).** In every evaluation with predicted Φ = 0: |Φ| < 1e-9 and the winner's cut matrix has no 1 on an existing connection (sum of cut matrix × cm = 0). *Predicted: SUPPORTED.*
- **H4 (four states).** For the 12 E tables at η = 0.45 and each of the four states 000…0, 100…0, 011…1, 111…1: Φ(T) = min(0, Φ(R)) within 1e-9, where Φ(R) is PyPhi's Φ of the reduced table (3 voters) at the same state and η. *Predicted: SUPPORTED.*
- **H5 (sign rule).** Across all evaluations Φ(T) < 0 exactly when η > η\*_R and p1 < f (the predicted-negative cells); in particular the predicted-negative cell count equals the measured count. *Predicted: SUPPORTED.*
- **Overall:** SUPPORTED if H1–H5 all hold; any failure is reported as it stands, with the failing table named.

## Where the derivation might fail (noted in advance)

1. **Non-monotone tables (set E).** The S-alone-type cut may not be R's winner for such tables above the onset; the value p1·log2(p1/f) then fails in R and in T alike. H4 would still hold (Φ(T) = min(0, Φ(R))), H1 would fail.
2. **The step-2 claim for cuts that sever S → dummy** (and the cause-side behaviour of cuts that keep S → dummy) is not tested cut by cut; only the winner's value and cut are tested. A different cut with an equal or lower normalized φ would show up as a failed H2/H1.
3. **Ties**: for the zero case PyPhi picks one of many tied zero cuts; H3 checks only that the pick severs nothing that exists.
4. **Positive-Φ calls at five voters are expensive**: the F tables whose reduced Φ is positive are run last and may not all finish.
5. **p1 ≥ f above a root (rt3_3e_d3 at 0.45 and 0.49):** the sign rule predicts 0 there; if PyPhi gives a negative value, H5 fails.

Venv `/workspace/obgs-venv/bin/python`, **stub graphillion (disclosed in FINDINGS.md)**, `--jobs 2`, every PyPhi value cached.
