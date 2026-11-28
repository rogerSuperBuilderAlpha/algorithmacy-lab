# On the "all yes" hub the cause side is the smaller of two cut values too, each equal to the effect-side value divided by one shared factor D, and the fitted formula held on 54 new cells

All six pre-registered hypotheses were supported. With commit noise p and people noise q, m = n − 1, a = (1 − q)^m, h0 = 2^(−m)(1 − 2p) + p, V_P = (1 − p) a log2((1 − p)/h0), V_H = (1 − p) a log2(a 2^m) and D = 2^m · h0 · (a + q^m): cause φ = min(V_P/D, V_H/D), effect φ = min(V_P, V_H), system φ = min(cause φ, effect φ).

**Provenance of the formula (a fit, not a derivation).** The Cut P form V_P/D came from a hand Bayes calculation compared with a PyPhi probe afterwards. The Cut H form V_H/D is a fit: my first hand derivation failed against the probe. The fit was checked against the 57 stored cause values of `two_noises_conjunctive` (57 of 57, but they were in view when it was shaped, so that is not evidence). The six hypotheses below were tested on 54 cells, none of which was used to build the formula. Hypotheses and every predicted number were committed (`21d5c892`) before those cells ran. Details in [hypotheses.md](hypotheses.md).

Exact IIT 4.0 φ, PyPhi pin `b78d0e342`, conjunctive hub at the all-ones state.

## Scores

- **H1 SUPPORTED, 54/54.** Cause φ equals the formula on n = 3, 4, 5 (grid), n = 6 (six cells) and the 12 crossing cells; largest difference 1.0e-15. Cut P is the smaller cause value in 31 cells and Cut H in 23.
- **H2 SUPPORTED, 12/12.** In the crossing cells the cause side and the effect side both choose Cut P at q* − 0.01 and Cut H at q* + 0.01 (q* = 0.191392, 0.292893 for n = 3; 0.235187, 0.330567 for n = 4; 0.276374, 0.361057 for n = 5). The cause side switches at the same q* as the effect side.
- **H3 SUPPORTED, 24/24.** The separately evaluated cause values of Cut P and Cut H equal V_P/D and V_H/D (largest differences 7.8e-16 and 5.6e-16). Example n = 4, p = 0.25: at q = 0.320567 the cause values are 0.342896 (Cut P) and 0.360318 (Cut H), cause φ 0.342896; at q = 0.340567 they are 0.333034 and 0.315858, cause φ 0.315858.
- **H4 SUPPORTED, 54/54.** System φ equals min(cause φ, effect φ), and it is below effect φ in exactly the 20 cells where D > 1.
- **H5 SUPPORTED, 54/54.** The effect formula from `two_noises_conjunctive` holds on the new cells (largest difference 4.7e-15).
- **H6 SUPPORTED, 54/54.** The specified cause and effect states are all-ones in every cell.

Other values: n = 5, p = 0.25, q = 0.01: D = 4.322682, cause 0.235840, effect 1.019460, system 0.235840. n = 4, p = 0.15, q = 0.01: D = 1.843570, cause 0.822949, effect 1.517164. n = 3, p = 0.03, q = 0.35: D = 0.577700, cause 0.537038, effect 0.310247, system 0.310247. n = 6, p = 0.10, q = 0.30: cause 0.538322, effect 0.367136.

Source: [results/results.json](results/results.json).

## Run notes

The two `--quick` cells ((4, 0.15, 0.01) and (3, 0.03, 0.35)) were run once after the hypotheses were pushed and before the full run; both are in the grid, both matched.

## Limits

Conjunctive hub only, all-ones state, n ≤ 6, p ≤ 0.25, q ≤ 0.371. The formula is a fit that survived a prospective test; it is not derived from PyPhi's definitions, and I do not have a derivation of why the Cut H cause value has the same factor D as Cut P.

## Reproduce

```sh
python org_frontier/studies/conjunctive_cause_law/run.py --quick           # CI subset, ~2 s
python org_frontier/studies/conjunctive_cause_law/run.py --write --jobs 4  # full run, ~1 min
python org_frontier/studies/conjunctive_cause_law/run.py --rescore         # re-score stored results
```
