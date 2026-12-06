# The fitted two-noise repair predicted all 51 new cells, picked the right cut on both sides of 12 predicted crossings, and matched the value of each cut separately

All six pre-registered hypotheses were supported. The candidate formula fitted in `two_noises_parity_hub` (effect φ = min(g(p) · a, (1 − p) · F(m, q)); cause φ = system φ = 2^(2−n) · effect / (a + q^m); crossing at q* = 1 − (2(1 − p))^(1/m) / 2) was frozen before this study and tested on cells with commit-noise rates and sizes that were not in that study's grid. It matched effect, cause and system φ in 51 of 51 cells (n = 3 to 7), the minimum cut flipped from Cut P to Cut H across each of the six predicted crossings (12 of 12 cells), and each cut's value matched its own term (24 of 24).

Hypotheses were committed (`3291f5e9`) before the full run; two `--quick` cells (n = 3, p = 0.15, q = 0.33808 and 0.35808) were run after the local commit and before the hypotheses reached GitHub, and matched the formula. Exact IIT 4.0 φ, PyPhi pin `b78d0e342`, parity hub at the all-ones state, commit noise p on the hub's output, people noise q on each person's copy. g(x) = (1 − x)(1 + log2(1 − x)), a = (1 − q)^m, F(m, q) = m · a · (1 + log2(1 − q)).

## Scores

- **H1 SUPPORTED, 51/51.** Effect φ equals the candidate: n = 3, 4, 5 at p in {0.02, 0.15, 0.30, 0.40} and q in {0.10, 0.25, 0.35, 0.45} (48 cells), plus n = 6 at (0.15, 0.35) and (0.30, 0.45) and n = 7 at (0.15, 0.40). Largest difference 5.6e-16.
- **H2 SUPPORTED, 51/51.** Cause φ and system φ equal the candidate's value; largest difference 1.4e-16.
- **H3 SUPPORTED, 12/12.** At q* − 0.01 the minimum effect cut is Cut P and at q* + 0.01 it is Cut H, for n = 3, 4, 5 at p = 0.15 and 0.30. Predicted crossings: n = 3: 0.348080, 0.408392; n = 4: 0.403258, 0.440656; n = 5: 0.429071, 0.456121.
- **H4 SUPPORTED, 24/24.** The separately evaluated effect value of Cut P equals g(p) · a (largest difference 8.3e-17) and of Cut H equals (1 − p) · F(m, q) (1.5e-16) in all 12 crossing cells, including the side where each is not the minimum. Example, n = 4, p = 0.30: at q = 0.430656 Cut P gives 0.062711 and Cut H 0.072619, effect φ 0.062711; at q = 0.450656 Cut P gives 0.056332 and Cut H 0.047271, effect φ 0.047271.
- **H5 SUPPORTED, 12/12.** In all 6 (n, p) pairs the effect φ equals the Cut P term below the crossing and the Cut H term above it, and the terms differ by more than 1e-4 in the predicted direction.
- **H6 SUPPORTED, 12/12.** The specified effect state is the same on both sides of the crossing: the hub is off when the number of people is even and on when it is odd, with every person on.

Other values: n = 3, p = 0.40, q = 0.45: effect 0.047741, system 0.047268; n = 3, p = 0.02, q = 0.10: effect 0.770664, system 0.469917; n = 6, p = 0.30, q = 0.45: effect 0.017102, system 0.01554; n = 7, p = 0.15, q = 0.40: effect 0.030359, system 0.018693.

Source: [results/results.json](results/results.json).

## Run defect (disclosed)

The first scoring of H6 used a Python expression that gives hub = 1 for even m, so H6 first printed 4/12 with eight "misses" in all the even-m cells (the stored state, hub off, was what the hypothesis said). I fixed the expression and re-scored the stored results without recomputing. No computed number changed.

## Limits

Parity hub at the all-ones state, commit and people noise together, n ≤ 7, p ≤ 0.40, q ≤ 0.45; sizes 6 and 7 have only three cells. The two terms are matched to PyPhi's output, not derived from its definitions. The cut matrices are read in PyPhi's convention.

## Reproduce

```sh
python org_frontier/studies/two_noises_repair/run.py --quick           # CI subset, ~4 s
python org_frontier/studies/two_noises_repair/run.py --write --jobs 4  # full run, ~5 min
python org_frontier/studies/two_noises_repair/run.py --rescore         # re-score stored results
```
