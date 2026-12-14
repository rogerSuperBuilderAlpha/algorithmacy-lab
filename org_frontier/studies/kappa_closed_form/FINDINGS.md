# kappa_closed_form — findings

Exact IIT 4.0, PyPhi pin `b78d0e342` (`1.2.1.dev1470+gb78d0e342`, built with a **stub `graphillion` module**; the `SET_UNI/BI` partitions and every quantity used here do not call it).
Hypotheses committed first (`6ee2cc93`, before any code). No amendment. Full-run output: `results/run_output.txt`, `results/results.json`. --jobs 2, no other run of this study at the same time; the CI output (`--quick`) has no timings.

**Short answer.** At a lone-dissenter state (voter d against the other n − 1, x_d ≠ a) branch B's best cut severs only the dissenter's input, and

  **κ_a = −(2^n f_{s0}/q0) · P_a(x) · log2((1 + R)/2) / n,  R = P_a(x^d)/P_a(x)**

(848 of 848 combinations, 13 rules, n = 2..5, new η 0.1–0.4). With the other voters reliable, B wins exactly when **log2(2ε_D) > n κ_a (1 − ε_D)**, so the product **n κ_a** sets the threshold ε_∞. PyPhi confirmed the switch at all 28 roots tested. This explains #1525's early switch: for 2of5, hub 1, a dissenting 1 among 0s, n κ_a = −4.14 against −1.72 for 2of4 (η = 0.2), so ε_∞ falls from 0.191 to 0.031. **But the drop is state-specific**: with a dissenting 0 among 1s, adding the fifth voter usually *raises* the threshold (H5 refuted, 8 of 22 rows). **Tally: 4 of 7 SUPPORTED (H1, H2, H6, H7), 3 REFUTED (H3, H4, H5)**; H3 and H4 failed on scoring slips described below, H5 on substance.

## Test points

13 rules: 1of2, 1of3, w211q2, 1of4, 2of4, 1of5, 2of5 (old rules at new η) and the new rules w2211q2, w2211q3, w3111q3, w22111q2, w22111q3, w31111q3 (f > ½ and no dummy voter, checked in C1). η ∈ {0.1, 0.2, 0.3, 0.4}, not used by #1511/#1518/#1523/#1525. For n = 2, 3 no new non-dummy rule with f > ½ exists, so there only the η is new. PyPhi: 28 roots × 3 points = 84 cut points, every partition scored (235,998 partitions).

## Results

- **H1 SUPPORTED.** Branch B's minimizing set is exactly {d} at 848 of 848 (rule, η, state, a) combinations with x_d ≠ a.
- **H2 SUPPORTED.** The closed-form κ_a equals #1518's β*/π_y at 848 of 848 (max relative difference 5.1e-15).
- **H3 REFUTED (scoring slip at n = 2).** The k-of-n binomial form matches at 352 of 368 symmetric-rule combinations. All 16 misses are 1of2 (4 per η). At n = 2 every state has u = 1 = n − 1, and the binomial code took x^d to be u = 0 whenever u = 1, which is wrong when the dissenter is the voter at 0; the hypothesis text has the same ambiguity. For n = 3, 4, 5 it matches at 336 of 336. I did not rerun with a fix.
- **H4 REFUTED (scan range).** The root of A − K equals ε_∞ within 1e-4 at 632 of 654 reliable-others families (max difference 9.5e-7 where a root was found). The 22 misses (1of4 η 0.1: 4; 1of5 η 0.1: 10, η 0.2: 5; w22111q2 η 0.1: 3) found no root in the pre-registered scan range [0.001, 0.499]; the 18 printed misses all have ε_∞ between 0.4991 and 0.49998, outside that range. The other 4 were not printed (the miss list is capped).
- **H5 REFUTED (substance).** n κ_a is more negative and ε_∞ lower at n = 5 than at n = 4 at 8 of 22 (pair, pattern, hub, η) rows. It holds at all 6 rows with a dissenting 1 among 0s (2of4 vs 2of5): e.g. hub 1, η = 0.1: n κ −1.456 vs −4.042, ε_∞ 0.2298 vs 0.0333; η = 0.2: 0.1910 vs 0.0310. With a dissenting 0 among 1s it holds only at η = 0.4, hub 1 (both pairs) and fails at the other 14 rows, where the fifth voter makes n κ less negative (e.g. 2of4 vs 2of5, hub 0, η = 0.2: −0.250 vs −0.090; ε_∞ 0.455 vs 0.484).
- **H6 SUPPORTED.** At all 28 PyPhi roots (η = 0.2, dissenter = voter 1, others 1e-6) the weakest cut is branch A just below e* and out({1}) just above, both at e*; per-partition φ as derived (max abs error 1.5e-14). e* ranges from 0.0265 (w22111q3, hub 1, x = 10000) to 0.4985 (1of4, hub 0, x = 0111); 2of4 hub 1 x = 1000: 0.1910.
- **H7 SUPPORTED (descriptive).** `sia` equals the early-stop scan at 84 of 84; it equals the true minimum at 12 of 84; `sia` − true minimum ranges over [−0.000000, +0.170075]. Not studied (FS-65 owns the early stop).
- **C1, C2 PASS.**

## Disclosures

- No code before the hypotheses commit. One quick run (H5 already refuted there) and one full run; the code was not changed between them.
- **Quick verdict.** The pre-registered quick verdict prints `QUICK FAIL` because H5 is refuted on the quick subset. The CI entry therefore checks the exact quick tally line (`H5 R`) and every hypothesis line, not the verdict, so any change in a score breaks CI. H5's pairs need the n = 5 rules, which the quick subset evaluates at its η (formulas only); I read "closed-form checks and limit families" as not covering H5's pair comparison.
- H3 and H4 are reported as refuted, as scored; their causes above come from the printed output and `results.json`, not from a rerun.
- `sia` is reported, not studied. PyPhi was built with a stub `graphillion`.
