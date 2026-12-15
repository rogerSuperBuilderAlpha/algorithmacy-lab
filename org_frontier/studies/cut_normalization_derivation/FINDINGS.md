# cut_normalization_derivation — findings

Exact IIT 4.0, PyPhi pin `b78d0e342` (`1.2.1.dev1470+gb78d0e342`, built with a **stub `graphillion`** module),
`SYSTEM_PARTITION_TYPE = SET_UNI/BI`. Hypotheses committed first (`c34088e1`); two amendments (`47c98935`, `75606436`) were
committed before the full run was scored (details below). Full run: `--jobs 2 --write`, 53 s. Output:
`results/run_output.txt`, `results/results.json`.

**Scores as pre-registered: H1, H2, H3, H5 supported; H4 refuted. Amendment A4 supported. (4 of 5 pre-registered; 5 of 6 with A4.)**
C1 and C2 passed (C2 after Amendment 2).

## What was derived, and what was not

`cuts.py` makes no PyPhi call. It builds the list of system partitions from the definition (every non-trivial set
partition of the N = n + 1 nodes; each part gets one direction: sever all connections into it, out of it, or both; the
cut matrix is the union; duplicates removed), and gives each cut the factor **1 / (number of severed connections)**, counted
from the cut matrix. That IIT 4.0 divides by this count is a definition (PyPhi's `GeneralKCut.normalization_factor` is
`1 / sum(cut_matrix)`); this study checks that the count reproduces PyPhi's value for every cut, it does not prove the
definition. Note that the count includes voter → voter connections, which do not exist in the network: they make a cut
cost more in the normalization without changing its φ.

- **H1 SUPPORTED.** The derived list equals PyPhi's as a set of cut matrices for N = 3, 4, 5, 6 nodes: 22, 150, 1061 and
  7896 cuts (150 and 7896 as pre-registered).
- **H2 SUPPORTED.** For all 22 + 150 + 1061 + 7896 cuts, PyPhi's normalization factor equals 1 / (number of 1s in the cut
  matrix) exactly (largest difference 0.0e+00). So the factor of the cut that severs only the voter → S connections is 1/n
  (0.25 for n = 4), of the bidirectional {S}/{voters} cut 1/(2n) (0.125).

## The weakest cut at the onset, no longer from PyPhi's list (n up to 5)

For each cut the code evaluates, at state 0…0 and a given η, the cause side φ_c = (p/Z)·log2(p/p_cut) and the effect side
φ_e = p_e·log2(p_e/p_cut,e) from #1480's definitions in floating point (a severed voter → S input is averaged over {0,1}; a
severed S → voter input makes that voter a fair coin), takes φ(cut) = min(φ_c, φ_e), ranks cuts by normalized φ = φ(cut)/(number
severed), and breaks ties by the larger φ (PyPhi's rule: smallest normalized φ, then largest φ).

- **C1 PASS.** The float TPM equals `input_tpm` to 1e-15 for all 13 rules at η = 0.25 and 0.45.
- **C2 PASS (after Amendment 2).** The float minimum normalized φ equals #1480's exact-polynomial `Hub.big_phi` minimum within
  1e-12 for 1of2 and (2,1,1) q2 at η = 0.2 and 0.45. (As first written C2 compared φ; `Hub.big_phi` breaks ties by list
  order, so its φ can differ from PyPhi's larger-φ rule. The full run stopped there, before any hypothesis was scored.)
- **H3 SUPPORTED.** At η* + 1e-6, for all 13 rules (n = 2 to 5), the derived minimizer is the cut that severs only voter → S
  (n connections), it is the single minimizer, and it is also PyPhi's `sia` cut. Derived Φ equals p1·log2(p1/f) (largest
  difference 3.3e-16) and PyPhi's φ (largest difference 3.2e-16). The next-best normalized value is always about half as
  negative (for example n = 5, 1of5: −0.039042 for the voter → S cut, −0.022396 next, among 7896 cuts).
- **H5 SUPPORTED.** Scanning η from 0.02 in steps of 0.005 and bisecting the first sign change of the derived whole-system Φ
  (all cuts) to 1e-10, the change is at #1480's η* for all 13 rules (to the 10 digits printed; for example 1of5:
  (0.2916478250, 0.2916478251], η* = 0.2916478251). This covers positive Φ on the grid below η*, not between grid points.
  The first full run had the bisection direction inverted (a code error, found when every rule "mismatched"); the criterion
  was not changed and the corrected run is the one scored.
- **H4 REFUTED (as written).** Below the onset (η* − 1e-6), derived Φ equals PyPhi's within 2.1e-15 and is positive for all
  13 rules, but the derived cut is the same cut matrix as PyPhi's for only 7 of 13 rules. In the other 6 (2of4, (2,1,1,1) q2,
  2of5, (2,1,1,1,1) q2, (2,1,1,1,1) q3, (2,2,1,1,1) q2) many cuts tie exactly in normalized φ (relabellings of equivalent
  voters) and PyPhi returns a different member of the tie. 1of5 has 31 tied cuts.
- **A4 SUPPORTED (Amendment 1, committed before the full run).** For all 13 rules PyPhi's cut is among the derived tied
  minimizers, with equal Φ (≤ 2.1e-15) and Φ > 0. Which member of a tie PyPhi reports depends on its enumeration order; the
  value does not.

## Limits

The 1/(number severed) factor is a definition we reproduce, not derive. The weakest cut was derived for state 0…0 and checked
at η* ± 1e-6 and on a 0.005 grid, for n up to 5 voters (six-node networks); six voters (seven nodes, 132 s per `sia` call
earlier today) were not run. The derived φ still uses PyPhi's choice of partition scheme (`SET_UNI/BI`) as its starting point;
what is derived is the list and the factors within that scheme.
