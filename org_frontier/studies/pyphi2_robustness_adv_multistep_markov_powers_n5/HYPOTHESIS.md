# Study 136 (Adversarial Robustness W): Multi-Timescale Markov Power Robustness P^t (t=1, 2, 3, 4, 8)

## Pre-Registered Hypotheses
1. H1: For strictly one-way n=5 systems (Ising and noisy-XOR), whole-system phi_s remains 0.0 for all Markov powers t in {1, 2, 3, 4, 8} under both 2023 and 2026, because block-triangular causal structure is closed under matrix powers.
2. H2: For reciprocal n=5 systems, phi_s(P^t) decays toward 0 with t as the Markov chain mixes; near-deterministic noisy-XOR (eps=0.02) exhibits a 2026 vs 2023 inversion at t=1 (small 2026 phi_s that initially RISES at t=2 as multi-step noise accumulates, an effective multi-step stochastic resonance!), whereas 2023 decays monotonically from t=1.
3. H3: PR #185 matches main (bffcf18e) within 1e-12 across all evaluations.
