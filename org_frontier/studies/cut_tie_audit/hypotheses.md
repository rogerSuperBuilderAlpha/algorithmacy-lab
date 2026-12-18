# cut_tie_audit — hypotheses

Follow-up to #1516 (tie_followup). Audit of earlier studies whose scoring picked the minimum over cuts by plain float comparison, (normalized φ, −φ) compared as ordinary floats, instead of PyPhi's own comparison: normalized φ values within 1e-13 count as ties, and among the tied cuts the larger φ is preferred (PyPhiFloat). The question: among the scored results of those studies that involve an OR rule (or another tie-prone rule) below the onset, which published numbers, if any, would change under PyPhi's rule? The audit is re-analysis of stored results only; nothing is recomputed unless a needed value is not stored.
Committed before any code of this study.

**What was read before this commit (disclosed).** The code and stored result files of #1500 (`dummy_min_cut`: `exploratory_allcuts.py`, `exploratory_prefix.py`, their result files, `fresh_sets.json`), #1510 (`onset_all_cuts`: `study.py`, `exploratory_pyphi_key.py`, their result files, `run_output.txt`), #1513 and #1516 (their `results/results.json`, which store the plain and the PyPhi-key all-cuts minimum for #1500's sets E, R and F), and the code of the other onset studies (#1476, #1489, #1493, #1495, #1502, #1506). A code search over the studies folder for scripts that evaluate every cut was also done. No PyPhi run was made and no number of this audit was computed by a script. Copies of the stored files are kept in `src/` for provenance.

## Definitions

- **Φ_plain**: φ of the cut with the smallest plain tuple (normalized φ, −φ) over all cuts of PyPhi's `SET_UNI/BI` list.
- **Φ_key**: the same with PyPhi's comparison (`PyPhiFloat`, tolerance 1e-13; ties go to the larger φ; first in list order). This is the true minimum under PyPhi's rule.
- **Tie issue**: |Φ_plain − Φ_key| ≥ 1e-9.
- **OR rule**: a reduced or full table that is 0 only for the all-zero input (1-of-n).
- **Below the onset**: for the non-dummy tables of #1510, η < η\* of the onset equation; for the dummy tables of #1500, a point where the stored minimum of the dummy-deleted table is positive and the dummy table's minimum is 0, or the η = 0.45 point of set E where the OR reduced table has positive Φ in the stored file.

## Which earlier studies used plain comparison (from the code search)

1. **#1510 `onset_all_cuts`**: `study.py` picks the all-cuts minimum and its early-stop replay by the plain tuple, and scores H1–H6 with it. Its post-hoc `exploratory_pyphi_key.py` re-scored all 198 evaluations with PyPhi's key and stored both values.
2. **#1500 `dummy_min_cut`**: the post-hoc scripts `exploratory_allcuts.py` and `exploratory_prefix.py` pick the all-cuts minimum of set E (48 dummy systems T and 48 dummy-deleted systems R) by the plain tuple. Sets R and F of #1500 were not scanned over all cuts in #1500. #1513 re-scored set E, and #1516 re-scored sets R and F, storing plain and key values.
3. The other onset studies (#1476, #1489, #1493 scored by `sia`; #1495, #1502 and #1506 chose the minimum as the largest φ among cuts within 1e-12 of the smallest normalized φ, which is PyPhi's tie rule apart from the tolerance) did not score by plain comparison.
4. Two studies of other workers, the f ≤ ½ rule study and the one-voter cut study, pick the all-cuts minimum by the plain tuple. They are **left out** of this audit by the overlap limits.

## Hypotheses

Tolerance 1e-9. No new PyPhi computation is planned.

- **H1 (census).** The only studies in scope that scored a minimum over cuts by plain comparison are #1510 and the post-hoc scripts of #1500. *Predicted: holds.*
- **H2 (#1510, stored).** (a) The tie issue occurs in exactly 7 of the 198 stored evaluations, all below the onset and all 1-of-n (OR) tables. (b) Re-scored under PyPhi's rule, H1 of #1510 changes from REFUTED (59 of 66) to SUPPORTED (66 of 66), and H6 changes from REFUTED (7 divergent evaluations) to no divergence. (c) H2, H3 and H5 of #1510 keep their scores; H2 of #1510 fails only on its clause "at most 3 cuts with φ ≤ 0", which does not depend on the comparison. (d) In 6 further below-onset evaluations the plain and key scans pick different cuts with the same φ, so no Φ changes there. *Predicted: all.*
- **H3 (#1500 set E, stored).** The plain all-cuts minimum stored by #1500 equals the PyPhi-key minimum stored by #1513 in 96 of 96 systems (T and R), including the OR reduced table rt3_fe_d3. So the published post-hoc numbers of #1500 (min_T = min(0, min_R) in 48 of 48) do not change. *Predicted: holds.*
- **H4 (#1500 sets R and F, stored by #1516).** No all-cuts scan of sets R and F was published by #1500, so no published number of #1500 can change there. In the #1516 re-run, the relation min_T = min(0, min_R) holds in 33 of 33 (R) and 8 of 8 (F) under both rules, although the tie issue occurs in 5 dummy-deleted OR systems of set R. *Predicted: holds.*
- **H5 (published scores).** The only published verdicts that would change under PyPhi's rule are H1 of #1510 (REFUTED → SUPPORTED) and H6 of #1510 (REFUTED → no divergence found). No published Φ value of #1500 changes. *Predicted: holds.*
- **Overall:** SUPPORTED if H1–H5 hold.

## Where the predictions might fail (noted in advance)

1. A study not caught by the code search may have scored a minimum by plain comparison.
2. #1510's H4(a) (early-stop replay) also used the plain tuple: 191 of 198. The early stop is out of scope here; the replay count under PyPhi's key is stored (198 of 198) and is reported as a number only, without analysis. H4 stays REFUTED on its part (b) either way, since part (b) does not depend on the comparison.
3. #1510's plain and key scans can pick different cuts with equal φ (symmetric voters); these are not tie issues by the definition above.

Venv `/workspace/obgs-venv/bin/python`, PyPhi `1.2.1.dev1470+gb78d0e342`, stub `graphillion` (disclosed in FINDINGS).

