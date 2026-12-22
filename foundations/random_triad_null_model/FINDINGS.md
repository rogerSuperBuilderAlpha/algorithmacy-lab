# Findings — Random Markov Triad Null Model

PyPhi 2.0 main 929093f0, IIT_4_0_2026. 120 seeded random 3-node binary systems (np.random.default_rng(20261222)): 40 UNIFORM_DENSE, 40 SHARP_DENSE, 40 SHARP_STAR; plus 8 canonical triads at ε = 0.05. The connectivity matrix is the exact minimal connectivity inferred from each TPM.

## Definitions
- UNIFORM_DENSE: every entry of the 8×3 state-by-node TPM i.i.d. Uniform(0.05, 0.95).
- SHARP_DENSE: every entry i.i.d. 0.05 + 0.9·Beta(0.2, 0.2).
- SHARP_STAR: mediated star topology (W' depends only on S, C' depends only on S, S' depends only on (W, C)); each distinct conditional probability i.i.d. 0.05 + 0.9·Beta(0.2, 0.2).
- TRUE_MACRO strict: the listed macro.complexes top complex is macro and beats the micro triad. Lenient: strict, or an unresolved tie whose best record is macro and beats the micro triad.
- Δφ_s: φ of the top valid_systems candidate minus micro triad φ.
- Percentile rank: 100 × (fraction of the null strictly below + half the fraction tied).
- Canonical ORACY is the direct dyad W' = C, S' = S, C' = W.

## Null ensemble summaries
| Ensemble | Metric | mean | median | IQR | p90 | p95 | min | max |
|---|---|---|---|---|---|---|---|---|
| UNIFORM_DENSE | E_pi_phi_s | 0.014927 | 0.008907 | 0.014862 | 0.041097 | 0.047052 | 0.0 | 0.092125 |
| UNIFORM_DENSE | E_pi_Phi | 1.610336 | 1.585967 | 1.045076 | 2.385231 | 2.990013 | 0.471515 | 3.612026 |
| UNIFORM_DENSE | pi_TM_strict | 0.157369 | 0.105646 | 0.235693 | 0.327997 | 0.568596 | 0.0 | 0.693148 |
| UNIFORM_DENSE | pi_TM_lenient | 0.157369 | 0.105646 | 0.235693 | 0.327997 | 0.568596 | 0.0 | 0.693148 |
| UNIFORM_DENSE | E_pi_delta_phi | 0.168639 | 0.176277 | 0.068896 | 0.223114 | 0.23583 | 0.087438 | 0.27499 |
| UNIFORM_DENSE | alpha_S | 0.329732 | 0.327256 | 0.038763 | 0.3764 | 0.416926 | 0.264235 | 0.428508 |
| UNIFORM_DENSE | share with φ_s > 0 / strict TM > 0 / lenient TM > 0 | 90.0% | 65.0% | 65.0% | | | | mean cm edges 9.0 |
| SHARP_DENSE | E_pi_phi_s | 0.051554 | 0.031551 | 0.072697 | 0.123979 | 0.15833 | 0.0 | 0.175463 |
| SHARP_DENSE | E_pi_Phi | 2.906213 | 2.916631 | 1.607723 | 4.307323 | 5.342744 | 0.703327 | 6.597579 |
| SHARP_DENSE | pi_TM_strict | 0.335517 | 0.261023 | 0.401994 | 0.648839 | 0.89194 | 0.0 | 0.962419 |
| SHARP_DENSE | pi_TM_lenient | 0.335517 | 0.261023 | 0.401994 | 0.648839 | 0.89194 | 0.0 | 0.962419 |
| SHARP_DENSE | E_pi_delta_phi | 0.162197 | 0.155108 | 0.078229 | 0.249086 | 0.279378 | 0.068295 | 0.289609 |
| SHARP_DENSE | alpha_S | 0.331638 | 0.33987 | 0.04772 | 0.366883 | 0.376819 | 0.253927 | 0.394033 |
| SHARP_DENSE | share with φ_s > 0 / strict TM > 0 / lenient TM > 0 | 95.0% | 95.0% | 95.0% | | | | mean cm edges 9.0 |
| SHARP_STAR | E_pi_phi_s | 0.017924 | 0.001379 | 0.013474 | 0.037669 | 0.061374 | 0.0 | 0.291739 |
| SHARP_STAR | E_pi_Phi | 1.029372 | 0.894954 | 0.941636 | 2.310279 | 2.559572 | 0.00105 | 3.176128 |
| SHARP_STAR | pi_TM_strict | 0.802307 | 0.856299 | 0.293275 | 1.0 | 1.0 | 0.140134 | 1.0 |
| SHARP_STAR | pi_TM_lenient | 0.802307 | 0.856299 | 0.293275 | 1.0 | 1.0 | 0.140134 | 1.0 |
| SHARP_STAR | E_pi_delta_phi | 0.193373 | 0.19431 | 0.1304 | 0.332293 | 0.344993 | 0.004127 | 0.44433 |
| SHARP_STAR | alpha_S | 0.477406 | 0.481666 | 0.020609 | 0.492105 | 0.495609 | 0.443564 | 0.499189 |
| SHARP_STAR | share with φ_s > 0 / strict TM > 0 / lenient TM > 0 | 80.0% | 100.0% | 100.0% | | | | mean cm edges 4.0 |

## Canonical triads
| Triad | E_π[φ_s] | E_π[Φ] | strict TM | lenient TM | E_π[Δφ] | α_S |
|---|---|---|---|---|---|---|
| ORACY | 0.0 | 5.278197 | 0.0 | 0.0 | 0.148001 | 0.333333 |
| LITERACY | 0.0 | 4.586319 | 0.0 | 0.0 | 0.111001 | 0.505211 |
| AND | 0.014815 | 4.123011 | 0.16375 | 0.345 | 0.078981 | 0.453088 |
| OR | 0.014815 | 4.052626 | 0.16375 | 0.345 | 0.078981 | 0.453088 |
| XOR | 0.200912 | 2.322744 | 0.905 | 0.905 | 0.150806 | 0.494085 |
| MAJ | 0.0555 | 13.60165 | 0.095 | 0.095 | 0.056612 | 0.4925 |
| W_AND_NOT_C | 0.0 | 1.233037 | 0.9525 | 0.9525 | 0.228423 | 0.486943 |
| NAND | 0.048635 | 3.41484 | 0.320689 | 0.568757 | 0.108952 | 0.450217 |

## Percentile ranks of canonical triads within each null ensemble
| Triad | UNIFORM_DENSE φ_s | UNIFORM_DENSE Φ | UNIFORM_DENSE TM strict | UNIFORM_DENSE α_S | SHARP_DENSE φ_s | SHARP_DENSE Φ | SHARP_DENSE TM strict | SHARP_DENSE α_S | SHARP_STAR φ_s | SHARP_STAR Φ | SHARP_STAR TM strict | SHARP_STAR α_S |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ORACY | 5.0 | 100.0 | 17.5 | 55.0 | 2.5 | 92.5 | 2.5 | 47.5 | 10.0 | 100.0 | 0.0 | 0.0 |
| LITERACY | 5.0 | 100.0 | 17.5 | 100.0 | 2.5 | 92.5 | 2.5 | 100.0 | 10.0 | 100.0 | 0.0 | 100.0 |
| AND | 65.0 | 100.0 | 57.5 | 100.0 | 37.5 | 80.0 | 35.0 | 100.0 | 77.5 | 100.0 | 5.0 | 7.5 |
| OR | 65.0 | 100.0 | 57.5 | 100.0 | 37.5 | 80.0 | 35.0 | 100.0 | 77.5 | 100.0 | 5.0 | 7.5 |
| XOR | 100.0 | 87.5 | 100.0 | 100.0 | 100.0 | 37.5 | 97.5 | 100.0 | 97.5 | 90.0 | 57.5 | 92.5 |
| MAJ | 97.5 | 100.0 | 47.5 | 100.0 | 62.5 | 100.0 | 25.0 | 100.0 | 92.5 | 100.0 | 0.0 | 90.0 |
| W_AND_NOT_C | 5.0 | 32.5 | 100.0 | 100.0 | 2.5 | 10.0 | 97.5 | 100.0 | 10.0 | 70.0 | 60.0 | 70.0 |
| NAND | 97.5 | 97.5 | 90.0 | 100.0 | 57.5 | 72.5 | 52.5 | 100.0 | 92.5 | 100.0 | 5.0 | 5.0 |

## Findings
1. High TRUE_MACRO is generic for mediated star topologies, not specific to canonical gates. All 40 SHARP_STAR systems have strict TRUE_MACRO > 0, with mean mass 80.2% and median 85.6%. Against SHARP_STAR, XOR (90.5%) sits at percentile 57.5 and W_AND_NOT_C (95.2%) at 60.0, while AND/OR (16.4%) and NAND (32.1%) fall to percentile 5.0. Against the dense nulls, XOR and W_AND_NOT_C are outliers (97.5–100th percentile).
2. α_S ≈ 0.45–0.50 is also generic for the star topology: SHARP_STAR has mean α_S 0.477 and IQR 0.021, and every canonical star triad except ORACY/LITERACY has α_S between 0.450 and 0.494, giving percentiles 5–92.5 within SHARP_STAR. In the dense nulls, S is symmetric with W and C, so mean α_S is about 0.33, and every canonical triad with α_S ≥ 0.45 is at the 100th percentile.
3. XOR is the clearest φ_s outlier: E_π[φ_s] = 0.2009, at the 100th percentile of UNIFORM_DENSE and SHARP_DENSE and the 97.5th of SHARP_STAR. MAJ and NAND are high in UNIFORM_DENSE and SHARP_STAR (92.5–97.5) but only moderate in SHARP_DENSE (62.5 and 57.5).
4. Full CES Φ is high for most canonical triads: ORACY, LITERACY, AND, OR and MAJ are at the 100th percentile of UNIFORM_DENSE and SHARP_STAR. MAJ (13.602) exceeds every null system. W_AND_NOT_C is low (1.233; 32.5th, 10th and 70th percentiles).
5. ORACY and LITERACY have E_π[φ_s] = 0 and TRUE_MACRO = 0, placing them at the bottom of every null.
6. Conclusion: the topology matters more than the gate. Canonical algorithmic triads are outliers relative to dense random wiring, but within random mediated-star systems, high TRUE_MACRO and α_S ≈ 0.48 are typical. What distinguishes XOR is high micro integration φ_s combined with high TRUE_MACRO.

## PyPhi 2.0 fuzz audit
Across all 120 random continuous-TPM systems and 8 canonical systems, no exceptions, warnings, non-finite values or stationary residuals were recorded (0 issues). No new PyPhi 2.0 bug was found, so no reproducer was written.
