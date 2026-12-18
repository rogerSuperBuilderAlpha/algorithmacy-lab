# voter_copy_noise_onset — findings

Exact IIT 4.0 whole-system Φ (`new_big_phi.sia`, state 0…0), PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), 2 workers, every PyPhi value cached on disk (cache not committed).
**Disclosure:** the runs used `/workspace/obgs-venv`, where `graphillion` is a one-file stub; system Φ does not use it. Hypotheses committed first (`0474bdca`), before any code or PyPhi run for this study;
they were not amended. Outputs: `results/quick_output.txt`, `results/run_output.txt`, `results/results.json`.

**Scores: H1–H8 all SUPPORTED (8 of 8).**

## The answer

**Voter-copy noise q moves the input-noise onset later, and replacing the "+1" by c(q, n) predicts where.** The onset η\*(q) is the first η where ii(1) > ii(0), the specified effect state switching from 0…0 to 10…0, with

- p1(η) = Σₓ t(x)·η^|x|·(1 − η)^(n − |x|),  f = Σₓ t(x)/2ⁿ,
- **c(q, n) = log2( 2 / (1 + (q/(1 − q))^n) )**  (the voters' "all 0" next pattern has conditional probability (1 − q)^n and unconstrained probability ½·[(1 − q)^n + q^n]; c = 1 at q = 0, so the old "+1" is the q = 0 case),
- ii(1) = (1 − q)^n·p1·[log2(p1/f) + c],  ii(0) = (1 − q)^n·(1 − p1)·[log2((1 − p1)/(1 − f)) + c],
- **onset η\*(q) solves p1·[log2(p1/f) + c] = (1 − p1)·[log2((1 − p1)/(1 − f)) + c]**; just above it Φ = (1 − q)^n·p1·log2(p1/f), effect side, on the same cut as at q = 0.

All 36 sign changes (6 rules × q ∈ {0, 0.01, 0.05, 0.10, 0.20, 0.30}) fall inside a PyPhi bracket (width ≤ 1e-5) around the formula's prediction. Φ above the onset equals the formula (1 − q)^n·p1·log2(p1/f)
to within 5.4e-16 in all 36 cells and equals the effect φ exactly: the weakest cut stays the bipartition of S from all voters at every q, the specified effect state stays 0…0 → 10…0, and the cause φ stays positive.
Shifts are positive (later) and small at q ≤ 0.10 (from 1e-9 to 8.8e-4); at q = 0.30 they run from +1.3e-3 (2of4) to +1.35e-2 (1of2). Larger q matters more with fewer voters, as c(q, n) falls further from 1 for small n (n = 2: c = 0.757 at q = 0.30).

## What was predicted vs bracketed

Window rule (as pre-registered): Φ(0…0) evaluated at η\* − a and η\* + b with a = 0.0103 + 0.00137·u, b = 0.0069 + 0.00113·u, u = (7·rule index + 3·q index) mod 11, then bisected to width ≤ 1e-5 (Φ < −1e-9 counts as negative).
No window needed widening. The study checks that the prediction is at least 1e-7 from every depth-12 bisection grid point of its window (PASS), so no midpoint sits on a prediction.
Φ(lo) / Φ(hi): exact PyPhi Φ at the bracket ends. "formula Φ(hi)" is (1 − q)^n·p1·log2(p1/f) at the bracket's upper end η = hi.

| rule | q | predicted η\* | PyPhi bracket (lo, hi] | | Φ(lo) / Φ(hi) | formula Φ(hi) | effect φ(hi) | cause φ(hi) |
|---|---:|---:|---|---|---|---:|---:|---:|
| 1of2 | 0 | 0.409062235 | (0.409058719, 0.409067118] | inside | 0.168381 / -0.133205 | -0.133205 | -0.133205 | 0.168361 |
| 1of2 | 0.01 | 0.409069510 | (0.409065834, 0.409071864] | inside | 0.165014 / -0.130548 | -0.130548 | -0.130548 | 0.168333 |
| 1of2 | 0.05 | 0.409259831 | (0.409253259, 0.409261120] | inside | 0.151564 / -0.119962 | -0.119962 | -0.119962 | 0.167456 |
| 1of2 | 0.1 | 0.409944031 | (0.409936052, 0.409945745] | inside | 0.134775 / -0.106855 | -0.106855 | -0.106855 | 0.164338 |
| 1of2 | 0.2 | 0.413558424 | (0.413556442, 0.413566061] | inside | 0.101277 / -0.081035 | -0.081035 | -0.081035 | 0.148917 |
| 1of2 | 0.3 | 0.422535285 | (0.422533410, 0.422540051] | inside | 0.067912 / -0.055588 | -0.055588 | -0.055588 | 0.117077 |
| 1of3 | 0 | 0.357989281 | (0.357982313, 0.357990785] | inside | 0.286345 / -0.184429 | -0.184429 | -0.184429 | 0.286319 |
| 1of3 | 0.01 | 0.357989380 | (0.357984448, 0.357989600] | inside | 0.277834 / -0.178953 | -0.178953 | -0.178953 | 0.286322 |
| 1of3 | 0.05 | 0.358003289 | (0.357998201, 0.358003621] | inside | 0.245463 / -0.158109 | -0.158109 | -0.158109 | 0.286237 |
| 1of3 | 0.1 | 0.358121110 | (0.358119670, 0.358126921] | inside | 0.208433 / -0.134303 | -0.134303 | -0.134303 | 0.285503 |
| 1of3 | 0.2 | 0.359495038 | (0.359486992, 0.359496074] | inside | 0.144214 / -0.093293 | -0.093293 | -0.093293 | 0.277307 |
| 1of3 | 0.3 | 0.365673603 | (0.365670087, 0.365678486] | inside | 0.090166 / -0.059390 | -0.059390 | -0.059390 | 0.243668 |
| 1of4 | 0 | 0.320830270 | (0.320826593, 0.320832623] | inside | 0.376062 / -0.198407 | -0.198407 | -0.198407 | 0.376038 |
| 1of4 | 0.01 | 0.320830271 | (0.320823699, 0.320831560] | inside | 0.361255 / -0.190590 | -0.190590 | -0.190590 | 0.376042 |
| 1of4 | 0.05 | 0.320831063 | (0.320823084, 0.320832776] | inside | 0.306316 / -0.161603 | -0.161603 | -0.161603 | 0.376034 |
| 1of4 | 0.1 | 0.320846019 | (0.320844036, 0.320853655] | inside | 0.246688 / -0.130154 | -0.130154 | -0.130154 | 0.375896 |
| 1of4 | 0.2 | 0.321234248 | (0.321232373, 0.321239013] | inside | 0.153367 / -0.081019 | -0.081019 | -0.081019 | 0.372948 |
| 1of4 | 0.3 | 0.324343810 | (0.324336842, 0.324345313] | inside | 0.086944 / -0.046385 | -0.046385 | -0.046385 | 0.350266 |
| 2of4 | 0 | 0.451808471 | (0.451803539, 0.451808691] | inside | 0.005813 / -0.102750 | -0.102750 | -0.102750 | 0.024237 |
| 2of4 | 0.01 | 0.451808471 | (0.451803384, 0.451808803] | inside | 0.005813 / -0.098701 | -0.098701 | -0.098701 | 0.024237 |
| 2of4 | 0.05 | 0.451808774 | (0.451807333, 0.451814584] | inside | 0.005812 / -0.083680 | -0.083680 | -0.083680 | 0.024234 |
| 2of4 | 0.1 | 0.451814480 | (0.451806433, 0.451815515] | inside | 0.005812 / -0.067405 | -0.067405 | -0.067405 | 0.024230 |
| 2of4 | 0.2 | 0.451962535 | (0.451959019, 0.451967417] | inside | 0.005770 / -0.041951 | -0.041951 | -0.041951 | 0.024053 |
| 2of4 | 0.3 | 0.453143571 | (0.453139895, 0.453145925] | inside | 0.005453 / -0.024003 | -0.024003 | -0.024003 | 0.022709 |
| (2,1,1) q2 | 0 | 0.459929629 | (0.459923057, 0.459930918] | inside | 0.004844 / -0.070259 | -0.070259 | -0.070259 | 0.026028 |
| (2,1,1) q2 | 0.01 | 0.459929664 | (0.459921685, 0.459931378] | inside | 0.004844 / -0.068172 | -0.068172 | -0.068172 | 0.026027 |
| (2,1,1) q2 | 0.05 | 0.459934537 | (0.459932555, 0.459942174] | inside | 0.004842 / -0.060222 | -0.060222 | -0.060222 | 0.026016 |
| (2,1,1) q2 | 0.1 | 0.459975815 | (0.459973940, 0.459980580] | inside | 0.004831 / -0.051157 | -0.051157 | -0.051157 | 0.025958 |
| (2,1,1) q2 | 0.2 | 0.460456452 | (0.460449484, 0.460457956] | inside | 0.004707 / -0.035514 | -0.035514 | -0.035514 | 0.025266 |
| (2,1,1) q2 | 0.3 | 0.462601447 | (0.462596515, 0.462601667] | inside | 0.004192 / -0.022540 | -0.022540 | -0.022540 | 0.022411 |
| (2,1,1,1) q2 | 0 | 0.426717458 | (0.426712370, 0.426717790] | inside | 0.007641 / -0.133212 | -0.133212 | -0.133212 | 0.042093 |
| (2,1,1,1) q2 | 0.01 | 0.426717458 | (0.426716018, 0.426723269] | inside | 0.007641 / -0.127953 | -0.127953 | -0.127953 | 0.042089 |
| (2,1,1,1) q2 | 0.05 | 0.426717903 | (0.426709856, 0.426718938] | inside | 0.007641 / -0.108500 | -0.108500 | -0.108500 | 0.042092 |
| (2,1,1,1) q2 | 0.1 | 0.426726313 | (0.426722797, 0.426731195] | inside | 0.007639 / -0.087385 | -0.087385 | -0.087385 | 0.042077 |
| (2,1,1,1) q2 | 0.2 | 0.426944507 | (0.426940830, 0.426946860] | inside | 0.007585 / -0.054395 | -0.054395 | -0.054395 | 0.041770 |
| (2,1,1,1) q2 | 0.3 | 0.428685806 | (0.428679234, 0.428687095] | inside | 0.007121 / -0.031134 | -0.031134 | -0.031134 | 0.039396 |

Shift = bracket midpoint at q minus bracket midpoint at q = 0, with the formula's shift in brackets:

| rule | q = 0.01 | q = 0.05 | q = 0.10 | q = 0.20 | q = 0.30 |
|---|---|---|---|---|---|
| 1of2 | +5.930e-06 (formula +7.275e-06) | +1.943e-04 (formula +1.976e-04) | +8.780e-04 (formula +8.818e-04) | +4.498e-03 (formula +4.496e-03) | +1.347e-02 (formula +1.347e-02) |
| 1of3 | +4.750e-07 (formula +9.902e-08) | +1.436e-05 (formula +1.401e-05) | +1.367e-04 (formula +1.318e-04) | +1.505e-03 (formula +1.506e-03) | +7.688e-03 (formula +7.684e-03) |
| 1of4 | -1.979e-06 (formula +1.076e-09) | -1.678e-06 (formula +7.929e-07) | +1.924e-05 (formula +1.575e-05) | +4.061e-04 (formula +4.040e-04) | +3.511e-03 (formula +3.514e-03) |
| 2of4 | -2.156e-08 (formula +4.103e-10) | +4.844e-06 (formula +3.025e-07) | +4.859e-06 (formula +6.009e-06) | +1.571e-04 (formula +1.541e-04) | +1.337e-03 (formula +1.335e-03) |
| (2,1,1) q2 | -4.560e-07 (formula +3.470e-08) | +1.038e-05 (formula +4.908e-06) | +5.027e-05 (formula +4.619e-05) | +5.267e-04 (formula +5.268e-04) | +2.672e-03 (formula +2.672e-03) |
| (2,1,1,1) q2 | +4.564e-06 (formula +6.048e-10) | -6.821e-07 (formula +4.458e-07) | +1.192e-05 (formula +8.855e-06) | +2.288e-04 (formula +2.270e-04) | +1.968e-03 (formula +1.968e-03) |

**Caveat about the shift table:** because the window offsets vary by cell, a measured shift is no longer equal to the formula's shift by construction. It agrees to about 1e-5 (the bracket width) at small q, e.g. 1of4 at q = 0.01 measures −2.0e-6 against a predicted +1e-9: shifts below about 1e-5 are not resolved by this study, and the 14 cells with predicted shift below 2e-5 are tested only by H1 (the sign change is where the formula says, within the bracket).
In all 30 cells with q > 0 the measured and predicted shifts agree within 5.5e-6 (largest: (2,1,1) q2 at q = 0.05); in the 12 cells with q ≥ 0.20 within 3.5e-6 (largest: 1of3 at q = 0.30). Five measured shifts are slightly negative (the most negative −2.0e-6, 1of4 at q = 0.01), all in cells with predicted shift below 1e-6, i.e. within bracket resolution.

## Hypotheses

| | statement | result |
|---|---|---|
| H1 | predicted η\*(q) inside the bracket for all 30 cells with q > 0 | 30/30 — SUPPORTED |
| H2 | control: the q = 0 brackets contain #1476's η\* (6 rules); the q = 0 tpm equals `input_tpm` | 6/6, tpm identity PASS — SUPPORTED |
| H3 | the bracket at q lies entirely above the q = 0 bracket in the 16 resolvable cells | 16/16 — SUPPORTED |
| H4 | for the 16 resolvable consecutive-q pairs, the higher-q bracket lies entirely above the lower | 16/16 — SUPPORTED |
| H5 | effect state 0…0 at the lower end and 10…0 at the upper end, all 36 cells | 36/36 — SUPPORTED |
| H6 | at the upper end Φ < −1e-9, Φ = effect φ, Φ = (1 − q)^n·p1·log2(p1/f) within 1e-6, all 36 cells | 36/36 — SUPPORTED (largest difference between Φ and the formula 5.4e-16; Φ equals the effect φ exactly) |
| H7 | the partition at the upper end equals the q = 0 partition string of the same rule, 30 cells | 30/30 — SUPPORTED |
| H8 | cause φ at the upper end > 1e-9, 30 cells | 30/30 (smallest +0.022411, (2,1,1) q2 at q = 0.30) — SUPPORTED |

Prediction vs outcome: all predictions held, including the riskiest (H6/H7 at q = 0.30, where c falls to 0.757 for n = 2). The cuts, one per rule size, are the bipartition of S (n0) from all voters:

```
2 parts: {n0,n1n2} [[0 0 0]  [1 0 0]  [1 0 0]]
2 parts: {n0,n1n2n3} [[0 0 0 0]  [1 0 0 0]  [1 0 0 0]  [1 0 0 0]]
2 parts: {n0,n1n2n3n4} [[0 0 0 0 0]  [1 0 0 0 0]  [1 0 0 0 0]  [1 0 0 0 0]  [1 0 0 0 0]]
```

## What was written in hypotheses.md that reads badly

Two sentences of the committed `hypotheses.md` are garbled and were left as committed: (i) "U(0…0) = ½·[ (1 − q)^n·... ]" should read U(0…0) = ½·[ q^n + (1 − q)^n ] (the same sentence's next clause gives this value);
(ii) the model sentence says "(…its first noise at 0…)": the repo function is `dummy_party_noise.run.noisy_tpm(w, quota, eta, eps)`, and q is passed as its `eps` argument (voter columns only). The code and every number follow the corrected readings.

## Limits

State 0…0 only, ≤ 4 voters, q ≤ 0.30 (the formula puts c → 0 at q = ½, not tested). Brackets are about 1e-5 wide, so shifts below that (14 of the 30 cells) are not resolved by the bracket positions; those cells only show that the onset has not moved by more than about 1e-5.
The alternative "the +1 stays" predicts no shift; it is refuted only in the 16 resolvable cells (H3), where the q = 0 bracket and the bracket at q do not overlap.

Reproduce: `python -m org_frontier.studies.voter_copy_noise_onset.study --quick` (formula table, tpm identity, window check, four PyPhi brackets, seconds);
`--compute --jobs 2` for all 36 cells (a few minutes on a busy box; cached).
