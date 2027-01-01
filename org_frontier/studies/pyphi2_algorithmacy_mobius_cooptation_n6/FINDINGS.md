# Study 42 Findings: Six-Unit Mobius Cooptation Spectrum Across Noise Temperatures

## Parity and Performance
- Grid evaluations: 96 SIA evaluations (4 regimes x 4 temperatures x 6 states) plus 4 unit-permutation invariance checks.
- Parity (main bffcf18e vs PR #185 20f48af6): 92/96 exact on phi_s within 1e-12; 96/96 exact on normalized_phi within 1e-12. The 4 phi_s differences (reason regime at T=0.7 and T=1.4, states (1,0,1,0,1,0) and (0,1,0,1,0,1)) are exact normalized_phi ties (0.01124898 at T=0.7, 0.00055300 at T=1.4) between a 9-cut 2-part partition and an 18-cut 4-part partition, where PR #185 selects the larger unnormalized phi (2.0x) under MAXIMUM_PHI tie-breaking while main selects the smaller unnormalized phi.
- Permutation invariance: 4/4 passed (0 failures).
- Runtime and memory: main 2.29s (10.35 MB peak) vs PR #185 1.95s (1.66 MB peak); PR #185 is 1.17x faster with 6.22x lower peak memory.

## Mean phi_s by Regime and Temperature (PR #185)
| Regime | T=0.4 | T=0.7 | T=1.0 | T=1.4 |
|---|---|---|---|---|
| threat | 0.000000 | 0.000000 | 0.000000 | 0.000000 |
| blackmail | 0.001531 | 0.001945 | 0.001677 | 0.001269 |
| inspiration | 0.050549 | 0.016119 | 0.014202 | 0.011428 |
| reason | 0.147289 | 0.101241 | 0.026372 | 0.004977 |

## Hypothesis Outcomes
- H1 (reason > threat at all temperatures): CONFIRMED.
- H2 (threat < blackmail < reason at T=0.7 and T=1.0): CONFIRMED.
- H3 (exact normalized_phi parity, 4/4 invariance, PR #185 faster and lower peak memory): CONFIRMED (with 4 main MAXIMUM_PHI tie-break differences fixed by PR #185).
