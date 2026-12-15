# dummy_min_cut (FS-53) — findings

Exact IIT 4.0 whole-system Φ (`new_big_phi.sia`), PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), `/workspace/obgs-venv`, **`graphillion` is a one-file stub** (system Φ does not use it),
at most 2 workers (`--jobs 2`), every PyPhi value cached. Connectivity short circuit forced off for the dummy tables only (`connectivity.is_strong` returns True); the dummy-deleted tables are run unmodified.
Hypotheses and the derivation committed first (`bd9a1b50`); `study.py` committed before the run (`b997b798`). Four states only: (S, all voters) = 0…0, 10…0, 01…1, 11…1.

## Answer

**The derivation was right about the minimum over cuts and wrong about what PyPhi reports.**

1. **The true minimum over all cuts of a dummy table T is exactly min(0, the true minimum over all cuts of the dummy-deleted table R): 48 of 48 systems, largest difference 2.8e-16** (post hoc, `exploratory_allcuts.py`).
   The attaining cut in T is R's attaining cut with the dummy added to one side: **34 of 34** negative systems (10 are ties between the two sides).
   When R's attaining cut is "all voters → S" (the case the pre-registration covered), the cut in T is **all voters, the dummy included, → S** (H2: 18 of 18).
2. **PyPhi's reported Φ is not that minimum.** `sia` stops searching at the first cut with φ ≤ 0 (`MapReduce(..., shortcircuit_func=utils.is_falsy)`, and `SIA.__bool__` is φ > 0). With negative φ possible, the search can stop on a cut with φ = 0 or with a φ that is not the lowest.
   Rule "best cut among those enumerated up to and including the first cut with φ ≤ 0" reproduces PyPhi's Φ(T) in **48 of 48** systems; the true minimum over all cuts equals PyPhi's value in only 30 of 48 (post hoc).
3. So **Φ(T) = min(0, Φ(R)) in PyPhi** held in **44 of 48** (table, state) pairs (H4), and the 4 failures are order effects: T has a φ = 0 cut at enumeration position 8, before its first negative cut (position 23 or 27), so `sia` returns 0 while R (no zero cut) goes on to its negative.

**Scores: H1 REFUTED, H2 SUPPORTED, H3 REFUTED, H4 REFUTED (44 of 48), H5 REFUTED.** 1 of 5.

## What was tested

Predicted Φ(T) = min(0, onset formula of R): with p1(η) = Σ_x t(x) η^|x| (1−η)^(n−|x|) and f = share of 1s in R's table, Φ_pred = p1·log2(p1/f) if η > η\*_R and p1 < f, else 0 (`study.predict`; η\*_R solves p1[log2(p1/f)+1] = (1−p1)[log2((1−p1)/(1−f))+1], the "+1" equation of #1476).
Three sets, 89 evaluations at state 0…0: **E** 12 random non-threshold 3-voter tables with t(000) = 0 plus one dummy voter (4 voters, 5 nodes) at η = 0.30, 0.40, 0.45, 0.49 (48); **R** the 11 dummy tables of #1493 (3–4 voters) at fresh η = 0.35, 0.40, 0.49 (33); **F** the 8 fresh 5-voter dummy tables (6 nodes) at η = 0.45 (8, all 8 run). The 5-voter tables are the weighted tables with ≥ 2 non-dummy voters that were not used before; no 4-voter ones remained, so E uses random tables instead (disclosed in hypotheses.md).

| hypothesis | result |
|---|---|
| H1 exact values, 89 evaluations, tolerance 1e-9 | **REFUTED**: 69 of 89 match. R 33 of 33, F 8 of 8, E 28 of 48; all 20 misses are in E, 6 tables, all measured Φ < 0 where 0 was predicted (largest gap 0.0909, rt3_86_d3 at η = 0.30) |
| H2 attaining cut, 18 predicted-negative evaluations | **SUPPORTED** 18 of 18: cut matrix ones exactly at rows 1…n, column 0 (all voters → S); normalized φ = Φ/n to 1e-12; effect φ = Φ; cause φ > 0 |
| H3 zero case, 71 predicted-zero evaluations | **REFUTED**: 47 of 71. 20 have Φ < 0 (same cells as the H1 misses); 4 have Φ = 0 with a cut that severs one existing connection (rt3_18_d1, all four η), which the criterion did not allow |
| H4 four states, 48 (table, state) pairs at η = 0.45: Φ(T) = min(0, Φ(R)) | **REFUTED**: 44 of 48 (max difference 0.00396). Failures: rt3_1e_d0 at 0…0 and 10…0 (Φ(T) = 0, Φ(R) = −0.003957), rt3_be_d0 at 01…1 and 11…1 (Φ(T) = 0, Φ(R) = −0.003241) |
| H5 sign rule, measured-negative cells = predicted-negative cells | **REFUTED**: predicted 18, measured 38, 20 sign mismatches (the same 20) |

**Why H1, H3 and H5 failed (a limit of the prediction rule, not of Φ(T) = Φ(R)).** The rule takes the sign and value from the S-alone onset equation of R. The six E tables that missed: four have f_R ≤ 1/2, where the equation has no onset (rt3_02_d3, rt3_1a_d1, rt3_86_d3, rt3_8a_d1); two have f_R = 5/8 and miss at η below the equation's onset (rt3_ae_d3 at 0.30, 0.40) or where p1 ≥ f (rt3_3e_d3 at 0.45, 0.49).
In every one of them T is negative where the rule said 0. The dummy-deleted table R was run at η = 0.45 only, and there Φ(T) = min(0, Φ(R)) held for these tables in 44 of 48 pairs (H4); that the negatives at the other η are R's own is not tested. The pre-registration noted the p1 ≥ f risk (item 5) and non-monotone tables (item 1) but not the f_R ≤ 1/2 case.
All 41 R-set and F-set evaluations matched to 1e-9, including the one F negative (n5_w12246q6, Φ = −0.089024891). So the #1476 equation is an onset law for the tables it was fitted on (monotone, f > 1/2); it is not a rule for every table.

## The derivation, with what held

1. **Zero cuts.** A cut whose cut matrix has no 1 on an existing edge leaves the TPM unchanged: φ = 0. A dummy has no outgoing edge, so a cut whose source side lies inside the dummies is one. (Used; H3's 47 of 71 are of this kind.)
2. **A cut that does not sever S → dummy acts as in R**, because the dummy copies S exactly as the voters do: φ_cause and φ_effect equal those of the induced cut of R. (Not tested cut by cut; the exploratory all-cuts check is consistent: min_T = min(0, min_R) in 48 of 48.)
3. **Hence min over cuts of T = min(0, min over cuts of R).** True (48 of 48). *PyPhi's Φ(T) = min(0, Φ(R)) is true only when the early stop does not intervene* (44 of 48).
4. **The attaining cut.** Among cuts of T with the same φ, the winner has the smallest count of nominal ones in the cut matrix (a 2-part cut has |from|·|to| ones; with φ < 0 the smallest count has the most negative normalized φ).
   Let R have m voters and so m + 1 nodes, and let R's cut have a source nodes. Adding the dummy to the sources gives (a+1)(m+1−a) ones, adding it to the targets gives a(m+2−a); the difference is 2a − m − 1, so the sources win when a > (m+1)/2 and the two tie when 2a = m + 1 (the 10 ties). For R's cut "m voters → S" (a = m ≥ 2), the dummy joins the sources (m + 1 ones against 2m): **the winner is all n voters → S, normalized φ = Φ/n.**
   Verified for the pre-registered cells (H2, 18 of 18) and post hoc for every negative system (34 of 34, `exploratory_dummy_side.py`; 24 of the 34 have an R cut that is not "voters → S").
5. **When 0 and when negative.** True minimum: 0 exactly when R has no negative cut (14 of 48 systems), negative otherwise (34 of 48). The sign is not given by the onset equation outside monotone tables with f > 1/2. In 4 of the 34 negative systems PyPhi reports 0 (the 4 failures above).

## Post-hoc analysis (not pre-registered; run after H1–H5 were scored)

- `exploratory_cuts.py` (rt3_1e_d0, η = 0.45, 0…0): R has 150 cuts, 4 with φ < 0; T has 1061 cuts, 13 with φ < 0, lowest φ = −0.00753615, yet `sia` returned 0. This sent me to the source of `sia`.
- `exploratory_prefix.py`: the early-stop rule reproduces PyPhi's Φ(T) in 48 of 48 (E tables, η = 0.45, four states); the true all-cuts minimum matches in 30 of 48. It is a replay of the code's logic, not an independent prediction.
- `exploratory_allcuts.py`: T and R, all cuts, 96 systems. min_T = min(0, min_R) in 48 of 48 (max 2.8e-16); PyPhi's value differs from the true minimum in 18 of 48 T systems and in 16 of 48 R systems. In T the first φ ≤ 0 cut is at position 1, 4 or 8 of 1061; the negative cuts that were missed come later.
- `exploratory_dummy_side.py`: attaining cut in T = R's attaining cut plus the dummy on the side with fewer ones, 34 of 34.
- `exploratory_states.py`: cause/effect states and φ for the two cuts in the first exception (outputs in `results/`).
- The negative onsets reported in #1476 and #1489 are PyPhi's reported Φ (matched to 1e-9); on those tables the early stop landed on the S-alone cut. This study shows that PyPhi's reported Φ in the negative regime can differ from the minimum over cuts (16 of 48 R systems here). Not checked on those studies' tables.

## Limits

- Four states (S, all voters equal), η ≤ 0.49, tables with one dummy voter (E, R: some of R have two) and 3–4 voters; 5 voters only at η = 0.45 (F, 8 tables, one negative).
- The exploratory results cover set E at η = 0.45 only (48 systems).
- "Which cut attains the minimum" is established for systems where it is negative; for ties PyPhi reports one of the tied cuts.
- The PyPhi order of partitions is an implementation fact of the pinned commit; it can change with the version.

## Process, disclosed

- Before the hypotheses commit: read PyPhi's source (per-cut φ, the winner rule, scheme `SET_UNI/BI`) and ran one PyPhi exploration on n3_w122q2 at η = 0.45 (not used for scoring); `pre_enum.py` computes the tables and predictions without PyPhi. A first set-E enumeration with random tables that had t(000) = 1 gave meaningless equation roots; E was restricted to t(000) = 0 before the commit.
- I read `sia` only after the run, so the early stop was not in the pre-registration. The set-F time cap (no new table after 12 minutes) was not reached: 8 of 8 ran.
- One wording flaw in hypotheses.md: the "Overall" line says "SUPPORTED if H1–H5 all hold"; with 1 of 5 holding the overall verdict is REFUTED.

Reproduce: `python -m org_frontier.studies.dummy_min_cut.study --quick` (set sizes, stored predictions against the equation, one exact PyPhi system; seconds); `--compute --jobs 2` for all of it (long; cached); the exploratory scripts read the compute results and the cache.
Outputs: `results/run_output.txt`, `results/results.json`, `results/exploratory_*.json`, `results/exploratory_*_output.txt`.
