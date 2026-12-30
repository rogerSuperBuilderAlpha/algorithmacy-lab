# PyPhi 2.0 Study: Hoel Effective Information (EI) and Shannon Entropy vs IIT 4.0

## Question

Can a coercive one-way organization achieve high Hoel Effective Information (EI) and high Determinism while having IIT 4.0 system integration phi_s = 0.0000? How do EI, Determinism, Degeneracy, stationary Shannon Entropy H(X), and stationary mutual information separate from IIT 4.0 phi_s and big_phi across n = 4, 5, 6?

## Protocol

Across n = 4, 5, 6 and five canonical governance regimes (coercive_one_way, pure_blackmail, conformist_ising, deliberative_parity, mobius_heterarchy; eps = 0.05, Ising beta = 1.5), we construct the exact state-by-state Markov transition matrix P and compute:
- Hoel Effective Information EI = I(U_t; X_{t+1}) = H(E_D) - mean_s H(P(.|s)) under uniform intervention U_t (verified against EI = Determinism - Degeneracy to < 1e-11).
- Exact stationary distribution pi, Shannon Entropy H(X), and stationary mutual information I(X_t; X_{t+1}).
- Exact IIT_4_0_2026 and IIT_4_0_2023 phi_s (plus full pyphi.analyze() big_phi at n = 4, 5).

## Verified Findings

| n | Regime | EI (bits) | Det (norm) | Deg (bits) | H(X) (bits) | phi_s (2026) | phi_s (2023) | big_phi (2026) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 4 | coercive_one_way | 2.3074 | 0.714 | 0.5471 | 2.7896 | 0.0000 | 0.0000 | 3.9586 |
| 4 | pure_blackmail | 1.8568 | 0.714 | 0.9976 | 2.5246 | 0.0000 | 0.0000 | 7.4739 |
| 4 | conformist_ising | 1.5804 | 0.488 | 0.3697 | 2.1585 | 0.0143 | 0.7333 | 10.4225 |
| 4 | deliberative_parity | 1.7603 | 0.714 | 1.0941 | 1.9288 | 0.2960 | 0.4604 | 3.6938 |
| 4 | mobius_heterarchy | 2.3074 | 0.714 | 0.5471 | 3.0253 | 0.2960 | 0.8334 | 5.6929 |
| 5 | coercive_one_way | 3.0210 | 0.714 | 0.5471 | 3.5807 | 0.0000 | 0.0000 | 5.2782 |
| 5 | pure_blackmail | 2.2364 | 0.714 | 1.3316 | 3.0685 | 0.0000 | 0.0000 | 11.6710 |
| 5 | conformist_ising | 2.1993 | 0.488 | 0.2383 | 1.7404 | 0.0179 | 0.6427 | 213.6231 |
| 5 | deliberative_parity | 3.2994 | 0.714 | 0.2687 | 4.7313 | 0.3700 | 0.9010 | 3126.2553 |
| 5 | mobius_heterarchy | 3.2994 | 0.714 | 0.2687 | 4.7313 | 0.3700 | 1.3515 | 12383.9639 |
| 6 | coercive_one_way | 3.7346 | 0.714 | 0.5471 | 4.4247 | 0.0000 | 0.0000 | n/a |
| 6 | pure_blackmail | 2.6122 | 0.714 | 1.6695 | 3.6304 | 0.0000 | 0.0000 | n/a |
| 6 | conformist_ising | 2.6901 | 0.488 | 0.2350 | 2.4673 | 0.0214 | 0.5371 | n/a |
| 6 | deliberative_parity | 3.4263 | 0.714 | 0.8553 | 5.1447 | 0.4440 | 0.4554 | n/a |
| 6 | mobius_heterarchy | 4.0670 | 0.714 | 0.2146 | 5.6372 | 0.4440 | 1.7779 | n/a |

## Key Conclusions

1. Pre-registered answer is yes: coercive_one_way achieves high Effective Information (2.3074 bits at n = 4, 3.0210 at n = 5, 3.7346 at n = 6) and high Determinism (0.7136 normalized at every n) while having phi_s = 0.0000 under both IIT_4_0_2026 and IIT_4_0_2023.
2. Exact EI tie with total IIT dissociation at n = 4: coercive_one_way and mobius_heterarchy have identical EI (2.3074 bits), Determinism (2.8544 bits), and Degeneracy (0.5471 bits), yet coercive_one_way has phi_s = 0.0000 while mobius_heterarchy has phi_s(2026) = 0.2960 (phi_s(2023) = 0.8334).
3. Coercive EI exceeds integrated architectures across every n: coercive_one_way beats conformist_ising in EI by 1.37x to 1.46x at all three sizes, and at n = 6 beats deliberative_parity (3.7346 vs 3.4263 bits). Even pure_blackmail (phi_s = 0.0000) beats conformist_ising in EI at n = 4 and n = 5.
4. Identical EI, different structure at n = 5: deliberative_parity and mobius_heterarchy share identical EI (3.2994 bits), H(X) (4.7313 bits), and stationary MI (3.2994 bits), yet mobius_heterarchy has 1.50x higher phi_s(2023) and 3.96x higher big_phi (12383.96 vs 3126.26).
5. Mechanism of separation: Hoel EI measures whole-system determinism minus degeneracy under uniform intervention and is blind to cut-reducibility. IIT 4.0 phi_s measures irreducibility across the minimum information partition, separating top-down deterministic chains from genuinely co-governed organizations.

## Reproduction

```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python study.py
```
