# High-Resolution Bifurcation and Critical-Exponent Sweep (n = 6)

## Question

When a 6-unit governance network transitions from coercive cooptation (Threat or Blackmail) toward deliberative Reason as reciprocity weight w rises from 0.00 to 1.00, is the onset of whole-system integration at w_c a continuous power law (w - w_c)^beta or a discontinuous first-order jump? And how does the extinction of whole-system integration behave under revolving-door regulatory capture r in 0.00..1.00?

## Architecture

We run three fine-resolution sweeps on 6-unit governance substrates under both IIT_4_0_2023 and IIT_4_0_2026 (mip_search="EXACT"):
1. Threat to Reason: 26 steps w = 0.00, 0.04, ..., 1.00 on the canonical 3-tier Mobius platform (controllers [0,1], intermediaries [2,3], workers [4,5]).
2. Blackmail to Reason: 26 steps w = 0.00, 0.04, ..., 1.00 on the same 3-tier platform.
3. Revolving-door capture: 21 steps r = 0.00, 0.05, ..., 1.00 on the 6-unit regulatory triangle (industry [0,1], agency [2,3], public [4,5]), recording micro phi_s, maximal_complex(), and macro.complexes() cartel flip.

Each onset threshold is bracketed on the grid, bisected to 1e-4 precision, probed at w_c + {1e-4, 5e-4, 1e-3, 5e-3, 1e-2} to test continuity vs a first-order jump, and fit in log-log coordinates.

## Results (n = 6, d = 0 Unanimous State)

| Sweep | Formalism | Grid bracket | Refined w_c | Probe at +1e-4 | Transition type | Grid beta (R^2) | Local beta (R^2) |
| --- | --- | --- | ---: | ---: | --- | --- | --- |
| Threat -> Reason | IIT_4_0_2023 | 0.64 -> 0.68 | 0.644209 | 0.011871 | first-order jump | 1.5198 (0.9909) | 0.4455 (0.7376) |
| Threat -> Reason | IIT_4_0_2026 | 0.64 -> 0.68 | 0.644209 | 0.011871 | first-order jump | 1.5198 (0.9909) | 0.4455 (0.7376) |
| Blackmail -> Reason | IIT_4_0_2023 | 0.60 -> 0.64 | 0.623379 | 0.039767 | first-order jump | 0.9320 (0.8930) | 0.2182 (0.7669) |
| Blackmail -> Reason | IIT_4_0_2026 | 0.60 -> 0.64 | 0.623379 | 0.037887 | first-order jump | 0.9320 (0.8930) | 0.2275 (0.7932) |
| Revolving door (u = 1 - r) | IIT_4_0_2023 | 0.00 -> 0.05 | 0.000012 | 0.000031 | continuous power law | 1.2156 (0.9062) | 1.0388 (0.9995) |
| Revolving door (u = 1 - r) | IIT_4_0_2026 | 0.00 -> 0.05 | 0.000012 | 0.000031 | continuous power law | 1.2156 (0.9062) | 1.0388 (0.9995) |

## Key Findings

- Both coercive-to-deliberative transitions are discontinuous first-order jumps, not continuous power laws vanishing at w_c. At w_c + 1e-4, Threat -> Reason jumps immediately to phi_s = 0.011871 (w_c = 0.644209) and Blackmail -> Reason jumps to phi_s = 0.039767 under 2023 (0.037887 under 2026) at w_c = 0.623379. Because phi_s starts from a finite step, near-threshold log-log linearity breaks down (local R^2 = 0.74 to 0.79), whereas the wider post-critical grid (w > w_c) follows an effective scaling slope beta = 1.5198 (R^2 = 0.9909) for Threat -> Reason and beta = 0.9320 (R^2 = 0.8930) for Blackmail -> Reason.
- On the 21-step revolving-door sweep, both micro exclusion and macro cartel capture flip simultaneously at r_c = 0.75: between r = 0.70 and r = 0.75, whole-system phi_s drops 60.3 percent (0.273842 to 0.108623), maximal_complex() shrinks from [0,1,2,3,4,5] to industry-only [0,1] (0.158748), and the winning macro complex flips from [[0,2],[1,3],[4],[5]] (0.505026, public included) to the industry-agency cartel [[0,2],[1,3]] (0.408747, public excluded).
- As full capture approaches (u = 1 - r -> 0+), whole-system micro phi_s vanishes continuously along a clean linear power law: beta = 1.0388 with R^2 = 0.999455 across the local scaling window.

## Reproducing

Run:

```bash
python org_frontier/studies/pyphi2_reciprocity_bifurcation_exponents/study.py
```
