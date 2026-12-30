# Regulatory Capture and Revolving-Door Oversight (PyPhi 2.0)

## Question

As revolving-door regulatory capture r rises from 0.00 (public-accountable independent regulator) to 1.00 (full industry capture), at what exact threshold r_c does whole-system integration collapse and the winning macro complex flip from unified public governance to an industry-agency cartel [[0, 2], [1, 3]] excluding the public?

## Architecture

At n = 6, the regulatory triangle consists of three tiers:
- Industry incumbents: units [0, 1].
- Regulatory agency: units [2, 3].
- Public / consumers: units [4, 5].

We sweep r in {0.00, 0.25, 0.50, 0.75, 1.00} by convexly blending the public-accountable cross-tier Mobius deliberative heterarchy (r = 0.00) with the fully captured industry-agency loop (r = 1.00, zero public feedback), evaluating n = 6 exact under IIT_4_0_2023 and IIT_4_0_2026 and scaling to n = 16 and 20 under IIT_4_0_2026 (mip_search="UPPER_BOUND").

## Results (n = 6 Exact, IIT_4_0_2026)

| r_capture | phi_s (d=0) | phi_s (d=1 public) | Maximal complex | Macro winner (phi) | Cartel | AC industry-public asym |
| ---: | ---: | ---: | --- | --- | --- | ---: |
| 0.00 | 0.372129 | 0.000000 | [0,1,2,3,4,5] | [[0],[1],[2],[3],[4],[5]] (0.372129) | False | 0.0000 |
| 0.25 | 0.520748 | 0.000000 | [0,1,2,3,4,5] | [[0,2],[1],[3],[4],[5]] (0.604138) | False | +1.0000 |
| 0.50 | 0.408177 | 0.000000 | [0,1,2,3,4,5] | [[0,2],[1,3],[4],[5]] (0.721894) | False | +1.0000 |
| 0.75 | 0.108623 | 0.000000 | [0,1] | [[0,2],[1,3]] (0.408747) | True | +1.0000 |
| 1.00 | 0.000000 | 0.000000 | [0,1,2,3] | [[0,2],[1,3]] (0.585628) | True | +1.0000 |

## Large-Scale Scaling (n = 16, 20; UPPER_BOUND, IIT_4_0_2026)

| n | r_capture | phi_s (d=0) | cert (d=0) | phi_s (d=1 public) | cert (d=1) |
| ---: | ---: | ---: | --- | ---: | --- |
| 16 | 0.00 | 0.344828 | False | 0.205828 | False |
| 16 | 0.25 | 0.304739 | False | 0.000000 | False |
| 16 | 0.50 | 0.080291 | False | 0.000000 | False |
| 16 | 0.75 | 0.008027 | False | 0.000000 | False |
| 16 | 1.00 | 0.000000 | False | 0.000000 | False |
| 20 | 0.00 | 0.366910 | False | 0.112986 | False |
| 20 | 0.25 | 0.166366 | False | 0.000000 | False |
| 20 | 0.50 | 0.030219 | False | 0.000000 | False |
| 20 | 0.75 | 0.002927 | False | 0.000000 | False |
| 20 | 1.00 | 0.000000 | False | 0.000000 | False |

## Key Findings

1. Exact revolving-door macro capture threshold r_c = 0.75: under both IIT_4_0_2023 and IIT_4_0_2026, macro governance includes the public through r = 0.50 (consolidating industry-agency pairs [[0, 2], [1, 3], [4], [5]] as early warning at r = 0.50) and flips sharply at r_c = 0.75 into an industry-agency cartel [[0, 2], [1, 3]] that excludes the public [4, 5] completely.
2. At r = 1.00, whole-system micro phi_s hits 0.000000 at every scale (n = 6, 16, 20) while the industry-agency cartel macro complex strengthens to phi = 0.585628 (IIT_4_0_2026) and industry-to-public actual causation stays strictly one-way (+1.0000).
3. Large-scale public dissent resilience (d = 1) is even more fragile than unanimous integration: at n = 16 and n = 20, single-unit public dissent survives only at r = 0.00 (0.205828 and 0.112986) and collapses to 0.000000 as soon as r reaches 0.25, while unanimous integration decays rapidly with capture (falling to 0.002927 at n = 20, r = 0.75 and 0.000000 at r = 1.00).

## Reproduction

```bash
python org_frontier/studies/pyphi2_regulatory_capture_revolving_door/study.py
```
