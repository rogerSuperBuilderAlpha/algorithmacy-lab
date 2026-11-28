# Under commit noise, a parity hub keeps a fixed share of its value, and a conjunctive hub's gain from one more person ends at a rate we could predict

All nine hypotheses were supported. Formulas fitted by hand to three points of earlier output predicted conjunctive-hub effect φ and cause φ in 73 of 73 new cells, and parity-hub effect φ and cause φ in 33 of 33 new cells (n = 2 to 7, noise 0.005 to 0.49). The parity hub's φ is exactly 2^(2−n) times the same noise factor g(p) = (1 − p)(1 + log2(1 − p)) that `noise_formula` found for "any yes", so each added person halves it at every noise rate. For the conjunctive hub, one more person raises φ only below a noise rate that falls with size; the five predicted rates were 0.321876, 0.109728, 0.039424, 0.015089 and 0.006070, and all 10 sign checks on either side of them came out as predicted.

Hypotheses were committed (`f54d25bc`) before any computation. The formulas were fitted to the stored `parity_vs_conjunctive_noise` sweep and one PyPhi inspection (three points for the conjunctive hub), disclosed in `hypotheses.md`. Exact IIT 4.0 φ, PyPhi pin `b78d0e342`, whole system at the all-ones state, hub-flip noise p as in `parity_vs_conjunctive_noise`.

## Formulas (g(p) = (1 − p)(1 + log2(1 − p)))

- Parity hub: effect φ = g(p); cause φ = 2^(2−n) · g(p); system φ = 2^(2−n) · g(p).
- Conjunctive hub: effect φ = (1 − p) · log2((1 − p) / (p + 2^(1−n)(1 − 2p))); with c = (1 − p) / (1 + (2^(n−1) − 2) p), cause φ = c · log2(c · 2^(n−1)); system φ = the smaller, which was the cause value in every cell.

## Scores

- **H1 SUPPORTED, 73/73.** Conjunctive effect φ equals the formula (n = 2..6 at 14 rates; n = 7 at 0.005, 0.01, 0.10).
- **H2 SUPPORTED, 73/73.** Conjunctive cause φ equals the formula.
- **H3 SUPPORTED, 73/73.** Cause φ ≤ effect φ, so system φ is the cause value.
- **H4 SUPPORTED, 33/33.** Parity effect φ equals g(p) (difference 0.0 in double precision).
- **H5 SUPPORTED, 33/33.** Parity cause φ equals 2^(2−n) · g(p) and equals system φ.
- **H6 SUPPORTED, 25/25.** Parity φ(n + 1)/φ(n) = 1/2 to 1e-9 in every pair.
- **H7 SUPPORTED, 10/10.** Sign of φ(n + 1) − φ(n) for the conjunctive hub (table below).
- **H8 SUPPORTED, 32/32.** Conjunctive system φ is larger than parity system φ at n = 3..6 and eight rates.
- **H9 SUPPORTED, 8/8.** The new computation reproduces the stored `sweep.csv` values at n = 3, 4 and p = 0.10, 0.25, both families.

## Values (system φ and effect φ)

| n | p | conjunctive φ | conjunctive effect φ | parity φ | parity effect φ |
|---:|---:|---:|---:|---:|---:|
| 3 | 0.01 | 1.899374 | 1.937362 | 0.487823 | 0.975645 |
| 3 | 0.1 | 1.188722 | 1.426466 | 0.381599 | 0.763197 |
| 3 | 0.3 | 0.353218 | 0.565148 | 0.169899 | 0.339799 |
| 3 | 0.49 | 0.011093 | 0.021965 | 0.007285 | 0.014570 |
| 4 | 0.01 | 2.709832 | 2.872422 | 0.243911 | 0.975645 |
| 4 | 0.1 | 1.220583 | 1.952933 | 0.190799 | 0.763197 |
| 4 | 0.3 | 0.250000 | 0.700000 | 0.084950 | 0.339799 |
| 4 | 0.49 | 0.006520 | 0.025690 | 0.003643 | 0.014570 |
| 5 | 0.01 | 3.296932 | 3.758502 | 0.121956 | 0.975645 |
| 5 | 0.1 | 0.969361 | 2.326466 | 0.095400 | 0.763197 |
| 5 | 0.3 | 0.149008 | 0.774841 | 0.042475 | 0.339799 |
| 5 | 0.49 | 0.003506 | 0.027560 | 0.001821 | 0.014570 |
| 6 | 0.01 | 3.508399 | 4.560919 | 0.060978 | 0.975645 |
| 6 | 0.1 | 0.640799 | 2.563197 | 0.047700 | 0.763197 |
| 6 | 0.3 | 0.081445 | 0.814449 | 0.021237 | 0.339799 |
| 6 | 0.49 | 0.001815 | 0.028497 | 0.000911 | 0.014570 |

n = 7 (all-ones state): conjunctive φ = 4.255867 at p = 0.005, 3.232476 at 0.01, 0.375000 at 0.10; parity φ = 0.023850 at 0.10.

## Does one more person help? (conjunctive hub)

Predicted rate at which φ(n + 1) = φ(n), and the observed change φ(n + 1) − φ(n) at the grid rate just below and just above it:

| step | predicted rate | change just below | change just above |
|---|---:|---:|---:|
| 2→3 | 0.321876 | 0.31: +0.006777 | 0.33: -0.003978 |
| 3→4 | 0.109728 | 0.1: +0.031861 | 0.12: -0.028007 |
| 4→5 | 0.039424 | 0.03: +0.123115 | 0.05: -0.095484 |
| 5→6 | 0.015089 | 0.01: +0.211468 | 0.02: -0.138183 |
| 6→7 | 0.00607 | 0.005: +0.110494 | 0.01: -0.275923 |

Parity is different: the change is always a halving (H6), so one more person always lowers φ for any noise rate in the tested range, 0.01 to 0.49, and at zero noise the earlier formula gives 2^(2−n) as well.

## Limits

Two hub families at the all-ones state, flip noise on the hub only, n ≤ 7, noise rates from 0.005 to 0.49. The formulas were fitted to a few earlier numbers, then confirmed on new cells; they are matched to PyPhi's output and are not derived from its definitions. No claim for other states or for noise on the people.

## Reproduce

```sh
python org_frontier/studies/hub_noise_laws/run.py --quick          # CI subset, ~4 s
python org_frontier/studies/hub_noise_laws/run.py --write          # full run, ~10 min with 3 workers on a loaded box
```
