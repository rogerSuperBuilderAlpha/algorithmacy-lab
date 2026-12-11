# Findings: switch drivers

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed before any census value was computed (one
disclosed state-level probe of AND_g04 beforehand; see there). All numbers from `run.py --write`
(results/results.json), PyPhi IIT 4.0 (pin `b78d0e342`), PHI_EPS = 1e-9. Whole Φ is the maximum full-group φ
over reachable states, the same definition as `gate_census`. Values for drivers P and R1 are the published
`gate_census` and `gate_census_r1` results. The two new drivers are R2 (G' = R2) and C1 (G' = C1), 48 forms each.

The `--quick` run (two forms, drivers P, R1, R2, C1) was run before the full census, so AND_g04 and XOR_g08
were seen first: AND_g04 gives 0.415037, 0.830075, 0, 0 and XOR_g08 gives 0.5, 2.0, 1.0, 0.5.

## Hypotheses

- H1 (mechanical): **SUPPORTED**. Under driver P, R1 = G at every reachable state of all 48 forms; under
  driver R1, 48 of 48 forms have a reachable state with R1 ≠ G (threshold was 40).
- H2 (R2, ≥ 10 of 12 XOR forms reach 2.0): **REFUTED**, 0 of 12.
- H3 (C1, ≥ 10 of 12 XOR forms reach 2.0): **REFUTED**, 0 of 12.
- H4 (R2, all 4 single-odd forms at 0.830075): **REFUTED**, 0 of 4 (all four drop to 0).
- H5 (C1, all 4 single-odd forms at 0.830075): **REFUTED**, 0 of 4 (all four drop to 0).
- H6 (zero/non-zero pattern as driver P in ≥ 40 of 48): **REFUTED**, 38 of 48 for each of R2 and C1.

Candidate verdict: **REFUTED** (all four of H2–H5 failed; the rule was refuted if two or more failed).
This is the fifth pre-registered explanation of the R1 gain to fail (delay, loop membership, echo,
reachable states, now twin redundancy).

## What the census shows

Whole Φ for the 48 forms, grouped by the four values (driver P, R1, R2, C1):

| forms | P | R1 | R2 | C1 | count |
|---|---:|---:|---:|---:|---:|
| 8 AND, 8 OR and 4 XOR forms, zero under every driver | 0 | 0 | 0 | 0 | 20 |
| single-odd AND/OR (AND_g04, g11; OR_g02, g13) | 0.415037 | 0.830075 | 0 | 0 | 4 |
| XOR g05, g10 | 0.5 | 2.0 | 0 | 0 | 2 |
| other non-zero XOR | 0.5 | 2.0 | 1.0 | 0.5 | 10 |
| AND/OR g05, g10 | 2.0 | 2.0 | 0 | 0 | 4 |
| AND/OR g06, g09 | 2.0 | 2.0 | 1.0 | 1.0 | 4 |
| AND/OR g07, g08 (AND); g01, g14 (OR) | 2.0 | 2.0 | 2.0 | 2.0 | 4 |

Under driver R2, 10 forms change zero/non-zero
status against driver P (AND_g04, g05, g10, g11; OR_g02, g05, g10, g13; XOR_g05, g10); under C1 the same 10.
Counting all value changes against driver P: 24 forms differ under R2 and 14 under C1.

## Post hoc (not pre-registered)

- The 10 XOR forms that stay non-zero under all four drivers form a ladder of whole Φ: 0.5 (driver P),
  2.0 (R1), 1.0 (R2), 0.5 (C1). Neither new driver reproduces the R1 value, and driver C1 gives the same value
  as driver P. That is the opposite of what the twin candidate said, since under C1 the switch is not a twin of
  R1 and nothing rises.
- The 12 forms whose whole Φ is 2.0 under driver P do not rise under R1 (2.0 → 2.0), so the R1 gain is
  specific to forms that sat below 2.0.
- 2.0 appears to be a ceiling for these 48 forms: no form in any driver column exceeds 2.0.

## Limits

Binary, deterministic, synchronous; five nodes; drivers R2 and C1 are the only untested single-node drivers
(G reading itself or the gate is not covered); full-group φ only; ties at 1e-9.
