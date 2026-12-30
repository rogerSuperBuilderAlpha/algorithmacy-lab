# Study 61 Findings: Actual Causation (AC 2019) Across Four Cooptation Modes (n=4)

- **Evaluations:** 24 transitions (4 modes x 6 transitions) + 4 permutation invariance checks
- **Differential exactness (main vs PR #185):** max abs diff across ac_alpha, sum_cause, sum_effect = `7.496e-13`
- **Permutation invariance:** PR #185 maxDiff = `0.00e+0` (4/4 pass); main maxDiff = `0.00e+0`
- **Performance:** PR #185 `76.54s / 5.501 MB` vs main `1176.111s / 37.371 MB` (**15.37x faster**, **6.79x lower peak memory**)

## Mean Whole-Transition AC Alpha (PR #185)
- threat: mean ac_alpha = 0.000000, max = 0.000000
- blackmail: mean ac_alpha = 0.114083, max = 0.684498
- inspiration: mean ac_alpha = 2.826656, max = 8.479969
- reason: mean ac_alpha = 1.413328, max = 8.479969
