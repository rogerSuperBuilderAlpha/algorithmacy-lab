# three_noise_onset — findings

Exact IIT 4.0 whole-system Φ (`new_big_phi.sia`, state 0…0), PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), 2 workers, every PyPhi value cached on disk (cache not committed).
**Disclosure:** the runs used `/workspace/obgs-venv`, where `graphillion` is a one-file stub; system Φ does not use it. Hypotheses committed first (`e2df58ed`), before any code or PyPhi run for this study;
they were not amended. Outputs: `results/quick_output.txt`, `results/run_output.txt`, `results/results.json`.

**Scores: H1–H11 all SUPPORTED (11 of 11).**

## The answer

**p and q compose through the two published equations, with no extra term: the combined onset η\*(p, q) uses #1484's P1 and F and #1488's c(q, n) together. Their shifts do not add, though.**
p acts on the hub's next-state probability (P1, F) and q on the voters' pattern (c and the factor (1 − q)^n); the nodes' next values are independent given the current state, so the two never share a factor.
But c sits inside the same bracket as P1 and F, so the onset equation couples them.

- p1(η) = Σₓ t(x)·η^|x|·(1 − η)^(n − |x|),  f = Σₓ t(x)/2ⁿ,  P1 = p1(1 − p) + (1 − p1)p,  F = f(1 − p) + (1 − f)p,  c(q, n) = log2(2 / (1 + (q/(1 − q))^n)),
- ii(1) = (1 − q)^n·P1·[log2(P1/F) + c],  ii(0) = (1 − q)^n·(1 − P1)·[log2((1 − P1)/(1 − F)) + c],
- **onset η\*(p, q) solves P1·[log2(P1/F) + c] = (1 − P1)·[log2((1 − P1)/(1 − F)) + c]**; just above it Φ = (1 − q)^n·P1·log2(P1/F), effect side, same cut as at p = q = 0.

All 63 sign changes fall inside a PyPhi bracket (width ≤ 9.7e-6, no widening needed) around the formula's prediction: 24 grid cells, 6 controls, 24 single-noise cells, 6 cancelling cells and 3 non-cancelling cells.
Φ above the onset equals the formula to within 4.4e-16 in all 63 cells and equals the effect φ exactly; the cut is the S-against-all-voters bipartition at every cell, the effect state is 0…0 → 10…0, and the cause φ is positive (smallest +0.00136, 2of4 at p = 0.45, q = 0.30).

**Cancelling combinations exist, and the formula finds them.** Where hub output noise (earlier) offsets voter-copy noise (later), η\*(p\*, q) = η\*(0, 0):
p\*(0.10) = 0.081679 (1of2), 0.001845 (1of3), 0.043456 ((2,1,1) q2); p\*(0.30) = 0.195511 (1of3), 0.019387 (1of4), 0.366054 ((2,1,1,1) q2). In all six cases the PyPhi bracket at (p\*, q) contains η\*(0, 0).
Where there is none (1of2, 2of4, (2,1,1) q2 at q = 0.30), the onset at p = 0.45 is still later than at (0, 0): +1.13e-2, +6.1e-4, +2.4e-3 predicted; the brackets lie entirely above the (0, 0) brackets.

## Predicted vs bracketed, all cells

Window rule (as pre-registered): offsets vary by cell (u = (7·rule index + 5·cell index) mod 11); the study checks the prediction is at least 1e-7 from every depth-12 bisection grid point of its window (PASS), so no midpoint sits on a prediction.
Φ(lo) / Φ(hi): exact PyPhi Φ at the bracket ends. "formula Φ(hi)" is (1 − q)^n·P1·log2(P1/F) at the bracket's upper end.

| rule | p | q | kind | predicted η\* | PyPhi bracket (lo, hi] | | Φ(lo) / Φ(hi) | formula Φ(hi) | cause φ(hi) |
|---|---:|---:|---|---:|---|---|---|---:|---:|
| 1of2 | 0 | 0 | control | 0.409062235 | (0.409058719, 0.409067118] | inside | 0.168381 / -0.133205 | -0.133205 | 0.168361 |
| 1of2 | 0.05 | 0.1 | grid | 0.409374596 | (0.409373155, 0.409380406] | inside | 0.119199 / -0.097289 | -0.097289 | 0.132137 |
| 1of2 | 0.05 | 0.3 | grid | 0.422053866 | (0.422048935, 0.422054086] | inside | 0.060217 / -0.050567 | -0.050567 | 0.094377 |
| 1of2 | 0.1 | 0.1 | grid | 0.408896968 | (0.408895093, 0.408901733] | inside | 0.104284 / -0.087433 | -0.087433 | 0.105970 |
| 1of2 | 0.1 | 0.3 | grid | 0.421651368 | (0.421643389, 0.421653082] | inside | 0.052805 / -0.045395 | -0.045395 | 0.075859 |
| 1of2 | 0.05 | 0 | p only | 0.408487207 | (0.408483530, 0.408489561] | inside | 0.135372 / -0.121298 | -0.121298 | 0.135361 |
| 1of2 | 0.1 | 0 | p only | 0.408004795 | (0.407996748, 0.408005830] | inside | 0.108552 / -0.109017 | -0.109017 | 0.108539 |
| 1of2 | 0 | 0.1 | q only | 0.409944031 | (0.409938943, 0.409944363] | inside | 0.134769 / -0.106857 | -0.106857 | 0.164341 |
| 1of2 | 0 | 0.3 | q only | 0.422535285 | (0.422528317, 0.422536789] | inside | 0.067917 / -0.055590 | -0.055590 | 0.117083 |
| 1of2 | 0.081679 | 0.1 | cancel | 0.409062231 | (0.409060249, 0.409069868] | inside | 0.109681 / -0.091074 | -0.091074 | 0.114961 |
| 1of2 | 0.45 | 0.3 | no cancel | 0.420351034 | (0.420344462, 0.420352323] | inside | 0.005566 / -0.006029 | -0.006029 | 0.005566 |
| 1of3 | 0 | 0 | control | 0.357989281 | (0.357982313, 0.357990785] | inside | 0.286345 / -0.184429 | -0.184429 | 0.286319 |
| 1of3 | 0.05 | 0.1 | grid | 0.355091831 | (0.355089848, 0.355099467] | inside | 0.178988 / -0.124546 | -0.124546 | 0.188588 |
| 1of3 | 0.05 | 0.3 | grid | 0.362770895 | (0.362764322, 0.362772184] | inside | 0.077602 / -0.055066 | -0.055066 | 0.161322 |
| 1of3 | 0.1 | 0.1 | grid | 0.352892008 | (0.352888493, 0.352896891] | inside | 0.131186 / -0.113381 | -0.113381 | 0.131175 |
| 1of3 | 0.1 | 0.3 | grid | 0.360669736 | (0.360668296, 0.360675547] | inside | 0.066560 / -0.050106 | -0.050106 | 0.112424 |
| 1of3 | 0.05 | 0 | p only | 0.354957954 | (0.354953022, 0.354958173] | inside | 0.189136 / -0.171036 | -0.171036 | 0.189126 |
| 1of3 | 0.1 | 0 | p only | 0.352756530 | (0.352754655, 0.352761295] | inside | 0.131543 / -0.155695 | -0.155695 | 0.131535 |
| 1of3 | 0 | 0.1 | q only | 0.358121110 | (0.358113132, 0.358122824] | inside | 0.208448 / -0.134307 | -0.134307 | 0.285515 |
| 1of3 | 0 | 0.3 | q only | 0.365673603 | (0.365669926, 0.365675956] | inside | 0.090166 / -0.059391 | -0.059391 | 0.243675 |
| 1of3 | 0.001845 | 0.1 | cancel | 0.357989294 | (0.357981247, 0.357990329] | inside | 0.207274 / -0.133981 | -0.133981 | 0.280801 |
| 1of3 | 0.195511 | 0.3 | cancel | 0.357989283 | (0.357984195, 0.357989615] | inside | 0.048066 / -0.039518 | -0.039518 | 0.059778 |
| 1of4 | 0 | 0 | control | 0.320830270 | (0.320826593, 0.320832623] | inside | 0.376062 / -0.198407 | -0.198407 | 0.376038 |
| 1of4 | 0.05 | 0.1 | grid | 0.313186050 | (0.313178003, 0.313187085] | inside | 0.181939 / -0.124689 | -0.124689 | 0.181922 |
| 1of4 | 0.05 | 0.3 | grid | 0.316753749 | (0.316748661, 0.316754081] | inside | 0.071628 / -0.044447 | -0.044447 | 0.169748 |
| 1of4 | 0.1 | 0.1 | grid | 0.308643635 | (0.308636668, 0.308645139] | inside | 0.107755 / -0.115300 | -0.115300 | 0.107746 |
| 1of4 | 0.1 | 0.3 | grid | 0.312261805 | (0.312259823, 0.312269442] | inside | 0.059959 / -0.041097 | -0.041097 | 0.100647 |
| 1of4 | 0.05 | 0 | p only | 0.313170004 | (0.313163432, 0.313171293] | inside | 0.181994 / -0.190068 | -0.190068 | 0.181979 |
| 1of4 | 0.1 | 0 | p only | 0.308627374 | (0.308623858, 0.308632256] | inside | 0.107784 / -0.175752 | -0.175752 | 0.107776 |
| 1of4 | 0 | 0.1 | q only | 0.320846019 | (0.320844578, 0.320851829] | inside | 0.246687 / -0.130156 | -0.130156 | 0.375903 |
| 1of4 | 0 | 0.3 | q only | 0.324343810 | (0.324338878, 0.324344029] | inside | 0.086942 / -0.046385 | -0.046385 | 0.350270 |
| 1of4 | 0.019387 | 0.3 | cancel | 0.320830275 | (0.320828400, 0.320835041] | inside | 0.080349 / -0.045884 | -0.045884 | 0.254600 |
| 2of4 | 0 | 0 | control | 0.451808471 | (0.451803539, 0.451808691] | inside | 0.005813 / -0.102750 | -0.102750 | 0.024237 |
| 2of4 | 0.05 | 0.1 | grid | 0.451660836 | (0.451658961, 0.451665602] | inside | 0.004935 / -0.061134 | -0.061134 | 0.020349 |
| 2of4 | 0.05 | 0.3 | grid | 0.452994564 | (0.452986585, 0.452996277] | inside | 0.004632 / -0.021768 | -0.021768 | 0.019080 |
| 2of4 | 0.1 | 0.1 | grid | 0.451527804 | (0.451524127, 0.451530158] | inside | 0.004151 / -0.054760 | -0.054760 | 0.016945 |
| 2of4 | 0.1 | 0.3 | grid | 0.452865583 | (0.452857536, 0.452866618] | inside | 0.003896 / -0.019495 | -0.019495 | 0.015892 |
| 2of4 | 0.05 | 0 | p only | 0.451654807 | (0.451649719, 0.451655139] | inside | 0.004936 / -0.093198 | -0.093198 | 0.020357 |
| 2of4 | 0.1 | 0 | p only | 0.451521757 | (0.451514789, 0.451523261] | inside | 0.004152 / -0.083475 | -0.083475 | 0.016950 |
| 2of4 | 0 | 0.1 | q only | 0.451814480 | (0.451812497, 0.451822117] | inside | 0.005811 / -0.067396 | -0.067396 | 0.024226 |
| 2of4 | 0 | 0.3 | q only | 0.453143571 | (0.453136999, 0.453144860] | inside | 0.005454 / -0.024003 | -0.024003 | 0.022710 |
| 2of4 | 0.45 | 0.3 | no cancel | 0.452419925 | (0.452416409, 0.452424808] | inside | 0.001361 / -0.002563 | -0.002563 | 0.001361 |
| (2,1,1) q2 | 0 | 0 | control | 0.459929629 | (0.459923057, 0.459930918] | inside | 0.004844 / -0.070259 | -0.070259 | 0.026028 |
| (2,1,1) q2 | 0.05 | 0.1 | grid | 0.459923086 | (0.459919570, 0.459927969] | inside | 0.004208 / -0.046269 | -0.046269 | 0.022468 |
| (2,1,1) q2 | 0.05 | 0.3 | grid | 0.462552727 | (0.462551287, 0.462558538] | inside | 0.003650 / -0.020378 | -0.020378 | 0.019404 |
| (2,1,1) q2 | 0.1 | 0.1 | grid | 0.459876549 | (0.459871617, 0.459876768] | inside | 0.003623 / -0.041335 | -0.041335 | 0.019234 |
| (2,1,1) q2 | 0.1 | 0.3 | grid | 0.462509742 | (0.462507867, 0.462514508] | inside | 0.003143 / -0.018198 | -0.018198 | 0.016616 |
| (2,1,1) q2 | 0.05 | 0 | p only | 0.459876832 | (0.459868853, 0.459878546] | inside | 0.004219 / -0.063545 | -0.063545 | 0.022529 |
| (2,1,1) q2 | 0.1 | 0 | p only | 0.459830235 | (0.459826558, 0.459832588] | inside | 0.003632 / -0.056761 | -0.056761 | 0.019283 |
| (2,1,1) q2 | 0 | 0.1 | q only | 0.459975815 | (0.459967768, 0.459976850] | inside | 0.004832 / -0.051162 | -0.051162 | 0.025960 |
| (2,1,1) q2 | 0 | 0.3 | q only | 0.462601447 | (0.462596359, 0.462601779] | inside | 0.004192 / -0.022540 | -0.022540 | 0.022411 |
| (2,1,1) q2 | 0.043456 | 0.1 | cancel | 0.459929629 | (0.459922662, 0.459931133] | inside | 0.004288 / -0.046915 | -0.046915 | 0.022912 |
| (2,1,1) q2 | 0.45 | 0.3 | no cancel | 0.462355226 | (0.462353244, 0.462362863] | inside | 0.000321 / -0.002349 | -0.002349 | 0.001644 |
| (2,1,1,1) q2 | 0 | 0 | control | 0.426717458 | (0.426712370, 0.426717790] | inside | 0.007641 / -0.133212 | -0.133212 | 0.042093 |
| (2,1,1,1) q2 | 0.05 | 0.1 | grid | 0.426257818 | (0.426250851, 0.426259322] | inside | 0.006268 / -0.079574 | -0.079574 | 0.033830 |
| (2,1,1,1) q2 | 0.05 | 0.3 | grid | 0.428230265 | (0.428228282, 0.428237901] | inside | 0.005885 / -0.028343 | -0.028343 | 0.031684 |
| (2,1,1,1) q2 | 0.1 | 0.1 | grid | 0.425864714 | (0.425858142, 0.425866003] | inside | 0.005117 / -0.071517 | -0.071517 | 0.027126 |
| (2,1,1,1) q2 | 0.1 | 0.3 | grid | 0.427848237 | (0.427844721, 0.427853120] | inside | 0.004805 / -0.025469 | -0.025469 | 0.025418 |
| (2,1,1,1) q2 | 0.05 | 0 | p only | 0.426248906 | (0.426247466, 0.426254717] | inside | 0.006269 / -0.121291 | -0.121291 | 0.033838 |
| (2,1,1,1) q2 | 0.1 | 0 | p only | 0.425855753 | (0.425850821, 0.425855973] | inside | 0.005119 / -0.109018 | -0.109018 | 0.027135 |
| (2,1,1,1) q2 | 0 | 0.1 | q only | 0.426726313 | (0.426724438, 0.426731078] | inside | 0.007639 / -0.087385 | -0.087385 | 0.042077 |
| (2,1,1,1) q2 | 0 | 0.3 | q only | 0.428685806 | (0.428677827, 0.428687520] | inside | 0.007121 / -0.031134 | -0.031134 | 0.039395 |
| (2,1,1,1) q2 | 0.366054 | 0.3 | cancel | 0.426717458 | (0.426713782, 0.426719812] | inside | 0.001116 / -0.008986 | -0.008986 | 0.005514 |

## Joint shift vs the additive null (grid)

Shift = bracket midpoint minus the (0, 0) bracket midpoint. "Joint" is the formula's shift; "additive" is [η\*(p, 0) − η\*(0, 0)] + [η\*(0, q) − η\*(0, 0)] from the formula. "Additive inside" says whether the additive prediction falls in the cell's bracket.

| rule | p | q | measured shift | joint shift (formula) | additive shift | additive inside bracket? |
|---|---:|---:|---:|---:|---:|---|
| 1of2 | 0.05 | 0.1 | +3.139e-04 | +3.124e-04 | +3.068e-04 | no |
| 1of2 | 0.05 | 0.3 | +1.299e-02 | +1.299e-02 | +1.290e-02 | no |
| 1of2 | 0.1 | 0.1 | -1.645e-04 | -1.653e-04 | -1.756e-04 | no |
| 1of2 | 0.1 | 0.3 | +1.259e-02 | +1.259e-02 | +1.242e-02 | no |
| 1of3 | 0.05 | 0.1 | -2.892e-03 | -2.897e-03 | -2.899e-03 | no |
| 1of3 | 0.05 | 0.3 | +4.782e-03 | +4.782e-03 | +4.653e-03 | no |
| 1of3 | 0.1 | 0.1 | -5.094e-03 | -5.097e-03 | -5.101e-03 | no |
| 1of3 | 0.1 | 0.3 | +2.685e-03 | +2.680e-03 | +2.452e-03 | no |
| 1of4 | 0.05 | 0.1 | -7.647e-03 | -7.644e-03 | -7.645e-03 | yes |
| 1of4 | 0.05 | 0.3 | -4.078e-03 | -4.077e-03 | -4.147e-03 | no |
| 1of4 | 0.1 | 0.1 | -1.219e-02 | -1.219e-02 | -1.219e-02 | yes |
| 1of4 | 0.1 | 0.3 | -8.565e-03 | -8.568e-03 | -8.689e-03 | no |
| 2of4 | 0.05 | 0.1 | -1.438e-04 | -1.476e-04 | -1.477e-04 | yes |
| 2of4 | 0.05 | 0.3 | +1.185e-03 | +1.186e-03 | +1.181e-03 | yes |
| 2of4 | 0.1 | 0.1 | -2.790e-04 | -2.807e-04 | -2.807e-04 | yes |
| 2of4 | 0.1 | 0.3 | +1.056e-03 | +1.057e-03 | +1.048e-03 | no |
| (2,1,1) q2 | 0.05 | 0.1 | -3.218e-06 | -6.543e-06 | -6.611e-06 | yes |
| (2,1,1) q2 | 0.05 | 0.3 | +2.628e-03 | +2.623e-03 | +2.619e-03 | no |
| (2,1,1) q2 | 0.1 | 0.1 | -5.279e-05 | -5.308e-05 | -5.321e-05 | yes |
| (2,1,1) q2 | 0.1 | 0.3 | +2.584e-03 | +2.580e-03 | +2.572e-03 | no |
| (2,1,1,1) q2 | 0.05 | 0.1 | -4.600e-04 | -4.596e-04 | -4.597e-04 | yes |
| (2,1,1,1) q2 | 0.05 | 0.3 | +1.518e-03 | +1.513e-03 | +1.500e-03 | no |
| (2,1,1,1) q2 | 0.1 | 0.1 | -8.530e-04 | -8.527e-04 | -8.528e-04 | yes |
| (2,1,1,1) q2 | 0.1 | 0.3 | +1.134e-03 | +1.131e-03 | +1.107e-03 | no |

The additive null is wrong, not just imprecise, in the 7 cells where it differs from the joint formula by 2e-5 or more (1of2, 1of3, 1of4 at q = 0.30, both p, and (2,1,1,1) q2 at p = 0.10, q = 0.30): the additive prediction lies outside the bracket in all 7 (the largest gap, 2.3e-4, is 1of3 at p = 0.10, q = 0.30). In every grid cell the joint shift is later than the additive one. Measured and joint shifts agree within 5.6e-6 in all 24 grid cells; bracket width, not the formula, limits resolution.
Caveat: because the window offsets vary by cell, measured shifts are not equal to the formula's shifts by construction; shifts below about 1e-5 are not resolved ((2,1,1) q2 at p = 0.05, q = 0.10 measures −3.2e-6 against −6.5e-6 predicted).

## Hypotheses

| | statement | result |
|---|---|---|
| H1 | predicted η\*(p, q) inside the bracket, 24 grid cells | 24/24 — SUPPORTED |
| H2 | controls (0, 0) inside (6); p = q = 0 tpm equals `input_tpm`; hub column independent of q and voter columns independent of p | 6/6, both tpm checks PASS — SUPPORTED |
| H3 | additive null outside the bracket where it differs from the joint formula by ≥ 2e-5 | 7/7 — SUPPORTED |
| H4 | the 23 grid cells with |joint shift| ≥ 2e-5 have their bracket entirely on the predicted side of the (0, 0) bracket | 23/23 — SUPPORTED |
| H5 | p-only and q-only cells inside (24) | 24/24 — SUPPORTED |
| H6 | at the 6 cancelling p\*(q) cells, the bracket contains η\*(0, 0) | 6/6 — SUPPORTED |
| H7 | at the 3 (0.45, 0.30) cells: inside, bracket entirely above the (0, 0) bracket | 3/3 — SUPPORTED |
| H8 | effect state 0…0 at the lower end and 10…0 at the upper end, 63 cells | 63/63 — SUPPORTED |
| H9 | at the upper end Φ < −1e-9, Φ = effect φ, Φ = (1 − q)^n·P1·log2(P1/F) within 1e-6, 63 cells | 63/63 — SUPPORTED (largest difference between Φ and the formula 4.4e-16; Φ equals the effect φ exactly) |
| H10 | partition at the upper end equals the (0, 0) partition string of the same rule, 63 cells | 63/63 — SUPPORTED |
| H11 | cause φ at the upper end > 1e-9, 63 cells | 63/63 — SUPPORTED (smallest +0.001361, 2of4 at p = 0.45, q = 0.30) |

Prediction vs outcome: all predictions held, including the riskiest (H8–H11 at p* = 0.366 and p = 0.45, and H3/H4). The cuts, one per rule size, are the bipartition of S (n0) from all voters:

```
2 parts: {n0,n1n2} [[0 0 0]  [1 0 0]  [1 0 0]]
2 parts: {n0,n1n2n3} [[0 0 0 0]  [1 0 0 0]  [1 0 0 0]  [1 0 0 0]]
2 parts: {n0,n1n2n3n4} [[0 0 0 0 0]  [1 0 0 0 0]  [1 0 0 0 0]  [1 0 0 0 0]  [1 0 0 0 0]]
```

## One sentence in hypotheses.md is wrong and was left as committed

The "Cancellation" paragraph says the p-only shift for 1of2 saturates "at about −1.7e-3"; the formula's p-only shift for 1of2 at p = 0.10, 0.20, 0.30, 0.40, 0.49 is −1.057e-3, −1.794e-3, −2.281e-3, −2.559e-3, −2.649e-3, so it levels off near −2.7e-3.
(−1.7e-3 was the joint shift at q = 0.10 and p = 0.49 from a scan I misread.) The conclusion drawn, that 1of2 cannot cancel at q = 0.30 (q-only shift +1.347e-2), is unaffected.

## Limits

State 0…0 only, ≤ 4 voters, p ≤ 0.45, q ≤ 0.30. The cancelling p\* were found by bisection over p ≤ 0.49; "no cancellation" was established by a scan at p steps of 0.01 (no sign change), not proved. Cancellation was tested only where the q-only shift is at least 2e-5
(not for 1of4, 2of4, (2,1,1,1) q2 at q = 0.10, whose q-only shifts are 1.6e-5, 6e-6 and 8.9e-6). The brackets are about 1e-5 wide, so "cancel" means the onset is within about 1e-5 of the no-noise onset.

Reproduce: `python -m org_frontier.studies.three_noise_onset.study --quick` (formula table, tpm identities, window check, four PyPhi brackets, seconds);
`--compute --jobs 2` for all 63 cells (a few minutes on a busy box; cached).
