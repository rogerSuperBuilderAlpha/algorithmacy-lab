# Memory on a three-valued vote hub: the median stays flat under a lazy coordinator, and "all must agree" loses its core fast

Exact IIT 4.0 Φ on the multivalued overlay `third_party/pyphi_iit4_mv` (stock pin `b78d0e342` underneath).
Hypotheses pushed in `a6547db8` before computation. Control passed: λ = 0 gives median whole Φ 0.022209
and min 3.133882 (1e-6, `ternary_ordinal_noise`).

## Setup

Mediator S over three parties with values {0,1,2}; parties copy S. S commits the median or the min of
the parties' values, misreading each uniformly with total probability r = 0.1. A lazy node keeps its last
value with probability λ ∈ {0.1, 0.25, 0.5, 0.75}, on the mediator, the three parties, or all four nodes.
2 rules × 3 placements × 4 λ = 24 cases plus 2 controls, ~5 min.

## Whole Φ

| rule | placement | λ=0 | 0.1 | 0.25 | 0.5 | 0.75 |
|---|---|---:|---:|---:|---:|---:|
| median | mediator | 0.022209 | 0.022209 | 0.022209 | 0.022209 | 0.001694 |
| median | party | 0.022209 | 0.024699 | 0.029297 | 0.039425 | 0.050352 |
| median | all | 0.022209 | 0.020997 | 0.014572 | 0.012651 | 0.011283 |
| min | mediator | 3.133882 | 0.525813 | 0.329667 | 0.219778 | 0.013466 |
| min | party | 3.133882 | 2.891057 | 2.187000 | 1.230552 | 0.408985 |
| min | all | 3.133882 | 0.616632 | 0.262254 | 0.195868 | 0.095759 |

For the min hub the full group is the strongest unit under party laziness up to λ = 0.5 (whole Φ 2.891057,
2.187000, 1.230552), and not at 0.75 (a single party, 0.833333, beats it). Under mediator or all laziness
the full group is never the strongest unit for min at any λ ≥ 0.1; the strongest unit is {S,P1,P2}
(0.569545 mediator, 0.631139 all) at λ = 0.1, {S} (0.396119) at 0.25 under mediator laziness. For the
median hub, the strongest unit is never the full group; it is {S} under mediator laziness (0.151078 at
λ = 0.1 up to 0.871550 at 0.75) and a single party under party laziness from λ = 0.25 (0.131517 up to
0.833333).

## Scores

- **H1 REFUTED.** Min, lazy mediator: whole Φ falls strictly with λ (0.525813, 0.329667, 0.219778,
  0.013466), but at λ = 0.1 it is 16.8% of the λ = 0 value, not 30 to 60%.
- **H2 SUPPORTED.** Median, lazy mediator: 0.022209 at λ = 0.1 and 0.25, and also at 0.5.
- **H3 SUPPORTED.** Median, lazy parties at λ = 0.25: 0.029297 > 0.022209.
- **H4 REFUTED.** Min, lazy parties at λ = 0.1: 2.891057, not 3.133882 (the binary OR3 value did not move).
- **H5 SUPPORTED.** The median hub's strongest unit is never the full group, in all 12 median cases.
- **H6 SUPPORTED.** Min, all four lazy: below party-only laziness at every λ.

Descriptive (not pre-registered): median under a lazy mediator keeps its λ = 0 value exactly through
λ = 0.5 and falls to 0.001694 at 0.75, the same shape as the binary MAJ3 (0.026981 flat through 0.5,
0.003744 at 0.75). Min under lazy parties at λ = 0.25 is 2.187000 = 3 × 0.729000, an exact multiple we have
not explained.

## Limits

One noise level (r = 0.1), uniform misreading, three answer values, three parties, one rule family.
