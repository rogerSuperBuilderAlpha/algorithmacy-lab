# weighted_cut_predicate_six_party — findings (FS-35)

Exact IIT 4.0 Φ of the all-off state on six-node networks (hub S + 5 voters), PyPhi 1.2.1.dev1470+gb78d0e342
(`/workspace/obgs-venv`, with a stub `graphillion` package; graphillion is not used by these calls).
Hypotheses, rule set and formula predictions were committed first (`9d339ee4`); `study.py` next
(`73a8d26f`), run once at `--jobs 2`: `results/compute.log`, `results/results.json` (36 runs).
Disclosed in `hypotheses.md`: one timing run of (5,2,2,2,1) q6 at η = 0.1 was made before
pre-registration (15.8 s); its rerun here gives the same Φ.

**All six hypotheses SUPPORTED, at both η = 0.10 and η = 0.20.**

## The rule set

Every five-voter weighted rule not already scored in #1445 (48) or #1455 (24): 18 rules, all with
largest weight 5 (weights 6–9 add none). With them the five-voter census is complete: 90 rules. Two of
the 18 are the only five-voter rules where #1445's predicate P_v1 and #1455's P_v2 disagree.

## Controls: all PASS

C1 (2,1,1) q3, η = 0.1 → 0.016637715. C2 (2,2,1,1,1) q3, η = 0.1 → 0.018781457, cut {SP1P2P3,P4,P5}.
C3 (4,1,1,1,1) q5, η = 0.2 → 0.006136087, cut {SP1,P2,P3,P4,P5}. C4: the formula reproduces #1455's 48
committed Φ values with 0 mismatches above 1e-8.

## The two decisive rules

| rule | P_v1 | P_v2 | η = 0.10 Φ | naive | ratio | η = 0.20 Φ | naive | ratio | weakest cut (both η) |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| (5,2,2,2,1) q6 | pass | fail | 0.004832652 | 0.002847860 | 1.697 | 0.005928495 | 0.003007721 | 1.971 | {P2,SP1P3P4,P5} |
| (5,2,2,1,1) q5 | fail | pass (tie) | 0.000560897 | 0.000360214 | 1.557 | 0.001396065 | 0.000856478 | 1.630 | {SP1P2P3,P4,P5} |

Both rules fail. Each predicate gets one right and one wrong, at both noise levels.

| on the disagreement set | precision | recall |
|---|---:|---:|
| P_v1 | 1/1 | 1/2 |
| P_v2 | 1/1 | 1/2 |
| formula (|I*| ≥ 2) | 2/2 | 2/2 |

On all 18 rules (4 failures at each η): P_v1 3/3 precision, 3/4 recall; P_v2 3/3, 3/4; formula 4/4, 4/4.

## Verdicts

- **H1 — formula: SUPPORTED.** Exact Φ equals A0·log2(A0/A_I*)/N in all 36 runs (largest error 2.6e-17).
- **H2 — formula cut: SUPPORTED.** The weakest cut is the formula's cut in all 36 runs, including the
  mixed-weight group in (5,2,2,2,1) q6: one weight-2 voter and the weight-1 voter cut off alone.
- **H3 — D: SUPPORTED.** P_v1 right on (5,2,2,1,1) q5 only, P_v2 right on (5,2,2,2,1) q6 only.
- **H4 — the tie rule fails: SUPPORTED.** (5,2,2,1,1) q5 is a leading-order tie and fails, so #1455's
  "ties pass" rule (7/7 before) is wrong here.
- **H5 — P_v2 cut: SUPPORTED.** Right on (5,3,3,1,1) q6 and (5,3,2,1,1) q8; wrong on (5,2,2,2,1) q6,
  where P_v2 also cuts off a second weight-2 voter.
- **H6 — controls: SUPPORTED.** All 16 agreeing rules come out as both predicates say (2 fail, 14 match;
  largest gap among matches below 1e-16).

## What this means

Across the whole five-voter census (90 rules, 180 runs in #1445, #1455 and here) 21 rules fail. The
formula gets all 180 Φ values and all 21 failures, with no false flags. P_v2 catches 20 of 21 with no
false flags (the miss is a low-noise tie), and P_v1 catches 16 of 21 with no false flags. Note that
P_v2 was built from #1445's 48 rules, so its count there is retrodiction. The structural predicates are
useful shortcuts; the formula is the full answer for five voters on the all-off state.

## Limits

Five voters, all-off state, two noise levels, independent input noise. The disagreement set has only
two rules because that is all there is at five voters. Six voters (seven nodes) took 133.5 s per run
in a timing test and were not run. The failure depends on PyPhi ranking cuts by loss per severed link
and reporting the raw loss. `study.py --quick` (CI, ~30 s) runs C1 under PyPhi, C4, the census, and
rescores the committed rows without rerunning the 36 PyPhi scores.
