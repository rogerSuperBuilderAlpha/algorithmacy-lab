# Findings: Cross-Triad Spillover and Shared AI Hub (W1, C1, S, W2)

Wave 163. PyPhi 2.0 main 929093f0, IIT_4_0_2026, eps = 0.05, p_noisy = (1-2eps) x + eps on every node, exact minimal cm inferred from each TPM, 60 exact 4-node systems (3 regimes x 5 S gates x coupling p in {0, 0.33, 0.67, 1.0}). Node order W1, C1, S, W2. Row field x is p. Max stationary residual 2.3e-15. No exceptions, warnings or non-finite values.

Rules (gate on two inputs; MAJ = majority including S's own state):
- SHARED_MODEL_CROSS_TRAINING: W1' <- (1-p) C1 + p S; C1' <- (1-p) W1 + p S; W2' <- S; S' <- E[gate] on (W1, (1-p) C1 + p W2)
- SILOED_TEAM_VS_SHARED_AI_BRIDGE: W1' <- (1-p) C1 + p S; C1' <- (1-p) W1 + p S; W2' <- S; S' <- E[gate] on ((1-p) W1 + p C1, (1-p) C1 + p W2)
- EXTERNAL_CAPTURE_VIA_SHARED_HUB: W1', C1' <- S; W2' <- 0.8 W2 + 0.2 S; S' <- (1-p) gate(W1, C1) + p W2

E_phi_W1C1 is the pi-weighted phi of the internal-team complex {W1, C1} as reported by Substrate.complexes. At p = 0 the first two regimes are identical (internal peer dyad, S reads (W1, C1), W2 copies S but nothing reads W2).

## Answers

**Q1 (SHARED_MODEL_CROSS_TRAINING): routing through the shared hub shatters the internal team {W1, C1}; it does not merge all four nodes into one {W1, C1, S, W2} complex.** At p = 0 the internal team {W1, C1} is a complex in 100% of stationary mass in every gate (E_phi_W1C1 0.148). At p = 0.33 it is still present in a mean 39.7%, mostly alongside S ({W1, C1, S} mean 59.0%). At p = 0.67 {W1, C1} is still present in a mean 56.1% (AND/OR 82.8%, MAJ 86.2%) but LITERACY loses it (0.0%, replaced by {W1, C1, S} 52.4% and {W1, S} 47.6%). At p = 1.0 {W1, C1} is gone (0.0% in all gates, E_phi_W1C1 0): C1 is no longer read by anyone, and the main complex is {W1, S, W2} (LITERACY and XOR 90.5%). The four-node complex {W1, C1, S, W2} appears only in XOR at p = 0.67 (45.3%) and AND/OR at p = 0.67 (3.6%); mean 10.5% at p = 0.67 and 0.0% at p = 1.0. Causal share confirms the asymmetry: mean alpha_C1 falls from 30.9% to 12.5%, while alpha_W1 ends at 20.3%, equal to alpha_W2 (20.3%), and alpha_S rises from 26.7% to 46.8%. Strict TRUE_MACRO peaks at intermediate coupling (mean 71.7% at p = 0.33) and is 27.9% at p = 1.0.

**Q2 (SILOED_TEAM_VS_SHARED_AI_BRIDGE): S does bridge the silo in alignment, but only by absorbing the team; {W1, C1} survives partially at intermediate p and disappears at full bridging, while alpha_S rises steadily.** Mean P(W1 = W2) rises from 0.631 (p = 0) to 0.763, 0.832 and 0.905 (p = 1), and mean P(W1 = C1) rises from 0.500 to 0.905. {W1, C1} stays present in a mean 41.7% at p = 0.33 and 49.4% at p = 0.67 (E_phi_W1C1 0.161 and 0.069), but at p = 1.0 it is 0.0% in every gate and C1 takes its place in {C1, S, W2} (LITERACY, XOR 90.5%). Mean alpha_S rises 26.7% -> 32.2% -> 38.4% -> 46.8%, while the internal team's share alpha_W1 + alpha_C1 falls 61.9% -> 32.8%. Bridging therefore transfers causal share to S at every step. Strict TRUE_MACRO is very high at intermediate bridging (mean 99.2% at p = 0.67) and 27.9% at p = 1.0. The siloed and cross-training regimes behave almost the same; the difference is which internal member is dropped at p = 1 (C1 in cross-training, W1 in the bridge, where S reads (C1, W2)).

**Q3 (EXTERNAL_CAPTURE_VIA_SHARED_HUB): W2 outweighs each internal member from p = 0.33 and the whole internal team from p = 1.0; S's share stays roughly constant.** Mean alpha_W2 rises 20.9% -> 27.0% -> 31.0% -> 35.0%, while each of alpha_W1 and alpha_C1 falls 20.4% -> 18.4% -> 15.7% -> 12.6%, and alpha_W1 + alpha_C1 falls 40.8% -> 25.2%. So alpha_W2 exceeds each internal member already at p = 0.33 and exceeds alpha_W1 + alpha_C1 at p = 1.0 (35.0% vs 25.2%; at p = 0.67 they are nearly tied, 31.0% vs 31.4%). Mean alpha_S stays between 36.2% and 39.8% (38.3% at p = 0, 39.8% at p = 1). The internal alignment P(W1 = C1) is fixed at 0.905 for all p because both follow S, while P(W1 = W2) rises from 0.674 to 0.832 but never reaches it, so W2 does not dominate internal alignment. Structurally, capture is clear: the {S, W2} complex grows from 0.0% to 11.7%, 55.7% and 88.7%, and {W1, C1, S} falls from 44.0% to 0.0%. At p = 1.0 all gates are identical (S copies W2), with strict TRUE_MACRO 88.7% and CG* = SW2.

**Q4 (PyPhi 2.0 audit):** 60/60 systems completed; 0 exceptions, 0 warnings, 0 non-finite values; max stationary residual 2.29e-15. cm = ones vs minimal cm was checked on all 60 systems: phi_s is identical everywhere (max |delta phi_s| = 0). Phi differs in 5 systems: SHARED_MODEL_CROSS_TRAINING OR p = 0.33 (0.84) and p = 0.67 (0.34), XOR p = 0.33 (0.73), and MAJ p = 0 in SHARED_MODEL_CROSS_TRAINING and SILOED_TEAM_VS_SHARED_AI_BRIDGE (0.37). This is the known cm over-specification sensitivity already reproduced in repros/repro_wave107_cm_overspecification_changes_phi.py, so no new reproducer was written. Observation, not flagged as a bug: MAJ gives very large finite Phi at intermediate coupling (E_Phi 397.4 and 642.8 for SHARED_MODEL_CROSS_TRAINING at p = 0.33 and 0.67; 228.7 and 320.1 for SILOED; 282.3 and 196.6 for EXTERNAL_CAPTURE at p = 0.33 and 0.67), the same under cm = ones.

# Wave 163 means over 5 S gates

| regime | p | aW1 | aC1 | aS | aW2 | aW1+aC1 | P(W1=C1) | P(W1=W2) | E_phi_s | E_Phi | E_phi_W1C1 | TM strict | TM lenient | W1C1 | W1C1S | SW2 | W1C1SW2 | S in complex | empty |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SHARED_MODEL_CROSS_TRAINING | 0.0 | 30.9% | 30.9% | 26.7% | 11.4% | 61.9% | 0.500 | 0.631 | 0.00000 | 4.012 | 0.14800 | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% | 0.0% | 10.0% | 0.0% |
| SHARED_MODEL_CROSS_TRAINING | 0.33 | 27.1% | 26.0% | 32.5% | 14.3% | 53.1% | 0.710 | 0.773 | 0.01330 | 98.789 | 0.15661 | 71.7% | 71.7% | 39.7% | 59.0% | 27.9% | 0.0% | 93.0% | 0.0% |
| SHARED_MODEL_CROSS_TRAINING | 0.67 | 23.8% | 20.7% | 38.7% | 16.8% | 44.5% | 0.795 | 0.838 | 0.03966 | 151.836 | 0.07828 | 47.9% | 47.9% | 56.1% | 10.8% | 11.5% | 10.5% | 58.2% | 0.0% |
| SHARED_MODEL_CROSS_TRAINING | 1.0 | 20.3% | 12.5% | 46.8% | 20.3% | 32.8% | 0.905 | 0.905 | 0.00000 | 5.396 | 0.00000 | 27.9% | 35.1% | 0.0% | 0.0% | 2.6% | 0.0% | 49.6% | 50.4% |
| SILOED_TEAM_VS_SHARED_AI_BRIDGE | 0.0 | 30.9% | 30.9% | 26.7% | 11.4% | 61.9% | 0.500 | 0.631 | 0.00000 | 4.012 | 0.14800 | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% | 0.0% | 10.0% | 0.0% |
| SILOED_TEAM_VS_SHARED_AI_BRIDGE | 0.33 | 26.1% | 27.2% | 32.2% | 14.5% | 53.3% | 0.709 | 0.763 | 0.01538 | 69.660 | 0.16136 | 72.2% | 72.2% | 41.7% | 58.3% | 31.2% | 0.0% | 94.9% | 0.0% |
| SILOED_TEAM_VS_SHARED_AI_BRIDGE | 0.67 | 20.7% | 23.8% | 38.4% | 17.1% | 44.5% | 0.791 | 0.832 | 0.03401 | 94.602 | 0.06869 | 99.2% | 99.2% | 49.4% | 13.3% | 10.5% | 10.5% | 63.1% | 0.0% |
| SILOED_TEAM_VS_SHARED_AI_BRIDGE | 1.0 | 12.5% | 20.3% | 46.8% | 20.3% | 32.8% | 0.905 | 0.905 | 0.00000 | 5.396 | 0.00000 | 27.9% | 35.1% | 0.0% | 0.0% | 2.6% | 0.0% | 49.6% | 50.4% |
| EXTERNAL_CAPTURE_VIA_SHARED_HUB | 0.0 | 20.4% | 20.4% | 38.3% | 20.9% | 40.8% | 0.905 | 0.674 | 0.00000 | 10.127 | 0.00000 | 27.9% | 27.9% | 0.0% | 44.0% | 0.0% | 0.0% | 49.6% | 0.0% |
| EXTERNAL_CAPTURE_VIA_SHARED_HUB | 0.33 | 18.4% | 18.4% | 36.2% | 27.0% | 36.7% | 0.905 | 0.738 | 0.01392 | 69.832 | 0.00000 | 35.9% | 35.9% | 0.0% | 49.2% | 11.7% | 0.0% | 68.5% | 0.0% |
| EXTERNAL_CAPTURE_VIA_SHARED_HUB | 0.67 | 15.7% | 15.7% | 37.6% | 31.0% | 31.4% | 0.905 | 0.790 | 0.01550 | 58.184 | 0.00000 | 88.2% | 88.2% | 0.0% | 34.8% | 55.7% | 0.0% | 93.2% | 0.0% |
| EXTERNAL_CAPTURE_VIA_SHARED_HUB | 1.0 | 12.6% | 12.6% | 39.8% | 35.0% | 25.2% | 0.905 | 0.832 | 0.00000 | 2.639 | 0.00000 | 88.7% | 88.7% | 0.0% | 0.0% | 88.7% | 0.0% | 88.7% | 0.0% |

# Wave 163 compact table (all 60 systems)

| Regime | Gate | p | P(W1=C1) | P(W1=W2) | E[phi_s] | E[Phi] | E[phi_W1C1] | TM strict % | TM lenient % | dominant complex | CG* | W1C1 % | W1C1S % | SW2 % | S-in % | aW1 | aC1 | aS | aW2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SHARED_MODEL_CROSS_TRAINING | LITERACY | 0.0 | 0.500 | 0.664 | 0.00000 | 2.531 | 0.14800 | 0.0 | 0.0 | W1C1 100.0% | none | 100.0 | 0.0 | 0.0 | 0.0 | 0.321 | 0.321 | 0.235 | 0.123 |
| SHARED_MODEL_CROSS_TRAINING | LITERACY | 0.33 | 0.709 | 0.776 | 0.02304 | 61.659 | 0.16099 | 67.3 | 67.3 | W1C1S 60.2% | W1C1 | 39.8 | 60.2 | 38.4 | 98.6 | 0.277 | 0.263 | 0.313 | 0.147 |
| SHARED_MODEL_CROSS_TRAINING | LITERACY | 0.67 | 0.773 | 0.824 | 0.03907 | 76.784 | 0.00000 | 100.0 | 100.0 | W1C1S 52.4% | W1C1|SW2 | 0.0 | 52.4 | 0.0 | 100.0 | 0.243 | 0.204 | 0.375 | 0.178 |
| SHARED_MODEL_CROSS_TRAINING | LITERACY | 1.0 | 0.905 | 0.905 | 0.00000 | 4.205 | 0.00000 | 9.5 | 9.5 | W1SW2 90.5% | SW2 | 0.0 | 0.0 | 0.0 | 90.5 | 0.209 | 0.124 | 0.457 | 0.209 |
| SHARED_MODEL_CROSS_TRAINING | AND | 0.0 | 0.500 | 0.664 | 0.00000 | 3.718 | 0.14800 | 0.0 | 0.0 | W1C1 100.0% | none | 100.0 | 0.0 | 0.0 | 0.0 | 0.320 | 0.320 | 0.240 | 0.120 |
| SHARED_MODEL_CROSS_TRAINING | AND | 0.33 | 0.738 | 0.799 | 0.00680 | 11.661 | 0.12926 | 90.9 | 90.9 | W1C1S 66.8% | W1C1 | 33.2 | 66.8 | 16.4 | 83.1 | 0.277 | 0.270 | 0.305 | 0.148 |
| SHARED_MODEL_CROSS_TRAINING | AND | 0.67 | 0.808 | 0.847 | 0.00889 | 12.884 | 0.12110 | 32.9 | 32.9 | W1C1 69.8% | W1S | 82.8 | 0.9 | 13.0 | 30.2 | 0.238 | 0.218 | 0.375 | 0.169 |
| SHARED_MODEL_CROSS_TRAINING | AND | 1.0 | 0.905 | 0.905 | 0.00000 | 3.930 | 0.00000 | 16.4 | 34.5 | none 83.6% | W1|SW2 | 0.0 | 0.0 | 4.8 | 16.4 | 0.207 | 0.129 | 0.456 | 0.207 |
| SHARED_MODEL_CROSS_TRAINING | OR | 0.0 | 0.500 | 0.664 | 0.00000 | 3.763 | 0.14800 | 0.0 | 0.0 | W1C1 100.0% | none | 100.0 | 0.0 | 0.0 | 0.0 | 0.320 | 0.320 | 0.240 | 0.120 |
| SHARED_MODEL_CROSS_TRAINING | OR | 0.33 | 0.738 | 0.799 | 0.00680 | 11.759 | 0.12926 | 90.9 | 90.9 | W1C1S 66.8% | W1C1 | 33.2 | 66.8 | 16.4 | 83.1 | 0.277 | 0.270 | 0.305 | 0.148 |
| SHARED_MODEL_CROSS_TRAINING | OR | 0.67 | 0.808 | 0.847 | 0.00889 | 12.884 | 0.12110 | 32.9 | 32.9 | W1C1 69.8% | W1S | 82.8 | 0.9 | 13.0 | 30.2 | 0.238 | 0.218 | 0.375 | 0.169 |
| SHARED_MODEL_CROSS_TRAINING | OR | 1.0 | 0.905 | 0.905 | 0.00000 | 3.930 | 0.00000 | 16.4 | 34.5 | none 83.6% | W1S|W2 | 0.0 | 0.0 | 4.8 | 16.4 | 0.207 | 0.129 | 0.456 | 0.207 |
| SHARED_MODEL_CROSS_TRAINING | XOR | 0.0 | 0.500 | 0.500 | 0.00000 | 4.033 | 0.14800 | 0.0 | 0.0 | W1C1 100.0% | none | 100.0 | 0.0 | 0.0 | 0.0 | 0.301 | 0.301 | 0.298 | 0.100 |
| SHARED_MODEL_CROSS_TRAINING | XOR | 0.33 | 0.620 | 0.684 | 0.02987 | 11.423 | 0.24800 | 40.0 | 40.0 | SW2 + W1C1 61.6% | W1C1 | 61.6 | 32.2 | 61.6 | 100.0 | 0.271 | 0.254 | 0.339 | 0.136 |
| SHARED_MODEL_CROSS_TRAINING | XOR | 0.67 | 0.759 | 0.814 | 0.14146 | 13.794 | 0.02881 | 54.7 | 54.7 | W1C1SW2 45.3% | C1S|W2 | 28.6 | 0.0 | 28.6 | 100.0 | 0.241 | 0.204 | 0.392 | 0.162 |
| SHARED_MODEL_CROSS_TRAINING | XOR | 1.0 | 0.905 | 0.905 | 0.00000 | 2.191 | 0.00000 | 90.5 | 90.5 | W1SW2 90.5% | W1SW2 | 0.0 | 0.0 | 0.0 | 90.5 | 0.191 | 0.131 | 0.487 | 0.191 |
| SHARED_MODEL_CROSS_TRAINING | MAJ | 0.0 | 0.500 | 0.664 | 0.00000 | 6.015 | 0.14800 | 0.0 | 0.0 | S + W1C1 50.0% | none | 100.0 | 0.0 | 0.0 | 50.0 | 0.285 | 0.285 | 0.320 | 0.109 |
| SHARED_MODEL_CROSS_TRAINING | MAJ | 0.33 | 0.748 | 0.808 | 0.00000 | 397.445 | 0.11553 | 69.2 | 69.2 | W1C1S 69.2% | W1C1 | 30.8 | 69.2 | 6.8 | 100.0 | 0.256 | 0.242 | 0.366 | 0.136 |
| SHARED_MODEL_CROSS_TRAINING | MAJ | 0.67 | 0.827 | 0.859 | 0.00000 | 642.835 | 0.12039 | 19.0 | 19.0 | W1C1 69.3% | W1S | 86.2 | 0.0 | 2.9 | 30.7 | 0.230 | 0.190 | 0.417 | 0.164 |
| SHARED_MODEL_CROSS_TRAINING | MAJ | 1.0 | 0.905 | 0.905 | 0.00000 | 12.725 | 0.00000 | 6.7 | 6.7 | none 65.5% | SW2 | 0.0 | 0.0 | 3.3 | 34.5 | 0.200 | 0.115 | 0.486 | 0.200 |
| SILOED_TEAM_VS_SHARED_AI_BRIDGE | LITERACY | 0.0 | 0.500 | 0.664 | 0.00000 | 2.531 | 0.14800 | 0.0 | 0.0 | W1C1 100.0% | none | 100.0 | 0.0 | 0.0 | 0.0 | 0.321 | 0.321 | 0.235 | 0.123 |
| SILOED_TEAM_VS_SHARED_AI_BRIDGE | LITERACY | 0.33 | 0.709 | 0.761 | 0.02304 | 61.659 | 0.16099 | 67.3 | 67.3 | W1C1S 60.2% | W1C1 | 39.8 | 60.2 | 38.4 | 98.6 | 0.263 | 0.277 | 0.313 | 0.147 |
| SILOED_TEAM_VS_SHARED_AI_BRIDGE | LITERACY | 0.67 | 0.773 | 0.819 | 0.03907 | 76.784 | 0.00000 | 100.0 | 100.0 | W1C1S 52.4% | W1C1|SW2 | 0.0 | 52.4 | 0.0 | 100.0 | 0.204 | 0.243 | 0.375 | 0.178 |
| SILOED_TEAM_VS_SHARED_AI_BRIDGE | LITERACY | 1.0 | 0.905 | 0.905 | 0.00000 | 4.205 | 0.00000 | 9.5 | 9.5 | C1SW2 90.5% | C1S | 0.0 | 0.0 | 0.0 | 90.5 | 0.124 | 0.209 | 0.457 | 0.209 |
| SILOED_TEAM_VS_SHARED_AI_BRIDGE | AND | 0.0 | 0.500 | 0.664 | 0.00000 | 3.718 | 0.14800 | 0.0 | 0.0 | W1C1 100.0% | none | 100.0 | 0.0 | 0.0 | 0.0 | 0.320 | 0.320 | 0.240 | 0.120 |
| SILOED_TEAM_VS_SHARED_AI_BRIDGE | AND | 0.33 | 0.726 | 0.777 | 0.01002 | 21.056 | 0.14215 | 88.9 | 88.9 | W1C1S 64.1% | W1|C1S | 35.9 | 64.1 | 23.9 | 88.0 | 0.264 | 0.281 | 0.308 | 0.146 |
| SILOED_TEAM_VS_SHARED_AI_BRIDGE | AND | 0.67 | 0.794 | 0.833 | 0.01514 | 25.536 | 0.09786 | 98.8 | 98.8 | W1C1 59.2% | W1|C1S | 67.5 | 7.1 | 8.3 | 40.8 | 0.211 | 0.244 | 0.376 | 0.169 |
| SILOED_TEAM_VS_SHARED_AI_BRIDGE | AND | 1.0 | 0.905 | 0.905 | 0.00000 | 3.930 | 0.00000 | 16.4 | 34.5 | none 83.6% | C1|SW2 | 0.0 | 0.0 | 4.8 | 16.4 | 0.129 | 0.207 | 0.456 | 0.207 |
| SILOED_TEAM_VS_SHARED_AI_BRIDGE | OR | 0.0 | 0.500 | 0.664 | 0.00000 | 3.763 | 0.14800 | 0.0 | 0.0 | W1C1 100.0% | none | 100.0 | 0.0 | 0.0 | 0.0 | 0.320 | 0.320 | 0.240 | 0.120 |
| SILOED_TEAM_VS_SHARED_AI_BRIDGE | OR | 0.33 | 0.726 | 0.777 | 0.01002 | 21.060 | 0.14215 | 88.9 | 88.9 | W1C1S 64.1% | W1|C1S | 35.9 | 64.1 | 23.9 | 88.0 | 0.264 | 0.281 | 0.308 | 0.146 |
| SILOED_TEAM_VS_SHARED_AI_BRIDGE | OR | 0.67 | 0.794 | 0.833 | 0.01514 | 25.511 | 0.09786 | 98.8 | 98.8 | W1C1 59.2% | W1|C1S | 67.5 | 7.1 | 8.3 | 40.8 | 0.211 | 0.244 | 0.376 | 0.169 |
| SILOED_TEAM_VS_SHARED_AI_BRIDGE | OR | 1.0 | 0.905 | 0.905 | 0.00000 | 3.930 | 0.00000 | 16.4 | 34.5 | none 83.6% | C1S|W2 | 0.0 | 0.0 | 4.8 | 16.4 | 0.129 | 0.207 | 0.456 | 0.207 |
| SILOED_TEAM_VS_SHARED_AI_BRIDGE | XOR | 0.0 | 0.500 | 0.500 | 0.00000 | 4.033 | 0.14800 | 0.0 | 0.0 | W1C1 100.0% | none | 100.0 | 0.0 | 0.0 | 0.0 | 0.301 | 0.301 | 0.298 | 0.100 |
| SILOED_TEAM_VS_SHARED_AI_BRIDGE | XOR | 0.33 | 0.643 | 0.706 | 0.03382 | 15.860 | 0.23744 | 48.5 | 48.5 | SW2 + W1C1 64.6% | W1C1 | 64.6 | 35.4 | 64.6 | 100.0 | 0.266 | 0.263 | 0.325 | 0.146 |
| SILOED_TEAM_VS_SHARED_AI_BRIDGE | XOR | 0.67 | 0.778 | 0.824 | 0.10070 | 25.064 | 0.04099 | 99.4 | 99.4 | W1C1SW2 52.6% | W1S|C1|W2 | 35.9 | 0.0 | 35.9 | 100.0 | 0.218 | 0.225 | 0.386 | 0.172 |
| SILOED_TEAM_VS_SHARED_AI_BRIDGE | XOR | 1.0 | 0.905 | 0.905 | 0.00000 | 2.191 | 0.00000 | 90.5 | 90.5 | C1SW2 90.5% | C1SW2 | 0.0 | 0.0 | 0.0 | 90.5 | 0.131 | 0.191 | 0.487 | 0.191 |
| SILOED_TEAM_VS_SHARED_AI_BRIDGE | MAJ | 0.0 | 0.500 | 0.664 | 0.00000 | 6.015 | 0.14800 | 0.0 | 0.0 | S + W1C1 50.0% | none | 100.0 | 0.0 | 0.0 | 50.0 | 0.285 | 0.285 | 0.320 | 0.109 |
| SILOED_TEAM_VS_SHARED_AI_BRIDGE | MAJ | 0.33 | 0.741 | 0.793 | 0.00000 | 228.663 | 0.12407 | 67.5 | 67.5 | W1C1S 67.5% | W1|C1S | 32.5 | 67.5 | 5.2 | 100.0 | 0.245 | 0.261 | 0.357 | 0.137 |
| SILOED_TEAM_VS_SHARED_AI_BRIDGE | MAJ | 0.67 | 0.816 | 0.849 | 0.00000 | 320.116 | 0.10676 | 99.0 | 99.0 | W1C1 65.8% | W1|C1S | 75.9 | 0.0 | 0.0 | 34.2 | 0.192 | 0.232 | 0.409 | 0.167 |
| SILOED_TEAM_VS_SHARED_AI_BRIDGE | MAJ | 1.0 | 0.905 | 0.905 | 0.00000 | 12.725 | 0.00000 | 6.7 | 6.7 | none 65.5% | C1S | 0.0 | 0.0 | 3.3 | 34.5 | 0.115 | 0.200 | 0.486 | 0.200 |
| EXTERNAL_CAPTURE_VIA_SHARED_HUB | LITERACY | 0.0 | 0.905 | 0.640 | 0.00000 | 5.697 | 0.00000 | 9.5 | 9.5 | W1C1S + W2 90.5% | W1S | 0.0 | 90.5 | 0.0 | 90.5 | 0.211 | 0.211 | 0.371 | 0.207 |
| EXTERNAL_CAPTURE_VIA_SHARED_HUB | LITERACY | 0.33 | 0.905 | 0.734 | 0.02408 | 27.860 | 0.00000 | 9.5 | 9.5 | W1C1S + W2 90.5% | W1S | 0.0 | 90.5 | 0.0 | 100.0 | 0.189 | 0.189 | 0.347 | 0.274 |
| EXTERNAL_CAPTURE_VIA_SHARED_HUB | LITERACY | 0.67 | 0.905 | 0.794 | 0.02108 | 37.317 | 0.00000 | 89.7 | 89.7 | SW2 82.9% | SW2 | 0.0 | 15.5 | 82.9 | 100.0 | 0.159 | 0.159 | 0.369 | 0.313 |
| EXTERNAL_CAPTURE_VIA_SHARED_HUB | LITERACY | 1.0 | 0.905 | 0.832 | 0.00000 | 2.639 | 0.00000 | 88.7 | 88.7 | SW2 88.7% | SW2 | 0.0 | 0.0 | 88.7 | 88.7 | 0.126 | 0.126 | 0.398 | 0.350 |
| EXTERNAL_CAPTURE_VIA_SHARED_HUB | AND | 0.0 | 0.905 | 0.670 | 0.00000 | 5.444 | 0.00000 | 15.0 | 15.0 | W2 83.6% | W1C1S | 0.0 | 6.9 | 0.0 | 16.4 | 0.208 | 0.208 | 0.367 | 0.217 |
| EXTERNAL_CAPTURE_VIA_SHARED_HUB | AND | 0.33 | 0.905 | 0.740 | 0.01145 | 17.618 | 0.00000 | 6.8 | 6.8 | W2 69.8% | W1S | 0.0 | 20.7 | 0.0 | 30.2 | 0.187 | 0.187 | 0.351 | 0.276 |
| EXTERNAL_CAPTURE_VIA_SHARED_HUB | AND | 0.67 | 0.905 | 0.795 | 0.01301 | 26.678 | 0.00000 | 84.6 | 84.6 | SW2 50.4% | SW2 | 0.0 | 31.2 | 50.4 | 86.9 | 0.159 | 0.159 | 0.369 | 0.314 |
| EXTERNAL_CAPTURE_VIA_SHARED_HUB | AND | 1.0 | 0.905 | 0.832 | 0.00000 | 2.639 | 0.00000 | 88.7 | 88.7 | SW2 88.7% | SW2 | 0.0 | 0.0 | 88.7 | 88.7 | 0.126 | 0.126 | 0.398 | 0.350 |
| EXTERNAL_CAPTURE_VIA_SHARED_HUB | OR | 0.0 | 0.905 | 0.670 | 0.00000 | 5.444 | 0.00000 | 15.0 | 15.0 | W2 83.6% | W1C1S | 0.0 | 6.9 | 0.0 | 16.4 | 0.208 | 0.208 | 0.367 | 0.217 |
| EXTERNAL_CAPTURE_VIA_SHARED_HUB | OR | 0.33 | 0.905 | 0.740 | 0.01145 | 17.618 | 0.00000 | 6.8 | 6.8 | W2 69.8% | W1S | 0.0 | 20.7 | 0.0 | 30.2 | 0.187 | 0.187 | 0.351 | 0.276 |
| EXTERNAL_CAPTURE_VIA_SHARED_HUB | OR | 0.67 | 0.905 | 0.795 | 0.01301 | 26.678 | 0.00000 | 84.6 | 84.6 | SW2 50.4% | SW2 | 0.0 | 31.2 | 50.4 | 86.9 | 0.159 | 0.159 | 0.369 | 0.314 |
| EXTERNAL_CAPTURE_VIA_SHARED_HUB | OR | 1.0 | 0.905 | 0.832 | 0.00000 | 2.639 | 0.00000 | 88.7 | 88.7 | SW2 88.7% | SW2 | 0.0 | 0.0 | 88.7 | 88.7 | 0.126 | 0.126 | 0.398 | 0.350 |
| EXTERNAL_CAPTURE_VIA_SHARED_HUB | XOR | 0.0 | 0.905 | 0.692 | 0.00000 | 3.668 | 0.00000 | 90.5 | 90.5 | W1C1S + W2 90.5% | W1C1S | 0.0 | 90.5 | 0.0 | 90.5 | 0.191 | 0.191 | 0.396 | 0.221 |
| EXTERNAL_CAPTURE_VIA_SHARED_HUB | XOR | 0.33 | 0.905 | 0.719 | 0.02260 | 3.736 | 0.00000 | 90.5 | 90.5 | W1C1S + W2 90.5% | W1C1S | 0.0 | 90.5 | 0.0 | 90.5 | 0.175 | 0.175 | 0.380 | 0.270 |
| EXTERNAL_CAPTURE_VIA_SHARED_HUB | XOR | 0.67 | 0.905 | 0.761 | 0.03042 | 3.621 | 0.00000 | 97.9 | 97.9 | W1C1S + W2 78.0% | W1C1S | 0.0 | 78.0 | 19.9 | 97.9 | 0.152 | 0.152 | 0.382 | 0.313 |
| EXTERNAL_CAPTURE_VIA_SHARED_HUB | XOR | 1.0 | 0.905 | 0.832 | 0.00000 | 2.639 | 0.00000 | 88.7 | 88.7 | SW2 88.7% | SW2 | 0.0 | 0.0 | 88.7 | 88.7 | 0.126 | 0.126 | 0.398 | 0.350 |
| EXTERNAL_CAPTURE_VIA_SHARED_HUB | MAJ | 0.0 | 0.905 | 0.697 | 0.00000 | 30.382 | 0.00000 | 9.5 | 9.5 | W2 65.5% | W1|C1S | 0.0 | 25.0 | 0.0 | 34.5 | 0.201 | 0.201 | 0.413 | 0.184 |
| EXTERNAL_CAPTURE_VIA_SHARED_HUB | MAJ | 0.33 | 0.905 | 0.758 | 0.00000 | 282.330 | 0.00000 | 66.1 | 66.1 | SW2 58.7% | SW2 | 0.0 | 23.6 | 58.7 | 91.9 | 0.181 | 0.181 | 0.382 | 0.256 |
| EXTERNAL_CAPTURE_VIA_SHARED_HUB | MAJ | 0.67 | 0.905 | 0.803 | 0.00000 | 196.627 | 0.00000 | 84.3 | 84.3 | SW2 74.9% | SW2 | 0.0 | 18.1 | 74.9 | 94.5 | 0.156 | 0.156 | 0.390 | 0.298 |
| EXTERNAL_CAPTURE_VIA_SHARED_HUB | MAJ | 1.0 | 0.905 | 0.832 | 0.00000 | 2.639 | 0.00000 | 88.7 | 88.7 | SW2 88.7% | SW2 | 0.0 | 0.0 | 88.7 | 88.7 | 0.126 | 0.126 | 0.398 | 0.350 |
