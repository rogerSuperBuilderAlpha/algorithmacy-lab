# Findings — Information Bottleneck and Lossy Summarization in Algorithmic Mediation

PyPhi 2.0 main 929093f0, IIT_4_0_2026. 30 systems: Part A binary bottleneck (3,2,3), 18 states, 6 maps × ε ∈ {0.02, 0.05, 0.15}; Part B uncompressed ternary mediator (3,3,3), 27 states, 4 rules × 3 noise levels.

## Definitions
- Humans W, C ∈ {0, 1, 2} respond to the mediator signal: target 0 if S = 0, target 2 if S ≥ 1, so the signal maps onto the two extreme human actions and 1 is the uncommitted middle state. Each of the two non-target states gets uniform error ε/2.
- Mediator noise: binary S flips with probability ε; ternary S moves to each of the other two states with ε/2.
- The connectivity matrix is the exact minimal connectivity inferred from the marginals.
- I(S'; W, C) is the mutual information in bits between (W_t, C_t) and S_t+1 under π. Compression efficiency = I(S'; W, C) / H(W, C).
- Complex-size class: size of the largest complex returned by Substrate.complexes (the exclusion cascade), weighted by π. macro.complexes does not support non-binary substrates (known Wave 98 issue), but Substrate.complexes works on (3,2,3) and (3,3,3).
- Full CES was computed on every state: one 27-state full CES took 0.088 s.
- Actual-causation shares: stationary-weighted actual.account, with α split equally over mechanism nodes. actual.account ran on all mixed-radix and ternary transitions with no failures.

## All 30 systems
| Part | Alphabet | Rule | ε | I(S'; W,C) | efficiency | E_π[φ_s] | E_π[Φ] | triad | dyad | singleton | empty | α_W | α_S | α_C |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | (3, 2, 3) | THRESHOLD_3 | 0.02 | 0.7844 | 0.6390 | 0.0286 | 4.268 | 32.8% | 3.9% | 0.0% | 63.3% | 0.277 | 0.446 | 0.277 |
| A | (3, 2, 3) | THRESHOLD_3 | 0.05 | 0.6498 | 0.4196 | 0.0368 | 3.844 | 31.8% | 9.6% | 0.0% | 58.5% | 0.276 | 0.448 | 0.276 |
| A | (3, 2, 3) | THRESHOLD_3 | 0.15 | 0.3538 | 0.1570 | 0.0247 | 2.600 | 28.4% | 26.6% | 0.0% | 45.0% | 0.273 | 0.454 | 0.273 |
| A | (3, 2, 3) | EXTREME_2 | 0.02 | 0.7859 | 0.6395 | 0.0099 | 4.910 | 11.3% | 3.9% | 0.0% | 84.8% | 0.278 | 0.444 | 0.278 |
| A | (3, 2, 3) | EXTREME_2 | 0.05 | 0.6531 | 0.4209 | 0.0255 | 4.358 | 11.5% | 9.6% | 0.0% | 78.9% | 0.277 | 0.447 | 0.277 |
| A | (3, 2, 3) | EXTREME_2 | 0.15 | 0.3597 | 0.1593 | 0.0207 | 2.804 | 11.6% | 26.6% | 0.0% | 61.8% | 0.274 | 0.452 | 0.274 |
| A | (3, 2, 3) | MOD2_PARITY | 0.02 | 0.0963 | 0.1738 | 0.0840 | 3.129 | 96.0% | 3.9% | 0.0% | 0.0% | 0.261 | 0.478 | 0.261 |
| A | (3, 2, 3) | MOD2_PARITY | 0.05 | 0.1629 | 0.1495 | 0.1426 | 2.707 | 90.3% | 9.6% | 0.0% | 0.1% | 0.262 | 0.477 | 0.262 |
| A | (3, 2, 3) | MOD2_PARITY | 0.15 | 0.1968 | 0.0925 | 0.0949 | 1.617 | 72.8% | 26.6% | 0.0% | 0.6% | 0.263 | 0.475 | 0.263 |
| A | (3, 2, 3) | AGREEMENT | 0.02 | 0.1773 | 0.2800 | 0.0791 | 3.703 | 90.5% | 0.0% | 0.0% | 9.5% | 0.251 | 0.499 | 0.251 |
| A | (3, 2, 3) | AGREEMENT | 0.05 | 0.2889 | 0.2392 | 0.1731 | 3.033 | 78.0% | 0.0% | 0.0% | 22.0% | 0.251 | 0.497 | 0.251 |
| A | (3, 2, 3) | AGREEMENT | 0.15 | 0.3115 | 0.1403 | 0.1357 | 1.538 | 48.3% | 0.0% | 0.0% | 51.7% | 0.254 | 0.491 | 0.254 |
| A | (3, 2, 3) | RANK_GT | 0.02 | 0.0958 | 0.1731 | 0.0000 | 1.518 | 0.0% | 99.0% | 0.0% | 1.0% | 0.298 | 0.497 | 0.205 |
| A | (3, 2, 3) | RANK_GT | 0.05 | 0.1610 | 0.1481 | 0.0000 | 1.388 | 0.0% | 97.6% | 0.0% | 2.4% | 0.288 | 0.493 | 0.219 |
| A | (3, 2, 3) | RANK_GT | 0.15 | 0.1905 | 0.0897 | 0.0000 | 0.995 | 0.0% | 93.1% | 0.0% | 6.9% | 0.270 | 0.483 | 0.246 |
| A | (3, 2, 3) | UNANIMOUS_2 | 0.02 | 0.6812 | 0.6047 | 0.0056 | 3.567 | 6.4% | 2.0% | 0.0% | 91.7% | 0.270 | 0.460 | 0.270 |
| A | (3, 2, 3) | UNANIMOUS_2 | 0.05 | 0.5529 | 0.3795 | 0.0145 | 3.292 | 6.5% | 4.8% | 0.0% | 88.7% | 0.269 | 0.462 | 0.269 |
| A | (3, 2, 3) | UNANIMOUS_2 | 0.15 | 0.2822 | 0.1285 | 0.0494 | 2.142 | 7.0% | 12.8% | 0.0% | 80.2% | 0.267 | 0.465 | 0.267 |
| B | (3, 3, 3) | MAX | 0.02 | 0.5393 | 0.5915 | 0.0020 | 3.594 | 2.3% | 3.9% | 0.0% | 93.8% | 0.287 | 0.426 | 0.287 |
| B | (3, 3, 3) | MAX | 0.05 | 0.4868 | 0.3892 | 0.0056 | 3.279 | 2.6% | 9.6% | 0.0% | 87.8% | 0.286 | 0.429 | 0.286 |
| B | (3, 3, 3) | MAX | 0.15 | 0.3678 | 0.1816 | 0.0188 | 2.397 | 3.8% | 26.6% | 0.0% | 69.6% | 0.281 | 0.438 | 0.281 |
| B | (3, 3, 3) | MIN | 0.02 | 0.9218 | 0.7217 | 0.0141 | 4.788 | 16.2% | 3.9% | 0.0% | 79.9% | 0.280 | 0.441 | 0.280 |
| B | (3, 3, 3) | MIN | 0.05 | 0.8544 | 0.5362 | 0.0355 | 4.397 | 16.3% | 9.6% | 0.0% | 74.0% | 0.279 | 0.442 | 0.279 |
| B | (3, 3, 3) | MIN | 0.15 | 0.6399 | 0.2806 | 0.0426 | 3.253 | 16.3% | 26.6% | 0.0% | 57.1% | 0.276 | 0.448 | 0.276 |
| B | (3, 3, 3) | ROUND_MEAN | 0.02 | 0.6390 | 0.7009 | 0.0839 | 5.860 | 96.0% | 3.9% | 0.0% | 0.0% | 0.285 | 0.431 | 0.285 |
| B | (3, 3, 3) | ROUND_MEAN | 0.05 | 0.6571 | 0.5254 | 0.1617 | 5.276 | 90.3% | 9.6% | 0.0% | 0.1% | 0.283 | 0.434 | 0.283 |
| B | (3, 3, 3) | ROUND_MEAN | 0.15 | 0.5797 | 0.2863 | 0.1276 | 3.656 | 72.8% | 26.6% | 0.0% | 0.6% | 0.279 | 0.443 | 0.279 |
| B | (3, 3, 3) | MOD3_SUM | 0.02 | 0.9294 | 0.7618 | 0.0840 | 2.710 | 96.0% | 0.0% | 0.0% | 4.0% | 0.251 | 0.499 | 0.251 |
| B | (3, 3, 3) | MOD3_SUM | 0.05 | 0.9035 | 0.5899 | 0.1747 | 2.453 | 90.3% | 0.0% | 0.0% | 9.7% | 0.251 | 0.497 | 0.251 |
| B | (3, 3, 3) | MOD3_SUM | 0.15 | 0.7168 | 0.3233 | 0.1635 | 1.734 | 72.8% | 0.0% | 0.0% | 27.2% | 0.254 | 0.492 | 0.254 |

## Binary vs ternary means
| ε | metric | binary (3,2,3) mean | ternary (3,3,3) mean |
|---|---|---|---|
| 0.02 | I_Sp_WC | 0.43681 | 0.757383 |
| 0.02 | compression_efficiency | 0.418342 | 0.693972 |
| 0.02 | E_pi_phi_s | 0.03453 | 0.045995 |
| 0.02 | E_pi_Phi | 3.515759 | 4.23807 |
| 0.02 | alpha_S | 0.470802 | 0.449031 |
| 0.02 | complex_triad | 0.394906 | 0.526356 |
| 0.02 | complex_dyad | 0.187983 | 0.02955 |
| 0.02 | complex_singleton | 0.0 | 0.0 |
| 0.02 | complex_empty | 0.41711 | 0.444094 |
| 0.05 | I_Sp_WC | 0.411435 | 0.725446 |
| 0.05 | compression_efficiency | 0.29278 | 0.510158 |
| 0.05 | E_pi_phi_s | 0.065406 | 0.09441 |
| 0.05 | E_pi_Phi | 3.103588 | 3.851306 |
| 0.05 | alpha_S | 0.470775 | 0.450614 |
| 0.05 | complex_triad | 0.363519 | 0.49898 |
| 0.05 | complex_dyad | 0.218646 | 0.072188 |
| 0.05 | complex_singleton | 0.0 | 0.0 |
| 0.05 | complex_empty | 0.417835 | 0.428832 |
| 0.15 | I_Sp_WC | 0.282411 | 0.576047 |
| 0.15 | compression_efficiency | 0.12789 | 0.267953 |
| 0.15 | E_pi_phi_s | 0.054242 | 0.088126 |
| 0.15 | E_pi_Phi | 1.949297 | 2.760152 |
| 0.15 | alpha_S | 0.470191 | 0.455268 |
| 0.15 | complex_triad | 0.280173 | 0.414193 |
| 0.15 | complex_dyad | 0.309479 | 0.199687 |
| 0.15 | complex_singleton | 0.0 | 0.0 |
| 0.15 | complex_empty | 0.410348 | 0.38612 |

## Correlations
| Set | Comparison | Spearman | Pearson |
|---|---|---|---|
| all_30 | I_vs_E_pi_phi_s | 0.1209 | 0.0362 |
| all_30 | I_vs_E_pi_Phi | 0.5671 | 0.5794 |
| all_30 | efficiency_vs_E_pi_phi_s | -0.0269 | -0.0564 |
| all_30 | efficiency_vs_E_pi_Phi | 0.7562 | 0.7202 |
| all_30 | I_vs_triad_complex_mass | 0.1651 | 0.0265 |
| all_30 | I_vs_alpha_S | -0.3548 | -0.3865 |
| binary_18 | I_vs_E_pi_phi_s | -0.1189 | -0.3581 |
| binary_18 | I_vs_E_pi_Phi | 0.6966 | 0.7658 |
| binary_18 | efficiency_vs_E_pi_phi_s | -0.1355 | -0.3318 |
| binary_18 | efficiency_vs_E_pi_Phi | 0.9071 | 0.8395 |
| binary_18 | I_vs_triad_complex_mass | -0.1189 | -0.3884 |
| binary_18 | I_vs_alpha_S | -0.8204 | -0.804 |
| ternary_12 | I_vs_E_pi_phi_s | 0.4406 | 0.308 |
| ternary_12 | I_vs_E_pi_Phi | 0.028 | 0.0767 |
| ternary_12 | efficiency_vs_E_pi_phi_s | -0.0769 | -0.0026 |
| ternary_12 | efficiency_vs_E_pi_Phi | 0.3986 | 0.4742 |
| ternary_12 | I_vs_triad_complex_mass | 0.5483 | 0.4099 |
| ternary_12 | I_vs_alpha_S | 0.6783 | 0.6051 |

## Findings
1. Shannon mutual information does not predict micro integration. Across all 30 systems, Spearman(I, E_π[φ_s]) = 0.1209 and Pearson = 0.0362. Within the binary bottlenecks the relation is negative (Spearman -0.1189). MOD2_PARITY and AGREEMENT carry little information (I = 0.163 and 0.289 at ε = 0.05) but have the highest binary φ_s (0.143 and 0.173). THRESHOLD_3 and EXTREME_2 carry the most information (I ≈ 0.65) but have low φ_s (0.037 and 0.026).
2. Mutual information tracks full CES Φ moderately: Spearman 0.5671, Pearson 0.5794 over 30 systems. Compression efficiency tracks Φ better (Spearman 0.7562), but not φ_s (Spearman -0.0269).
3. The binary bottleneck loses information and integration on average. At ε = 0.05 the mean I is 0.411435 bits for (3,2,3) vs 0.725446 for (3,3,3); mean φ_s is 0.065406 vs 0.09441; mean Φ is 3.103588 vs 3.851306. The same ordering holds at ε = 0.02 and 0.15.
4. Lossy compression does not by itself lower integration. The binary MOD2_PARITY bottleneck matches the ternary MOD3_SUM φ_s (0.1426 vs 0.1747 at ε = 0.05) despite carrying far less information (0.163 vs 0.904 bits). Integration depends on the structure of the compression, not on how many bits it keeps.
5. RANK_GT is the asymmetric case: E_π[φ_s] = 0 at all noise levels, and its complex is a dyad in 93–99% of stationary mass. Its actual-causation shares are asymmetric (α_W 0.288 vs α_C 0.219 at ε = 0.05).
6. The mediator's actual-causation share α_S is slightly higher for binary bottlenecks (mean 0.471 vs 0.451 at ε = 0.05).

## PyPhi 2.0 audit
No crashes or failures: 0 recorded issues across analyze, Substrate.complexes and actual.account on mixed-radix and ternary substrates. No new non-binary bug was found, so no reproducer was written.
