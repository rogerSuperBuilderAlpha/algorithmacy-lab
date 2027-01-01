# Study 123 (Adversarial Robustness J): Common-Cause External Environment Confounder (n=5)

## Claim Under Attack
Can a shared external environment (Env -> Platform AND Env -> Users) create spurious positive phi_s in a one-way coopted system, either with Env conditioned as background or included in the system?

## Pre-Registered Hypotheses
1. H1: When Platform -> Users is one-way and Env drives both Platform and Users (no Users -> Env or Users -> Platform return), whole-system phi_s = 0.0 AND background-conditioned phi_s(Platform, Users | Env) = 0.0 under both IIT_4_0_2023 and IIT_4_0_2026.
2. H2: Closing the loop via Users -> Env (indirect environmental feedback!) restores strictly positive whole-system phi_s even with ZERO direct Users -> Platform edge, showing indirect ecological reciprocity counts as genuine reciprocity.
3. H3: PR #185 matches main (bffcf18e) within 1e-12 across all evaluations.
