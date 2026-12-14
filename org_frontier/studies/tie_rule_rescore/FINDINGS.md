# tie_rule_rescore — findings

Exact IIT 4.0, PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), `/workspace/obgs-venv`, **`graphillion` is a one-file stub** (system Φ does not use it), `--jobs 2`, every scan cached.
Hypotheses committed first (`99bbc8fe`); `study.py` and the source copies committed before the full run (`c55f14a2`). Follow-up to #1510; no earlier study was edited.

## Answer

**The tie issue of #1510 changes no scored minimum-over-cuts result of the other onset studies checked here.** With PyPhi's own comparison (normalized φ within 1e-13 is a tie, the larger φ is preferred), the all-cuts minimum equals the plain-float all-cuts minimum in all 96 dummy-table systems (#1500, set E), all 120 other-state points (#1495) and all 302 noisy-voter points (#1506). Ties on the minimum normalized φ are common (29 of 96, 82 of 120, 38 of 302 systems), but the tied cuts have the same φ wherever the plain and PyPhi rules could differ, so the chosen φ is the same.

**Scores: H1 SUPPORTED, H2 SUPPORTED, H3 SUPPORTED, H4 SUPPORTED. 4 of 4.**

## Definitions

Every cut of PyPhi's `SET_UNI/BI` list is evaluated. **Φ_sia**: Φ returned by `sia`. **Φ_plain**: φ of the cut with the smallest plain tuple (normalized φ, −φ). **Φ_key**: the same with PyPhi's comparison (`PyPhiFloat`, tolerance 1e-13; ties go to the larger φ; first in list order). The tie issue is |Φ_plain − Φ_key| ≥ 1e-9.

## Results

| set | systems | Φ_key = Φ_plain | ties on minimum normalized φ | Φ_key ≠ Φ_sia |
|---|---:|---:|---:|---:|
| S0: #1510, state 0…0, stored file | 198 | 191 (7 differ) | 38 of 66 below onset, 0 of 132 above | 0 of 198 |
| D: dummy tables #1500 set E, 4 states, η = 0.45, T and R | 96 | 96 | 29 | 34 |
| O: other states #1495, A, B, C, n ≤ 4 | 120 | 120 | 82 | 0 |
| N: noisy-voter states #1506 | 302 | 302 | 38 | 246 |

- **H1 (S0, stored #1510 file, re-reading):** Φ_key = Φ_sia in 198 of 198; Φ_plain differs from Φ_key in exactly 7, all below the onset and all in the 1-of-n tables; ties on the minimum normalized φ in 38 of 66 below-onset and 0 of 132 above-onset evaluations. As predicted.
- **H2 (D, dummy tables):** Φ_key = Φ_plain in 96 of 96. The relation min over all cuts of T = min(0, min over all cuts of R) holds in 48 of 48 (table, state) pairs with the PyPhi key and with the plain rule. Where Φ_sia > 0 (10 systems, all dummy-deleted tables R), Φ_key = Φ_sia in 10 of 10.
- **H3 (O, other states of #1495):** the stored `sia` values of #1495 are reproduced in 120 of 120. Φ_sia > 0 at 106 points, and Φ_key = Φ_sia at 106 of 106. The tie issue occurs at 0 of 120 points. Ties on the minimum normalized φ occur at 82 of 120 points (A 30 of 40, B 19 of 40, C 33 of 40), all of them points with Φ_sia > 0; none of the 14 B points with Φ_sia < 0 has such a tie. They do not change φ.
- **H4 (N, #1506):** Φ_key equals the stored `phi_true` of #1506 in 302 of 302 points, and the tie issue occurs in 0 of 302. #1506 used a tolerance of 1e-12 on normalized φ and then the largest φ; it agrees with PyPhi's 1e-13 rule everywhere here.
- **#1502 (disagreeing states at ε = 0):** not re-scored. PyPhi refuses these states (`StateUnreachableError`), so there is no PyPhi minimum without the labelled patch of #1502.


## The true minimum next to sia (reported, not analysed)

- **D:** Φ_key differs from Φ_sia in 34 of 96 systems (18 dummy tables T, 16 dummy-deleted tables R); Φ_sia is above Φ_key in all 34, by at most 0.019599217. In 4 systems the sign differs (Φ_sia = 0, Φ_key < 0).
- **O:** Φ_key differs from Φ_sia in 0 of 120.
- **N:** Φ_key differs from Φ_sia in 246 of 302 (246 of the 248 disagreeing-state points, 0 of the 54 agreeing-state points); Φ_sia is above Φ_key in all 246, by at most 2.638647668. This matches #1506's own report (246 of 248, up to 2.64).
- These differences are the early stop of `sia`, which this study does not study.

## Limits

- Dummy tables: set E of #1500 only (12 tables, 4 voters, η = 0.45, four states); sets R and F of #1500 not re-run. Other states: n ≤ 4. #1502 not re-scored.
- H1 re-reads stored numbers; it is a check of the file, not a new measurement.
- The comparison rule is a property of the pinned PyPhi commit.

## Process, disclosed

- Before the hypotheses commit: read the stored result files of #1510, #1500, #1495, #1502 and #1506 (copies in `src/`); no PyPhi run.
- While testing `--quick`, three systems were scanned (D_rt3_bc_d2_T_00000, O_1of2_A_0.25 and the first N point); they are re-computed and scored in the full run.
- The worker session was interrupted once while the full run was going in the background; the run continued and finished with all 518 scans cached.

Reproduce: `python -m org_frontier.studies.tie_rule_rescore.study --quick` (S0 check and three scans; seconds); `--compute --jobs 2` for all of it (cached).
