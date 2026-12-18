# cut_normalization_derivation — hypotheses (fixed before study.py exists)

Date: 13 Dec 2026. Follows #1480 (onset_derivation), which derived the onset equation but chose {S}/{voters} as the
weakest cut using PyPhi's partition list and normalization factors, checked only for n ≤ 4 voters. This study
removes that dependence and extends the check to n = 5 (six-node networks).

## What is derived, and what is not (stated before any run)

- **Derived:** the list of system partitions (non-trivial set partitions of the N = n + 1 nodes; each part is
  assigned one of three directions: cut the connections into the part, out of the part, or both; the cut matrix is
  the union; duplicates removed) and the normalization factor of each cut, as 1 / (number of severed connections)
  counted from the cut matrix. Both are written in this study's own code with no PyPhi call.
- **Not derivable:** that IIT 4.0 divides by the number of severed connections is a definition (PyPhi's
  `GeneralKCut.normalization_factor` is `1 / sum(cut_matrix)`). We check that our count equals PyPhi's value for
  every cut; we do not claim to prove the definition.
- The derived φ for each cut reuses #1480's definitions (forward probability, selectivity, cut-unconstrained
  probability) in floating point at a given η (exact polynomials are not needed for ranking cuts).

## Predictions

- **H1 (partition list).** Our enumeration equals PyPhi's `SET_UNI/BI` list as a set of cut matrices for N = 3, 4,
  5, 6, with equal counts; counts N = 4: 150 and N = 6: 7896 (both seen in earlier runs).
- **H2 (normalization).** For every cut of all four sizes, PyPhi's normalization factor equals 1 / (number of 1s
  in the cut matrix) exactly (≤ 1e-15). Hence the factor of the cut that severs only the voter → S connections
  (n connections) is 1/n, of the bidirectional {S}/{voters} cut 1/(2n), and of a one-voter bidirectional cut 1/2.
- **H3 (weakest cut at the onset, n ≤ 5).** At η* + 1e-6, for all 13 rules of #1480, the minimizer of
  (normalized φ, −φ) over all derived cuts is the cut that severs only the voter → S connections; it is unique
  (no other cut within 1e-12 in normalized φ); the derived Φ equals p1·log2(p1/f) and PyPhi's `sia` φ within
  1e-12; and PyPhi's `sia` returns that same cut matrix.
- **H4 (below the onset).** At η* − 1e-6, for all 13 rules, the derived minimizer has the same cut matrix as
  PyPhi's `sia` and the derived Φ matches PyPhi's within 1e-12, and is > 0.
- **H5 (sign change).** Scanning η from 0.02 in steps of 0.005 and bisecting the first sign change of the derived
  whole-system Φ (all cuts) to 1e-10, the change is at #1480's η* within 1e-9 for all 13 rules. This rules out an
  earlier negative value only at the grid resolution.

## Controls

- **C1.** The float TPM equals `input_tpm` to 1e-15 for all 13 rules at η = 0.25 and 0.45.
- **C2.** The float derived Φ equals #1480's exact-polynomial `Hub.big_phi` for 1of2 and (2,1,1) q2 at η = 0.2
  and 0.45 within 1e-12.

## Call rules

Each hypothesis is SUPPORTED or REFUTED by its exact criterion. A failed control stops the run. Differences are
reported plainly with numbers. PyPhi cost for n = 5 was measured once before writing this file (0.14 s per
`sia` call at η = 0.291648825, 1of5); no other result was seen.

## Amendment 1 (after the first `--quick` run, before the full run and before anything was scored)

The first `--quick` run (4 rules) showed H3 holding and H4 failing as written: below the onset many cuts tie in
normalized φ (cuts related by relabelling equivalent voters; for 1of5, 31 cuts), PyPhi returns one of them, and the first
version of the derived code broke ties by the order of its list instead of by PyPhi's rule (smallest normalized φ, then
largest φ). H4 as written (identical cut matrix) is **kept and will be scored as written**; it is expected to be
REFUTED for rules with symmetric voters. Added:

- **A4.** At η* − 1e-6, for all 13 rules: derived Φ equals PyPhi's within 1e-12, is > 0, and PyPhi's cut matrix is among
  the derived cuts tied at the minimum normalized φ (within 1e-12), with the derived tie-break "largest φ among ties".

## Amendment 2 (control C2 only; still before anything was scored)

The full run stopped at C2 after Amendment 1's tie rule was added: #1480's `Hub.big_phi` returns the first cut in list order
among ties, so its φ can differ from the "largest φ among ties" φ. C2 now compares the **minimum normalized φ** of the two
(`Hub.big_phi(...)["norm"]` against the derived float minimum), within 1e-12, for 1of2 and (2,1,1) q2 at η = 0.2 and 0.45.
