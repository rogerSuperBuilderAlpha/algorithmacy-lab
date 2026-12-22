# Findings: Consensus Protocols and Quorum Thresholds in Triads (W, S, C)

Wave 172. PyPhi 2.0 main 929093f0, IIT_4_0_2026, eps = 0.05, c_eps(x) = (1-2eps) x + eps, exact minimal cm inferred from each TPM, 90 exact 3-node (W, S, C) systems (3 regimes x 5 S gates x q in {0, 0.2, 0.4, 0.6, 0.8, 1.0}). Row field x is q. Max stationary residual 1.3e-15. No exceptions, warnings or non-finite values.

Rules (baseline hybrid: W' <- 0.5 c_eps(C) + 0.5 c_eps(S); C' <- 0.5 c_eps(W) + 0.5 c_eps(S); S' <- gate_eps(W, C), MAJ = MAJ(W, S, C)). At adoption q both humans update as (1-q) hybrid + q c_eps(quorum target):
- UNANIMOUS_CONSENSUS_GATE: quorum = AND(W, S, C)
- TRIADIC_MAJORITY_RULE: quorum = MAJ(W, S, C)
- AI_VETO_SUPERMAJORITY: quorum = S AND (W OR C)

All three regimes are identical at q = 0. In every regime, at q = 1 both humans follow the same quorum target with independent noise, so P(W = C) = 0.905 for every gate.

## Answers

**Q1 (UNANIMOUS_CONSENSUS_GATE): 3-way unanimity does not strengthen {W, S, C}; it collapses the stationary distribution onto (0,0,0) and, at full adoption, onto empty complexes.** Mean pi(0,0,0) rises monotonically 0.359 -> 0.504 -> 0.629 -> 0.718 -> 0.776 -> 0.815, while pi(1,1,1) falls 0.296 -> 0.001 and mean P(W=1) falls 0.472 -> 0.051. Mean {W, S, C} complex mass falls from 63.9% at q = 0 to 39.3%, 40.0%, 27.6%, 29.3% and 0.0%; {W, C} rises to 53-63% for q = 0.2 to 0.8. At q = 1 the empty-complex mass is 97.1% on average (LITERACY 98.9%, AND 99.4%, OR 98.4%, XOR 98.4%, MAJ 90.4%), mean E_phi_s is about 0 (at most 4.9e-05), and strict TRUE_MACRO is 0.0%. Strict TRUE_MACRO is high at intermediate adoption (mean 98.6% at q = 0.6, 95.5% at q = 0.8). Mean alpha_S stays near baseline (34.6% -> 35.6%). So unanimity starves the triad of the "1" states it needs and ends in disintegration rather than stronger triadic integration.

**Q2 (TRIADIC_MAJORITY_RULE): equal-vote majority shifts causal share away from S, below 1/3, and moves the complex from {W, S, C} to {W, C} before collapsing at full adoption.** Mean alpha_S falls monotonically 34.6% -> 33.3% -> 32.1% -> 31.1% -> 30.3% -> 29.4%, while alpha_W and alpha_C each rise 32.7% -> 35.3%. For the MAJ gate alpha_S is exactly 1/3 at q = 1 (0.3333), but the other gates end lower (LITERACY 28.2%, AND/OR 27.5%, XOR 30.5%). Mean {W, S, C} falls from 63.9% to 0.0%, and mean {W, C} rises from 28.1% to 68.2%, 62.8%, 63.0% and 80.7% at q = 0.8. At q = 1 {W, C} drops to 4.7% and empty-complex mass is 80.4%; mean E_phi_s falls to 0 while mean E_Phi rises 9.55 -> 22.93. Stationary mass stays balanced (mean pi(0,0,0) 0.359 -> 0.466, pi(1,1,1) 0.296 -> 0.338). Majority rule therefore favours the human pair over S, but full adoption removes integration from the whole triad.

**Q3 (AI_VETO_SUPERMAJORITY): giving S a hard veto raises alpha_S relative to majority rule, but not relative to unanimity or the baseline.** At q = 1 mean alpha_S is 33.7% under the AI veto, versus 29.4% under majority rule (+4.3 points) and 35.6% under unanimity (-1.9 points); it is slightly below the baseline 34.6%. Across q, veto alpha_S stays between 33.7% and 34.9%. The veto does pull states toward 0: mean pi(0,0,0) rises 0.359 -> 0.754 and mean P(W=1) falls 0.472 -> 0.120, less extremely than unanimity. At q = 1 empty-complex mass is 82.7% (mean {W, C} 7.8%), and mean E_phi_s is 0.0030. Intermediate adoption favours {W, C} (mean 86.2% at q = 0.8). So the veto's main effect is structural collapse toward 0 and empty complexes, not a large transfer of causal share to S.

**Q4 (PyPhi 2.0 audit):** 90/90 systems completed; 0 exceptions, 0 warnings, 0 non-finite values; max stationary residual 1.28e-15. cm = ones vs minimal cm was checked on all 90 systems: phi_s is identical everywhere (max |delta phi_s| = 0). Phi differs in 4 systems: UNANIMOUS_CONSENSUS_GATE XOR q = 0.8 (0.80), TRIADIC_MAJORITY_RULE OR q = 1.0 (0.09) and XOR q = 0.8 (2.10), and AI_VETO_SUPERMAJORITY XOR q = 0.8 (0.19). This is the known cm over-specification sensitivity already reproduced in repros/repro_wave107_cm_overspecification_changes_phi.py, so no new reproducer was written.

# Wave 172 means over 5 S gates

| regime | q | aW | aS | aC | pi(0,0,0) | pi(1,1,1) | P(W=1) | P(W=C) | E_phi_s | E_Phi | TM strict | WC | WS | SC | WSC | S in complex | empty |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UNANIMOUS_CONSENSUS_GATE | 0.0 | 32.7% | 34.6% | 32.7% | 0.359 | 0.296 | 0.472 | 0.765 | 0.11828 | 9.55 | 21.4% | 28.1% | 4.0% | 4.0% | 63.9% | 75.9% | 0.0% |
| UNANIMOUS_CONSENSUS_GATE | 0.2 | 32.9% | 34.1% | 32.9% | 0.504 | 0.162 | 0.310 | 0.777 | 0.11324 | 9.04 | 45.1% | 53.6% | 3.6% | 3.6% | 39.3% | 50.2% | 0.0% |
| UNANIMOUS_CONSENSUS_GATE | 0.4 | 32.9% | 34.3% | 32.9% | 0.629 | 0.068 | 0.185 | 0.808 | 0.10229 | 7.34 | 59.9% | 53.1% | 3.4% | 3.4% | 40.0% | 50.1% | 0.0% |
| UNANIMOUS_CONSENSUS_GATE | 0.6 | 32.7% | 34.7% | 32.7% | 0.718 | 0.022 | 0.109 | 0.845 | 0.06689 | 6.88 | 98.6% | 63.4% | 4.2% | 4.2% | 27.6% | 38.7% | 0.7% |
| UNANIMOUS_CONSENSUS_GATE | 0.8 | 32.4% | 35.1% | 32.4% | 0.776 | 0.006 | 0.071 | 0.879 | 0.02924 | 4.92 | 95.5% | 58.2% | 4.0% | 4.0% | 29.3% | 39.7% | 0.3% |
| UNANIMOUS_CONSENSUS_GATE | 1.0 | 32.2% | 35.6% | 32.2% | 0.815 | 0.001 | 0.051 | 0.905 | 0.00002 | 2.74 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.9% | 97.1% |
| TRIADIC_MAJORITY_RULE | 0.0 | 32.7% | 34.6% | 32.7% | 0.359 | 0.296 | 0.472 | 0.765 | 0.11828 | 9.55 | 21.4% | 28.1% | 4.0% | 4.0% | 63.9% | 75.9% | 0.0% |
| TRIADIC_MAJORITY_RULE | 0.2 | 33.4% | 33.3% | 33.4% | 0.380 | 0.310 | 0.467 | 0.797 | 0.10492 | 10.63 | 27.7% | 68.2% | 3.2% | 3.2% | 25.4% | 35.2% | 0.0% |
| TRIADIC_MAJORITY_RULE | 0.4 | 34.0% | 32.1% | 34.0% | 0.403 | 0.319 | 0.458 | 0.827 | 0.09115 | 13.97 | 50.6% | 62.8% | 4.6% | 4.6% | 28.0% | 40.2% | 0.0% |
| TRIADIC_MAJORITY_RULE | 0.6 | 34.4% | 31.1% | 34.4% | 0.428 | 0.326 | 0.448 | 0.855 | 0.06310 | 17.72 | 35.5% | 63.0% | 3.8% | 3.8% | 17.0% | 27.2% | 0.0% |
| TRIADIC_MAJORITY_RULE | 0.8 | 34.9% | 30.3% | 34.9% | 0.451 | 0.332 | 0.439 | 0.881 | 0.03084 | 19.79 | 85.5% | 80.7% | 3.1% | 3.1% | 0.6% | 9.0% | 0.0% |
| TRIADIC_MAJORITY_RULE | 1.0 | 35.3% | 29.4% | 35.3% | 0.466 | 0.338 | 0.438 | 0.905 | 0.00000 | 22.93 | 12.3% | 4.7% | 3.8% | 3.8% | 0.0% | 7.6% | 80.4% |
| AI_VETO_SUPERMAJORITY | 0.0 | 32.7% | 34.6% | 32.7% | 0.359 | 0.296 | 0.472 | 0.765 | 0.11828 | 9.55 | 21.4% | 28.1% | 4.0% | 4.0% | 63.9% | 75.9% | 0.0% |
| AI_VETO_SUPERMAJORITY | 0.2 | 32.6% | 34.8% | 32.6% | 0.436 | 0.255 | 0.403 | 0.798 | 0.10917 | 9.53 | 55.1% | 66.7% | 3.6% | 3.6% | 26.1% | 36.8% | 0.0% |
| AI_VETO_SUPERMAJORITY | 0.4 | 32.6% | 34.9% | 32.6% | 0.518 | 0.207 | 0.329 | 0.828 | 0.09987 | 10.40 | 68.9% | 61.2% | 3.2% | 3.2% | 32.4% | 41.8% | 0.0% |
| AI_VETO_SUPERMAJORITY | 0.6 | 32.8% | 34.5% | 32.8% | 0.602 | 0.156 | 0.253 | 0.856 | 0.06864 | 11.21 | 60.6% | 80.0% | 3.5% | 3.5% | 10.9% | 20.6% | 1.4% |
| AI_VETO_SUPERMAJORITY | 0.8 | 33.0% | 33.9% | 33.0% | 0.682 | 0.107 | 0.182 | 0.882 | 0.03482 | 10.26 | 67.1% | 86.2% | 4.8% | 4.8% | 2.9% | 14.7% | 0.9% |
| AI_VETO_SUPERMAJORITY | 1.0 | 33.1% | 33.7% | 33.1% | 0.754 | 0.063 | 0.120 | 0.905 | 0.00296 | 7.74 | 15.7% | 7.8% | 3.8% | 3.8% | 1.6% | 9.2% | 82.7% |
