# Noise on a parity hub's people hurts least and noise in its reading hurts most; the people-side formula needed a repair that then predicted 20 of 20 new cells

The pre-registered formulas for the conjunctive hub with people noise (41 of 41 cells) and the parity hub with reading noise (31 of 31), and the ordering of the three noise places (12 of 12), held; the first people-side parity formula failed in 11 of 32 cells. A one-line repair, fitted after seeing those misses, then predicted all 20 new cells, all eight branch cells on the correct side of their crossing, and the next three pre-registered ratios. Nine of the thirteen hypotheses were supported in full; H3, H4 and H8 were refuted as written.

Hypotheses were committed (`4f2ab137`) before any run; the follow-up hypotheses (`421f9424`) were committed after seeing the first run's misses and before any follow-up cell was computed. Exact IIT 4.0 φ, PyPhi pin `b78d0e342`, whole system at the all-ones state. A hub of n nodes is the hub plus m = n − 1 people; "commit" noise flips the hub's output (as in `hub_noise_laws`), "people" noise flips each person's copy of the hub, "reading" noise makes the hub misread each person.

## Formulas (g(x) = (1 − x)(1 + log2(1 − x)); a = (1 − x)^m; F(m, x) = m · a · (1 + log2(1 − x)))

- Parity hub, reading noise r: p_eff = (1 − (1 − 2r)^m)/2; effect φ = g(p_eff); cause φ = system φ = 2^(2−n) · g(p_eff). (Derived: the table equals the commit-noise table with p = p_eff.)
- Conjunctive hub, people noise q: effect φ = system φ = F(m, q); cause φ = [a/(a + q^m)] · m · (1 + log2(1 − q)). (From `noise_formula` with n = m.)
- Parity hub, people noise q (the repair, fitted after seeing the first run): effect φ = min(a, F(m, q)); cause φ = system φ = 2^(2−n) · min(a, F(m, q)) / (a + q^m). The two expressions cross at q* = 1 − 2^(1/m − 1): 0.292893, 0.370039, 0.405396, 0.425651 for m = 2, 3, 4, 5.

## Scores (grid: rates 0.01, 0.05, 0.10, 0.20, 0.30, 0.45; n = 2..6, plus n = 7 at a few rates)

- **H1 SUPPORTED, 31/31.** The table built by averaging over misread patterns equals the commit-noise table at p_eff; largest difference 5.6e-16.
- **H2 SUPPORTED, 31/31.** Parity reading-noise effect, cause and system φ equal the formula (n = 2..6 on the grid and n = 7 at 0.05).
- **H3 REFUTED, 21/32.** Parity people-noise effect φ equals (1 − q)^m in 21 cells. The 11 misses: n = 2 at all six rates; n = 3 at 0.30 and 0.45; n = 4, 5, 6 at 0.45.
- **H4 REFUTED, 21/32.** Same 11 cells for the cause-φ formula 2^(2−n) · a/(a + q^m).
- **H5 SUPPORTED, 41/41.** Conjunctive people-noise effect, cause and system φ equal formula C (includes the ten sign-check cells added after the first run).
- **H6 SUPPORTED, 12/12.** Conjunctive system φ is the same under reading noise and people noise for rates 0.05, 0.10, 0.20 and n = 3..6 (for n = 4: 2.381786, 1.854569, 1.041518).
- **H7 SUPPORTED, 12/12.** For parity, system φ is largest with people noise, middle with commit noise, smallest with reading noise, at the same rate. n = 4: at 0.05 the values are 0.249964, 0.219925, 0.170725; at 0.10: 0.249658, 0.190799, 0.112731; at 0.20: 0.246154, 0.135614, 0.042886.
- **H8 REFUTED, 16/26.** The predicted ratio window (0.5 to 0.61) and formula ratio failed in ten pairs: n = 2 → 3 at all six rates, n = 3 → 4 at 0.30 and 0.45, n = 4 → 5 and 5 → 6 at 0.45.
- **H9 SUPPORTED, 7/7.** One more person raises conjunctive system φ under people noise exactly below 1/n: n = 2 → 3 up at 0.45 (+0.007563); 3 → 4 up at 0.30 (+0.023786), down at 0.36 (−0.011670); 4 → 5 up at 0.24 (+0.010607), down at 0.26 (−0.009168); 5 → 6 up at 0.19 (+0.014980), down at 0.21 (−0.012852).
- **H10 SUPPORTED, 20/20.** The repair holds for effect, cause and system φ in all 20 new cells.
- **H11 SUPPORTED, 8/8.** At q* − 0.01 the effect φ equals a, at q* + 0.01 it equals F(m, q) (for n = 3: 0.514242 at 0.282893 and 0.465987 at 0.302893; for n = 6: 0.068134 at 0.415651 and 0.049992 at 0.435651).
- **H12 SUPPORTED, 3/3.** The first person added to the pair lowers parity φ at q = 0.23 (0.479656 → 0.459043) and raises it at 0.26 (0.418542 → 0.445059) and 0.40 (0.157821 → 0.182101). The predicted crossing is 0.242792.
- **H13 SUPPORTED, 3/3.** φ(4)/φ(3) = 0.838824 at 0.373, φ(5)/φ(4) = 0.722016 at 0.409, φ(6)/φ(5) = 0.664958 at 0.429, each to 1e-6.

Source: [results/results.json](results/results.json); the first run, before the follow-up cells, is kept in [results/results_first_run.json](results/results_first_run.json).

## Found after the scoring (post-hoc, not pre-registered)

**P1: the repair fits the 32 cells that suggested it (32/32).** This is a fit, not a test; the test is H10 to H13 on 20 new cells.

**P2: a hub with one person gives g(x) in every placement.** In all 21 n = 2 cells (parity people, parity reading, conjunctive people; effect, cause and system φ) the value equals g(x) = (1 − x)(1 + log2(1 − x)) to 1.1e-16. So g is the φ of a single person and hub copying each other under noise, in these three placements. Commit noise at n = 2 was not run here.

**P3: a first person can raise parity φ.** At q = 0.30 going from two to three nodes multiplies parity φ by 1.206897, at 0.45 by 1.089109. For n ≥ 3 no ratio above 1 was found on the grid; the repair gives maxima of 0.838824 (3 → 4), 0.722016 (4 → 5), 0.664958 (5 → 6), 0.631192 (6 → 7), found by a grid scan of the formula, only the first three of which were pre-registered and tested.

**Grid omission.** The first `run.py` left out the cells H9 needed for its sign checks, so H9 showed 2/2; they were added and the grid rerun. Every other result was unchanged.

## Limits

Binary conjunctive and parity hubs at the all-ones state, n ≤ 7, independent noise. The parity people-side formula is a repair fitted after seeing 32 cells and tested on 20; it is matched to PyPhi's output, not derived from its definitions. Reading noise for the conjunctive hub was taken from `noise_formula` and compared only at rates up to 0.20 (H6).

## Reproduce

```sh
python org_frontier/studies/hub_placements/run.py --quick            # CI subset, ~2 s
python org_frontier/studies/hub_placements/run.py --write --jobs 4   # full run, ~5 min
python org_frontier/studies/hub_placements/run.py --rescore          # re-score stored results
```
