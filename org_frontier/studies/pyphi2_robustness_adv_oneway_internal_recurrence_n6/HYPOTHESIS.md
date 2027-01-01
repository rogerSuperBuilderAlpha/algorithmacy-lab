# Study 114 (Adversarial Robustness A): One-Way Cooptation with Rich Internal User Recurrence (n=6)

## Claim Under Attack
"One-way cooptation (platform -> mediator -> users, zero return edges) drives phi_s to 0.0."

## Pre-Registered Hypotheses
1. H1 (Whole-system falsification check): Even with strong bidirectional internal recurrence among the 4 coopted users (u2..u5), whole-system phi_s on all 6 units remains 0.0 under both IIT_4_0_2023 and IIT_4_0_2026 because the directed cut {u0,u1} <- {u2,u3,u4,u5} severs zero edges.
2. H2 (Sub-complex qualification / partial refutation of naive claim): Unlike the whole-system value, pyphi.compute.maximal_complex() finds a strictly positive autonomous 4-unit user complex {u2,u3,u4,u5} whose phi_s and big_phi grow with internal user coupling w_int, under BOTH IIT_4_0_2023 and IIT_4_0_2026.
3. H3 (Parity): PR #185 matches main (bffcf18e) on whole-system phi_s, maximal_complex units, and complex phi_s across all evaluations.
