# tie_tolerance — hypotheses

Follow-up to #1553 (cut_tie_audit). PyPhi calls two normalized φ values tied when they agree within 1e-13 (PyPhiFloat). Several earlier studies counted "near-ties" with other tolerances (1e-12 in #1476-era hub studies, #1495, #1502, #1506; 1e-9 in tie_robust_phi). Question: on the exact systems of #1510, does the tolerance choice (1e-13, 1e-12, 1e-9) change the tie set, and therefore any near-tie count or the chosen Φ? This is a count of cuts in a tolerance window; it does not study how ties are broken, the early stop of `sia`, the f ≤ ½ slopes or the one-voter cut. Committed before any code and before any new Φ was computed.

**What was read before this commit (disclosed).** The stored #1510 files (`tables.json`, `results.json`, `exploratory_pyphi_key.json`), the code of #1513 and #1553, and a timing probe of one 4-voter system (1of4, 1061 cuts, about 2 s; the probe printed the cut count and the time only, no Φ). Nothing else was computed.

## Definitions

Every cut of the `SET_UNI/BI` list is evaluated for each system (state 0…0, input noise η, as in #1510). ν = normalized φ of a cut, m = the smallest ν.
- **Tie set at tolerance τ**: cuts with ν − m ≤ τ. PyPhi's own set uses PyPhiFloat equality (1e-13).
- **Window count**: number of cuts with 1e-13 < ν − m ≤ 1e-9 (cuts that one tolerance calls tied and another does not).
- **First gap**: the smallest ν − m among cuts outside PyPhi's tie set.
- **Spread**: the largest ν − m inside PyPhi's tie set.
- **Φ_key**: φ of the PyPhi-key minimum (as in #1553). **Φ_τ**: the largest φ among the tie set at τ. **sia**: Φ from `new_big_phi.sia`, always reported next to Φ_key.

## Systems

The 55 non-dummy tables of #1510 at its η grid (η = 0.8η\*, η\*−5e-6, η\*+5e-6 and the further-above points). Order of work: all 3- and 4-voter (n ≤ 4) systems first, then 5-voter systems at η = 0.8η\* and η\*−5e-6 (below the onset, where ties occur) until the time budget ends; 5-voter systems not reached are listed as not reached and are not scored. `--jobs 2`.

## Hypotheses

PyPhi `1.2.1.dev1470+gb78d0e342`, `/workspace/obgs-venv`, stub `graphillion` (disclosed in FINDINGS).

- **H1 (window empty).** The window count is 0 in every scanned system, so the tie sets at 1e-13, 1e-12 and 1e-9 are identical. *Predicted: holds.*
- **H2 (spread).** The spread is below 1e-14 in every system (tied cuts differ only by rounding). *Predicted: holds.*
- **H3 (gap).** The first gap is above 1e-6 in every system. *Predicted: holds; this is a looser condition than H1 and is a check on how close a near-miss comes.*
- **H4 (Φ unchanged).** Φ_1e-12 = Φ_1e-9 = Φ_key in every system. *Predicted: holds (follows from H1).*
- **H5 (sia).** Φ_key = sia in every system. *Predicted: holds (#1553: 198 of 198 on the same systems).*
- **Overall:** SUPPORTED if H1–H5 hold.

## Where the predictions might fail (noted in advance)

1. Tables with symmetric weights can produce cuts whose ν differ by a few ulps times a large factor; a spread between 1e-14 and 1e-13 would break H2 without breaking H1.
2. A system with a genuinely close but distinct ν (gap between 1e-9 and 1e-6) would break H3 only.
3. Time budget: 5-voter systems may not all be reached.
4. This study counts a tolerance window. It does not decide which cut wins among tied cuts and does not study float noise as a tie-breaker.

