# slope_law_edge — findings

Exact IIT 4.0 whole-system Φ (`new_big_phi.sia`, state 0…0), PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), 2 workers, every PyPhi value cached on disk (cache not committed).
**Disclosure:** the runs used `/workspace/obgs-venv`, where `graphillion` is a one-file stub; system Φ does not use it. Hypotheses committed first (`f225020a`), before any code or PyPhi run for this study.
One correction to `hypotheses.md` was committed afterwards (`769726ba`), still before any study code existed: the sentence on the range of the formula Φ said "between −2.7e-9 and −1.4e-4" and now says "magnitude between 2.7e-9 and 0.2" (the first version was wrong about the larger end; the 54 predicted values in the table did not change).
Outputs: `results/quick_output.txt`, `results/run_output.txt`, `results/results.json`.

**Scores: HA1–HA9 and HB1–HB4 all SUPPORTED (13 of 13).**

## The answer

**Part A. The slope law holds in exact PyPhi at q = 0.499 and 0.4999, and it does not depend on p, to the resolution of the measurement.** In all 24 slope cells the measured ratio R = (½ − η*)/(½ − q) agrees with the 60-digit formula prediction to within 3.5e-4 relative (pre-registered tolerance 1.5e-3), and it approaches K as q → ½:
the largest |R/K − 1| is 3.49% at q = 0.499 (1of4) and 0.36% at q = 0.4999 (1of4); the deviation at q = 0.4999 is 5% to 13% of the deviation at q = 0.499 for the same rule and p (predicted: about 10%).
All 54 predicted onsets are inside their PyPhi brackets, including the six cells at p = q = 0.4999 where Φ is only 2.7e-9 to 8.1e-9 in magnitude, 7 orders above float64 noise but below #1498's 1e-9 threshold; the tolerance there was 1e-12.

**Part B. At the edges the zero-φ cut is the cut that severs only connections that do not exist.** At p = ½ S's column is constant, so no voter → S connection exists; at q = ½ every voter column is constant, so no S → voter connection exists. A cut that severs only such connections changes neither repertoire.
With PyPhi's strong-connectivity short circuit bypassed (as in #1493), Φ = 0 exactly in all 36 evaluations, and the cut PyPhi returns is always the bipartition S | all voters, in the direction that severs only the missing connections (voters → S at p = ½; S → voters at q = ½).
A census of every cut of the 12 systems at η = 0.3 (7010 cuts) shows the rest: every cut that severs at least one existing connection has φ > 0 (smallest 4.4e-3, at q = ½), and every cut that severs none has φ = 0 exactly, both directions. So the minimum is 0 and it is attained exactly on that set (4, 14, 51 cuts for n = 2, 3, 4).

## Precision

- Decimal reference: the 54 predicted onsets (60 digits, printed to 12 decimals) equal `hypotheses.md` for all cells. The float64 root of the same formula is within 1e-12 of the decimal root in all cells (largest difference 6.5e-13).
- Smallest formula |Φ| at η* + g/1000: 2.70e-9. Sign threshold 1e-12. The smallest PyPhi |Φ(hi)| is 2.70e-9 (2of4, p = q = 0.4999); PyPhi's Φ(hi) equals the decimal formula to a relative 3.7e-9 at worst.
- Smallest fraction of a grid step between the prediction and a bisection grid point (depths 12–15): 0.043 (required ≥ 0.02). No bracket needed widening. Largest relative bracket width 9.59e-4 (limit 1e-3), so R is resolved to ±5e-4 relative.
- Consequence for the p-dependence: at q = 0.4999 the predicted p effect on R is below 4e-4, the same size as the resolution. HA6 passes there, but only the q = 0.499 pairs (predicted effects up to 3.7e-3) say more than "no p effect larger than the resolution".

## Slope cells (R = (½ − η*)/(½ − q), bracket midpoint)

| rule | p | q | K | R measured | R predicted | R measured / predicted − 1 | R/K − 1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1of2 | 0.1 | 0.499 | 1 | 0.992440 | 0.992674 | -2.36e-4 | -0.00756 |
| 1of2 | 0.1 | 0.4999 | 1 | 0.999178 | 0.999262 | -8.48e-5 | -0.00082 |
| 1of2 | 0.4999 | 0.499 | 1 | 0.993297 | 0.993047 | 2.52e-4 | -0.00670 |
| 1of2 | 0.4999 | 0.4999 | 1 | 0.999645 | 0.999300 | 3.45e-4 | -0.00036 |
| 1of3 | 0.1 | 0.499 | 3 | 2.950150 | 2.950863 | -2.41e-4 | -0.01662 |
| 1of3 | 0.1 | 0.4999 | 3 | 2.995217 | 2.995003 | 7.12e-5 | -0.00159 |
| 1of3 | 0.4999 | 0.499 | 3 | 2.955461 | 2.955711 | -8.48e-5 | -0.01485 |
| 1of3 | 0.4999 | 0.4999 | 3 | 2.996052 | 2.995507 | 1.82e-4 | -0.00132 |
| 1of4 | 0.1 | 0.499 | 7 | 6.755501 | 6.753174 | 3.45e-4 | -0.03493 |
| 1of4 | 0.1 | 0.4999 | 7 | 6.975009 | 6.974326 | 9.80e-5 | -0.00357 |
| 1of4 | 0.4999 | 0.499 | 7 | 6.778312 | 6.777829 | 7.12e-5 | -0.03167 |
| 1of4 | 0.4999 | 0.4999 | 7 | 6.976916 | 6.976992 | -1.09e-5 | -0.00330 |
| 2of4 | 0.1 | 0.499 | 1 | 0.986953 | 0.986774 | 1.82e-4 | -0.01305 |
| 2of4 | 0.1 | 0.4999 | 1 | 0.998611 | 0.998662 | -5.12e-5 | -0.00139 |
| 2of4 | 0.4999 | 0.499 | 1 | 0.987252 | 0.987155 | 9.80e-5 | -0.01275 |
| 2of4 | 0.4999 | 0.4999 | 1 | 0.999026 | 0.998702 | 3.25e-4 | -0.00097 |
| (2,1,1) q2 | 0.1 | 0.499 | 0.6 | 0.594423 | 0.594429 | -1.09e-5 | -0.00930 |
| (2,1,1) q2 | 0.1 | 0.4999 | 0.6 | 0.599297 | 0.599439 | -2.36e-4 | -0.00117 |
| (2,1,1) q2 | 0.4999 | 0.499 | 0.6 | 0.594472 | 0.594502 | -5.12e-5 | -0.00921 |
| (2,1,1) q2 | 0.4999 | 0.4999 | 0.6 | 0.599597 | 0.599446 | 2.52e-4 | -0.00067 |
| (2,1,1,1) q2 | 0.1 | 0.499 | 1.6 | 1.577362 | 1.576849 | 3.25e-4 | -0.01415 |
| (2,1,1,1) q2 | 0.1 | 0.4999 | 1.6 | 1.597269 | 1.597654 | -2.41e-4 | -0.00171 |
| (2,1,1,1) q2 | 0.4999 | 0.499 | 1.6 | 1.577648 | 1.578020 | -2.36e-4 | -0.01397 |
| (2,1,1,1) q2 | 0.4999 | 0.4999 | 1.6 | 1.597640 | 1.597776 | -8.48e-5 | -0.00147 |

Convergence in q (R/K − 1 at q = 0.499 → 0.4999, same rule and p):

| rule | p | R/K − 1 at q = 0.499 | at q = 0.4999 | ratio |
|---|---:|---:|---:|---:|
| 1of2 | 0.1 | -0.00756 | -0.00082 | 0.109 |
| 1of2 | 0.4999 | -0.00670 | -0.00036 | 0.053 |
| 1of3 | 0.1 | -0.01662 | -0.00159 | 0.096 |
| 1of3 | 0.4999 | -0.01485 | -0.00132 | 0.089 |
| 1of4 | 0.1 | -0.03493 | -0.00357 | 0.102 |
| 1of4 | 0.4999 | -0.03167 | -0.00330 | 0.104 |
| 2of4 | 0.1 | -0.01305 | -0.00139 | 0.106 |
| 2of4 | 0.4999 | -0.01275 | -0.00097 | 0.076 |
| (2,1,1) q2 | 0.1 | -0.00930 | -0.00117 | 0.126 |
| (2,1,1) q2 | 0.4999 | -0.00921 | -0.00067 | 0.073 |
| (2,1,1,1) q2 | 0.1 | -0.01415 | -0.00171 | 0.121 |
| (2,1,1,1) q2 | 0.4999 | -0.01397 | -0.00147 | 0.106 |

p-dependence: R(p = 0.4999) / R(p = 0.10) at the same q:

| rule | q | measured | predicted | difference |
|---|---:|---:|---:|---:|
| 1of2 | 0.499 | 1.000864 | 1.000376 | 4.9e-4 |
| 1of2 | 0.4999 | 1.000467 | 1.000038 | 4.3e-4 |
| 1of3 | 0.499 | 1.001800 | 1.001643 | 1.6e-4 |
| 1of3 | 0.4999 | 1.000279 | 1.000168 | 1.1e-4 |
| 1of4 | 0.499 | 1.003377 | 1.003651 | -2.7e-4 |
| 1of4 | 0.4999 | 1.000273 | 1.000382 | -1.1e-4 |
| 2of4 | 0.499 | 1.000302 | 1.000386 | -8.4e-5 |
| 2of4 | 0.4999 | 1.000416 | 1.000039 | 3.8e-4 |
| (2,1,1) q2 | 0.499 | 1.000083 | 1.000123 | -4.0e-5 |
| (2,1,1) q2 | 0.4999 | 1.000500 | 1.000012 | 4.9e-4 |
| (2,1,1,1) q2 | 0.499 | 1.000181 | 1.000742 | -5.6e-4 |
| (2,1,1,1) q2 | 0.4999 | 1.000233 | 1.000076 | 1.6e-4 |

## Edge systems

Cuts counted from the cut matrices and the connectivity matrix (cm); "in Z" = no 1 of the cut matrix lies on a 1 of the cm. Census at η = 0.3: max |φ| over the cuts in Z, smallest φ outside Z (normalized φ, the smaller of cause and effect). Φ bypassed = `sia` with `connectivity.is_strong` patched to true, at η = 0.1, 0.3, 0.45. With the short circuit on, all 36 evaluations return a null SIA with reason NO_STRONG_CONNECTIVITY.

| rule | edge | cuts | in Z | connections in cm | max \|φ\| in Z | smallest φ outside Z | Φ bypassed | cut returned |
|---|---|---:|---:|---:|---:|---:|---|---|
| 1of2 | p = 0.5, q = 0.2 | 22 | 4 | 2 | 0.0e+0 | 1.595e-1 | 0.0e+0, 0.0e+0, 0.0e+0 | 2 parts: {n0,n1n2} [[0 0 0]  [1 0 0]  [1 0 0]] |
| 1of2 | q = 0.5, p = 0.1 | 22 | 4 | 2 | 0.0e+0 | 4.584e-2 | 0.0e+0, 0.0e+0, 0.0e+0 | 2 parts: {n0,n1n2} [[0 1 1]  [0 0 0]  [0 0 0]] |
| 1of3 | p = 0.5, q = 0.2 | 150 | 14 | 3 | 0.0e+0 | 8.346e-2 | 0.0e+0, 0.0e+0, 0.0e+0 | 2 parts: {n0,n1n2n3} [[0 0 0 0]  [1 0 0 0]  [1 0 0 0]  [1 0 0 0]] |
| 1of3 | q = 0.5, p = 0.1 | 150 | 14 | 3 | 0.0e+0 | 1.586e-2 | 0.0e+0, 0.0e+0, 0.0e+0 | 2 parts: {n0,n1n2n3} [[0 1 1 1]  [0 0 0 0]  [0 0 0 0]  [0 0 0 0]] |
| 1of4 | p = 0.5, q = 0.2 | 1061 | 51 | 4 | 0.0e+0 | 4.221e-2 | 0.0e+0, 0.0e+0, 0.0e+0 | 2 parts: {n0,n1n2n3n4} [[0 0 0 0 0]  [1 0 0 0 0]  [1 0 0 0 0]  [1 0 0 0 0]  [1 0 0 0 0]] |
| 1of4 | q = 0.5, p = 0.1 | 1061 | 51 | 4 | 0.0e+0 | 5.481e-3 | 0.0e+0, 0.0e+0, 0.0e+0 | 2 parts: {n0,n1n2n3n4} [[0 1 1 1 1]  [0 0 0 0 0]  [0 0 0 0 0]  [0 0 0 0 0]  [0 0 0 0 0]] |
| 2of4 | p = 0.5, q = 0.2 | 1061 | 51 | 4 | 0.0e+0 | 4.221e-2 | 0.0e+0, 0.0e+0, 0.0e+0 | 2 parts: {n0,n1n2n3n4} [[0 0 0 0 0]  [1 0 0 0 0]  [1 0 0 0 0]  [1 0 0 0 0]  [1 0 0 0 0]] |
| 2of4 | q = 0.5, p = 0.1 | 1061 | 51 | 4 | 0.0e+0 | 6.753e-3 | 0.0e+0, 0.0e+0, 0.0e+0 | 2 parts: {n0,n1n2n3n4} [[0 1 1 1 1]  [0 0 0 0 0]  [0 0 0 0 0]  [0 0 0 0 0]  [0 0 0 0 0]] |
| (2,1,1) q2 | p = 0.5, q = 0.2 | 150 | 14 | 3 | 0.0e+0 | 8.346e-2 | 0.0e+0, 0.0e+0, 0.0e+0 | 2 parts: {n0,n1n2n3} [[0 0 0 0]  [1 0 0 0]  [1 0 0 0]  [1 0 0 0]] |
| (2,1,1) q2 | q = 0.5, p = 0.1 | 150 | 14 | 3 | 0.0e+0 | 6.233e-3 | 0.0e+0, 0.0e+0, 0.0e+0 | 2 parts: {n0,n1n2n3} [[0 1 1 1]  [0 0 0 0]  [0 0 0 0]  [0 0 0 0]] |
| (2,1,1,1) q2 | p = 0.5, q = 0.2 | 1061 | 51 | 4 | 0.0e+0 | 4.221e-2 | 0.0e+0, 0.0e+0, 0.0e+0 | 2 parts: {n0,n1n2n3n4} [[0 0 0 0 0]  [1 0 0 0 0]  [1 0 0 0 0]  [1 0 0 0 0]  [1 0 0 0 0]] |
| (2,1,1,1) q2 | q = 0.5, p = 0.1 | 1061 | 51 | 4 | 0.0e+0 | 4.438e-3 | 0.0e+0, 0.0e+0, 0.0e+0 | 2 parts: {n0,n1n2n3n4} [[0 1 1 1 1]  [0 0 0 0 0]  [0 0 0 0 0]  [0 0 0 0 0]  [0 0 0 0 0]] |

## Predicted vs bracketed, all 54 cells

The window is pre-registered and scaled with g = ½ − η*; the prediction is inside every bracket. Columns: k, cell kind, predicted η* (decimal reference), PyPhi bracket (lo, hi], R measured and predicted, Φ(lo) / Φ(hi), formula Φ(hi), cause φ(hi).

| rule | k | p | q | kind | predicted η* | PyPhi bracket (lo, hi] | | R measured | R predicted | Φ(lo) / Φ(hi) | formula Φ(hi) | cause φ(hi) |
|---|---:|---:|---:|---|---:|---|---|---:|---:|---|---:|---:|
| 1of2 | 0 | 0 | 0 | control | 0.409062234927 | (0.409058719302, 0.409067117740] | inside |  |  | 1.68e-01 / -1.332e-01 | -1.332e-01 | 1.684e-01 |
| 1of2 | 1 | 0.1 | 0.4 | mid | 0.442827542660 | (0.442826102230, 0.442833353207] | inside | 0.571703 | 0.571725 | 2.70e-02 / -2.422e-02 | -2.422e-02 | 4.332e-02 |
| 1of2 | 2 | 0.1 | 0.49 | mid | 0.490687000030 | (0.490684728847, 0.490689473596] | inside | 0.931290 | 0.931300 | 2.86e-03 / -2.806e-03 | -2.806e-03 | 4.758e-03 |
| 1of2 | 3 | 0.1 | 0.499 | slope | 0.499007326210 | (0.499007234169, 0.499007886123] | inside | 0.992440 | 0.992674 | 2.88e-04 / -2.875e-04 | -2.875e-04 | 4.801e-04 |
| 1of2 | 4 | 0.1 | 0.4999 | slope | 0.499900073754 | (0.499900034329, 0.499900130117] | inside | 0.999178 | 0.999262 | 2.89e-05 / -2.883e-05 | -2.883e-05 | 4.806e-05 |
| 1of2 | 5 | 0.4999 | 0.4 | mid | 0.441984870208 | (0.441981193450, 0.441987223723] | inside | 0.580158 | 0.580151 | 6.13e-06 / -6.376e-06 | -6.376e-06 | 6.131e-06 |
| 1of2 | 6 | 0.4999 | 0.49 | mid | 0.490655749083 | (0.490652030796, 0.490660424016] | inside | 0.934377 | 0.934425 | 7.08e-07 / -7.075e-07 | -7.075e-07 | 7.073e-07 |
| 1of2 | 7 | 0.4999 | 0.499 | slope | 0.499006952995 | (0.499006436990, 0.499006969300] | inside | 0.993297 | 0.993047 | 7.20e-08 / -7.199e-08 | -7.199e-08 | 7.200e-08 |
| 1of2 | 8 | 0.4999 | 0.4999 | slope | 0.499900069953 | (0.499899993657, 0.499900077384] | inside | 0.999645 | 0.999300 | 7.22e-09 / -7.211e-09 | -7.211e-09 | 7.212e-09 |
| 1of3 | 0 | 0 | 0 | control | 0.357989281023 | (0.357982313249, 0.357990784929] | inside |  |  | 2.86e-01 / -1.844e-01 | -1.844e-01 | 2.863e-01 |
| 1of3 | 1 | 0.1 | 0.4 | mid | 0.384353145516 | (0.384351163094, 0.384360782235] | inside | 1.156440 | 1.156469 | 3.22e-02 / -2.549e-02 | -2.549e-02 | 7.179e-02 |
| 1of3 | 2 | 0.1 | 0.49 | mid | 0.474224841466 | (0.474218269201, 0.474226130529] | inside | 2.577780 | 2.577516 | 2.46e-03 / -3.083e-03 | -3.083e-03 | 8.086e-03 |
| 1of3 | 3 | 0.1 | 0.499 | slope | 0.497049137242 | (0.497048624236, 0.497051075266] | inside | 2.950150 | 2.950863 | 2.19e-04 / -3.225e-04 | -3.225e-04 | 8.108e-04 |
| 1of3 | 4 | 0.1 | 0.4999 | slope | 0.499700499682 | (0.499700370958, 0.499700585739] | inside | 2.995217 | 2.995003 | 2.17e-05 / -3.243e-05 | -3.243e-05 | 8.113e-05 |
| 1of3 | 5 | 0.4999 | 0.4 | mid | 0.379913882519 | (0.379908950879, 0.379914102246] | inside | 1.200885 | 1.200861 | 6.31e-06 / -7.069e-06 | -7.069e-06 | 6.313e-06 |
| 1of3 | 6 | 0.4999 | 0.49 | mid | 0.473884426837 | (0.473882551837, 0.473889192462] | inside | 2.611413 | 2.611557 | 7.89e-07 / -7.894e-07 | -7.894e-07 | 7.885e-07 |
| 1of3 | 7 | 0.4999 | 0.499 | slope | 0.497044288673 | (0.497043122521, 0.497045955829] | inside | 2.955461 | 2.955711 | 8.09e-08 / -8.086e-08 | -8.086e-08 | 8.088e-08 |
| 1of3 | 8 | 0.4999 | 0.4999 | slope | 0.499700449277 | (0.499700305488, 0.499700484140] | inside | 2.996052 | 2.995507 | 8.12e-09 / -8.112e-09 | -8.112e-09 | 8.113e-09 |
| 1of4 | 0 | 0 | 0 | control | 0.320830269773 | (0.320826593016, 0.320832623289] | inside |  |  | 3.76e-01 / -1.984e-01 | -1.984e-01 | 3.760e-01 |
| 1of4 | 1 | 0.1 | 0.4 | mid | 0.331071563299 | (0.331063516424, 0.331072598455] | inside | 1.689319 | 1.689284 | 2.68e-02 / -1.920e-02 | -1.920e-02 | 7.193e-02 |
| 1of4 | 2 | 0.1 | 0.49 | mid | 0.448022523170 | (0.448017435279, 0.448022855201] | inside | 5.197985 | 5.197748 | 1.35e-03 / -2.334e-03 | -2.334e-03 | 8.480e-03 |
| 1of4 | 3 | 0.1 | 0.499 | slope | 0.493246826135 | (0.493241670158, 0.493247328362] | inside | 6.755501 | 6.753174 | 1.11e-04 / -2.501e-04 | -2.501e-04 | 8.427e-04 |
| 1of4 | 4 | 0.1 | 0.4999 | slope | 0.499302567437 | (0.499302167317, 0.499302830815] | inside | 6.975009 | 6.974326 | 1.08e-05 / -2.521e-05 | -2.521e-05 | 8.414e-05 |
| 1of4 | 5 | 0.4999 | 0.4 | mid | 0.322394918546 | (0.322388346280, 0.322396207608] | inside | 1.776077 | 1.776051 | 4.47e-06 / -5.546e-06 | -5.546e-06 | 4.468e-06 |
| 1of4 | 6 | 0.4999 | 0.49 | mid | 0.446720203979 | (0.446716688354, 0.446725086792] | inside | 5.327911 | 5.327980 | 6.08e-07 / -6.091e-07 | -6.091e-07 | 6.078e-07 |
| 1of4 | 7 | 0.4999 | 0.499 | slope | 0.493222170931 | (0.493219257855, 0.493224118437] | inside | 6.778312 | 6.777829 | 6.29e-08 / -6.285e-08 | -6.285e-08 | 6.286e-08 |
| 1of4 | 8 | 0.4999 | 0.4999 | slope | 0.499302300807 | (0.499302130658, 0.499302486119] | inside | 6.976916 | 6.976992 | 6.31e-09 / -6.308e-09 | -6.308e-09 | 6.309e-09 |
| 2of4 | 0 | 0 | 0 | control | 0.451808471053 | (0.451803539412, 0.451808690779] | inside |  |  | 5.81e-03 / -1.027e-01 | -1.027e-01 | 2.424e-02 |
| 2of4 | 1 | 0.1 | 0.4 | mid | 0.459566516670 | (0.459564641670, 0.459571282295] | inside | 0.404320 | 0.404335 | 2.48e-03 / -9.042e-03 | -9.042e-03 | 1.158e-02 |
| 2of4 | 2 | 0.1 | 0.49 | mid | 0.491188202575 | (0.491184725951, 0.491193172828] | inside | 0.881105 | 0.881180 | 2.64e-04 / -1.032e-03 | -1.032e-03 | 1.505e-03 |
| 2of4 | 3 | 0.1 | 0.499 | slope | 0.499013226199 | (0.499012752530, 0.499013341042] | inside | 0.986953 | 0.986774 | 2.70e-05 / -1.076e-04 | -1.076e-04 | 1.541e-04 |
| 2of4 | 4 | 0.1 | 0.4999 | slope | 0.499900133785 | (0.499900094046, 0.499900183748] | inside | 0.998611 | 0.998662 | 2.71e-06 / -1.081e-05 | -1.081e-05 | 1.545e-05 |
| 2of4 | 5 | 0.4999 | 0.4 | mid | 0.459192664502 | (0.459187576612, 0.459192996533] | inside | 0.408097 | 0.408073 | 1.91e-06 / -2.377e-06 | -2.377e-06 | 1.915e-06 |
| 2of4 | 6 | 0.4999 | 0.49 | mid | 0.491160473777 | (0.491153724892, 0.491161131163] | inside | 0.884257 | 0.883953 | 2.61e-07 / -2.611e-07 | -2.611e-07 | 2.605e-07 |
| 2of4 | 7 | 0.4999 | 0.499 | slope | 0.499012845239 | (0.499012278905, 0.499013218028] | inside | 0.987252 | 0.987155 | 2.70e-08 / -2.693e-08 | -2.693e-08 | 2.694e-08 |
| 2of4 | 8 | 0.4999 | 0.4999 | slope | 0.499900129844 | (0.499900058561, 0.499900136210] | inside | 0.999026 | 0.998702 | 2.71e-09 / -2.704e-09 | -2.704e-09 | 2.704e-09 |
| (2,1,1) q2 | 0 | 0 | 0 | control | 0.459929629202 | (0.459923056937, 0.459930918265] | inside |  |  | 4.84e-03 / -7.026e-02 | -7.026e-02 | 2.603e-02 |
| (2,1,1) q2 | 1 | 0.1 | 0.4 | mid | 0.470204470220 | (0.470200954595, 0.470209353033] | inside | 0.297948 | 0.297955 | 1.86e-03 / -9.148e-03 | -9.148e-03 | 1.086e-02 |
| (2,1,1) q2 | 2 | 0.1 | 0.49 | mid | 0.494517046344 | (0.494514689799, 0.494518621787] | inside | 0.548334 | 0.548295 | 2.10e-04 / -1.046e-03 | -1.046e-03 | 1.321e-03 |
| (2,1,1) q2 | 3 | 0.1 | 0.499 | slope | 0.499405570581 | (0.499405425616, 0.499405728464] | inside | 0.594423 | 0.594429 | 2.16e-05 / -1.078e-04 | -1.078e-04 | 1.349e-04 |
| (2,1,1) q2 | 4 | 0.1 | 0.4999 | slope | 0.499940056141 | (0.499940050583, 0.499940089952] | inside | 0.599297 | 0.599439 | 2.16e-06 / -1.081e-05 | -1.081e-05 | 1.351e-05 |
| (2,1,1) q2 | 5 | 0.4999 | 0.4 | mid | 0.470089168583 | (0.470081190067, 0.470090882450] | inside | 0.299140 | 0.299108 | 4.15e-07 / -2.356e-06 | -2.356e-06 | 2.104e-06 |
| (2,1,1) q2 | 6 | 0.4999 | 0.49 | mid | 0.494511244675 | (0.494508609974, 0.494511883471] | inside | 0.548975 | 0.548876 | 5.25e-08 / -2.631e-07 | -2.631e-07 | 2.628e-07 |
| (2,1,1) q2 | 7 | 0.4999 | 0.499 | slope | 0.499405497562 | (0.499405260996, 0.499405794992] | inside | 0.594472 | 0.594502 | 5.39e-09 / -2.696e-08 | -2.696e-08 | 2.696e-08 |
| (2,1,1) q2 | 8 | 0.4999 | 0.4999 | slope | 0.499940055393 | (0.499940024245, 0.499940056377] | inside | 0.599597 | 0.599446 | 1.08e-09 / -2.704e-09 | -2.704e-09 | 2.704e-09 |
| (2,1,1,1) q2 | 0 | 0 | 0 | control | 0.426717457545 | (0.426712369655, 0.426717789576] | inside |  |  | 7.64e-03 / -1.332e-01 | -1.332e-01 | 4.209e-02 |
| (2,1,1,1) q2 | 1 | 0.1 | 0.4 | mid | 0.437819481204 | (0.437812513430, 0.437820985110] | inside | 0.621833 | 0.621805 | 2.62e-03 / -1.184e-02 | -1.184e-02 | 1.845e-02 |
| (2,1,1,1) q2 | 2 | 0.1 | 0.49 | mid | 0.486050579657 | (0.486049212170, 0.486055847515] | inside | 1.394747 | 1.394942 | 2.81e-04 / -1.369e-03 | -1.369e-03 | 2.354e-03 |
| (2,1,1,1) q2 | 3 | 0.1 | 0.499 | slope | 0.498423150708 | (0.498422025234, 0.498423251224] | inside | 1.577362 | 1.576849 | 2.88e-05 / -1.434e-04 | -1.434e-04 | 2.399e-04 |
| (2,1,1,1) q2 | 4 | 0.1 | 0.4999 | slope | 0.499840234565 | (0.499840206790, 0.499840339494] | inside | 1.597269 | 1.597654 | 2.89e-06 / -1.441e-05 | -1.441e-05 | 2.402e-05 |
| (2,1,1,1) q2 | 5 | 0.4999 | 0.4 | mid | 0.436767853364 | (0.436766412934, 0.436773663911] | inside | 0.632300 | 0.632321 | 5.28e-07 / -3.169e-06 | -3.169e-06 | 2.553e-06 |
| (2,1,1,1) q2 | 6 | 0.4999 | 0.49 | mid | 0.485967260174 | (0.485963837977, 0.485970987319] | inside | 1.403259 | 1.403274 | 7.02e-08 / -3.480e-07 | -3.480e-07 | 3.472e-07 |
| (2,1,1,1) q2 | 7 | 0.4999 | 0.499 | slope | 0.498421980300 | (0.498421833987, 0.498422870375] | inside | 1.577648 | 1.578020 | 2.16e-08 / -3.590e-08 | -3.590e-08 | 3.591e-08 |
| (2,1,1,1) q2 | 8 | 0.4999 | 0.4999 | slope | 0.499840222425 | (0.499840159386, 0.499840312546] | inside | 1.597640 | 1.597776 | 2.16e-09 / -3.603e-09 | -3.603e-09 | 3.604e-09 |

## Hypotheses

| | statement | result |
|---|---|---|
| HA1 | predicted η* inside the bracket, 54 cells | 54/54 — SUPPORTED |
| HA2 | float64 root within 1e-12 of decimal; alignment ≥ 2% of a grid step at depths 12–15; formula \|Φ\| ≥ 1e-9 | PASS (6.5e-13; 0.043; 2.70e-9) — SUPPORTED |
| HA3 | measured R within 1.5e-3 of predicted, 24 slope cells | 24/24, largest 3.45e-4 — SUPPORTED |
| HA4 | \|R/K − 1\| ≤ 0.04 at q = 0.499, ≤ 0.006 at q = 0.4999 | 24/24 (largest 0.0349 and 0.0036) — SUPPORTED |
| HA5 | deviation at q = 0.4999 ≤ one third of that at q = 0.499 | 12/12 (largest ratio 0.126) — SUPPORTED |
| HA6 | measured R(p = 0.4999)/R(p = 0.10) within 3e-3 of predicted | 12/12 (largest difference 5.6e-4) — SUPPORTED |
| HA7 | effect state 0…0 → 10…0 | 54/54 — SUPPORTED |
| HA8 | Φ < −1e-12, Φ = effect φ, Φ = decimal formula to 1e-6 relative | 54/54 (formula to 3.7e-9 relative) — SUPPORTED |
| HA9 | partition equals the (0, 0) partition; cause φ > 1e-12 | 54/54, 0 cells differ (smallest cause φ 2.7e-9) — SUPPORTED |
| HB1 | cuts / \|Z\| = 22/4, 150/14, 1061/51 | 12/12 systems — SUPPORTED |
| HB2 | short circuit on: null SIA, NO_STRONG_CONNECTIVITY | 36/36 — SUPPORTED |
| HB3 | census at η = 0.3: Z cuts φ = 0, cuts outside Z φ > 1e-9 | 12/12 systems (7010 cuts) — SUPPORTED |
| HB4 | bypassed `sia`: Φ = 0 and the returned cut is in Z | 36/36 — SUPPORTED |

Prediction vs outcome: every prediction held, including the ones marked riskiest in `hypotheses.md` (HA1 and HA8 at p = q = 0.4999, HA3, HB3).
The weakest cut at every cell is the bipartition of S (n0) from all voters, the same as at p = q = 0.

## Limits and disclosures

- State 0…0 only, ≤ 4 voters, six rules. q reaches 0.4999 and p reaches 0.4999, not closer. The slope law is an asymptotic result; the tests are at two finite q values, with the formula's own finite-q deviation from K (up to 3.5%) predicted and observed.
- HB3 is stated in `hypotheses.md` as "both repertoires unchanged to 1e-12" for cuts in Z. The code checks the cause φ and effect φ of every cut in Z (all exactly 0.0), which is the same thing for this purpose (φ is a distance between the intact and cut repertoires) but is not a direct comparison of repertoire arrays.
  The cause-side claim for cuts outside Z, which `hypotheses.md` said was argued and not proved, is covered by the census: the φ it reports is the smaller of the cause and effect φ, so both are positive for every such cut at η = 0.3. This is a test at one η, not a proof for all η.
- The edge evaluations sit at one other-noise value each (q = 0.20 for p = ½; p = 0.10 for q = ½).
- The p-dependence test at q = 0.4999 is limited by the bracket resolution (see Precision).
- The decimal root scan (60 digits, 190 bisection steps) uses a grid of 1e-3 steps plus ½ − 10^−j/2 for j = 4…11; the pre-registered tables came from the same scan.

Reproduce: `python -m org_frontier.studies.slope_law_edge.study --quick` (formula and precision checks, four PyPhi brackets, Part B on 1of2, seconds);
`--compute --jobs 2` for all 54 cells and 12 edge systems (about 15 minutes on a busy box; cached).
