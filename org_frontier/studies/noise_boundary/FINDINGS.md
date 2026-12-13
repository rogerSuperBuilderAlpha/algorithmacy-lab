# noise_boundary — findings

Exact IIT 4.0 whole-system Φ (`new_big_phi.sia`, state 0…0), PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), 2 workers, every PyPhi value cached on disk (cache not committed).
**Disclosure:** the runs used `/workspace/obgs-venv`, where `graphillion` is a one-file stub; system Φ does not use it. Hypotheses committed first (`6f5ed481`), before any code or PyPhi run for this study;
they were not amended. Outputs: `results/quick_output.txt`, `results/run_output.txt`, `results/results.json`.

**Scores: H1–H12 all SUPPORTED (12 of 12).**

## The answer

**The onset does not disappear anywhere inside the square p, q < ½. It disappears only on the two edges p = ½ and q = ½, where PyPhi calls the system reducible and Φ is 0 for every η.**
Neither the specified effect state nor the weakest cut changes anywhere we looked (p up to 0.499, q up to 0.49).

- **Why the onset persists (derived, then tested).** With f > ½ for all six rules, the formula's gap ii(1) − ii(0) is negative as η → 0 (checked at η = 1e-6 in all 90 cells) and equals c(q, n)·(2f − 1)(1 − 2p) > 0 at η = ½, so it crosses zero in (0, ½) for every p, q < ½.
  All 72 grid cells (p ∈ {0.45, 0.47, 0.49, 0.499} × q ∈ {0.40, 0.45, 0.49}, six rules) have the PyPhi sign change inside a bracket (width ≤ 9.7e-6, no widening) around the formula's prediction.
- **p → ½: the onset stays put.** The onset barely depends on p once p ≥ 0.45: across p = 0.45 … 0.499 the predicted onset moves by at most 9.1e-5 (1of4, q = 0.40) and as little as 8.7e-8 ((2,1,1) q2, q = 0.49); measured midpoint spreads agree with the predicted ones within 5.7e-6.
  What shrinks is the size of Φ: at q = 0.49, p = 0.499 the Φ just above the onset is only −2.6e-6 to −7.9e-6 ((1 − 2p) scaling), still far above the 1e-9 tolerance and equal to the formula to within 4.4e-16.
- **q → ½: the onset runs to ½ with a slope that does not depend on p.** Derived: (½ − η*)/(½ − q) → K = n(2f − 1)/p1′(½), with K = 1 (1of2), 3 (1of3), 7 (1of4), 1 (2of4), 0.6 ((2,1,1) q2), 1.6 ((2,1,1,1) q2) (for 1-of-n rules K = 2^(n−1) − 1).
  The formula at q = 0.4999 is within 0.33% of K for all six rules (H9, formula check only, not PyPhi). The measured PyPhi brackets at q = 0.49 give the same ratio as the formula at q = 0.49 (table below), which is a finite-q value and below K.

| rule | K (derived) | formula ratio at q = 0.4999 | formula ratio at q = 0.49 (p = 0.499) | measured ratio at q = 0.49 (p = 0.499, bracket midpoint) |
|---|---:|---:|---:|---:|
| 1of2 | 1 | 0.9993 | 0.9344 | 0.9340 |
| 1of3 | 3 | 2.9955 | 2.6116 | 2.6118 |
| 1of4 | 7 | 6.9770 | 5.3280 | 5.3282 |
| 2of4 | 1 | 0.9987 | 0.8840 | 0.8842 |
| (2,1,1) q2 | 0.6 | 0.5994 | 0.5489 | 0.5490 |
| (2,1,1,1) q2 | 1.6 | 1.5978 | 1.4033 | 1.4030 |

- **The edges.** At p = 0.5 (q = 0.20) and at q = 0.5 (p = 0.10), for six rules and η = 0.1, 0.3, 0.45, PyPhi returns a null (reducible) SIA: Φ = 0.0 exactly in all 36 values. There is no sign change on an edge. The derivation said this is because a zero-φ cut exists
  (voters → S severed at p = ½, where S reads nothing; S → voters severed at q = ½, where the voters' columns are constant); PyPhi's null SIA does not say which cut, so that mechanism is derived, not observed.
- **The weakest cut and the state do not change.** At all 90 bracketed cells the upper-end partition is the same S-against-all-voters bipartition as at p = q = 0 (H7), the effect state is 0…0 → 10…0 (H5), and the cause φ is positive (smallest +2.6e-6, 2of4 at p = 0.499, q = 0.49) (H8).
- **Cancellation at q = 0.20 exists for four rules.** η*(p*, 0.20) = η*(0, 0) at p* = 0.022889 (1of3), 0.001959 (1of4), 0.050326 (2of4), 0.023217 ((2,1,1,1) q2); the PyPhi bracket contains η*(0, 0) in all four. For 1of2 and (2,1,1) q2 there is none (onset at p = 0.45 is +2.0e-3 and +2.6e-4 later than at (0, 0); brackets entirely above).

## Predicted vs bracketed, all 90 cells

Window rule (as pre-registered): [η* − a, min(η* + b, 0.4999)], offsets vary by cell; the study checks the prediction is at least 1e-7 from every depth-12 bisection grid point of its clipped window (PASS).
Φ(lo) / Φ(hi): exact PyPhi Φ at the bracket ends. "formula Φ(hi)" is (1 − q)^n·P1·log2(P1/F) at the upper end.

| rule | p | q | kind | predicted η* | PyPhi bracket (lo, hi] | | Φ(lo) / Φ(hi) | formula Φ(hi) | cause φ(hi) |
|---|---:|---:|---|---:|---|---|---|---:|---:|
| 1of2 | 0 | 0 | control | 0.409062235 | (0.409058719, 0.409067118] | inside | 1.684e-01 / -1.332e-01 | -1.332e-01 | 1.684e-01 |
| 1of2 | 0 | 0.2 | q only | 0.413558424 | (0.413556984, 0.413564235] | inside | 1.013e-01 / -8.104e-02 | -8.104e-02 | 1.489e-01 |
| 1of2 | 0.45 | 0.4 | grid | 0.441996583 | (0.441991652, 0.441996803] | inside | 3.208e-03 / -3.169e-03 | -3.169e-03 | 3.247e-03 |
| 1of2 | 0.45 | 0.45 | grid | 0.463110875 | (0.463109000, 0.463115640] | inside | 1.676e-03 / -1.663e-03 | -1.663e-03 | 1.746e-03 |
| 1of2 | 0.45 | 0.49 | grid | 0.490656165 | (0.490655343, 0.490663124] | inside | 3.543e-04 / -3.533e-04 | -3.533e-04 | 3.725e-04 |
| 1of2 | 0.47 | 0.4 | grid | 0.441989082 | (0.441985405, 0.441991436] | inside | 1.903e-03 / -1.906e-03 | -1.906e-03 | 1.903e-03 |
| 1of2 | 0.47 | 0.45 | grid | 0.463107360 | (0.463099313, 0.463108395] | inside | 1.004e-03 / -9.994e-04 | -9.994e-04 | 1.025e-03 |
| 1of2 | 0.47 | 0.49 | grid | 0.490655899 | (0.490650811, 0.490656231] | inside | 2.126e-04 / -2.122e-04 | -2.122e-04 | 2.189e-04 |
| 1of2 | 0.49 | 0.4 | grid | 0.441985338 | (0.441978370, 0.441986842] | inside | 6.201e-04 / -6.368e-04 | -6.368e-04 | 6.200e-04 |
| 1of2 | 0.49 | 0.45 | grid | 0.463105606 | (0.463103623, 0.463113242] | inside | 3.342e-04 / -3.336e-04 | -3.336e-04 | 3.341e-04 |
| 1of2 | 0.49 | 0.49 | grid | 0.490655766 | (0.490654293, 0.490661071] | inside | 7.081e-05 / -7.073e-05 | -7.073e-05 | 7.144e-05 |
| 1of2 | 0.499 | 0.4 | grid | 0.441984875 | (0.441981359, 0.441989758] | inside | 6.138e-05 / -6.375e-05 | -6.375e-05 | 6.137e-05 |
| 1of2 | 0.499 | 0.45 | grid | 0.463105389 | (0.463103948, 0.463111199] | inside | 3.310e-05 / -3.338e-05 | -3.338e-05 | 3.309e-05 |
| 1of2 | 0.499 | 0.49 | grid | 0.490655749 | (0.490655566, 0.490663682] | inside | 7.079e-06 / -7.072e-06 | -7.072e-06 | 7.077e-06 |
| 1of2 | 0.45 | 0.2 | nocancel | 0.411070719 | (0.411068844, 0.411075485] | inside | 6.991e-03 / -8.858e-03 | -8.858e-03 | 6.990e-03 |
| 1of3 | 0 | 0 | control | 0.357989281 | (0.357982313, 0.357990785] | inside | 2.863e-01 / -1.844e-01 | -1.844e-01 | 2.863e-01 |
| 1of3 | 0 | 0.2 | q only | 0.359495038 | (0.359493056, 0.359502675] | inside | 1.442e-01 / -9.329e-02 | -9.329e-02 | 2.773e-01 |
| 1of3 | 0.45 | 0.4 | grid | 0.379966544 | (0.379959971, 0.379967833] | inside | 3.452e-03 / -3.495e-03 | -3.495e-03 | 3.451e-03 |
| 1of3 | 0.45 | 0.45 | grid | 0.413748994 | (0.413745479, 0.413753877] | inside | 1.851e-03 / -1.823e-03 | -1.823e-03 | 1.943e-03 |
| 1of3 | 0.45 | 0.49 | grid | 0.473888010 | (0.473886570, 0.473893821] | inside | 3.956e-04 / -3.939e-04 | -3.939e-04 | 4.270e-04 |
| 1of3 | 0.47 | 0.4 | grid | 0.379932795 | (0.379927864, 0.379933015] | inside | 1.997e-03 / -2.107e-03 | -2.107e-03 | 1.996e-03 |
| 1of3 | 0.47 | 0.45 | grid | 0.413728660 | (0.413726785, 0.413733426] | inside | 1.107e-03 / -1.097e-03 | -1.097e-03 | 1.125e-03 |
| 1of3 | 0.47 | 0.49 | grid | 0.473885713 | (0.473877734, 0.473887426] | inside | 2.372e-04 / -2.365e-04 | -2.365e-04 | 2.480e-04 |
| 1of3 | 0.49 | 0.4 | grid | 0.379915981 | (0.379912304, 0.379918335] | inside | 6.423e-04 / -7.053e-04 | -7.053e-04 | 6.422e-04 |
| 1of3 | 0.49 | 0.45 | grid | 0.413718534 | (0.413710487, 0.413719569] | inside | 3.627e-04 / -3.668e-04 | -3.668e-04 | 3.626e-04 |
| 1of3 | 0.49 | 0.49 | grid | 0.473884569 | (0.473879482, 0.473884901] | inside | 7.900e-05 / -7.892e-05 | -7.892e-05 | 8.009e-05 |
| 1of3 | 0.499 | 0.4 | grid | 0.379913903 | (0.379906936, 0.379915407] | inside | 6.323e-05 / -7.068e-05 | -7.068e-05 | 6.323e-05 |
| 1of3 | 0.499 | 0.45 | grid | 0.413717283 | (0.413715300, 0.413724920] | inside | 3.572e-05 / -3.673e-05 | -3.673e-05 | 3.572e-05 |
| 1of3 | 0.499 | 0.49 | grid | 0.473884428 | (0.473877856, 0.473885717] | inside | 7.898e-06 / -7.894e-06 | -7.894e-06 | 7.897e-06 |
| 1of3 | 0.022889 | 0.2 | cancel | 0.357989281 | (0.357985765, 0.357994164] | inside | 1.345e-01 / -9.034e-02 | -9.034e-02 | 2.274e-01 |
| 1of4 | 0 | 0 | control | 0.320830270 | (0.320826593, 0.320832623] | inside | 3.761e-01 / -1.984e-01 | -1.984e-01 | 3.760e-01 |
| 1of4 | 0 | 0.2 | q only | 0.321234248 | (0.321226201, 0.321235283] | inside | 1.534e-01 / -8.102e-02 | -8.102e-02 | 3.730e-01 |
| 1of4 | 0.45 | 0.4 | grid | 0.322486050 | (0.322480963, 0.322486382] | inside | 2.485e-03 / -2.733e-03 | -2.733e-03 | 2.485e-03 |
| 1of4 | 0.45 | 0.45 | grid | 0.358631364 | (0.358624396, 0.358632868] | inside | 1.425e-03 / -1.395e-03 | -1.395e-03 | 1.473e-03 |
| 1of4 | 0.45 | 0.49 | grid | 0.446731687 | (0.446729704, 0.446739324] | inside | 3.056e-04 / -3.036e-04 | -3.036e-04 | 3.340e-04 |
| 1of4 | 0.47 | 0.4 | grid | 0.322427622 | (0.322421049, 0.322428911] | inside | 1.427e-03 / -1.649e-03 | -1.649e-03 | 1.427e-03 |
| 1of4 | 0.47 | 0.45 | grid | 0.358589047 | (0.358585531, 0.358593929] | inside | 8.476e-04 / -8.404e-04 | -8.404e-04 | 8.475e-04 |
| 1of4 | 0.47 | 0.49 | grid | 0.446724320 | (0.446722879, 0.446730130] | inside | 1.831e-04 / -1.824e-04 | -1.824e-04 | 1.928e-04 |
| 1of4 | 0.49 | 0.4 | grid | 0.322398546 | (0.322393615, 0.322398766] | inside | 4.560e-04 / -5.530e-04 | -5.530e-04 | 4.560e-04 |
| 1of4 | 0.49 | 0.45 | grid | 0.358567999 | (0.358566124, 0.358572764] | inside | 2.713e-04 / -2.813e-04 | -2.813e-04 | 2.713e-04 |
| 1of4 | 0.49 | 0.49 | grid | 0.446720660 | (0.446712682, 0.446722374] | inside | 6.097e-05 / -6.088e-05 | -6.088e-05 | 6.189e-05 |
| 1of4 | 0.499 | 0.4 | grid | 0.322394954 | (0.322391278, 0.322397308] | inside | 4.476e-05 / -5.545e-05 | -5.545e-05 | 4.476e-05 |
| 1of4 | 0.499 | 0.45 | grid | 0.358565399 | (0.358557352, 0.358566434] | inside | 2.665e-05 / -2.819e-05 | -2.819e-05 | 2.665e-05 |
| 1of4 | 0.499 | 0.49 | grid | 0.446720208 | (0.446715121, 0.446720541] | inside | 6.089e-06 / -6.092e-06 | -6.092e-06 | 6.088e-06 |
| 1of4 | 0.001959 | 0.2 | cancel | 0.320830246 | (0.320823278, 0.320831750] | inside | 1.521e-01 / -8.097e-02 | -8.097e-02 | 3.600e-01 |
| 2of4 | 0 | 0 | control | 0.451808471 | (0.451803539, 0.451808691] | inside | 5.813e-03 / -1.027e-01 | -1.027e-01 | 2.424e-02 |
| 2of4 | 0 | 0.2 | q only | 0.451962535 | (0.451960660, 0.451967300] | inside | 5.770e-03 / -4.195e-02 | -4.195e-02 | 2.405e-02 |
| 2of4 | 0.45 | 0.4 | grid | 0.459198181 | (0.459190203, 0.459199895] | inside | 1.001e-03 / -1.181e-03 | -1.181e-03 | 1.001e-03 |
| 2of4 | 0.45 | 0.45 | grid | 0.470338111 | (0.470334434, 0.470340464] | inside | 5.949e-04 / -6.014e-04 | -6.014e-04 | 5.948e-04 |
| 2of4 | 0.45 | 0.49 | grid | 0.491160873 | (0.491155137, 0.491162461] | inside | 1.308e-04 / -1.303e-04 | -1.303e-04 | 1.355e-04 |
| 2of4 | 0.47 | 0.4 | grid | 0.459194649 | (0.459189562, 0.459194981] | inside | 5.899e-04 / -7.104e-04 | -7.104e-04 | 5.898e-04 |
| 2of4 | 0.47 | 0.45 | grid | 0.470335903 | (0.470328936, 0.470337407] | inside | 3.509e-04 / -3.615e-04 | -3.615e-04 | 3.508e-04 |
| 2of4 | 0.47 | 0.49 | grid | 0.491160617 | (0.491158635, 0.491168254] | inside | 7.841e-05 / -7.819e-05 | -7.819e-05 | 7.993e-05 |
| 2of4 | 0.49 | 0.4 | grid | 0.459192885 | (0.459186313, 0.459194174] | inside | 1.932e-04 / -2.374e-04 | -2.374e-04 | 1.931e-04 |
| 2of4 | 0.49 | 0.45 | grid | 0.470334801 | (0.470331285, 0.470339684] | inside | 1.150e-04 / -1.207e-04 | -1.207e-04 | 1.149e-04 |
| 2of4 | 0.49 | 0.49 | grid | 0.491160490 | (0.491158498, 0.491164819] | inside | 2.612e-05 / -2.609e-05 | -2.609e-05 | 2.624e-05 |
| 2of4 | 0.499 | 0.4 | grid | 0.459192667 | (0.459187735, 0.459192886] | inside | 1.916e-05 / -2.377e-05 | -2.377e-05 | 1.916e-05 |
| 2of4 | 0.499 | 0.45 | grid | 0.470334664 | (0.470332789, 0.470339430] | inside | 1.141e-05 / -1.208e-05 | -1.208e-05 | 1.141e-05 |
| 2of4 | 0.499 | 0.49 | grid | 0.491160474 | (0.491153907, 0.491161565] | inside | 2.609e-06 / -2.610e-06 | -2.610e-06 | 2.606e-06 |
| 2of4 | 0.050326 | 0.2 | cancel | 0.451808471 | (0.451804794, 0.451810824] | inside | 4.894e-03 / -3.803e-02 | -3.803e-02 | 2.018e-02 |
| (2,1,1) q2 | 0 | 0 | control | 0.459929629 | (0.459923057, 0.459930918] | inside | 4.844e-03 / -7.026e-02 | -7.026e-02 | 2.603e-02 |
| (2,1,1) q2 | 0 | 0.2 | q only | 0.460456452 | (0.460452937, 0.460461335] | inside | 4.707e-03 / -3.551e-02 | -3.551e-02 | 2.526e-02 |
| (2,1,1) q2 | 0.45 | 0.4 | grid | 0.470090924 | (0.470089484, 0.470096735] | inside | 2.128e-04 / -1.174e-03 | -1.174e-03 | 1.083e-03 |
| (2,1,1) q2 | 0.45 | 0.45 | grid | 0.479752585 | (0.479747654, 0.479752805] | inside | 1.209e-04 / -6.107e-04 | -6.107e-04 | 6.112e-04 |
| (2,1,1) q2 | 0.45 | 0.49 | grid | 0.494511332 | (0.494509639, 0.494514807] | inside | 2.627e-05 / -1.314e-04 | -1.314e-04 | 1.348e-04 |
| (2,1,1) q2 | 0.47 | 0.4 | grid | 0.470089800 | (0.470081822, 0.470091514] | inside | 1.264e-04 / -7.053e-04 | -7.053e-04 | 6.422e-04 |
| (2,1,1) q2 | 0.47 | 0.45 | grid | 0.479751976 | (0.479748300, 0.479754330] | inside | 7.177e-05 / -3.667e-04 | -3.667e-04 | 3.626e-04 |
| (2,1,1) q2 | 0.47 | 0.49 | grid | 0.494511276 | (0.494506496, 0.494513002] | inside | 1.577e-05 / -7.889e-05 | -7.889e-05 | 8.007e-05 |
| (2,1,1) q2 | 0.49 | 0.4 | grid | 0.470089239 | (0.470084151, 0.470089571] | inside | 4.168e-05 / -2.355e-04 | -2.355e-04 | 2.116e-04 |
| (2,1,1) q2 | 0.49 | 0.45 | grid | 0.479751672 | (0.479744704, 0.479753176] | inside | 2.368e-05 / -1.224e-04 | -1.224e-04 | 1.195e-04 |
| (2,1,1) q2 | 0.49 | 0.49 | grid | 0.494511248 | (0.494510834, 0.494519163] | inside | 5.252e-06 / -2.628e-05 | -2.628e-05 | 2.638e-05 |
| (2,1,1) q2 | 0.499 | 0.4 | grid | 0.470089169 | (0.470082597, 0.470090458] | inside | 4.149e-06 / -2.356e-05 | -2.356e-05 | 2.105e-05 |
| (2,1,1) q2 | 0.499 | 0.45 | grid | 0.479751634 | (0.479748119, 0.479756517] | inside | 2.357e-06 / -1.224e-05 | -1.224e-05 | 1.189e-05 |
| (2,1,1) q2 | 0.499 | 0.49 | grid | 0.494511245 | (0.494507427, 0.494512929] | inside | 5.251e-07 / -2.631e-06 | -2.631e-06 | 2.629e-06 |
| (2,1,1) q2 | 0.45 | 0.2 | nocancel | 0.460193433 | (0.460188501, 0.460193653] | inside | 3.606e-04 / -3.711e-03 | -3.711e-03 | 1.848e-03 |
| (2,1,1,1) q2 | 0 | 0 | control | 0.426717458 | (0.426712370, 0.426717790] | inside | 7.641e-03 / -1.332e-01 | -1.332e-01 | 4.209e-02 |
| (2,1,1,1) q2 | 0 | 0.2 | q only | 0.426944507 | (0.426937539, 0.426946011] | inside | 7.586e-03 / -5.440e-02 | -5.440e-02 | 4.177e-02 |
| (2,1,1,1) q2 | 0.45 | 0.4 | grid | 0.436782646 | (0.436780664, 0.436790283] | inside | 2.782e-04 / -1.571e-03 | -1.571e-03 | 1.355e-03 |
| (2,1,1,1) q2 | 0.45 | 0.45 | grid | 0.453683367 | (0.453676794, 0.453684656] | inside | 1.647e-04 / -8.006e-04 | -8.006e-04 | 8.048e-04 |
| (2,1,1,1) q2 | 0.45 | 0.49 | grid | 0.485968379 | (0.485964863, 0.485973262] | inside | 3.519e-05 / -1.737e-04 | -1.737e-04 | 1.830e-04 |
| (2,1,1,1) q2 | 0.47 | 0.4 | grid | 0.436773173 | (0.436771733, 0.436778984] | inside | 1.634e-04 / -9.459e-04 | -9.459e-04 | 7.934e-04 |
| (2,1,1,1) q2 | 0.47 | 0.45 | grid | 0.453677365 | (0.453672433, 0.453677584] | inside | 9.672e-05 / -4.816e-04 | -4.816e-04 | 4.718e-04 |
| (2,1,1,1) q2 | 0.47 | 0.49 | grid | 0.485967662 | (0.485965787, 0.485972428] | inside | 2.111e-05 / -1.043e-04 | -1.043e-04 | 1.075e-04 |
| (2,1,1,1) q2 | 0.49 | 0.4 | grid | 0.436768444 | (0.436760466, 0.436770158] | inside | 5.333e-05 / -3.164e-04 | -3.164e-04 | 2.583e-04 |
| (2,1,1,1) q2 | 0.49 | 0.45 | grid | 0.453674369 | (0.453670692, 0.453676722] | inside | 3.157e-05 / -1.609e-04 | -1.609e-04 | 1.537e-04 |
| (2,1,1,1) q2 | 0.49 | 0.49 | grid | 0.485967305 | (0.485963830, 0.485972422] | inside | 7.037e-06 / -3.479e-05 | -3.479e-05 | 3.508e-05 |
| (2,1,1,1) q2 | 0.499 | 0.4 | grid | 0.436767859 | (0.436762771, 0.436768191] | inside | 5.283e-06 / -3.169e-05 | -3.169e-05 | 2.556e-05 |
| (2,1,1,1) q2 | 0.499 | 0.45 | grid | 0.453673998 | (0.453667030, 0.453675502] | inside | 3.128e-06 / -1.611e-05 | -1.611e-05 | 1.521e-05 |
| (2,1,1,1) q2 | 0.499 | 0.49 | grid | 0.485967261 | (0.485965278, 0.485974897] | inside | 7.026e-07 / -3.479e-06 | -3.479e-06 | 3.474e-06 |
| (2,1,1,1) q2 | 0.023217 | 0.2 | cancel | 0.426717462 | (0.426710890, 0.426718751] | inside | 6.922e-03 / -5.216e-02 | -5.216e-02 | 3.775e-02 |

## Edge values: Φ(0…0)

| rule | p = 0.5, q = 0.20: η = 0.1, 0.3, 0.45 | | | q = 0.5, p = 0.10: η = 0.1, 0.3, 0.45 | | |
|---|---|---|---|---|---|---|
| 1of2 | +0.0e+00 | +0.0e+00 | +0.0e+00 | +0.0e+00 | +0.0e+00 | +0.0e+00 |
| 1of3 | +0.0e+00 | +0.0e+00 | +0.0e+00 | +0.0e+00 | +0.0e+00 | +0.0e+00 |
| 1of4 | +0.0e+00 | +0.0e+00 | +0.0e+00 | +0.0e+00 | +0.0e+00 | +0.0e+00 |
| 2of4 | +0.0e+00 | +0.0e+00 | +0.0e+00 | +0.0e+00 | +0.0e+00 | +0.0e+00 |
| (2,1,1) q2 | +0.0e+00 | +0.0e+00 | +0.0e+00 | +0.0e+00 | +0.0e+00 | +0.0e+00 |
| (2,1,1,1) q2 | +0.0e+00 | +0.0e+00 | +0.0e+00 | +0.0e+00 | +0.0e+00 | +0.0e+00 |

## Hypotheses

| | statement | result |
|---|---|---|
| H1 | predicted η* inside the bracket, 72 grid cells | 72/72 — SUPPORTED |
| H2 | controls (0, 0) and (0, 0.20) inside (12); p = q = 0 tpm equals `input_tpm`; constant ½ columns at p = 0.5 and q = 0.5 | 12/12, both tpm checks PASS — SUPPORTED |
| H3 | the bracket moves up with q (0.40 < 0.45 < 0.49), 4 p × 6 rules × 2 pairs | 48/48 — SUPPORTED |
| H4 | measured p-spread of midpoints within 1.5e-5 of the predicted spread, 18 (rule, q) pairs | 18/18 — SUPPORTED (largest difference 5.7e-6). The predicted spreads are mostly below 1e-5, so only 1of3 and 1of4 at q ≤ 0.45 and (2,1,1,1) q2 at q = 0.40 test more than "no movement" |
| H5 | effect state 0…0 → 10…0, 90 cells | 90/90 — SUPPORTED |
| H6 | Φ < −1e-9, Φ = effect φ, Φ = formula within 1e-8, 90 cells | 90/90 — SUPPORTED (largest difference to the formula 4.4e-16; Φ equals the effect φ exactly) |
| H7 | upper-end partition equals the (0, 0) partition of the same rule, 90 cells | 90/90 — SUPPORTED |
| H8 | cause φ > 1e-9 at the upper end, 90 cells | 90/90 — SUPPORTED (smallest +2.6e-6) |
| H9 | slope law K, formula check at q = 0.4999 within 1% (formula only) | 6/6 — SUPPORTED |
| H10 | |Φ| < 1e-9 at the 36 edge values | 36/36 (all exactly 0, null SIA) — SUPPORTED |
| H11 | cancellation at q = 0.20: bracket contains η*(0, 0), 4 rules | 4/4 — SUPPORTED |
| H12 | no cancellation at q = 0.20: inside and entirely above the (0, 0) bracket, 2 rules | 2/2 — SUPPORTED |

Prediction vs outcome: all predictions held, including those marked riskiest in hypotheses.md (H7, H8, H10, H6 at p = 0.499, H3 for (2,1,1) q2). The cut at every cell, one per rule size, is the bipartition of S (n0) from all voters:

```
2 parts: {n0,n1n2} [[0 0 0]  [1 0 0]  [1 0 0]]
2 parts: {n0,n1n2n3} [[0 0 0 0]  [1 0 0 0]  [1 0 0 0]  [1 0 0 0]]
2 parts: {n0,n1n2n3n4} [[0 0 0 0 0]  [1 0 0 0 0]  [1 0 0 0 0]  [1 0 0 0 0]  [1 0 0 0 0]]
```

## Limits

State 0…0 only (the other-states study is separate), ≤ 4 voters. p was tested up to 0.499 and q up to 0.49, not closer to ½: the onset at q = 0.499 is predicted by the formula (for example 0.499007 for 1of2) but was not run in PyPhi.
The edges were tested at one other-noise value each (q = 0.20 for p = ½; p = 0.10 for q = ½) and three η; they show PyPhi's null SIA, not a computed zero for a minimum cut. The slope law K is an asymptotic result checked against the formula, not against PyPhi at q close enough to ½.
The "no interior boundary" argument rests on f > ½ (true for all six rules; a rule with f < ½ would need its own check) and on the gap being negative as η → 0, which was verified numerically, not proved. The no-cancellation claim rests on a scan at p steps of 0.01, not a proof.
Cancellation at q = 0.20 for 1of4 has p* = 0.001959, so the p-driven shift there (4.0e-4) is small but resolvable (bracket width ≤ 9.7e-6).
Code note: `study.py` scans η up to ½ − 1e-9 (the scan in the scratch script used for the pre-registered table stopped at ½ − 1e-4); all 90 roots are below 0.4999, so the table values are unaffected, and the extension is only needed for the slope check at q = 0.4999.

Reproduce: `python -m org_frontier.studies.noise_boundary.study --quick` (formula checks, tpm identities, window check, four PyPhi brackets, two edge values, seconds);
`--compute --jobs 2` for all 90 cells and 36 edge values (about 10 minutes on a busy box; cached).
