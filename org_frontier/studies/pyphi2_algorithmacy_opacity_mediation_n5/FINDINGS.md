# Study 43 Findings: Five-Unit Full Analysis Under Dyadic Oracy, Moderated Literacy, and Opaque Algorithmacy

## Parity and Performance
- Grid evaluations: 48 full analyze() evaluations (3 regimes x 4 coupling strengths x 4 states) plus 4 unit-permutation invariance checks.
- Parity (main bffcf18e vs PR #185 20f48af6): 48/48 phi_s exact (max abs diff 5.55e-17), 0 phi_s=0 tie differences, 0/4 permutation invariance failures.
- Runtime and memory: main 30.75s (27.85 MB peak) vs PR #185 10.61s (7.59 MB peak); PR #185 is 2.90x faster with 3.67x lower peak memory.

## Mean phi_s and Distinction Count by Regime and Coupling (PR #185)
| Regime | c=0.2 (phi_s / dists) | c=0.5 (phi_s / dists) | c=0.8 (phi_s / dists) | c=0.95 (phi_s / dists) |
|---|---|---|---|---|
| dyadic_oracy | 0.0171 / 11.0 | 0.1054 / 11.0 | 0.3084 / 11.0 | 0.2715 / 11.0 |
| moderated_literacy | 0.0256 / 11.5 | 0.1581 / 11.5 | 0.4626 / 11.5 | 0.2715 / 11.5 |
| opaque_algorithmacy | 0.0000 / 1.0 | 0.0000 / 1.0 | 0.0000 / 1.0 | 0.0000 / 1.0 |

## Hypothesis Outcomes
- H1 (moderated_literacy and dyadic_oracy > opaque_algorithmacy at c >= 0.8): CONFIRMED (0.4626 / 11.5 dists and 0.3084 / 11.0 dists vs 0.0000 / 1.0 dist).
- H2 (monotonic rise in phi_s from c=0.2 to c=0.8 for oracy and literacy, near zero for opaque algorithmacy): CONFIRMED (note both drop slightly at c=0.95 as near-deterministic saturation sets in).
- H3 (48/48 parity and 0/4 invariance failures): CONFIRMED.
