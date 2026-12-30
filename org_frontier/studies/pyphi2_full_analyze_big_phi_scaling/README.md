# PyPhi 2.0 Study: Full analyze() Distinction and Relation Structure Scaling

## Question

How do exact IIT 4.0 cause-effect structure quantities (system integration phi_s, total structure phi big_phi, distinction count |D|, relation count |R|, and the ratio big_phi / phi_s) scale with system size n = 3, 4, 5, 6 across four canonical governance architectures under IIT_4_0_2023 and IIT_4_0_2026?

## Architectures and Protocol

We run exact pyphi.analyze() and Substrate.maximal_complex() on PyPhi PR #187 (404a74b81) across n = 3, 4, 5, 6 in both consensus (d = 0) and single-unit dissent (d = 1) states (64 exact analyses total):

1. coercive_one_way: one-way forcing cascade (unit 0 self-reinforces, unit u follows u - 1, noise eps = 0.05).
2. conformist_ising_ring: symmetric ferromagnetic 2-neighbor Ising ring (beta = 1.5).
3. deliberative_parity_ring: 2-neighbor XOR parity ring (eps = 0.05).
4. mobius_heterarchy: cross-cutting XOR heterarchy that breaks even/odd bipartite parity decoupling (eps = 0.05).

## Verified Findings (Consensus d = 0)

| n | Architecture | phi_s (2023) | phi_s (2026) | big_phi (2023 & 2026) | |D| | |R| | max deg | big_phi / phi_s (2023) | big_phi / phi_s (2026) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | coercive_one_way | 0.0000 | 0.0000 | 2.6391 | 2 | 2 | 2 | n/a | n/a |
| 3 | conformist_ising_ring | 0.4715 | 0.0107 | 12.6839 | 7 | 37 | 4 | 26.90 | 1183.75 |
| 3 | deliberative_parity_ring | 1.3776 | 0.2220 | 8.1046 | 4 | 15 | 4 | 5.88 | 36.51 |
| 3 | mobius_heterarchy | 1.3776 | 0.2220 | 8.1046 | 4 | 15 | 4 | 5.88 | 36.51 |
| 4 | coercive_one_way | 0.0000 | 0.0000 | 3.9586 | 3 | 3 | 2 | n/a | n/a |
| 4 | conformist_ising_ring | 0.7333 | 0.0143 | 10.4225 | 6 | 14 | 3 | 14.21 | 729.53 |
| 4 | deliberative_parity_ring | 0.4604 | 0.2960 | 3.6938 | 2 | 2 | 1 | 8.02 | 12.48 |
| 4 | mobius_heterarchy | 0.8334 | 0.2960 | 5.6929 | 4 | 15 | 4 | 6.83 | 19.23 |
| 5 | coercive_one_way | 0.0000 | 0.0000 | 5.2782 | 4 | 4 | 2 | n/a | n/a |
| 5 | conformist_ising_ring | 0.6427 | 0.0179 | 213.6231 | 21 | 2401 | 9 | 332.39 | 11962.13 |
| 5 | deliberative_parity_ring | 0.9010 | 0.3700 | 3126.2553 | 16 | 28863 | 13 | 3469.74 | 8449.27 |
| 5 | mobius_heterarchy | 1.3515 | 0.3700 | 12383.9639 | 16 | 63482 | 15 | 9163.06 | 33469.91 |
| 6 | coercive_one_way | 0.0000 | 0.0000 | 6.5977 | 5 | 5 | 2 | n/a | n/a |
| 6 | conformist_ising_ring | 0.5371 | 0.0214 | 25.3677 | 14 | 74 | 4 | 47.23 | 1183.75 |
| 6 | deliberative_parity_ring | 0.4554 | 0.4440 | 16.2092 | 8 | 30 | 4 | 35.59 | 36.51 |
| 6 | mobius_heterarchy | 1.7779 | 0.4440 | 3007827.8141 | 25 | 25165811 | 23 | 1691768.38 | 6774333.74 |

## Key Conclusions

1. Exact 2023 vs 2026 CES invariance: across all 64 exact analyses, big_phi, |D|, and |R| match identically between IIT_4_0_2023 and IIT_4_0_2026 (max_big_phi_diff = 0.0). The 2026 formalism alters system-level phi_s through the intrinsic-information cap while leaving the cause-effect structure unchanged, which inflates big_phi / phi_s by up to 44x on low-entropy conformist Ising rings.
2. Super-exponential relation divergence on non-bipartite deliberative architectures: at n = 3 and n = 4, the conformist Ising ring has larger big_phi than the deliberative architectures. Starting at n = 5, full-rank deliberative architectures overtake the Ising ring sharply: deliberative_parity_ring reaches 14.63x Ising big_phi (3126.26 vs 213.62) and mobius_heterarchy reaches 57.97x (12383.96, 63482 relations).
3. Even-n bipartite parity bottleneck vs Mobius twist at n = 6: a 2-neighbor parity ring splits into two even/odd sub-lattices at even n, capping it at |D| = 8, |R| = 30, and big_phi = 16.21 at n = 6. The cross-tier Mobius twist keeps the network non-bipartite and full-rank, reaching |D| = 25, |R| = 25,165,811 (max relation degree 23), and big_phi = 3,007,827.81 (118,569x the Ising ring).
4. Reducible candidate warning: coercive_one_way has phi_s = 0.0000 and fails maximal-complex inclusion at every size, yet pyphi.analyze() still computes a raw candidate big_phi (2.64 to 6.60). Reporting big_phi requires first verifying phi_s > 0 and maximal-complex status.

## Reproduction

```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python study.py
```
