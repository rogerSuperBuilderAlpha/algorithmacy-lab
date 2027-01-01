# Information Cascades and Sequential Herding Collapse (PyPhi 2.0)

## Question

How does causal integration differ across three epistemic collective designs: a one-way sequential herding cascade (0 -> 1 -> ... -> n-1), a symmetric conformist majority pool, and cross-cutting deliberative signal cross-checking? Which architecture sustains whole-collective integration when a single contrarian private signal (d = 1) enters the network?

## Architecture

At n = 6, the epistemic collective is grouped into three tiers: early movers [0, 1], mid-chain adopters [2, 3], and late observers [4, 5]. Three regimes are evaluated under both IIT_4_0_2023 and IIT_4_0_2026 (exact MIP search at n = 6) and scaled to n = 16 and 20 under IIT_4_0_2026 (mip_search="UPPER_BOUND"):
1. sequential_herding_cascade: one-way chain copying the immediate predecessor while ignoring downstream feedback.
2. conformist_majority_pool: bidirectional peer majority ring with ferromagnetic consensus alignment.
3. deliberative_signal_crosscheck: cross-cutting private-signal deliberative synthesis on a canonical Mobius heterarchy (noisy parity with eps = 0.12 and 10% self-persistence).

## Results (n = 6 Exact, IIT_4_0_2026)

| Regime | phi_s (d=0) | phi_s (d=1 contrarian) | Maximal complex | Macro winner (phi) | AC forward-backward asym |
| --- | ---: | ---: | --- | --- | ---: |
| sequential_herding_cascade | 0.000000 | 0.000000 | [0] | [[0]] (0.151603) | +1.0000 |
| conformist_majority_pool | 0.250503 | 0.000000 | [0,1,2,3,4,5] | [[0],[1],[2],[3],[4],[5]] (0.250503) | 0.0000 |
| deliberative_signal_crosscheck | 0.372129 | 0.000000 | [0,1,2,3,4,5] | [[0],[1],[2],[3],[4],[5]] (0.372129) | 0.0000 |

IIT_4_0_2023 matches IIT_4_0_2026 on micro phi_s and maximal complex membership across all three regimes.

## Large-Scale Scaling (n = 16, 20; UPPER_BOUND, IIT_4_0_2026)

| n | Regime | phi_s (d=0) | cert (d=0) | phi_s (d=1 contrarian) | cert (d=1) |
| ---: | --- | ---: | --- | ---: | --- |
| 16 | sequential_herding_cascade | 0.000000 | False | 0.000000 | False |
| 16 | conformist_majority_pool | 0.020183 | False | 0.000000 | False |
| 16 | deliberative_signal_crosscheck | 0.344828 | False | 0.205828 | False |
| 20 | sequential_herding_cascade | 0.000000 | False | 0.000000 | False |
| 20 | conformist_majority_pool | 0.007385 | False | 0.000000 | False |
| 20 | deliberative_signal_crosscheck | 0.366910 | False | 0.112986 | False |

## Key Findings

1. In sequential_herding_cascade, whole-collective phi_s is 0.000000 at every scale. Only the first mover [0] forms a trivial complex (macro [[0]], phi = 0.151603), and actual causation is strictly one-way forward (+1.0000).
2. A conformist_majority_pool achieves positive integration at unanimous consensus (0.250503 at n = 6), yet decays sharply with scale (0.020183 at n = 16, 0.007385 at n = 20) and collapses to 0.000000 under a single contrarian signal (d = 1) at every scale.
3. Only deliberative_signal_crosscheck sustains high integration at scale (0.372129 at n = 6, 0.344828 at n = 16, 0.366910 at n = 20: 17.1x conformist pooling at n = 16 and 49.7x at n = 20) and survives a single contrarian signal (d = 1) at scale (0.205828 at n = 16, 0.112986 at n = 20).

## Reproduction

```bash
python org_frontier/studies/pyphi2_information_cascade_herding/study.py
```
