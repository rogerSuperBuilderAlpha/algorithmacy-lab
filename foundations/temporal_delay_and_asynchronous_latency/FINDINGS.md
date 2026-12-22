# Findings: Temporal Delay and Asynchronous Latency (W, S, D, C)

Wave 158. PyPhi 2.0 main 929093f0, IIT_4_0_2026, eps = 0.05, p = (1-2eps) x + eps on every node including the delay register D, exact minimal cm inferred from each TPM, 75 exact 4-node systems (3 regimes x 5 S gates x q in {0, 0.25, 0.5, 0.75, 1.0}). Node order W, S, D, C. Row field x is q. Max stationary residual 1.8e-15. No exceptions, warnings or non-finite values.

Rules (gate(W, C); MAJ = MAJ(W, S, C)):
- AI_LAG_BUFFER: S' <- gate(W, C); D' <- S; W', C' <- (1-q) S + q D
- HUMAN_FEEDBACK_LAG: W', C' <- S; D' <- W; S' <- E[gate] with W's input replaced by eW = (1-q) W + q D (exact multilinear expectation; MAJ over eW, S, C)
- FAST_AI_VS_SLOW_HUMAN_CHANNEL: S' <- gate(W, C); D' <- W; W' <- (1-q) S + q C; C' <- (1-q) S + q D

Baseline note: at q = 0 the 4-node systems are not the 3-node baseline, because D is still present. In AI_LAG_BUFFER at q = 0, D copies S but nothing reads D; in the other two regimes at q = 0, D copies W but nothing reads D. phi_s of the 4-node system is 0 at q = 0 in all regimes, and the unread register takes 11-16% of causal share, so alpha_S at q = 0 is 46.8% (AI lag) or 36.3% (other two), not directly comparable to the 3-node 46.9%. alpha_H = alpha_W + alpha_C excludes D; in HUMAN_FEEDBACK_LAG and FAST_AI_VS_SLOW_HUMAN_CHANNEL, D is a copy of human W, so it is human-side there.

## Answers

**Q1 (AI_LAG_BUFFER): delaying AI output moves causal share from S into the buffer D, but it does not create an {S, D} complex, and humans are not kept out of the main complex.** Mean alpha_S falls from 46.8% (q = 0) to 24.3% (q = 1), while mean alpha_D rises from 12.5% to 35.2%; alpha_S + alpha_D stays between 59.4% and 63.0%. Human shares barely move (mean alpha_W = alpha_C about 18.5-20.3%). The complex {S, D} never appears (0.0% in all 25 systems). Instead, as q grows, D joins the whole-system complex: mean WSDC mass is 0.0% at q <= 0.25, 9.1% at q = 0.5, 35.3% at q = 0.75 and 44.4% at q = 1.0 (LITERACY 90.5%, XOR 90.5% at q = 1), and that complex includes W and C. Strict TRUE_MACRO is weakened only at full lag: mean 27.9% at q = 0 and 7.2% at q = 1.0 (XOR 90.5% -> 0.0%; AND 16.4% -> 7.4%), with lenient TM 19.6% at q = 1. So AI lag redistributes causal share inside the algorithmic side (S to D) and absorbs the buffer into the main complex together with the humans, rather than isolating an {S, D} core.

**Q2 (HUMAN_FEEDBACK_LAG): stale human telemetry does not break TRUE_MACRO; it strengthens macro co-option at intermediate lag, and phi_s rises rather than falls.** Mean strict TM goes 26.3% (q = 0) -> 53.1% -> 54.3% -> 44.9% -> 34.7% (q = 1). LITERACY reaches 100% strict TM at q = 1 (45.2% at q = 0), with WSD as the leading coarse-graining; XOR is the exception, falling from 23.7% to 0.0% at q = 1 while WSDC covers 90.5%. Mean E_phi_s rises from 0.00000 at q = 0 to 0.07655 at q = 1 (XOR 0.2679). Mean alpha_S is flat at 34.8-36.3% across q. The {S, C} complex becomes prominent (mean 40.8% at q = 0.25, 100% for LITERACY at q = 0.25 and 0.5), i.e. the approver-side pair {S, C} with the delayed W excluded. So stale telemetry leaves AI causal share intact and increases, rather than reduces, both macro co-option (except XOR) and phi_s.

**Q3 (FAST_AI_VS_SLOW_HUMAN_CHANNEL): yes, the lagged human-to-human channel forms the human-side complex {W, D, C} and pushes S out, but strict TRUE_MACRO is not fully dissolved.** {W, D, C} appears in a mean 38.4% of stationary mass at q = 0.25, 82.7% at q = 0.5, and 100.0% at q = 0.75 and q = 1.0 in every gate. {W, C} never appears (0.0%). S-in-complex mass falls from a mean 60.7% at q = 0 to 6.4% at q = 0.75 and 10.0% at q = 1.0 (the remainder at q = 1 is an S-only complex in MAJ, 50%). Mean alpha_S falls from 36.3% to 15.3%, and mean alpha_H rises from 50.9% to 60.2%. However, strict TM is 37.5% in every gate at q = 1.0 (mean 78.2% at q = 0.25), with CG* = WDC: the macro structure that remains is the human-side {W, D, C} coarse-graining, not AI co-option. So the slow peer relay wins the complex competition against instant S once q >= 0.75, and the residual strict macro mass is human-side.

**Q4 (PyPhi 2.0 audit):** 75/75 systems completed; 0 exceptions, 0 warnings, 0 non-finite values; max stationary residual 1.76e-15. cm = ones vs minimal cm was checked on all 75 systems: phi_s is identical everywhere (max |delta phi_s| = 0). Phi differs in 8 systems: HUMAN_FEEDBACK_LAG MAJ at every q (|delta Phi| = 2.58, 2.95, 4.01, 17.31, 2.18), FAST_AI_VS_SLOW_HUMAN_CHANNEL LITERACY q = 0.5 (0.98) and MAJ q = 0 and 1 (2.58, 0.69). This is the known cm over-specification sensitivity already reproduced in repros/repro_wave107_cm_overspecification_changes_phi.py, so no new reproducer was written. Observation, not flagged as a bug: AI_LAG_BUFFER MAJ gives very large finite Phi at intermediate q (E_Phi 78.8 at q = 0.25, 118.8 at q = 0.5, 70.4 at q = 0.75; state (0,0,0,0) reaches 175.7 at q = 0.5), identical under cm = ones.

# Wave 158 means over 5 S gates

| regime | q | aW | aS | aD | aC | aH | aS+aD | E_phi_s | E_Phi | TM strict | TM lenient | WDC | WSDC | SC | WSC | WSD | SDC | S in complex | empty |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AI_LAG_BUFFER | 0.0 | 20.3% | 46.8% | 12.5% | 20.3% | 40.6% | 59.4% | 0.00000 | 5.396 | 27.9% | 35.1% | 0.0% | 0.0% | 2.6% | 44.0% | 0.0% | 0.0% | 49.6% | 50.4% |
| AI_LAG_BUFFER | 0.25 | 19.2% | 41.4% | 20.1% | 19.2% | 38.5% | 61.5% | 0.02466 | 18.186 | 22.5% | 25.2% | 0.0% | 0.0% | 6.4% | 35.4% | 0.0% | 0.0% | 49.1% | 50.9% |
| AI_LAG_BUFFER | 0.5 | 18.5% | 36.4% | 26.6% | 18.5% | 37.0% | 63.0% | 0.04088 | 26.281 | 26.2% | 28.7% | 0.0% | 9.1% | 7.3% | 24.5% | 0.0% | 0.0% | 49.3% | 50.7% |
| AI_LAG_BUFFER | 0.75 | 19.2% | 30.4% | 31.2% | 19.2% | 38.4% | 61.6% | 0.09335 | 16.928 | 28.2% | 32.1% | 0.0% | 35.3% | 1.1% | 1.5% | 6.3% | 6.3% | 51.6% | 48.4% |
| AI_LAG_BUFFER | 1.0 | 20.2% | 24.3% | 35.2% | 20.2% | 40.5% | 59.5% | 0.10928 | 4.396 | 7.2% | 19.6% | 0.0% | 44.4% | 0.0% | 0.0% | 3.8% | 3.8% | 52.0% | 48.0% |
| HUMAN_FEEDBACK_LAG | 0.0 | 31.1% | 36.3% | 12.8% | 19.8% | 50.9% | 49.1% | 0.00000 | 6.239 | 26.3% | 26.3% | 0.0% | 0.0% | 4.1% | 44.0% | 0.0% | 0.0% | 60.7% | 39.3% |
| HUMAN_FEEDBACK_LAG | 0.25 | 30.0% | 35.5% | 14.9% | 19.6% | 49.6% | 50.4% | 0.01381 | 6.840 | 53.1% | 53.1% | 0.0% | 0.0% | 40.8% | 14.5% | 0.0% | 0.0% | 63.1% | 36.9% |
| HUMAN_FEEDBACK_LAG | 0.5 | 28.9% | 34.8% | 16.9% | 19.4% | 48.3% | 51.7% | 0.02712 | 8.555 | 54.3% | 54.3% | 0.0% | 3.3% | 35.1% | 10.7% | 0.0% | 0.0% | 60.0% | 40.0% |
| HUMAN_FEEDBACK_LAG | 0.75 | 27.2% | 35.3% | 17.9% | 19.5% | 46.8% | 53.2% | 0.07316 | 6.410 | 44.9% | 44.9% | 0.0% | 19.3% | 23.4% | 0.0% | 15.6% | 0.0% | 58.3% | 41.7% |
| HUMAN_FEEDBACK_LAG | 1.0 | 25.4% | 36.0% | 19.0% | 19.7% | 45.1% | 54.9% | 0.07655 | 3.562 | 34.7% | 34.7% | 0.0% | 19.1% | 16.1% | 0.0% | 17.7% | 0.0% | 52.9% | 47.1% |
| FAST_AI_VS_SLOW_HUMAN_CHANNEL | 0.0 | 31.1% | 36.3% | 12.8% | 19.8% | 50.9% | 49.1% | 0.00000 | 6.239 | 26.3% | 26.3% | 0.0% | 0.0% | 4.1% | 44.0% | 0.0% | 0.0% | 60.7% | 39.3% |
| FAST_AI_VS_SLOW_HUMAN_CHANNEL | 0.25 | 29.6% | 31.6% | 16.6% | 22.1% | 51.8% | 48.2% | 0.04128 | 9.226 | 78.2% | 78.2% | 38.4% | 0.0% | 8.7% | 24.1% | 0.0% | 0.0% | 54.5% | 8.3% |
| FAST_AI_VS_SLOW_HUMAN_CHANNEL | 0.5 | 28.4% | 27.6% | 19.5% | 24.5% | 52.9% | 47.1% | 0.07427 | 13.158 | 76.7% | 76.7% | 82.7% | 0.0% | 3.9% | 6.7% | 0.0% | 0.0% | 21.6% | 0.0% |
| FAST_AI_VS_SLOW_HUMAN_CHANNEL | 0.75 | 29.8% | 21.3% | 22.1% | 26.7% | 56.6% | 43.4% | 0.06132 | 8.114 | 61.2% | 61.2% | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 6.4% | 0.0% |
| FAST_AI_VS_SLOW_HUMAN_CHANNEL | 1.0 | 31.1% | 15.3% | 24.5% | 29.1% | 60.2% | 39.8% | 0.00000 | 3.566 | 37.5% | 37.5% | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 10.0% | 0.0% |

# Wave 158 compact table (all 75 systems)

| Regime | Gate | q | E[phi_s] | E[Phi] | TM strict % | TM lenient % | dominant complex | CG* | WDC % | WSDC % | SC % | S-in % | aW | aS | aD | aC | aH |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AI_LAG_BUFFER | LITERACY | 0.0 | 0.00000 | 4.205 | 9.5 | 9.5 | WSC 90.5% | WS | 0.0 | 0.0 | 0.0 | 90.5 | 0.209 | 0.457 | 0.124 | 0.209 | 0.419 |
| AI_LAG_BUFFER | LITERACY | 0.25 | 0.05693 | 4.007 | 20.5 | 20.5 | WSC 79.5% | WS | 0.0 | 0.0 | 10.2 | 100.0 | 0.200 | 0.406 | 0.194 | 0.200 | 0.400 |
| AI_LAG_BUFFER | LITERACY | 0.5 | 0.06899 | 4.356 | 12.0 | 12.0 | WSC 76.1% | SC | 0.0 | 0.0 | 12.0 | 100.0 | 0.192 | 0.354 | 0.262 | 0.192 | 0.384 |
| AI_LAG_BUFFER | LITERACY | 0.75 | 0.13061 | 4.881 | 31.7 | 31.7 | WSDC 78.3% | WSC|D | 0.0 | 78.3 | 0.0 | 100.0 | 0.199 | 0.292 | 0.309 | 0.199 | 0.398 |
| AI_LAG_BUFFER | LITERACY | 1.0 | 0.15881 | 4.979 | 9.5 | 9.5 | WSDC 90.5% | SDC | 0.0 | 90.5 | 0.0 | 100.0 | 0.209 | 0.230 | 0.352 | 0.209 | 0.418 |
| AI_LAG_BUFFER | AND | 0.0 | 0.00000 | 3.930 | 16.4 | 34.5 | none 83.6% | W|SC | 0.0 | 0.0 | 4.8 | 16.4 | 0.207 | 0.456 | 0.129 | 0.207 | 0.415 |
| AI_LAG_BUFFER | AND | 0.25 | 0.00630 | 3.017 | 16.6 | 23.3 | none 79.6% | W|SC | 0.0 | 0.0 | 8.3 | 20.4 | 0.193 | 0.399 | 0.215 | 0.193 | 0.386 |
| AI_LAG_BUFFER | AND | 0.5 | 0.00728 | 2.914 | 18.6 | 24.7 | none 77.9% | WS|D | 0.0 | 2.5 | 9.3 | 22.1 | 0.184 | 0.345 | 0.286 | 0.184 | 0.368 |
| AI_LAG_BUFFER | AND | 0.75 | 0.01171 | 3.417 | 20.3 | 30.0 | none 77.6% | W|SC|D | 0.0 | 4.3 | 0.0 | 22.4 | 0.194 | 0.281 | 0.331 | 0.194 | 0.388 |
| AI_LAG_BUFFER | AND | 1.0 | 0.03217 | 4.280 | 7.4 | 28.8 | none 79.4% | WSD | 0.0 | 11.1 | 0.0 | 20.6 | 0.209 | 0.227 | 0.355 | 0.209 | 0.418 |
| AI_LAG_BUFFER | OR | 0.0 | 0.00000 | 3.930 | 16.4 | 34.5 | none 83.6% | WS|C | 0.0 | 0.0 | 4.8 | 16.4 | 0.207 | 0.456 | 0.129 | 0.207 | 0.415 |
| AI_LAG_BUFFER | OR | 0.25 | 0.00630 | 3.017 | 16.6 | 23.3 | none 79.6% | W|SC | 0.0 | 0.0 | 8.3 | 20.4 | 0.193 | 0.399 | 0.215 | 0.193 | 0.386 |
| AI_LAG_BUFFER | OR | 0.5 | 0.00728 | 3.027 | 18.6 | 24.7 | none 77.9% | WS|D | 0.0 | 2.5 | 9.3 | 22.1 | 0.184 | 0.345 | 0.286 | 0.184 | 0.368 |
| AI_LAG_BUFFER | OR | 0.75 | 0.01171 | 3.417 | 20.3 | 30.0 | none 77.6% | W|SC|D | 0.0 | 4.3 | 0.0 | 22.4 | 0.194 | 0.281 | 0.331 | 0.194 | 0.388 |
| AI_LAG_BUFFER | OR | 1.0 | 0.03217 | 4.226 | 9.5 | 30.9 | none 79.4% | WSD | 0.0 | 11.1 | 0.0 | 20.6 | 0.209 | 0.227 | 0.355 | 0.209 | 0.418 |
| AI_LAG_BUFFER | XOR | 0.0 | 0.00000 | 2.191 | 90.5 | 90.5 | WSC 90.5% | WSC | 0.0 | 0.0 | 0.0 | 90.5 | 0.191 | 0.487 | 0.131 | 0.191 | 0.383 |
| AI_LAG_BUFFER | XOR | 0.25 | 0.05380 | 2.113 | 48.3 | 48.3 | WSC 79.4% | WSC | 0.0 | 0.0 | 0.0 | 79.4 | 0.184 | 0.430 | 0.201 | 0.184 | 0.369 |
| AI_LAG_BUFFER | XOR | 0.5 | 0.12086 | 2.279 | 70.0 | 70.0 | WSDC 40.8% | WSC|D | 0.0 | 40.8 | 0.0 | 74.2 | 0.178 | 0.376 | 0.268 | 0.178 | 0.356 |
| AI_LAG_BUFFER | XOR | 0.75 | 0.28845 | 2.517 | 44.9 | 44.9 | WSDC 79.4% | WSC|D | 0.0 | 79.4 | 0.0 | 79.4 | 0.184 | 0.313 | 0.320 | 0.184 | 0.367 |
| AI_LAG_BUFFER | XOR | 1.0 | 0.26788 | 2.703 | 0.0 | 0.0 | WSDC 90.5% | none | 0.0 | 90.5 | 0.0 | 90.5 | 0.190 | 0.248 | 0.372 | 0.190 | 0.381 |
| AI_LAG_BUFFER | MAJ | 0.0 | 0.00000 | 12.725 | 6.7 | 6.7 | none 65.5% | SC | 0.0 | 0.0 | 3.3 | 34.5 | 0.200 | 0.486 | 0.115 | 0.200 | 0.399 |
| AI_LAG_BUFFER | MAJ | 0.25 | 0.00000 | 78.776 | 10.5 | 10.5 | none 74.7% | SC | 0.0 | 0.0 | 5.2 | 25.3 | 0.192 | 0.438 | 0.179 | 0.192 | 0.383 |
| AI_LAG_BUFFER | MAJ | 0.5 | 0.00000 | 118.831 | 11.9 | 11.9 | none 72.1% | WS | 0.0 | 0.0 | 5.9 | 27.9 | 0.187 | 0.400 | 0.227 | 0.187 | 0.374 |
| AI_LAG_BUFFER | MAJ | 0.75 | 0.02426 | 70.408 | 24.0 | 24.0 | none 66.0% | WSC | 0.0 | 10.0 | 5.6 | 34.0 | 0.190 | 0.352 | 0.268 | 0.190 | 0.381 |
| AI_LAG_BUFFER | MAJ | 1.0 | 0.05536 | 5.794 | 9.5 | 29.1 | none 71.8% | WSD | 0.0 | 18.7 | 0.0 | 28.2 | 0.195 | 0.286 | 0.325 | 0.195 | 0.390 |
| HUMAN_FEEDBACK_LAG | LITERACY | 0.0 | 0.00000 | 4.725 | 45.2 | 45.2 | WSC 90.5% | WS | 0.0 | 0.0 | 1.3 | 100.0 | 0.324 | 0.349 | 0.120 | 0.207 | 0.531 |
| HUMAN_FEEDBACK_LAG | LITERACY | 0.25 | 0.01446 | 3.970 | 98.3 | 98.3 | SC 100.0% | WS|C | 0.0 | 0.0 | 100.0 | 100.0 | 0.309 | 0.342 | 0.143 | 0.206 | 0.515 |
| HUMAN_FEEDBACK_LAG | LITERACY | 0.5 | 0.03353 | 3.823 | 87.1 | 87.1 | SC 100.0% | SC | 0.0 | 0.0 | 100.0 | 100.0 | 0.293 | 0.336 | 0.167 | 0.204 | 0.497 |
| HUMAN_FEEDBACK_LAG | LITERACY | 0.75 | 0.06443 | 3.584 | 98.8 | 98.8 | SC 51.8% | WSD|C | 0.0 | 0.0 | 51.8 | 100.0 | 0.272 | 0.343 | 0.182 | 0.203 | 0.475 |
| HUMAN_FEEDBACK_LAG | LITERACY | 1.0 | 0.09983 | 3.154 | 100.0 | 100.0 | WSD 61.6% | WSD | 0.0 | 0.0 | 38.4 | 100.0 | 0.251 | 0.351 | 0.197 | 0.202 | 0.452 |
| HUMAN_FEEDBACK_LAG | AND | 0.0 | 0.00000 | 4.396 | 16.4 | 16.4 | none 65.5% | WSC | 0.0 | 0.0 | 7.0 | 34.5 | 0.326 | 0.344 | 0.126 | 0.205 | 0.530 |
| HUMAN_FEEDBACK_LAG | AND | 0.25 | 0.00295 | 3.430 | 39.2 | 39.2 | none 59.4% | W|SC | 0.0 | 0.0 | 22.3 | 40.6 | 0.317 | 0.335 | 0.149 | 0.199 | 0.515 |
| HUMAN_FEEDBACK_LAG | AND | 0.5 | 0.00394 | 3.382 | 33.6 | 33.6 | none 65.9% | SC | 0.0 | 1.7 | 27.7 | 34.1 | 0.307 | 0.329 | 0.169 | 0.195 | 0.502 |
| HUMAN_FEEDBACK_LAG | AND | 0.75 | 0.00239 | 2.971 | 29.0 | 29.0 | none 69.5% | SC | 0.0 | 0.8 | 19.4 | 30.5 | 0.293 | 0.332 | 0.180 | 0.195 | 0.488 |
| HUMAN_FEEDBACK_LAG | AND | 1.0 | 0.00073 | 3.168 | 23.5 | 23.5 | none 76.0% | W|SC|D | 0.0 | 0.3 | 14.5 | 24.0 | 0.278 | 0.336 | 0.190 | 0.197 | 0.475 |
| HUMAN_FEEDBACK_LAG | OR | 0.0 | 0.00000 | 4.480 | 16.4 | 16.4 | none 65.5% | WSC | 0.0 | 0.0 | 7.0 | 34.5 | 0.326 | 0.344 | 0.126 | 0.205 | 0.530 |
| HUMAN_FEEDBACK_LAG | OR | 0.25 | 0.00295 | 3.066 | 39.2 | 39.2 | none 59.4% | W|SC | 0.0 | 0.0 | 22.3 | 40.6 | 0.317 | 0.335 | 0.149 | 0.199 | 0.515 |
| HUMAN_FEEDBACK_LAG | OR | 0.5 | 0.00394 | 2.986 | 33.6 | 33.6 | none 65.9% | SC | 0.0 | 1.7 | 27.7 | 34.1 | 0.307 | 0.329 | 0.169 | 0.195 | 0.502 |
| HUMAN_FEEDBACK_LAG | OR | 0.75 | 0.00239 | 2.532 | 29.0 | 29.0 | none 69.5% | SC | 0.0 | 0.8 | 19.4 | 30.5 | 0.293 | 0.332 | 0.180 | 0.195 | 0.488 |
| HUMAN_FEEDBACK_LAG | OR | 1.0 | 0.00073 | 3.041 | 23.7 | 23.7 | none 76.0% | W|SC|D | 0.0 | 0.3 | 14.5 | 24.0 | 0.278 | 0.336 | 0.190 | 0.197 | 0.475 |
| HUMAN_FEEDBACK_LAG | XOR | 0.0 | 0.00000 | 3.492 | 23.7 | 23.7 | WSC 90.5% | WSC | 0.0 | 0.0 | 4.8 | 100.0 | 0.281 | 0.385 | 0.164 | 0.170 | 0.451 |
| HUMAN_FEEDBACK_LAG | XOR | 0.25 | 0.04869 | 2.759 | 69.7 | 69.7 | WSC 49.9% | WS | 0.0 | 0.0 | 48.9 | 100.0 | 0.279 | 0.370 | 0.172 | 0.178 | 0.458 |
| HUMAN_FEEDBACK_LAG | XOR | 0.5 | 0.09422 | 2.094 | 90.3 | 90.3 | WS 41.6% | W|SC|D | 0.0 | 12.9 | 4.8 | 100.0 | 0.276 | 0.359 | 0.180 | 0.186 | 0.461 |
| HUMAN_FEEDBACK_LAG | XOR | 0.75 | 0.28349 | 1.481 | 37.2 | 37.2 | WSDC 90.5% | W|SC|D | 0.0 | 90.5 | 9.5 | 100.0 | 0.267 | 0.363 | 0.183 | 0.188 | 0.454 |
| HUMAN_FEEDBACK_LAG | XOR | 1.0 | 0.26788 | 1.487 | 0.0 | 0.0 | WSDC 90.5% | none | 0.0 | 90.5 | 0.0 | 90.5 | 0.252 | 0.372 | 0.186 | 0.190 | 0.443 |
| HUMAN_FEEDBACK_LAG | MAJ | 0.0 | 0.00000 | 14.100 | 29.8 | 29.8 | none 65.5% | WS | 0.0 | 0.0 | 0.6 | 34.5 | 0.298 | 0.395 | 0.106 | 0.202 | 0.500 |
| HUMAN_FEEDBACK_LAG | MAJ | 0.25 | 0.00000 | 20.977 | 18.9 | 18.9 | none 65.9% | SC | 0.0 | 0.0 | 10.7 | 34.1 | 0.280 | 0.391 | 0.132 | 0.196 | 0.476 |
| HUMAN_FEEDBACK_LAG | MAJ | 0.5 | 0.00000 | 30.489 | 26.9 | 26.9 | none 68.4% | SC | 0.0 | 0.0 | 15.5 | 31.6 | 0.263 | 0.385 | 0.159 | 0.193 | 0.456 |
| HUMAN_FEEDBACK_LAG | MAJ | 0.75 | 0.01311 | 21.483 | 30.6 | 30.6 | none 69.4% | SC | 0.0 | 4.4 | 16.7 | 30.6 | 0.238 | 0.394 | 0.173 | 0.196 | 0.433 |
| HUMAN_FEEDBACK_LAG | MAJ | 1.0 | 0.01359 | 6.961 | 26.2 | 26.2 | none 73.8% | SC | 0.0 | 4.6 | 13.1 | 26.2 | 0.210 | 0.404 | 0.187 | 0.198 | 0.409 |
| FAST_AI_VS_SLOW_HUMAN_CHANNEL | LITERACY | 0.0 | 0.00000 | 4.725 | 45.2 | 45.2 | WSC 90.5% | WS | 0.0 | 0.0 | 1.3 | 100.0 | 0.324 | 0.349 | 0.120 | 0.207 | 0.531 |
| FAST_AI_VS_SLOW_HUMAN_CHANNEL | LITERACY | 0.25 | 0.04386 | 6.209 | 100.0 | 100.0 | WSC 47.8% | WDC|S | 0.0 | 0.0 | 17.5 | 100.0 | 0.306 | 0.302 | 0.159 | 0.233 | 0.539 |
| FAST_AI_VS_SLOW_HUMAN_CHANNEL | LITERACY | 0.5 | 0.07842 | 10.064 | 67.5 | 67.5 | WDC 80.2% | WDC | 80.2 | 0.0 | 7.0 | 19.8 | 0.293 | 0.261 | 0.189 | 0.257 | 0.550 |
| FAST_AI_VS_SLOW_HUMAN_CHANNEL | LITERACY | 0.75 | 0.06652 | 5.907 | 68.1 | 68.1 | WDC 100.0% | WDC | 100.0 | 0.0 | 0.0 | 0.0 | 0.306 | 0.191 | 0.218 | 0.284 | 0.591 |
| FAST_AI_VS_SLOW_HUMAN_CHANNEL | LITERACY | 1.0 | 0.00000 | 2.712 | 37.5 | 37.5 | WDC 100.0% | WDC | 100.0 | 0.0 | 0.0 | 0.0 | 0.321 | 0.111 | 0.253 | 0.315 | 0.635 |
| FAST_AI_VS_SLOW_HUMAN_CHANNEL | AND | 0.0 | 0.00000 | 4.396 | 16.4 | 16.4 | none 65.5% | WSC | 0.0 | 0.0 | 7.0 | 34.5 | 0.326 | 0.344 | 0.126 | 0.205 | 0.530 |
| FAST_AI_VS_SLOW_HUMAN_CHANNEL | AND | 0.25 | 0.03626 | 3.923 | 80.3 | 80.3 | WDC 60.1% | WDC | 60.1 | 0.0 | 5.6 | 23.8 | 0.309 | 0.291 | 0.170 | 0.229 | 0.538 |
| FAST_AI_VS_SLOW_HUMAN_CHANNEL | AND | 0.5 | 0.08052 | 4.803 | 86.6 | 86.6 | WDC 95.5% | WDC | 95.5 | 0.0 | 1.0 | 4.5 | 0.292 | 0.246 | 0.205 | 0.256 | 0.549 |
| FAST_AI_VS_SLOW_HUMAN_CHANNEL | AND | 0.75 | 0.06925 | 3.985 | 60.5 | 60.5 | WDC 100.0% | WDC | 100.0 | 0.0 | 0.0 | 0.0 | 0.308 | 0.177 | 0.232 | 0.283 | 0.591 |
| FAST_AI_VS_SLOW_HUMAN_CHANNEL | AND | 1.0 | 0.00000 | 3.209 | 37.5 | 37.5 | WDC 100.0% | WDC | 100.0 | 0.0 | 0.0 | 0.0 | 0.320 | 0.120 | 0.251 | 0.308 | 0.629 |
| FAST_AI_VS_SLOW_HUMAN_CHANNEL | OR | 0.0 | 0.00000 | 4.480 | 16.4 | 16.4 | none 65.5% | WSC | 0.0 | 0.0 | 7.0 | 34.5 | 0.326 | 0.344 | 0.126 | 0.205 | 0.530 |
| FAST_AI_VS_SLOW_HUMAN_CHANNEL | OR | 0.25 | 0.03626 | 3.846 | 80.3 | 80.3 | WDC 60.1% | WDC | 60.1 | 0.0 | 5.6 | 23.8 | 0.309 | 0.291 | 0.170 | 0.229 | 0.538 |
| FAST_AI_VS_SLOW_HUMAN_CHANNEL | OR | 0.5 | 0.08052 | 4.640 | 81.4 | 81.4 | WDC 95.5% | WDC | 95.5 | 0.0 | 1.0 | 4.5 | 0.292 | 0.246 | 0.205 | 0.256 | 0.549 |
| FAST_AI_VS_SLOW_HUMAN_CHANNEL | OR | 0.75 | 0.06925 | 3.976 | 60.5 | 60.5 | WDC 100.0% | WDC | 100.0 | 0.0 | 0.0 | 0.0 | 0.308 | 0.177 | 0.232 | 0.283 | 0.591 |
| FAST_AI_VS_SLOW_HUMAN_CHANNEL | OR | 1.0 | 0.00000 | 3.211 | 37.5 | 37.5 | WDC 100.0% | WDC | 100.0 | 0.0 | 0.0 | 0.0 | 0.320 | 0.120 | 0.251 | 0.308 | 0.629 |
| FAST_AI_VS_SLOW_HUMAN_CHANNEL | XOR | 0.0 | 0.00000 | 3.492 | 23.7 | 23.7 | WSC 90.5% | WSC | 0.0 | 0.0 | 4.8 | 100.0 | 0.281 | 0.385 | 0.164 | 0.170 | 0.451 |
| FAST_AI_VS_SLOW_HUMAN_CHANNEL | XOR | 0.25 | 0.04865 | 5.484 | 45.5 | 45.5 | WSC 66.1% | WDC|S | 1.8 | 0.0 | 13.6 | 98.2 | 0.276 | 0.340 | 0.190 | 0.194 | 0.470 |
| FAST_AI_VS_SLOW_HUMAN_CHANNEL | XOR | 0.5 | 0.04739 | 6.600 | 59.8 | 59.8 | WDC 43.5% | SC | 43.5 | 0.0 | 8.8 | 56.5 | 0.274 | 0.300 | 0.213 | 0.213 | 0.487 |
| FAST_AI_VS_SLOW_HUMAN_CHANNEL | XOR | 0.75 | 0.02842 | 3.830 | 52.7 | 52.7 | WDC 100.0% | WDC | 100.0 | 0.0 | 0.0 | 0.0 | 0.289 | 0.249 | 0.233 | 0.229 | 0.518 |
| FAST_AI_VS_SLOW_HUMAN_CHANNEL | XOR | 1.0 | 0.00000 | 3.172 | 37.5 | 37.5 | WDC 100.0% | WDC | 100.0 | 0.0 | 0.0 | 0.0 | 0.301 | 0.199 | 0.251 | 0.249 | 0.550 |
| FAST_AI_VS_SLOW_HUMAN_CHANNEL | MAJ | 0.0 | 0.00000 | 14.100 | 29.8 | 29.8 | none 65.5% | WS | 0.0 | 0.0 | 0.6 | 34.5 | 0.298 | 0.395 | 0.106 | 0.202 | 0.500 |
| FAST_AI_VS_SLOW_HUMAN_CHANNEL | MAJ | 0.25 | 0.04139 | 26.666 | 84.8 | 84.8 | WDC 63.8% | WDC | 69.9 | 0.0 | 1.0 | 26.9 | 0.281 | 0.358 | 0.139 | 0.223 | 0.503 |
| FAST_AI_VS_SLOW_HUMAN_CHANNEL | MAJ | 0.5 | 0.08447 | 39.682 | 88.4 | 88.4 | WDC 77.4% | WDC | 98.6 | 0.0 | 1.4 | 22.6 | 0.269 | 0.326 | 0.165 | 0.241 | 0.509 |
| FAST_AI_VS_SLOW_HUMAN_CHANNEL | MAJ | 0.75 | 0.07314 | 22.871 | 64.3 | 64.3 | WDC 67.9% | WDC | 100.0 | 0.0 | 0.0 | 32.1 | 0.280 | 0.273 | 0.188 | 0.258 | 0.539 |
| FAST_AI_VS_SLOW_HUMAN_CHANNEL | MAJ | 1.0 | 0.00000 | 5.524 | 37.5 | 37.5 | S + WDC 50.0% | WDC | 100.0 | 0.0 | 0.0 | 50.0 | 0.293 | 0.214 | 0.219 | 0.273 | 0.567 |
