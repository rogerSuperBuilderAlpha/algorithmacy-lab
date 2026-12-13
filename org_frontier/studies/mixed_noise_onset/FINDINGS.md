# mixed_noise_onset — findings

Exact IIT 4.0 whole-system Φ (`new_big_phi.sia`, state 0…0), PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), 2 workers, every PyPhi value cached on disk.
**Disclosure:** the runs used `/workspace/obgs-venv`, where `graphillion` is a one-file stub; system Φ does not use it. Hypotheses committed first (`2b328aad`);
Amendment 1 (`ba159549`) committed after a 3-cell `--quick` run and before the full run (see below). Full run: 24 cells in 88.8 s (`results/run_output.txt`, `results/results.json`);
quick run: `results/quick_output.txt`.

**Scores: H1–H8 all SUPPORTED (8 of 8).**

## The answer

**Yes: hub output noise p moves the input-noise onset earlier, and the #1476/#1480 equation with P1 and F corrected for p predicts where.**
The onset η\*(p) is the first η where ii(1) > ii(0), the specified effect state switching from 0…0 to 10…0, with

- p1(η) = Σₓ t(x)·η^|x|·(1 − η)^(n − |x|),  f = Σₓ t(x)/2ⁿ,
- **P1 = p1(η)·(1 − p) + (1 − p1(η))·p**,  **F = f·(1 − p) + (1 − f)·p**,
- ii(1) = P1·[log2(P1/F) + 1],  ii(0) = (1 − P1)·[log2((1 − P1)/(1 − F)) + 1];
- **onset η\*(p) solves P1·[log2(P1/F) + 1] = (1 − P1)·[log2((1 − P1)/(1 − F)) + 1]**; just above it Φ = P1·log2(P1/F), effect side.

All 24 sign changes (6 rules × p ∈ {0, 0.01, 0.05, 0.10}) fall inside a 1e-5-wide PyPhi bracket around the formula's prediction. The shift is small in
absolute terms: −1.1e-5 to −1.2e-2 at p up to 0.10, larger for rules where one voter suffices and for more voters (1of4: −1.220e-2 at p = 0.10).
The "+1" (voters copy the hub) is unchanged by output noise; output noise changes only the two probabilities that S' = 1.

## What was predicted vs bracketed

Window rule (Amendment 1): Φ(0…0) evaluated at η\* − 0.0123 and η\* + 0.0077, then bisected to width ≤ 1e-5 (Φ < −1e-9 counts as negative). No widening was needed.
Φ(lo) / Φ(hi): exact PyPhi Φ at the bracket ends. "formula Φ(hi)" is P1·log2(P1/F) at the bracket's upper end η = hi.

| rule | p | predicted η\* | PyPhi bracket (lo, hi] | | Φ(lo) / Φ(hi) | formula Φ(hi) | effect φ(hi) | cause φ(hi) |
|---|---:|---:|---|---|---|---:|---:|---:|
| 1of2 | 0 | 0.409062235 | (0.409057157, 0.409066922] | inside | 0.168384 / -0.133206 | -0.133206 | -0.133206 | 0.168362 |
| 1of2 | 0.01 | 0.408939049 | (0.408933970, 0.408943736] | inside | 0.161193 / -0.130855 | -0.130855 | -0.130855 | 0.161172 |
| 1of2 | 0.05 | 0.408487207 | (0.408482129, 0.408491895] | inside | 0.135375 / -0.121294 | -0.121294 | -0.121294 | 0.135357 |
| 1of2 | 0.1 | 0.408004795 | (0.407999717, 0.408009483] | inside | 0.108547 / -0.109013 | -0.109013 | -0.109013 | 0.108534 |
| 1of3 | 0 | 0.357989281 | (0.357984203, 0.357993969] | inside | 0.286340 / -0.184424 | -0.184424 | -0.184424 | 0.286309 |
| 1of3 | 0.01 | 0.357295475 | (0.357290397, 0.357300162] | inside | 0.262001 / -0.181944 | -0.181944 | -0.181944 | 0.261973 |
| 1of3 | 0.05 | 0.354957954 | (0.354952875, 0.354962641] | inside | 0.189137 / -0.171030 | -0.171030 | -0.171030 | 0.189117 |
| 1of3 | 0.1 | 0.352756530 | (0.352751452, 0.352761217] | inside | 0.131548 / -0.155695 | -0.155695 | -0.155695 | 0.131535 |
| 1of4 | 0 | 0.320830270 | (0.320825192, 0.320834957] | inside | 0.376068 / -0.198403 | -0.198403 | -0.198403 | 0.376028 |
| 1of4 | 0.01 | 0.318883315 | (0.318878237, 0.318888003] | inside | 0.316383 / -0.197501 | -0.197501 | -0.197501 | 0.316350 |
| 1of4 | 0.05 | 0.313170004 | (0.313164926, 0.313174692] | inside | 0.181991 / -0.190063 | -0.190063 | -0.190063 | 0.181973 |
| 1of4 | 0.1 | 0.308627374 | (0.308622295, 0.308632061] | inside | 0.107786 / -0.175752 | -0.175752 | -0.175752 | 0.107776 |
| 2of4 | 0 | 0.451808471 | (0.451803393, 0.451813159] | inside | 0.005813 / -0.102740 | -0.102740 | -0.102740 | 0.024235 |
| 2of4 | 0.01 | 0.451775997 | (0.451770919, 0.451780685] | inside | 0.005629 / -0.100844 | -0.100844 | -0.100844 | 0.023417 |
| 2of4 | 0.05 | 0.451654807 | (0.451649729, 0.451659495] | inside | 0.004936 / -0.093190 | -0.093190 | -0.093190 | 0.020355 |
| 2of4 | 0.1 | 0.451521757 | (0.451516679, 0.451526444] | inside | 0.004152 / -0.083469 | -0.083469 | -0.083469 | 0.016949 |
| (2,1,1) q2 | 0 | 0.459929629 | (0.459924551, 0.459934317] | inside | 0.004844 / -0.070253 | -0.070253 | -0.070253 | 0.026025 |
| (2,1,1) q2 | 0.01 | 0.459918562 | (0.459913484, 0.459923249] | inside | 0.004716 / -0.068916 | -0.068916 | -0.068916 | 0.025304 |
| (2,1,1) q2 | 0.05 | 0.459876832 | (0.459871754, 0.459881519] | inside | 0.004219 / -0.063540 | -0.063540 | -0.063540 | 0.022527 |
| (2,1,1) q2 | 0.1 | 0.459830235 | (0.459825156, 0.459834922] | inside | 0.003632 / -0.056758 | -0.056758 | -0.056758 | 0.019282 |
| (2,1,1,1) q2 | 0 | 0.426717458 | (0.426712379, 0.426722145] | inside | 0.007641 / -0.133204 | -0.133204 | -0.133204 | 0.042090 |
| (2,1,1,1) q2 | 0.01 | 0.426617089 | (0.426612011, 0.426621776] | inside | 0.007346 / -0.130854 | -0.130854 | -0.130854 | 0.040292 |
| (2,1,1,1) q2 | 0.05 | 0.426248906 | (0.426243828, 0.426253594] | inside | 0.006270 / -0.121293 | -0.121293 | -0.121293 | 0.033839 |
| (2,1,1,1) q2 | 0.1 | 0.425855753 | (0.425850675, 0.425860440] | inside | 0.005119 / -0.109011 | -0.109011 | -0.109011 | 0.027133 |

Shift = bracket midpoint at p minus bracket midpoint at p = 0, with the formula's shift in brackets:

| rule | p = 0.01 | p = 0.05 | p = 0.10 |
|---|---|---|---|
| 1of2 | -1.232e-4 (formula -1.232e-4) | -5.750e-4 (formula -5.750e-4) | -1.057e-3 (formula -1.057e-3) |
| 1of3 | -6.938e-4 (formula -6.938e-4) | -3.031e-3 (formula -3.031e-3) | -5.233e-3 (formula -5.233e-3) |
| 1of4 | -1.947e-3 (formula -1.947e-3) | -7.660e-3 (formula -7.660e-3) | -1.220e-2 (formula -1.220e-2) |
| 2of4 | -3.247e-5 (formula -3.247e-5) | -1.537e-4 (formula -1.537e-4) | -2.867e-4 (formula -2.867e-4) |
| (2,1,1) q2 | -1.107e-5 (formula -1.107e-5) | -5.280e-5 (formula -5.280e-5) | -9.939e-5 (formula -9.939e-5) |
| (2,1,1,1) q2 | -1.004e-4 (formula -1.004e-4) | -4.686e-4 (formula -4.686e-4) | -8.617e-4 (formula -8.617e-4) |

**Caveat about the shift column:** the windows have the same offsets from the prediction in every cell, so every bracket sits at the same place relative to its prediction
and the measured midpoint shift equals the formula's shift by construction (to ~1e-9). What PyPhi tests is that the sign change lies within about ±5e-6 of the predicted
η\* in each of the 24 cells (and nowhere else in the window); the shift is therefore known to about 1e-5, not better.

## Amendment 1 (disclosed)

The protocol in the original `hypotheses.md` centred the window on the prediction, which put the first bisection midpoint exactly on the prediction, so the bracket's upper end was the
prediction and "inside" was close to automatic. A 3-cell `--quick` run showed this (brackets ending exactly at the prediction for 1of2 p = 0.1, 1of3 p = 0.05, 1of2 p = 0). Those values were not
used as evidence; the window was changed to [η\* − 0.0123, η\* + 0.0077] before the full run. The final `--quick` and full run use the amended window.

## Hypotheses

| | statement | result |
|---|---|---|
| H1 | predicted η\*(p) inside the bracket for all 18 cells with p > 0 | 18/18 — SUPPORTED |
| H2 | control: p = 0 brackets contain #1476's η\* (6 rules) | 6/6 — SUPPORTED |
| H3 | onset earlier for all 18 cells (bracket entirely below the p = 0 bracket for the three 1-of-n rules; midpoint below for the others) | 18/18 — SUPPORTED. The (2,1,1) q2, p = 0.01 shift (−1.1e-5) is about the bracket width; its brackets are disjoint here (0.459913484–0.459923249 vs 0.459924551–0.459934317) |
| H4 | midpoints fall strictly with p for all 6 rules | 6/6 — SUPPORTED |
| H5 | |shift| grows 1of2 < 1of3 < 1of4 at each p | 3/3 — SUPPORTED |
| H6 | at the upper end: Φ < −1e-9, equals effect φ, effect state 10…0, Φ = P1·log2(P1/F) within 1e-6 | 18/18 — SUPPORTED (largest difference between Φ and the formula 4.4e-16; Φ equals the effect φ exactly) |
| H7 | |shift| at p = 0.10 > 1e-3 for the 1-of-n rules, < 1e-3 for the other three | 1.057e-3, 5.233e-3, 1.220e-2 vs 2.867e-4, 9.94e-5, 8.617e-4 — SUPPORTED |
| H8 | cause φ at the upper end > 1e-9 | 18/18 (smallest +0.016949, 2of4 at p = 0.10) — SUPPORTED |

Prediction vs outcome: all predictions held, including the riskiest, H6 and H8. The cut at every upper end is the bipartition of S from all voters (one distinct cut per rule size, as at p = 0 in #1476):

```
cut 2 parts: {n0,n1n2n3n4} [[0 0 0 0 0]  [1 0 0 0 0]  [1 0 0 0 0]  [1 0 0 0 0]  [1 0 0 0 0]]
   cut 2 parts: {n0,n1n2n3} [[0 0 0 0]  [1 0 0 0]  [1 0 0 0]  [1 0 0 0]]
   cut 2 parts: {n0,n1n2} [[0 0 0]  [1 0 0]  [1 0 0]]
```

## Limits

State 0…0 only, ≤ 4 voters, three nonzero p values, hub output noise only (not voter-copy noise). Brackets are 1e-5 wide, so shifts below about 1e-5 would not be resolved
((2,1,1) q2 at p = 0.01 is the closest, −1.107e-5). The window offsets are the same in every cell (see the caveat above). Whether the equation holds at large p (0.2–0.5) was not tested; the
formula gives η\* = 0.407268 for 1of2 at p = 0.2 but this was not run in PyPhi.

Reproduce: `python -m org_frontier.studies.mixed_noise_onset.study --quick` (formula table, tpm identity, three PyPhi brackets, seconds);
`--compute --jobs 2` for all 24 cells (about 1.5 minutes on a busy box; cached).
