# Findings: Channel Asymmetry and Feedback Bandwidth (W, S, C)

Wave 155. PyPhi 2.0 main 929093f0, IIT_4_0_2026, eps = 0.05, p = (1-2eps) x + eps, exact minimal cm inferred from each TPM, 90 systems (3 regimes x 5 S gates x 6 parameter values). Each row stores its regime parameter as x (s, d or b). Max stationary residual 1.2e-15. No exceptions, warnings or non-finite values. The fully mediated baseline (s = 1, d = 0, b = 0) is identical across regimes and reproduces the Wave 151/154 baseline (mean aS 46.9%, E_phi_s 0.09064, TM strict 28.5%).

Rules (S' <- gate(W, C); MAJ = MAJ(W, S, C)):
- SURVEILLANCE_VS_NUDGE: W' <- s S + (1-s) W; C' <- s S + (1-s) C; S senses (W, C) at full fidelity. s in {0, 0.2, 0.4, 0.6, 0.8, 1.0}
- NOISY_TELEMETRY_HARD_ENFORCEMENT: W', C' <- S; S' <- sum_{wt,ct} P(wt|W) P(ct|C) gate(wt, S, ct) with independent bit-flip probability d on the telemetry of W and C (exact marginal). d in {0, 0.1, 0.2, 0.3, 0.4, 0.48}
- PARALLEL_PEER_BACKCHANNEL: W' <- (1-b/2) S + (b/2) C; C' <- (1-b/2) S + (b/2) W. b in {0, 0.2, 0.4, 0.6, 0.8, 1.0}

E_phi_WC is the pi-weighted phi of the human-only complex {W, C} as reported by Substrate.complexes (0 when {W, C} is not a complex).

## Answers

**Q1 (SURVEILLANCE_VS_NUDGE): strict TRUE_MACRO co-option appears at the smallest nonzero steering tested, s = 0.2, in 4 of 5 gates; XOR needs s = 0.4.** At s = 0 (humans keep their own state, S only senses) strict TM is 0.0% in every gate, phi_s = 0, and W and C are separate singleton complexes. At s = 0.2 strict TM is LITERACY 59.7%, AND 27.7%, OR 27.7%, MAJ 30.6%, XOR 0.0%; XOR first becomes positive at s = 0.4 (8.4%). The onset is not monotone: LITERACY, AND and OR fall back to 0.0% at s = 0.4, and XOR reaches 90.5% only at full steering s = 1.0. alpha_S rises nearly linearly with s in every gate: mean 19.7% (s = 0) -> 25.7% -> 31.8% -> 36.7% -> 41.5% -> 46.9% (s = 1). Linear slopes of alpha_S per unit s: LITERACY 0.298, AND/OR 0.295, XOR 0.242, MAJ 0.217 (max deviation from the linear fit 0.019). So even weak downstream steering is enough to create macro co-option, while S's causal share grows steadily with steering strength. Note that weak steering creates macro structure without a human dyad: the {W, C} complex never appears in this regime (0.0%).

**Q2 (NOISY_TELEMETRY_HARD_ENFORCEMENT): blinding S does not break co-option; hard downstream enforcement preserves, and slightly raises, alpha_S.** As d goes from 0 to 0.48, mean alpha_S rises from 46.9% to 50.7% (mean alpha_H falls to 49.3%). By gate at d = 0.48: LITERACY 49.0%, AND/OR 49.0%, XOR 49.1%, MAJ 57.7%. Strict TM stays 9.5% for LITERACY and 90.5% for XOR at every d; AND/OR stay between 7.7% and 31.4%; MAJ drops to 0.0% for most d > 0. Mean strict TM at d = 0.48 is 23.8%, close to the 28.5% baseline. What does collapse is integration: mean E_phi_s falls from 0.09064 to 0.00348 and mean E_Phi from 5.698 to 0.358. For MAJ the S-only complex grows to 100% of stationary mass at d >= 0.4. So a nearly blind S that still forces W and C to follow it keeps its causal dominance, even though the triad carries almost no integrated information.

**Q3 (PARALLEL_PEER_BACKCHANNEL): the 50/50 cap does not dissolve strict TRUE_MACRO in general, but it lets {W, C} form alongside S.** At b = 1.0 strict TM is 0.0% only for LITERACY; it remains AND/OR 21.1%, XOR 38.8%, MAJ 26.0% (mean 21.4%). The {W, C} complex is present at b = 1.0 in LITERACY 12.1%, AND/OR 28.6%, XOR 45.3%, MAJ 26.0% (mean 28.1%), but WSC is still the dominant complex for LITERACY, AND, OR and MAJ, and S is in some complex in a mean 75.9% of stationary mass. Intermediate backchannels *increase* co-option: mean strict TM is 78.3% at b = 0.2, 94.1% at b = 0.6 and 93.6% at b = 0.8, while the {W, C} complex reaches a mean 68.2% at b = 0.8. Mean alpha_S falls only from 46.9% to 34.6% at b = 1.0. So keeping S at 50% weight locks in substantial co-option; the backchannel builds a human dyad but does not free it from S, unlike the full override in Wave 154 (u = 1.0 there gives TM 0 and WC 100% in all gates).

**Q4 (PyPhi 2.0 audit):** 90/90 systems completed; 0 exceptions, 0 warnings, 0 non-finite values; max stationary residual 1.17e-15. cm = ones vs minimal cm was checked on all 90 systems: phi_s is identical everywhere (max |delta phi_s| = 0). Phi differs in 7 systems: SURVEILLANCE_VS_NUDGE XOR at s = 0.2, 0.4, 0.6, 0.8 (|delta Phi| = 0.273, 0.576, 0.745, 0.563), and the MAJ baseline (s = 1, d = 0, b = 0) in all three regimes (|delta Phi| = 2.035). This is the known cm over-specification sensitivity already reproduced in repros/repro_wave107_cm_overspecification_changes_phi.py, so no new reproducer was written.

# Wave 155 means over 5 S gates

| regime | x | aW | aS | aC | aH | P(W=C) | E_phi_s | E_Phi | E_phi_WC | TM strict | TM lenient | WC complex | SC complex | WS complex | WSC | S only | S in complex | empty |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SURVEILLANCE_VS_NUDGE | 0.0 | 40.1% | 19.7% | 40.1% | 80.3% | 0.500 | 0.00000 | 3.624 | 0.00000 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 10.0% | 10.0% | 0.0% |
| SURVEILLANCE_VS_NUDGE | 0.2 | 37.2% | 25.7% | 37.2% | 74.3% | 0.663 | 0.03460 | 6.408 | 0.00000 | 29.2% | 29.2% | 0.0% | 11.7% | 11.7% | 21.7% | 0.0% | 45.1% | 0.0% |
| SURVEILLANCE_VS_NUDGE | 0.4 | 34.1% | 31.8% | 34.1% | 68.2% | 0.739 | 0.05568 | 8.673 | 0.00000 | 6.2% | 6.2% | 0.0% | 11.0% | 11.0% | 24.5% | 0.0% | 46.4% | 0.0% |
| SURVEILLANCE_VS_NUDGE | 0.6 | 31.6% | 36.7% | 31.6% | 63.3% | 0.789 | 0.06478 | 9.275 | 0.00000 | 17.1% | 17.1% | 0.0% | 9.0% | 9.0% | 26.4% | 0.0% | 44.5% | 0.0% |
| SURVEILLANCE_VS_NUDGE | 0.8 | 29.2% | 41.5% | 29.2% | 58.5% | 0.834 | 0.08988 | 7.138 | 0.00000 | 13.7% | 13.7% | 0.0% | 6.9% | 6.9% | 36.6% | 0.0% | 50.5% | 0.0% |
| SURVEILLANCE_VS_NUDGE | 1.0 | 26.5% | 46.9% | 26.5% | 53.1% | 0.905 | 0.09064 | 5.698 | 0.00000 | 28.5% | 35.7% | 0.0% | 2.9% | 2.9% | 44.0% | 0.0% | 49.6% | 50.4% |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | 0.0 | 26.5% | 46.9% | 26.5% | 53.1% | 0.905 | 0.09064 | 5.698 | 0.00000 | 28.5% | 35.7% | 0.0% | 2.9% | 2.9% | 44.0% | 0.0% | 49.6% | 50.4% |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | 0.1 | 26.1% | 47.7% | 26.1% | 52.3% | 0.905 | 0.10824 | 4.883 | 0.00000 | 23.8% | 23.8% | 0.0% | 1.9% | 1.9% | 75.9% | 16.5% | 96.2% | 3.8% |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | 0.2 | 25.8% | 48.4% | 25.8% | 51.6% | 0.905 | 0.09178 | 4.107 | 0.00000 | 23.1% | 23.1% | 0.0% | 1.9% | 1.9% | 75.9% | 16.5% | 96.2% | 3.8% |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | 0.3 | 25.4% | 49.2% | 25.4% | 50.8% | 0.905 | 0.05899 | 3.114 | 0.00000 | 29.2% | 29.2% | 0.0% | 1.9% | 1.9% | 76.2% | 16.2% | 96.2% | 3.8% |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | 0.4 | 25.0% | 50.0% | 25.0% | 50.0% | 0.905 | 0.02887 | 1.652 | 0.00000 | 32.5% | 32.5% | 0.0% | 1.9% | 1.9% | 72.4% | 20.0% | 96.2% | 3.8% |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | 0.48 | 24.6% | 50.7% | 24.6% | 49.3% | 0.905 | 0.00348 | 0.358 | 0.00000 | 23.8% | 23.8% | 0.0% | 1.9% | 1.9% | 62.7% | 20.0% | 86.5% | 13.5% |
| PARALLEL_PEER_BACKCHANNEL | 0.0 | 26.5% | 46.9% | 26.5% | 53.1% | 0.905 | 0.09064 | 5.698 | 0.00000 | 28.5% | 35.7% | 0.0% | 2.9% | 2.9% | 44.0% | 0.0% | 49.6% | 50.4% |
| PARALLEL_PEER_BACKCHANNEL | 0.2 | 27.9% | 44.2% | 27.9% | 55.8% | 0.862 | 0.10477 | 6.054 | 0.01536 | 78.3% | 78.3% | 41.3% | 5.6% | 5.6% | 43.2% | 2.5% | 57.0% | 4.2% |
| PARALLEL_PEER_BACKCHANNEL | 0.4 | 29.2% | 41.5% | 29.2% | 58.5% | 0.834 | 0.10652 | 7.153 | 0.03859 | 84.7% | 84.7% | 46.5% | 5.5% | 5.5% | 39.5% | 2.9% | 53.4% | 3.0% |
| PARALLEL_PEER_BACKCHANNEL | 0.6 | 30.5% | 39.0% | 30.5% | 61.0% | 0.811 | 0.11035 | 8.308 | 0.08163 | 94.1% | 94.1% | 61.4% | 3.5% | 3.5% | 31.6% | 3.2% | 41.9% | 0.0% |
| PARALLEL_PEER_BACKCHANNEL | 0.8 | 31.6% | 36.7% | 31.6% | 63.3% | 0.789 | 0.10874 | 9.298 | 0.10885 | 93.6% | 93.6% | 68.2% | 4.0% | 4.0% | 23.7% | 3.6% | 35.3% | 0.0% |
| PARALLEL_PEER_BACKCHANNEL | 1.0 | 32.7% | 34.6% | 32.7% | 65.4% | 0.765 | 0.11828 | 9.553 | 0.07112 | 21.4% | 21.4% | 28.1% | 4.0% | 4.0% | 63.9% | 4.0% | 75.9% | 0.0% |

# Wave 155 compact table (all 90 systems)

| Regime | Gate | x | P(W=C) | E[phi_s] | E[Phi] | E[phi_WC] | TM strict % | TM lenient % | dominant complex | CG* | WC % | SC % | WS % | S-in % | aW | aS | aC | aH |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SURVEILLANCE_VS_NUDGE | LITERACY | 0.0 | 0.500 | 0.00000 | 2.199 | 0.00000 | 0.0 | 0.0 | C + W 100.0% | none | 0.0 | 0.0 | 0.0 | 0.0 | 0.426 | 0.148 | 0.426 | 0.852 |
| SURVEILLANCE_VS_NUDGE | LITERACY | 0.2 | 0.674 | 0.08754 | 5.221 | 0.00000 | 59.7 | 59.7 | WSC 59.7% | WSC | 0.0 | 0.0 | 0.0 | 59.7 | 0.383 | 0.234 | 0.383 | 0.766 |
| SURVEILLANCE_VS_NUDGE | LITERACY | 0.4 | 0.737 | 0.14059 | 6.965 | 0.00000 | 0.0 | 0.0 | WSC 63.3% | none | 0.0 | 13.2 | 13.2 | 89.6 | 0.348 | 0.304 | 0.348 | 0.696 |
| SURVEILLANCE_VS_NUDGE | LITERACY | 0.6 | 0.777 | 0.14957 | 6.786 | 0.00000 | 22.3 | 22.3 | WSC 63.3% | WS | 0.0 | 11.2 | 11.2 | 85.6 | 0.323 | 0.354 | 0.323 | 0.646 |
| SURVEILLANCE_VS_NUDGE | LITERACY | 0.8 | 0.818 | 0.15463 | 5.464 | 0.00000 | 18.2 | 18.2 | WSC 81.8% | WS|C | 0.0 | 9.1 | 9.1 | 100.0 | 0.299 | 0.402 | 0.299 | 0.598 |
| SURVEILLANCE_VS_NUDGE | LITERACY | 1.0 | 0.905 | 0.16717 | 4.388 | 0.00000 | 9.5 | 9.5 | WSC 90.5% | SC | 0.0 | 0.0 | 0.0 | 90.5 | 0.273 | 0.454 | 0.273 | 0.546 |
| SURVEILLANCE_VS_NUDGE | AND | 0.0 | 0.500 | 0.00000 | 3.128 | 0.00000 | 0.0 | 0.0 | C + W 100.0% | none | 0.0 | 0.0 | 0.0 | 0.0 | 0.421 | 0.158 | 0.421 | 0.842 |
| SURVEILLANCE_VS_NUDGE | AND | 0.2 | 0.690 | 0.01816 | 3.664 | 0.00000 | 27.7 | 27.7 | C + W 61.6% | WS | 0.0 | 13.9 | 13.9 | 38.4 | 0.392 | 0.217 | 0.392 | 0.783 |
| SURVEILLANCE_VS_NUDGE | AND | 0.4 | 0.765 | 0.01660 | 5.080 | 0.00000 | 0.0 | 0.0 | C + W 72.1% | none | 0.0 | 10.2 | 10.2 | 27.9 | 0.357 | 0.287 | 0.357 | 0.713 |
| SURVEILLANCE_VS_NUDGE | AND | 0.6 | 0.808 | 0.01333 | 5.207 | 0.00000 | 19.2 | 19.2 | C + W 74.8% | WS | 0.0 | 9.6 | 9.6 | 25.2 | 0.328 | 0.344 | 0.328 | 0.656 |
| SURVEILLANCE_VS_NUDGE | AND | 0.8 | 0.842 | 0.01126 | 3.897 | 0.00000 | 15.8 | 15.8 | C + W 79.1% | WS|C | 0.0 | 7.9 | 7.9 | 20.9 | 0.302 | 0.396 | 0.302 | 0.604 |
| SURVEILLANCE_VS_NUDGE | AND | 1.0 | 0.905 | 0.01482 | 4.123 | 0.00000 | 16.4 | 34.5 | none 83.6% | W|SC | 0.0 | 4.8 | 4.8 | 16.4 | 0.274 | 0.453 | 0.274 | 0.547 |
| SURVEILLANCE_VS_NUDGE | OR | 0.0 | 0.500 | 0.00000 | 3.128 | 0.00000 | 0.0 | 0.0 | C + W 100.0% | none | 0.0 | 0.0 | 0.0 | 0.0 | 0.421 | 0.158 | 0.421 | 0.842 |
| SURVEILLANCE_VS_NUDGE | OR | 0.2 | 0.690 | 0.01816 | 3.664 | 0.00000 | 27.7 | 27.7 | C + W 61.6% | SC | 0.0 | 13.9 | 13.9 | 38.4 | 0.392 | 0.217 | 0.392 | 0.783 |
| SURVEILLANCE_VS_NUDGE | OR | 0.4 | 0.765 | 0.01660 | 5.080 | 0.00000 | 0.0 | 0.0 | C + W 72.1% | none | 0.0 | 10.2 | 10.2 | 27.9 | 0.357 | 0.287 | 0.357 | 0.713 |
| SURVEILLANCE_VS_NUDGE | OR | 0.6 | 0.808 | 0.01333 | 5.054 | 0.00000 | 19.2 | 19.2 | C + W 74.8% | WS | 0.0 | 9.6 | 9.6 | 25.2 | 0.328 | 0.344 | 0.328 | 0.656 |
| SURVEILLANCE_VS_NUDGE | OR | 0.8 | 0.842 | 0.01126 | 3.806 | 0.00000 | 15.8 | 15.8 | C + W 79.1% | W|SC | 0.0 | 7.9 | 7.9 | 20.9 | 0.302 | 0.396 | 0.302 | 0.604 |
| SURVEILLANCE_VS_NUDGE | OR | 1.0 | 0.905 | 0.01482 | 4.053 | 0.00000 | 16.4 | 34.5 | none 83.6% | WS|C | 0.0 | 4.8 | 4.8 | 16.4 | 0.274 | 0.453 | 0.274 | 0.547 |
| SURVEILLANCE_VS_NUDGE | XOR | 0.0 | 0.500 | 0.00000 | 3.340 | 0.00000 | 0.0 | 0.0 | C + W 100.0% | none | 0.0 | 0.0 | 0.0 | 0.0 | 0.376 | 0.248 | 0.376 | 0.752 |
| SURVEILLANCE_VS_NUDGE | XOR | 0.2 | 0.570 | 0.04911 | 4.281 | 0.00000 | 0.0 | 0.0 | C + W 41.6% | none | 0.0 | 15.5 | 15.5 | 58.4 | 0.353 | 0.294 | 0.353 | 0.706 |
| SURVEILLANCE_VS_NUDGE | XOR | 0.4 | 0.654 | 0.09009 | 6.832 | 0.00000 | 8.4 | 8.4 | WSC 44.1% | WSC | 0.0 | 9.9 | 9.9 | 63.9 | 0.329 | 0.342 | 0.329 | 0.658 |
| SURVEILLANCE_VS_NUDGE | XOR | 0.6 | 0.729 | 0.11134 | 6.859 | 0.00000 | 7.1 | 7.1 | WSC 50.2% | WSC | 0.0 | 5.8 | 5.8 | 61.7 | 0.307 | 0.386 | 0.307 | 0.614 |
| SURVEILLANCE_VS_NUDGE | XOR | 0.8 | 0.813 | 0.23963 | 4.840 | 0.00000 | 4.4 | 4.4 | WSC 81.3% | WSC | 0.0 | 2.6 | 2.6 | 86.6 | 0.283 | 0.434 | 0.283 | 0.566 |
| SURVEILLANCE_VS_NUDGE | XOR | 1.0 | 0.905 | 0.20091 | 2.323 | 0.00000 | 90.5 | 90.5 | WSC 90.5% | WSC | 0.0 | 0.0 | 0.0 | 90.5 | 0.253 | 0.494 | 0.253 | 0.506 |
| SURVEILLANCE_VS_NUDGE | MAJ | 0.0 | 0.500 | 0.00000 | 6.323 | 0.00000 | 0.0 | 0.0 | C + W 50.0% | none | 0.0 | 0.0 | 0.0 | 50.0 | 0.364 | 0.272 | 0.364 | 0.728 |
| SURVEILLANCE_VS_NUDGE | MAJ | 0.2 | 0.694 | 0.00000 | 15.213 | 0.00000 | 30.6 | 30.6 | C + W 69.4% | WS | 0.0 | 15.3 | 15.3 | 30.6 | 0.339 | 0.322 | 0.339 | 0.678 |
| SURVEILLANCE_VS_NUDGE | MAJ | 0.4 | 0.774 | 0.01454 | 19.408 | 0.00000 | 22.6 | 22.6 | C + W 77.4% | WS | 0.0 | 11.3 | 11.3 | 22.6 | 0.316 | 0.369 | 0.316 | 0.631 |
| SURVEILLANCE_VS_NUDGE | MAJ | 0.6 | 0.821 | 0.03637 | 22.466 | 0.00000 | 17.9 | 17.9 | C + W 75.4% | SC | 0.0 | 9.0 | 9.0 | 24.6 | 0.296 | 0.408 | 0.296 | 0.592 |
| SURVEILLANCE_VS_NUDGE | MAJ | 0.8 | 0.856 | 0.03262 | 17.683 | 0.00000 | 14.4 | 14.4 | C + W 75.7% | SC | 0.0 | 7.2 | 7.2 | 24.3 | 0.276 | 0.449 | 0.276 | 0.551 |
| SURVEILLANCE_VS_NUDGE | MAJ | 1.0 | 0.905 | 0.05550 | 13.602 | 0.00000 | 9.5 | 9.5 | none 65.5% | W|SC | 0.0 | 4.8 | 4.8 | 34.5 | 0.254 | 0.492 | 0.254 | 0.507 |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | LITERACY | 0.0 | 0.905 | 0.16717 | 4.388 | 0.00000 | 9.5 | 9.5 | WSC 90.5% | SC | 0.0 | 0.0 | 0.0 | 90.5 | 0.273 | 0.454 | 0.273 | 0.546 |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | LITERACY | 0.1 | 0.905 | 0.13148 | 3.414 | 0.00000 | 9.5 | 9.5 | WSC 90.5% | WS | 0.0 | 0.0 | 0.0 | 90.5 | 0.270 | 0.461 | 0.270 | 0.539 |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | LITERACY | 0.2 | 0.905 | 0.09663 | 2.481 | 0.00000 | 9.5 | 9.5 | WSC 90.5% | WS | 0.0 | 0.0 | 0.0 | 90.5 | 0.266 | 0.468 | 0.266 | 0.532 |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | LITERACY | 0.3 | 0.905 | 0.06285 | 1.596 | 0.00000 | 9.5 | 9.5 | WSC 90.5% | SC | 0.0 | 0.0 | 0.0 | 90.5 | 0.262 | 0.476 | 0.262 | 0.524 |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | LITERACY | 0.4 | 0.905 | 0.03047 | 0.766 | 0.00000 | 9.5 | 9.5 | WSC 90.5% | SC | 0.0 | 0.0 | 0.0 | 90.5 | 0.258 | 0.483 | 0.258 | 0.516 |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | LITERACY | 0.48 | 0.905 | 0.00591 | 0.147 | 0.00000 | 9.5 | 9.5 | WSC 90.5% | WS | 0.0 | 0.0 | 0.0 | 90.5 | 0.255 | 0.490 | 0.255 | 0.510 |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | AND | 0.0 | 0.905 | 0.01482 | 4.123 | 0.00000 | 16.4 | 34.5 | none 83.6% | W|SC | 0.0 | 4.8 | 4.8 | 16.4 | 0.274 | 0.453 | 0.274 | 0.547 |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | AND | 0.1 | 0.905 | 0.03693 | 2.830 | 0.00000 | 9.5 | 9.5 | WSC 90.5% | SC | 0.0 | 4.8 | 4.8 | 100.0 | 0.270 | 0.461 | 0.270 | 0.539 |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | AND | 0.2 | 0.905 | 0.05239 | 2.128 | 0.00000 | 7.7 | 7.7 | WSC 90.5% | SC | 0.0 | 4.8 | 4.8 | 100.0 | 0.266 | 0.468 | 0.266 | 0.532 |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | AND | 0.3 | 0.905 | 0.04560 | 1.459 | 0.00000 | 13.5 | 13.5 | WSC 90.5% | SC | 0.0 | 4.8 | 4.8 | 100.0 | 0.262 | 0.476 | 0.262 | 0.524 |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | AND | 0.4 | 0.905 | 0.02833 | 0.745 | 0.00000 | 31.4 | 31.4 | WSC 90.5% | WSC | 0.0 | 4.8 | 4.8 | 100.0 | 0.258 | 0.483 | 0.258 | 0.517 |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | AND | 0.48 | 0.905 | 0.00409 | 0.110 | 0.00000 | 9.5 | 9.5 | WSC 66.2% | WS | 0.0 | 4.8 | 4.8 | 75.7 | 0.255 | 0.490 | 0.255 | 0.510 |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | OR | 0.0 | 0.905 | 0.01482 | 4.053 | 0.00000 | 16.4 | 34.5 | none 83.6% | WS|C | 0.0 | 4.8 | 4.8 | 16.4 | 0.274 | 0.453 | 0.274 | 0.547 |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | OR | 0.1 | 0.905 | 0.03693 | 2.775 | 0.00000 | 9.5 | 9.5 | WSC 90.5% | SC | 0.0 | 4.8 | 4.8 | 100.0 | 0.270 | 0.461 | 0.270 | 0.539 |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | OR | 0.2 | 0.905 | 0.05239 | 2.088 | 0.00000 | 7.7 | 7.7 | WSC 90.5% | WS | 0.0 | 4.8 | 4.8 | 100.0 | 0.266 | 0.468 | 0.266 | 0.532 |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | OR | 0.3 | 0.905 | 0.04560 | 1.433 | 0.00000 | 13.5 | 13.5 | WSC 90.5% | SC | 0.0 | 4.8 | 4.8 | 100.0 | 0.262 | 0.476 | 0.262 | 0.524 |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | OR | 0.4 | 0.905 | 0.02833 | 0.732 | 0.00000 | 31.4 | 31.4 | WSC 90.5% | WSC | 0.0 | 4.8 | 4.8 | 100.0 | 0.258 | 0.483 | 0.258 | 0.517 |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | OR | 0.48 | 0.905 | 0.00409 | 0.108 | 0.00000 | 9.5 | 9.5 | WSC 66.2% | SC | 0.0 | 4.8 | 4.8 | 75.7 | 0.255 | 0.490 | 0.255 | 0.510 |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | XOR | 0.0 | 0.905 | 0.20091 | 2.323 | 0.00000 | 90.5 | 90.5 | WSC 90.5% | WSC | 0.0 | 0.0 | 0.0 | 90.5 | 0.253 | 0.494 | 0.253 | 0.506 |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | XOR | 0.1 | 0.905 | 0.23336 | 1.282 | 0.00000 | 90.5 | 90.5 | WSC 90.5% | WSC | 0.0 | 0.0 | 0.0 | 90.5 | 0.253 | 0.493 | 0.253 | 0.507 |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | XOR | 0.2 | 0.905 | 0.12096 | 0.631 | 0.00000 | 90.5 | 90.5 | WSC 90.5% | WSC | 0.0 | 0.0 | 0.0 | 90.5 | 0.254 | 0.492 | 0.254 | 0.508 |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | XOR | 0.3 | 0.905 | 0.05010 | 0.251 | 0.00000 | 90.5 | 90.5 | WSC 90.5% | WSC | 0.0 | 0.0 | 0.0 | 90.5 | 0.254 | 0.492 | 0.254 | 0.508 |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | XOR | 0.4 | 0.905 | 0.01193 | 0.058 | 0.00000 | 90.5 | 90.5 | WSC 90.5% | WSC | 0.0 | 0.0 | 0.0 | 90.5 | 0.254 | 0.491 | 0.254 | 0.509 |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | XOR | 0.48 | 0.905 | 0.00047 | 0.002 | 0.00000 | 90.5 | 90.5 | WSC 90.5% | WSC | 0.0 | 0.0 | 0.0 | 90.5 | 0.254 | 0.491 | 0.254 | 0.509 |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | MAJ | 0.0 | 0.905 | 0.05550 | 13.602 | 0.00000 | 9.5 | 9.5 | none 65.5% | W|SC | 0.0 | 4.8 | 4.8 | 34.5 | 0.254 | 0.492 | 0.254 | 0.507 |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | MAJ | 0.1 | 0.905 | 0.10249 | 14.114 | 0.00000 | 0.0 | 0.0 | S 82.5% | none | 0.0 | 0.0 | 0.0 | 100.0 | 0.245 | 0.510 | 0.245 | 0.490 |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | MAJ | 0.2 | 0.905 | 0.13650 | 13.207 | 0.00000 | 0.0 | 0.0 | S 82.7% | none | 0.0 | 0.0 | 0.0 | 100.0 | 0.237 | 0.525 | 0.237 | 0.475 |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | MAJ | 0.3 | 0.905 | 0.09083 | 10.829 | 0.00000 | 19.2 | 19.2 | S 80.8% | WSC | 0.0 | 0.0 | 0.0 | 100.0 | 0.229 | 0.542 | 0.229 | 0.458 |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | MAJ | 0.4 | 0.905 | 0.04530 | 5.958 | 0.00000 | 0.0 | 0.0 | S 100.0% | none | 0.0 | 0.0 | 0.0 | 100.0 | 0.220 | 0.561 | 0.220 | 0.439 |
| NOISY_TELEMETRY_HARD_ENFORCEMENT | MAJ | 0.48 | 0.905 | 0.00286 | 1.422 | 0.00000 | 0.0 | 0.0 | S 100.0% | none | 0.0 | 0.0 | 0.0 | 100.0 | 0.212 | 0.577 | 0.212 | 0.423 |
| PARALLEL_PEER_BACKCHANNEL | LITERACY | 0.0 | 0.905 | 0.16717 | 4.388 | 0.00000 | 9.5 | 9.5 | WSC 90.5% | SC | 0.0 | 0.0 | 0.0 | 90.5 | 0.273 | 0.454 | 0.273 | 0.546 |
| PARALLEL_PEER_BACKCHANNEL | LITERACY | 0.2 | 0.849 | 0.16448 | 4.819 | 0.00000 | 70.2 | 70.2 | WSC 84.9% | WC|S | 0.0 | 7.5 | 7.5 | 100.0 | 0.286 | 0.429 | 0.286 | 0.571 |
| PARALLEL_PEER_BACKCHANNEL | LITERACY | 0.4 | 0.818 | 0.15378 | 5.464 | 0.00000 | 77.9 | 77.9 | WSC 81.8% | WC|S | 0.0 | 9.1 | 9.1 | 100.0 | 0.299 | 0.402 | 0.299 | 0.598 |
| PARALLEL_PEER_BACKCHANNEL | LITERACY | 0.6 | 0.796 | 0.14650 | 5.741 | 0.02675 | 100.0 | 100.0 | WSC 62.1% | WC|S | 17.5 | 10.2 | 10.2 | 82.5 | 0.312 | 0.377 | 0.312 | 0.624 |
| PARALLEL_PEER_BACKCHANNEL | LITERACY | 0.8 | 0.777 | 0.14087 | 6.786 | 0.03411 | 100.0 | 100.0 | WSC 63.3% | WC|S | 14.4 | 11.2 | 11.2 | 85.6 | 0.323 | 0.354 | 0.323 | 0.646 |
| PARALLEL_PEER_BACKCHANNEL | LITERACY | 1.0 | 0.758 | 0.14140 | 7.790 | 0.04228 | 0.0 | 0.0 | WSC 63.7% | none | 12.1 | 12.1 | 12.1 | 87.9 | 0.333 | 0.333 | 0.333 | 0.667 |
| PARALLEL_PEER_BACKCHANNEL | AND | 0.0 | 0.905 | 0.01482 | 4.123 | 0.00000 | 16.4 | 34.5 | none 83.6% | W|SC | 0.0 | 4.8 | 4.8 | 16.4 | 0.274 | 0.453 | 0.274 | 0.547 |
| PARALLEL_PEER_BACKCHANNEL | AND | 0.2 | 0.863 | 0.02813 | 3.767 | 0.02350 | 79.0 | 79.0 | WC 60.2% | WC|S | 60.2 | 6.8 | 6.8 | 29.3 | 0.287 | 0.425 | 0.287 | 0.575 |
| PARALLEL_PEER_BACKCHANNEL | AND | 0.4 | 0.842 | 0.04859 | 3.897 | 0.05822 | 80.3 | 80.3 | WC 64.5% | WC|S | 64.5 | 7.9 | 7.9 | 28.1 | 0.302 | 0.396 | 0.302 | 0.604 |
| PARALLEL_PEER_BACKCHANNEL | AND | 0.6 | 0.825 | 0.07451 | 4.755 | 0.12402 | 89.3 | 89.3 | WC 91.1% | WC|S | 91.1 | 1.7 | 1.7 | 8.9 | 0.316 | 0.369 | 0.316 | 0.631 |
| PARALLEL_PEER_BACKCHANNEL | AND | 0.8 | 0.808 | 0.09788 | 5.207 | 0.13750 | 89.9 | 89.9 | WC 90.7% | WC|S | 90.7 | 1.6 | 1.6 | 9.3 | 0.328 | 0.344 | 0.328 | 0.656 |
| PARALLEL_PEER_BACKCHANNEL | AND | 1.0 | 0.789 | 0.11991 | 5.733 | 0.06543 | 21.1 | 21.1 | WSC 71.4% | W|SC | 28.6 | 0.0 | 0.0 | 71.4 | 0.340 | 0.319 | 0.340 | 0.681 |
| PARALLEL_PEER_BACKCHANNEL | OR | 0.0 | 0.905 | 0.01482 | 4.053 | 0.00000 | 16.4 | 34.5 | none 83.6% | WS|C | 0.0 | 4.8 | 4.8 | 16.4 | 0.274 | 0.453 | 0.274 | 0.547 |
| PARALLEL_PEER_BACKCHANNEL | OR | 0.2 | 0.863 | 0.02813 | 3.691 | 0.02350 | 79.0 | 79.0 | WC 60.2% | WC|S | 60.2 | 6.8 | 6.8 | 29.3 | 0.287 | 0.425 | 0.287 | 0.575 |
| PARALLEL_PEER_BACKCHANNEL | OR | 0.4 | 0.842 | 0.04859 | 3.806 | 0.05822 | 80.3 | 80.3 | WC 64.5% | WC|S | 64.5 | 7.9 | 7.9 | 28.1 | 0.302 | 0.396 | 0.302 | 0.604 |
| PARALLEL_PEER_BACKCHANNEL | OR | 0.6 | 0.825 | 0.07451 | 4.595 | 0.12402 | 89.3 | 89.3 | WC 91.1% | WC|S | 91.1 | 1.7 | 1.7 | 8.9 | 0.316 | 0.369 | 0.316 | 0.631 |
| PARALLEL_PEER_BACKCHANNEL | OR | 0.8 | 0.808 | 0.09788 | 5.054 | 0.13750 | 89.9 | 89.9 | WC 90.7% | WC|S | 90.7 | 1.6 | 1.6 | 9.3 | 0.328 | 0.344 | 0.328 | 0.656 |
| PARALLEL_PEER_BACKCHANNEL | OR | 1.0 | 0.789 | 0.11991 | 5.650 | 0.06543 | 21.1 | 21.1 | WSC 71.4% | WS|C | 28.6 | 0.0 | 0.0 | 71.4 | 0.340 | 0.319 | 0.340 | 0.681 |
| PARALLEL_PEER_BACKCHANNEL | XOR | 0.0 | 0.905 | 0.20091 | 2.323 | 0.00000 | 90.5 | 90.5 | WSC 90.5% | WSC | 0.0 | 0.0 | 0.0 | 90.5 | 0.253 | 0.494 | 0.253 | 0.506 |
| PARALLEL_PEER_BACKCHANNEL | XOR | 0.2 | 0.860 | 0.24816 | 3.693 | 0.00000 | 77.0 | 77.0 | WSC 86.0% | WC|S | 0.0 | 7.0 | 7.0 | 100.0 | 0.269 | 0.461 | 0.269 | 0.539 |
| PARALLEL_PEER_BACKCHANNEL | XOR | 0.4 | 0.813 | 0.20897 | 4.916 | 0.00421 | 94.8 | 94.8 | WSC 81.3% | WC|S | 13.4 | 2.6 | 2.6 | 86.6 | 0.283 | 0.434 | 0.283 | 0.566 |
| PARALLEL_PEER_BACKCHANNEL | XOR | 0.6 | 0.769 | 0.16023 | 6.007 | 0.01003 | 100.0 | 100.0 | WSC 76.9% | WC|S | 14.9 | 4.1 | 4.1 | 85.1 | 0.295 | 0.409 | 0.295 | 0.591 |
| PARALLEL_PEER_BACKCHANNEL | XOR | 0.8 | 0.729 | 0.10328 | 6.975 | 0.08539 | 88.4 | 88.4 | WC 45.3% | WC|S | 45.3 | 5.8 | 5.8 | 54.7 | 0.307 | 0.386 | 0.307 | 0.614 |
| PARALLEL_PEER_BACKCHANNEL | XOR | 1.0 | 0.691 | 0.08721 | 8.204 | 0.12239 | 38.8 | 38.8 | WC 45.3% | WC | 45.3 | 7.7 | 7.7 | 54.7 | 0.317 | 0.365 | 0.317 | 0.634 |
| PARALLEL_PEER_BACKCHANNEL | MAJ | 0.0 | 0.905 | 0.05550 | 13.602 | 0.00000 | 9.5 | 9.5 | none 65.5% | W|SC | 0.0 | 4.8 | 4.8 | 34.5 | 0.254 | 0.492 | 0.254 | 0.507 |
| PARALLEL_PEER_BACKCHANNEL | MAJ | 0.2 | 0.875 | 0.05496 | 14.300 | 0.02979 | 86.2 | 86.2 | WC 73.7% | WC|S | 86.2 | 0.0 | 0.0 | 26.3 | 0.264 | 0.472 | 0.264 | 0.528 |
| PARALLEL_PEER_BACKCHANNEL | MAJ | 0.4 | 0.856 | 0.07268 | 17.683 | 0.07231 | 90.1 | 90.1 | WC 75.7% | WC|S | 90.1 | 0.0 | 0.0 | 24.3 | 0.276 | 0.449 | 0.276 | 0.551 |
| PARALLEL_PEER_BACKCHANNEL | MAJ | 0.6 | 0.839 | 0.09602 | 20.440 | 0.12335 | 92.1 | 92.1 | WC 76.0% | WC|S | 92.1 | 0.0 | 0.0 | 24.0 | 0.286 | 0.427 | 0.286 | 0.573 |
| PARALLEL_PEER_BACKCHANNEL | MAJ | 0.8 | 0.821 | 0.10380 | 22.466 | 0.14975 | 100.0 | 100.0 | WC 82.1% | WC|S | 100.0 | 0.0 | 0.0 | 17.9 | 0.296 | 0.408 | 0.296 | 0.592 |
| PARALLEL_PEER_BACKCHANNEL | MAJ | 1.0 | 0.800 | 0.12297 | 20.388 | 0.06006 | 26.0 | 26.0 | WSC 74.0% | WC | 26.0 | 0.0 | 0.0 | 94.0 | 0.304 | 0.391 | 0.304 | 0.609 |
