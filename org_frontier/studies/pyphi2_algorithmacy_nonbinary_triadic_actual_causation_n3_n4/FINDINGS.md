# Study 45 Findings: Non-Binary Triadic Platform Mediation under IIT 4.0 and Actual Causation

- PyPhi versions: main (2.0.0rc5.dev338+gbffcf18ea) vs PR #185 (2.0.0rc5.dev1306+g20f48af6b)
- Performance: PR #185 ran in 97.569s (peak 3.744 MB) vs main 579.649s (peak 33.915 MB): 5.94x faster, 9.06x less peak memory.
- Exact parity (36 evaluations across ternary n=3 and mixed-arity (2,3,2,2) n=4): max diff phi_s=1.11e-16, ac_alpha=2.20e-13, sum_cause=3.75e-13, sum_effect=2.49e-13.
- Cyclic state-relabeling invariance (6 checks, 0->1->2->0 on ternary mediator): max diff main=2.22e-16, PR #185=1.78e-15 (0 failures).

## Mean IIT 4.0 phi_s and AC 2019 Actual Causation by Regime
| Regime | Mean phi_s | Mean AC sia_alpha | Mean sum_cause | Mean sum_effect |
|---|---:|---:|---:|---:|
| dyadic_oracy | 0.120278 | 1.563329 | 4.642943 | 3.473821 |
| moderated_literacy | 0.573712 | 2.296908 | 5.100601 | 4.004435 |
| opaque_algorithmacy | 0.000000 | 0.000000 | 2.589341 | 2.331343 |

## Hypothesis Verdicts
- H1 (moderated_literacy and dyadic_oracy > opaque_algorithmacy in phi_s): CONFIRMED
- H2 (moderated_literacy > opaque_algorithmacy in AC sia_alpha): CONFIRMED
- H3 (PR #185 parity <= 1e-12 and 6/6 cyclic relabeling invariance): CONFIRMED
