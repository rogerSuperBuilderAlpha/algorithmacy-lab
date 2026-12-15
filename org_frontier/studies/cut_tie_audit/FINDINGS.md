# cut_tie_audit — findings

Audit of earlier studies whose scoring picked the minimum over cuts by plain float comparison, (normalized φ, −φ) as ordinary floats, instead of PyPhi's own comparison (normalized φ within 1e-13 = tie, then the larger φ). Follow-up to #1516.
Exact IIT 4.0 whole-system Φ, PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), `/workspace/obgs-venv`, **`graphillion` is a one-file stub** (system Φ does not use it).
Hypotheses committed first (`10d4446b`); `study.py` committed with the results (`324ffe97`). **The audit is re-analysis of stored files only (`src/`); PyPhi was not run and no Φ was recomputed.**
The early stop of `sia` is not analysed. The f ≤ ½ rule study and the one-voter cut study (other workers) also pick the all-cuts minimum by the plain tuple; they are left out by the overlap limits.

## Answer

**One earlier study would change: #1510. Two of its verdicts would change, and no published Φ value of any study changes.**

| study | scored a minimum over cuts by plain comparison? | OR / tie-prone results below the onset | re-scored under PyPhi's rule |
|---|---|---|---|
| #1510 `onset_all_cuts` | yes, `study.py` (198 evaluations) | 7 tie issues, all 1-of-n (OR) tables below the onset | **H1 REFUTED → SUPPORTED (59 → 66 of 66); H6 REFUTED → no divergence (7 → 0)**; H2, H3, H5 unchanged |
| #1500 `dummy_min_cut`, post hoc | yes, `exploratory_allcuts.py` and `exploratory_prefix.py` (set E, 96 systems) | OR reduced table rt3_fe_d3, 3 tied cuts at 01111 and 11111, but all with the same φ | no change: stored plain = PyPhi key in 96 of 96 |
| #1500 sets R and F | no all-cuts scan published in #1500 | 5 dummy-deleted OR systems of set R show the tie issue in the #1516 re-run | no published number of #1500 affected; min_T = min(0, min_R) holds 33/33 and 8/8 under both rules |
| #1476, #1489, #1493 | scored by `sia` | — | not affected by the comparison |
| #1495, #1502, #1506 | largest φ among cuts within 1e-12 of the smallest normalized φ (PyPhi's tie rule apart from tolerance) | — | re-scored in #1513: no change |
| #1513, #1516 | scored under PyPhi's rule | — | — |

## #1510 in detail (stored values)

The tie issue is in exactly 7 of 198 evaluations, all below the onset, all 1-of-n:

| table | point | sia | plain-float all-cuts | PyPhi-key all-cuts | cuts tied on normalized φ |
|---|---|---:|---:|---:|---:|
| 1of2 | 0.8 η\* | 0.387548780 | 0.193774390 | 0.387548780 | 3 |
| 1of2 | η\*−5e-6 | 0.168383912 | 0.084191956 | 0.168383912 | 3 |
| 1of3 | 0.8 η\* | 0.559489825 | 0.372993217 | 0.559489825 | 7 |
| 1of3 | η\*−5e-6 | 0.286339283 | 0.095446428 | 0.286339283 | 7 |
| 1of4 | 0.8 η\* | 0.698652868 | 0.174663217 | 0.698652868 | 15 |
| 1of4 | η\*−5e-6 | 0.376067267 | 0.188033633 | 0.376067267 | 15 |
| 1of5 | η\*−5e-6 | 0.448135982 | 0.358508786 | 0.448135982 | 31 |

In each case the plain scan returned the smallest φ among the tied cuts and PyPhi returns the largest, which equals `sia`. Under PyPhi's rule `sia` equals the all-cuts minimum in 198 of 198.

Re-scored with the stored PyPhi-key values, using #1510's own scoring conditions:

| #1510 hypothesis | as published (plain) | under PyPhi's rule |
|---|---|---|
| H1 below the onset, reported = true | 59 of 66, REFUTED | 66 of 66, **SUPPORTED** |
| H2 at η\*+5e-6 | 0 of 55, REFUTED | 0 of 55, REFUTED (fails only on "at most 3 cuts with φ ≤ 0"; without that clause 55 of 55 under both rules) |
| H3 further above | 77 of 77 agree, SUPPORTED | 77 of 77, SUPPORTED |
| H4 | REFUTED | REFUTED (see note) |
| H5 sign of true = sign of reported | 198 of 198, SUPPORTED | 198 of 198, SUPPORTED |
| H6 divergences | 7 divergent, REFUTED | 0 divergent, **no divergence found (vacuous)** |

#1510's overall verdict stays REFUTED, because H2 stays REFUTED on its count clause, which does not depend on the comparison.

Note on H4: part (a), the early-stop replay, also used the plain tuple and reproduced `sia` in 191 of 198; with PyPhi's key the stored replay reproduces `sia` in 198 of 198. Part (b) (first cut with φ ≤ 0 at position 0 or 1) does not depend on the comparison and keeps H4 REFUTED. The early stop is not analysed here.

In 6 further below-onset evaluations (2of5, n5_w11224q4, n5_w22334q7, n5_w22345q8, n5_w11334q6, n5_w11124q4, all at η\*−5e-6) the plain and key scans pick different cuts with the same φ (symmetric voters); no Φ changes there. No #1510 hypothesis below the onset scores the cut, so this changes nothing published.

## #1500 in detail (stored values)

- Set E: the stored plain all-cuts minimum of `exploratory_allcuts.py` equals the plain and the PyPhi-key minimum stored by #1513 in 96 of 96 systems; `exploratory_prefix.py`'s all-cuts value equals #1513's plain value in 48 of 48 T systems. min_T = min(0, min_R) holds in 48 of 48 under both rules. The OR reduced table rt3_fe_d3 has 3 tied cuts at 01111 (R key 0.014689260) and 11111 (R key 0.002098466), but they have the same φ, so the tie cannot change the value.
- Sets R and F: #1500 published no all-cuts scan of them. In the #1516 re-run the tie issue occurs in 5 dummy-deleted OR systems of set R (n4_w1133q3 at 0.35 and 0.40, n4_w1222q2 at 0.35, n3_w122q2 at 0.35 and 0.40), and in none of set F; min_T = min(0, min_R) holds in 33 of 33 and 8 of 8 under both rules.

## Scores

- **H1 SUPPORTED.** The scripts in `src/` that pick the all-cuts minimum by the plain tuple are `1500_exploratory_allcuts.py`, `1500_exploratory_prefix.py` and `1510_study.py`. (The script checks the copied files; the search over the whole studies folder was done by hand before the hypotheses commit.)
- **H2 SUPPORTED.** #1510: (a) 7 tie issues, all below the onset, all 1-of-n; (b) H1 59 → 66 of 66 and H6 7 → 0; (c) H2, H3, H5 keep their scores; (d) 6 same-φ cut swaps.
- **H3 SUPPORTED.** #1500 set E: 96 of 96 unchanged; 48 of 48 under both rules.
- **H4 SUPPORTED.** #1500 sets R and F: nothing published there; relation holds 33/33 and 8/8 under both rules.
- **H5 SUPPORTED.** Only the verdicts of H1 and H6 of #1510 would change; no published Φ value of #1500 changes.
- **Overall: SUPPORTED (5 of 5).**

## Limits

- Re-analysis of stored values; the stored PyPhi-key values come from #1510's post-hoc script, #1513 and #1516.
- The census covers the studies folder as of the hypotheses commit plus the onset study branches; studies of other workers named in the overlap limits were not audited.
- #1510 and #1500 are not edited.

Reproduce: `python -m org_frontier.studies.cut_tie_audit.study --quick` (stored files present and consistent, census; seconds); `python -m org_frontier.studies.cut_tie_audit.study` for the audit (seconds, no PyPhi).
Outputs: `results/run_output.txt`, `results/results.json`.

