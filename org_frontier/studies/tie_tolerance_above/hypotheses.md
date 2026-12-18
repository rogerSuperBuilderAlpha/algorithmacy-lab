# tie_tolerance_above — hypotheses

Follow-up to #1557 (tie_tolerance). #1557 scanned all 154 systems of #1510 with 2 to 4 voters, and the five-voter systems below the onset, and found that the cutoff used to call normalized φ values tied (PyPhi 1e-13, or 1e-12 and 1e-9 in earlier studies) never changed the tie set or Φ. It did not scan #1510's five-voter systems above the onset. This study does that. It counts cuts in a tolerance window; it does not study how ties are broken, the early stop of `sia`, the f ≤ ½ slopes or the one-voter cut.
Committed before any code of this study and before any new Φ was computed.

**What was read before this commit (disclosed).** The stored #1510 tables and the code and results of #1557, and a timing probe of one five-voter system (1of5 at η*+5e-6, 7896 cuts, about 15 s; it printed only the cut count and the time, no Φ).

## Definitions

As in #1557. ν = normalized φ of a cut; m = smallest ν. **Tie set at tolerance τ**: cuts with ν − m ≤ τ; PyPhi's own set uses PyPhiFloat equality (1e-13). **Window count**: cuts with 1e-13 < ν − m ≤ 1e-9. **First gap**: the smallest ν − m among cuts outside PyPhi's tie set. **Spread**: the largest ν − m inside PyPhi's tie set. **Φ_key**: φ of the PyPhi-key minimum. **Φ_τ**: largest φ among the tie set at τ. **sia**: Φ from `new_big_phi.sia`, always reported next to Φ_key.

## Systems

The 44 five-voter non-dummy tables of #1510 at state 0…0 and its four points above the onset: η*+5e-6, and the three further-above points (η* + q(0.5 − η*), q = 0.25, 0.5, 0.75). 176 systems, `--jobs 2`. If the time budget ends, systems not reached are listed and not scored.

## Hypotheses

PyPhi `1.2.1.dev1470+gb78d0e342`, `/workspace/obgs-venv`, stub `graphillion` (disclosed in FINDINGS).

- **H1 (window empty).** The window count is 0 in every scanned system, so the tie sets at 1e-13, 1e-12 and 1e-9 are identical. *Predicted: holds.*
- **H2 (spread).** The spread is below 1e-14 in every system. *Predicted: holds.*
- **H3 (ties above the onset).** No system has more than one cut in PyPhi's tie set, as in #1557's 44 above-onset systems with 4 or fewer voters. *Predicted: holds.*
- **H4 (gap).** The first gap is above 1e-6 in every system. *Predicted: holds; #1557 found the small gaps only just below the onset.*
- **H5 (Φ).** Φ at tolerance 1e-12 and 1e-9 equals Φ_key, and Φ_key equals sia, in every system. *Predicted: holds.*
- **Overall:** SUPPORTED if H1–H5 hold.

## Where the predictions might fail (noted in advance)

1. Above the onset, all minimum cuts are negative; a zero or negative cut may tie with another on normalized φ.
2. The nearest untied cut was smaller near the onset than further above in #1557, so η*+5e-6 is the most likely place for H4 to fail.
3. Time budget.

