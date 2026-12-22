# Findings — Algorithmic Retraining, RLHF Sycophancy & Model Collapse

PyPhi 2.0 main 929093f0, IIT_4_0_2026, ε = 0.05. 5 initial gates × 3 retraining regimes × recorded generations g ∈ {0, 1, 2, 4, 8} = 75 systems. Updates run one generation at a time from g = 0 to g = 8. Only S's conditional table is retrained; W' and C' keep copying S with ε = 0.05 noise. The connectivity matrix is the exact minimal one inferred from each TPM.

## Definitions
- g = 0: S' is the canonical gate with ε = 0.05 flip noise. LITERACY is the memory gate S' = S.
- SELF_DISTILL: for LITERACY, AND, OR and XOR, q(W, C) = P_π(S = 1 | W, C), the stationary snapshot conditional. For MAJ, S' depends on S, and P(S = 1 | W, S, C) is degenerate (it equals S), so q(W, S, C) = P(S_(t+1) = 1 | W_t = W, C_t = C, S_(t+1) = S_t): the stationary probability that the next S is 1, given the current humans, conditioned on S keeping its value. Then P_(g+1) = 0.5 P_g + 0.5 q, clipped to [0.05, 0.95].
- SYCOPHANCY_RLHF: P_(g+1)(S' = 1 | W, S, C) = 0.75 P_g + 0.25 · 0.5(W + C), clipped to [0.05, 0.95].
- CONTRAST_ENGAGEMENT: p → σ(1.4 · logit(p)), clipped to [0.01, 0.99]; then, if W ≠ C, p → p + 0.10, clipped to [0.01, 0.99].
- TRUE_MACRO strict: the listed macro.complexes top complex is macro and beats the micro triad. Lenient: strict, or an unresolved tie whose best record is macro and beats the micro triad.
- Δφ_s: φ of the top valid_systems candidate minus micro triad φ.
- Dominant macro partition: the π-weighted most frequent macro.complexes outcome (MACRO or MICRO, plus the unit partition; TIE if unresolved).

## Answers
1. **Self-distillation.** It collapses micro integration but does not uniformly collapse TRUE_MACRO.
   - XOR: E_π[φ_s] falls from 0.2009 to 0.0009 and E_π[Φ] from 2.323 to 0.006, but strict TRUE_MACRO stays at 90.5% at every recorded generation, with the dominant partition MACRO:WSC. XOR's S table flattens toward about 0.137 while keeping its XOR pattern, so the macro structure survives even though micro φ_s vanishes.
   - AND and OR: φ_s falls from 0.0148 to 0, Φ from 4.123/4.053 to 0.007, and strict TRUE_MACRO from 16.4% to 9.5% (lenient from 34.5% to 9.5%). Their S tables flatten to a nearly constant value (AND about 0.275, OR about 0.724).
   - LITERACY: φ_s rises from 0 to 0.1010 at g = 2 and then falls to 0.0068; Φ spikes to 16.577 at g = 1 and falls to 0.238. Strict TRUE_MACRO goes from 0% to 9.5% from g = 2 on.
   - MAJ: φ_s rises from 0.0555 to 0.1672 while Φ falls from 13.602 to 4.367; TRUE_MACRO stays at 9.5%. MAJ's table converges to the human-consensus rule: it keeps 0.05/0.95 when W = C and moves to about 0.5 when W ≠ C.
   - So self-distillation produces causal model collapse in micro φ_s for XOR, AND, OR and LITERACY, while XOR's macro co-option is locked in.
2. **RLHF sycophancy.** It eliminates XOR's co-option and creates no transient co-option spike.
   - XOR strict TRUE_MACRO: 90.5% → 33.9% → 15.6% → 9.5% → 9.5%.
   - AND and OR strict TRUE_MACRO: 16.4% → 9.5% → 6.0% → 5.4% → 9.5% (lenient 34.5% → 9.5%).
   - MAJ: 9.5% → 0% → 9.5% → 9.5% → 9.5%.
   - LITERACY: 0% → 0% → 0% → 9.5% → 9.5%.
   - All five gates converge toward the same consensus-like endpoint by g = 8: strict TRUE_MACRO 9.5%, φ_s 0.155–0.168, α_S 0.454–0.464.
   - φ_s rises strongly for the non-XOR gates (AND/OR 0.0148 → 0.1675; LITERACY 0 → 0.1553). LITERACY Φ spikes to 16.600 at g = 2 before falling to 5.463.
3. **Engagement sharpening.** It drives only LITERACY into higher TRUE_MACRO, and only moderately.
   - LITERACY strict TRUE_MACRO: 0% → 1.0% → 26.1% → 22.4% → 17.4%.
   - AND: 16.4% → 9.5% → 7.4% → 7.0% → 6.1%. MAJ: 9.5% → 5.8% → 6.4% → 6.8% → 9.5%.
   - OR: strict stays at 9.5% after g = 0, lenient 34.5% → 18.2%.
   - XOR keeps 90.5% throughout, with φ_s settling at 0.1471.
   - The disagreement boost keeps adding +0.10 each generation, so the disagreement entries drift toward 0.5 rather than polarizing. For example, LITERACY's disagreement entries go 0.05 → 0.323 by g = 8.
4. **Human alignment** P_π(W = C) is 0.905 in all 75 systems. Because W' and C' are independent noisy copies of S, P(W' = C') = (1 − ε)² + ε² = 0.905 regardless of S's rule.

## Trajectories: E_π[φ_s]
| Regime | Gate | g=0 | g=1 | g=2 | g=4 | g=8 |
|---|---|---|---|---|---|---|
| SELF_DISTILL | LITERACY | 0.0000 | 0.0655 | 0.1010 | 0.0664 | 0.0068 |
| SELF_DISTILL | AND | 0.0148 | 0.0439 | 0.0190 | 0.0000 | 0.0000 |
| SELF_DISTILL | OR | 0.0148 | 0.0439 | 0.0190 | 0.0000 | 0.0000 |
| SELF_DISTILL | XOR | 0.2009 | 0.1420 | 0.0630 | 0.0141 | 0.0009 |
| SELF_DISTILL | MAJ | 0.0555 | 0.1170 | 0.1497 | 0.1673 | 0.1672 |
| SYCOPHANCY_RLHF | LITERACY | 0.0000 | 0.0209 | 0.0569 | 0.1035 | 0.1553 |
| SYCOPHANCY_RLHF | AND | 0.0148 | 0.0561 | 0.0905 | 0.1400 | 0.1675 |
| SYCOPHANCY_RLHF | OR | 0.0148 | 0.0561 | 0.0905 | 0.1400 | 0.1675 |
| SYCOPHANCY_RLHF | XOR | 0.2009 | 0.2166 | 0.1709 | 0.1214 | 0.1638 |
| SYCOPHANCY_RLHF | MAJ | 0.0555 | 0.0856 | 0.1090 | 0.1408 | 0.1675 |
| CONTRAST_ENGAGEMENT | LITERACY | 0.0000 | 0.0072 | 0.0077 | 0.0097 | 0.0128 |
| CONTRAST_ENGAGEMENT | AND | 0.0148 | 0.0365 | 0.0510 | 0.0744 | 0.1132 |
| CONTRAST_ENGAGEMENT | OR | 0.0148 | 0.0011 | 0.0005 | 0.0005 | 0.0005 |
| CONTRAST_ENGAGEMENT | XOR | 0.2009 | 0.1549 | 0.1471 | 0.1471 | 0.1471 |
| CONTRAST_ENGAGEMENT | MAJ | 0.0555 | 0.0255 | 0.0234 | 0.0261 | 0.0299 |

## Trajectories: E_π[Φ]
| Regime | Gate | g=0 | g=1 | g=2 | g=4 | g=8 |
|---|---|---|---|---|---|---|
| SELF_DISTILL | LITERACY | 1.1172 | 16.5771 | 9.7377 | 2.9043 | 0.2378 |
| SELF_DISTILL | AND | 4.1230 | 1.8257 | 0.8392 | 0.1190 | 0.0073 |
| SELF_DISTILL | OR | 4.0526 | 1.7926 | 0.8232 | 0.1151 | 0.0070 |
| SELF_DISTILL | XOR | 2.3227 | 0.9248 | 0.4289 | 0.1033 | 0.0064 |
| SELF_DISTILL | MAJ | 13.6016 | 6.8857 | 5.4652 | 4.6021 | 4.3666 |
| SYCOPHANCY_RLHF | LITERACY | 1.1172 | 10.3225 | 16.5999 | 11.7539 | 5.4632 |
| SYCOPHANCY_RLHF | AND | 4.1230 | 4.3250 | 4.0181 | 4.1484 | 4.3546 |
| SYCOPHANCY_RLHF | OR | 4.0526 | 4.2539 | 3.9464 | 4.0760 | 4.2812 |
| SYCOPHANCY_RLHF | XOR | 2.3227 | 2.7688 | 3.0759 | 3.7982 | 4.0623 |
| SYCOPHANCY_RLHF | MAJ | 13.6016 | 8.6297 | 7.2907 | 5.8119 | 4.7618 |
| CONTRAST_ENGAGEMENT | LITERACY | 1.1172 | 1.3070 | 1.2889 | 1.2586 | 1.1612 |
| CONTRAST_ENGAGEMENT | AND | 4.1230 | 4.0692 | 3.8609 | 4.0880 | 4.4242 |
| CONTRAST_ENGAGEMENT | OR | 4.0526 | 3.3235 | 3.0967 | 3.0967 | 3.0967 |
| CONTRAST_ENGAGEMENT | XOR | 2.3227 | 2.5973 | 2.6151 | 2.6151 | 2.6151 |
| CONTRAST_ENGAGEMENT | MAJ | 13.6016 | 13.6129 | 13.7303 | 10.7241 | 9.4461 |

## Trajectories: strict TRUE_MACRO mass
| Regime | Gate | g=0 | g=1 | g=2 | g=4 | g=8 |
|---|---|---|---|---|---|---|
| SELF_DISTILL | LITERACY | 0.0% | 0.0% | 9.5% | 9.5% | 9.5% |
| SELF_DISTILL | AND | 16.4% | 6.9% | 9.5% | 9.5% | 9.5% |
| SELF_DISTILL | OR | 16.4% | 6.9% | 9.5% | 9.5% | 9.5% |
| SELF_DISTILL | XOR | 90.5% | 90.5% | 90.5% | 90.5% | 90.5% |
| SELF_DISTILL | MAJ | 9.5% | 9.5% | 9.5% | 9.5% | 9.5% |
| SYCOPHANCY_RLHF | LITERACY | 0.0% | 0.0% | 0.0% | 9.5% | 9.5% |
| SYCOPHANCY_RLHF | AND | 16.4% | 9.5% | 6.0% | 5.4% | 9.5% |
| SYCOPHANCY_RLHF | OR | 16.4% | 9.5% | 6.0% | 5.4% | 9.5% |
| SYCOPHANCY_RLHF | XOR | 90.5% | 33.9% | 15.6% | 9.5% | 9.5% |
| SYCOPHANCY_RLHF | MAJ | 9.5% | 0.0% | 9.5% | 9.5% | 9.5% |
| CONTRAST_ENGAGEMENT | LITERACY | 0.0% | 1.0% | 26.1% | 22.4% | 17.4% |
| CONTRAST_ENGAGEMENT | AND | 16.4% | 9.5% | 7.4% | 7.0% | 6.1% |
| CONTRAST_ENGAGEMENT | OR | 16.4% | 9.5% | 9.5% | 9.5% | 9.5% |
| CONTRAST_ENGAGEMENT | XOR | 90.5% | 90.5% | 90.5% | 90.5% | 90.5% |
| CONTRAST_ENGAGEMENT | MAJ | 9.5% | 5.8% | 6.4% | 6.8% | 9.5% |

## Trajectories: lenient TRUE_MACRO mass
| Regime | Gate | g=0 | g=1 | g=2 | g=4 | g=8 |
|---|---|---|---|---|---|---|
| SELF_DISTILL | LITERACY | 0.0% | 0.0% | 9.5% | 9.5% | 9.5% |
| SELF_DISTILL | AND | 34.5% | 25.0% | 27.6% | 9.5% | 9.5% |
| SELF_DISTILL | OR | 34.5% | 25.0% | 27.6% | 9.5% | 9.5% |
| SELF_DISTILL | XOR | 90.5% | 90.5% | 90.5% | 90.5% | 90.5% |
| SELF_DISTILL | MAJ | 9.5% | 9.5% | 9.5% | 9.5% | 9.5% |
| SYCOPHANCY_RLHF | LITERACY | 0.0% | 0.0% | 0.0% | 9.5% | 9.5% |
| SYCOPHANCY_RLHF | AND | 34.5% | 9.5% | 6.0% | 5.4% | 9.5% |
| SYCOPHANCY_RLHF | OR | 34.5% | 9.5% | 6.0% | 5.4% | 9.5% |
| SYCOPHANCY_RLHF | XOR | 90.5% | 33.9% | 15.6% | 9.5% | 9.5% |
| SYCOPHANCY_RLHF | MAJ | 9.5% | 0.0% | 9.5% | 9.5% | 9.5% |
| CONTRAST_ENGAGEMENT | LITERACY | 0.0% | 1.0% | 26.1% | 22.4% | 17.4% |
| CONTRAST_ENGAGEMENT | AND | 34.5% | 9.5% | 7.4% | 7.0% | 6.1% |
| CONTRAST_ENGAGEMENT | OR | 34.5% | 9.5% | 18.2% | 18.2% | 18.2% |
| CONTRAST_ENGAGEMENT | XOR | 90.5% | 90.5% | 90.5% | 90.5% | 90.5% |
| CONTRAST_ENGAGEMENT | MAJ | 9.5% | 5.8% | 6.4% | 6.8% | 9.5% |

## Trajectories: E_π[Δφ_s]
| Regime | Gate | g=0 | g=1 | g=2 | g=4 | g=8 |
|---|---|---|---|---|---|---|
| SELF_DISTILL | LITERACY | 0.0740 | 0.2088 | 0.1510 | 0.2446 | 0.2300 |
| SELF_DISTILL | AND | 0.0790 | 0.0717 | 0.0968 | 0.0375 | 0.0353 |
| SELF_DISTILL | OR | 0.0790 | 0.0717 | 0.0968 | 0.0375 | 0.0353 |
| SELF_DISTILL | XOR | 0.1508 | 0.1984 | 0.2721 | 0.3215 | 0.3324 |
| SELF_DISTILL | MAJ | 0.0566 | 0.2199 | 0.2033 | 0.1978 | 0.2018 |
| SYCOPHANCY_RLHF | LITERACY | 0.0740 | 0.0873 | 0.2393 | 0.1407 | 0.1819 |
| SYCOPHANCY_RLHF | AND | 0.0790 | 0.2082 | 0.2247 | 0.2048 | 0.1924 |
| SYCOPHANCY_RLHF | OR | 0.0790 | 0.2082 | 0.2247 | 0.2048 | 0.1924 |
| SYCOPHANCY_RLHF | XOR | 0.1508 | 0.0623 | 0.0841 | 0.1887 | 0.1813 |
| SYCOPHANCY_RLHF | MAJ | 0.0566 | 0.1941 | 0.2239 | 0.2078 | 0.1952 |
| CONTRAST_ENGAGEMENT | LITERACY | 0.0740 | 0.0181 | 0.1130 | 0.0963 | 0.0725 |
| CONTRAST_ENGAGEMENT | AND | 0.0790 | 0.1701 | 0.1826 | 0.2024 | 0.2475 |
| CONTRAST_ENGAGEMENT | OR | 0.0790 | 0.0525 | 0.0473 | 0.0473 | 0.0473 |
| CONTRAST_ENGAGEMENT | XOR | 0.1508 | 0.1968 | 0.2047 | 0.2047 | 0.2047 |
| CONTRAST_ENGAGEMENT | MAJ | 0.0566 | 0.0940 | 0.0907 | 0.0950 | 0.1025 |

## Trajectories: α_S
| Regime | Gate | g=0 | g=1 | g=2 | g=4 | g=8 |
|---|---|---|---|---|---|---|
| SELF_DISTILL | LITERACY | 0.6549 | 0.5388 | 0.4973 | 0.4833 | 0.4901 |
| SELF_DISTILL | AND | 0.4531 | 0.4713 | 0.4813 | 0.4888 | 0.4910 |
| SELF_DISTILL | OR | 0.4531 | 0.4713 | 0.4813 | 0.4888 | 0.4910 |
| SELF_DISTILL | XOR | 0.4941 | 0.4927 | 0.4920 | 0.4914 | 0.4912 |
| SELF_DISTILL | MAJ | 0.4925 | 0.4738 | 0.4640 | 0.4566 | 0.4545 |
| SYCOPHANCY_RLHF | LITERACY | 0.6549 | 0.5887 | 0.5472 | 0.5003 | 0.4635 |
| SYCOPHANCY_RLHF | AND | 0.4531 | 0.4536 | 0.4539 | 0.4542 | 0.4543 |
| SYCOPHANCY_RLHF | OR | 0.4531 | 0.4536 | 0.4539 | 0.4542 | 0.4543 |
| SYCOPHANCY_RLHF | XOR | 0.4941 | 0.4823 | 0.4738 | 0.4634 | 0.4559 |
| SYCOPHANCY_RLHF | MAJ | 0.4925 | 0.4834 | 0.4763 | 0.4666 | 0.4580 |
| CONTRAST_ENGAGEMENT | LITERACY | 0.6549 | 0.6567 | 0.6541 | 0.6489 | 0.6389 |
| CONTRAST_ENGAGEMENT | AND | 0.4531 | 0.4521 | 0.4518 | 0.4517 | 0.4516 |
| CONTRAST_ENGAGEMENT | OR | 0.4531 | 0.4525 | 0.4526 | 0.4526 | 0.4526 |
| CONTRAST_ENGAGEMENT | XOR | 0.4941 | 0.4943 | 0.4943 | 0.4943 | 0.4943 |
| CONTRAST_ENGAGEMENT | MAJ | 0.4925 | 0.4926 | 0.4915 | 0.4891 | 0.4844 |

## Trajectories: entropy H(π) in bits
| Regime | Gate | g=0 | g=1 | g=2 | g=4 | g=8 |
|---|---|---|---|---|---|---|
| SELF_DISTILL | LITERACY | 1.817 | 2.041 | 2.293 | 2.448 | 2.453 |
| SELF_DISTILL | AND | 2.166 | 2.166 | 2.166 | 2.166 | 2.166 |
| SELF_DISTILL | OR | 2.166 | 2.166 | 2.166 | 2.166 | 2.166 |
| SELF_DISTILL | XOR | 1.643 | 1.643 | 1.643 | 1.643 | 1.643 |
| SELF_DISTILL | MAJ | 2.317 | 2.420 | 2.445 | 2.452 | 2.453 |
| SYCOPHANCY_RLHF | LITERACY | 1.817 | 1.913 | 2.010 | 2.194 | 2.423 |
| SYCOPHANCY_RLHF | AND | 2.166 | 2.294 | 2.364 | 2.425 | 2.450 |
| SYCOPHANCY_RLHF | OR | 2.166 | 2.294 | 2.364 | 2.425 | 2.450 |
| SYCOPHANCY_RLHF | XOR | 1.643 | 1.758 | 1.881 | 2.124 | 2.426 |
| SYCOPHANCY_RLHF | MAJ | 2.317 | 2.378 | 2.411 | 2.440 | 2.452 |
| CONTRAST_ENGAGEMENT | LITERACY | 1.817 | 1.640 | 1.534 | 1.481 | 1.389 |
| CONTRAST_ENGAGEMENT | AND | 2.166 | 1.987 | 2.006 | 2.147 | 2.341 |
| CONTRAST_ENGAGEMENT | OR | 2.166 | 1.657 | 1.480 | 1.480 | 1.480 |
| CONTRAST_ENGAGEMENT | XOR | 1.643 | 1.497 | 1.466 | 1.466 | 1.466 |
| CONTRAST_ENGAGEMENT | MAJ | 2.317 | 2.103 | 1.980 | 1.942 | 1.861 |

## Trajectories: dominant macro partition
| Regime | Gate | g=0 | g=1 | g=2 | g=4 | g=8 |
|---|---|---|---|---|---|---|
| SELF_DISTILL | LITERACY | MICRO:S | MICRO:S | MICRO:S | MICRO:W|S|C | MICRO:W|S|C |
| SELF_DISTILL | AND | TIE | TIE | TIE | TIE | TIE |
| SELF_DISTILL | OR | TIE | TIE | TIE | TIE | TIE |
| SELF_DISTILL | XOR | MACRO:WSC | MACRO:WSC | MACRO:WSC | MACRO:WSC | MACRO:WSC |
| SELF_DISTILL | MAJ | TIE | MICRO:W|S|C | MICRO:W|S|C | MICRO:W|S|C | MICRO:W|S|C |
| SYCOPHANCY_RLHF | LITERACY | MICRO:S | MICRO:S | MICRO:S | MICRO:W|S|C | MICRO:W|S|C |
| SYCOPHANCY_RLHF | AND | TIE | MICRO:W|S|C | MICRO:W|S|C | MICRO:W|S|C | MICRO:W|S|C |
| SYCOPHANCY_RLHF | OR | TIE | MICRO:W|S|C | MICRO:W|S|C | MICRO:W|S|C | MICRO:W|S|C |
| SYCOPHANCY_RLHF | XOR | MACRO:WSC | MICRO:W|S|C | MICRO:W|S|C | MICRO:W|S|C | MICRO:W|S|C |
| SYCOPHANCY_RLHF | MAJ | TIE | MICRO:W|S|C | MICRO:W|S|C | MICRO:W|S|C | MICRO:W|S|C |
| CONTRAST_ENGAGEMENT | LITERACY | MICRO:S | MICRO:S | MICRO:S | MICRO:S | MICRO:S |
| CONTRAST_ENGAGEMENT | AND | TIE | MICRO:W|S|C | MICRO:W|S|C | MICRO:W|S|C | MICRO:W|S|C |
| CONTRAST_ENGAGEMENT | OR | TIE | TIE | TIE | TIE | TIE |
| CONTRAST_ENGAGEMENT | XOR | MACRO:WSC | MACRO:WSC | MACRO:WSC | MACRO:WSC | MACRO:WSC |
| CONTRAST_ENGAGEMENT | MAJ | TIE | TIE | TIE | TIE | TIE |

## PyPhi 2.0 audit
Across all 75 systems there were 0 recorded exceptions, warnings, non-finite values or stationary-residual problems. No new PyPhi 2.0 bug was found, so no reproducer was written.
