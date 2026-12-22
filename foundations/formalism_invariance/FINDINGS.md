# FINDINGS: Cross-Formalism & Distance-Metric Invariance of Triadic Coordination Results

PyPhi 2.0 `main` `929093f0`, $\varepsilon = 0.05$. All reported runs finished with 0 issues: no crashes, no non-finite or negative values, and no ineffective config overrides.

## Verdict by headline finding

| finding | invariant? | evidence |
|---|---|---|
| Oracy baseline $\mathbb{E}_\pi[\varphi_s] = 0$ | **Yes** | 0.0000 in all 3 formalisms and all 15 measure settings. Literacy is also 0.0000 everywhere. |
| `XOR > MAJ > AND > LITERACY` on $\mathbb{E}_\pi[\varphi_s]$ | **Only within IIT 4.0** | Holds under `IIT_4_0_2023` and `IIT_4_0_2026` and under all three 2026 specification measures. Fails under IIT 3.0, where MAJ (0.5606) > XOR (0.2430). Under IIT 3.0 with `SUM_SMALL_PHI`, XOR often falls below AND. |
| Ranking by $\Phi$ | **No** | IIT 4.0 structure $\Phi$ ranks MAJ > oracy > literacy > AND > OR > NAND > XOR > W_AND_NOT_C. Spearman ρ between IIT 3.0 $\Phi$ and IIT 4.0 $\Phi$ is −0.05. |
| `TRUE_MACRO` co-option | **Partly** | XOR is 90.5% under both IIT 4.0 versions. Other triads change: MAJ 0.0% (2023) vs 9.5% (2026); NAND 5.0% vs 32.1%; AND 6.9% vs 16.4%. The top triad is XOR under 2023 and W_AND_NOT_C (95.2%) under 2026. Undefined under IIT 3.0. |
| Micro-complex decomposition | **Within IIT 4.0 yes; vs IIT 3.0 no** | The two IIT 4.0 versions give identical partitions. IIT 3.0 makes AND, OR, MAJ, XOR and NAND a single WSC complex in 90.5–100% of the mass, where IIT 4.0 mostly finds no complex. |
| `actual.account` causal shares | **Yes, by construction** | Actual causation uses `AC_2019`, independent of the IIT preset. S share: literacy 0.505, XOR 0.494, MAJ 0.493, W_AND_NOT_C 0.487, AND/OR 0.453, NAND 0.450, oracy 0.333. |

## Axis 1: formalisms

| formalism | oracy_ring | literacy_moderator | AND | OR | MAJ | XOR | W_AND_NOT_C | NAND |
|---|---|---|---|---|---|---|---|---|
| IIT_3_0 E_π[φ_s] | 0.0000 | 0.0000 | 0.2292 | 0.2292 | 0.5606 | 0.2430 | 0.1892 | 0.2704 |
| IIT_3_0 E_π[Φ] | 0.0000 | 0.0000 | 0.2292 | 0.2292 | 0.5606 | 0.2430 | 0.1892 | 0.2704 |
| IIT_3_0 TRUE_MACRO strict / lenient % | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a |
| IIT_3_0 dominant micro-complex partition | WC | WC | WSC | WSC | WSC | WSC | WS | WSC |
| IIT_4_0_2023 E_π[φ_s] | 0.0000 | 0.0000 | 0.1054 | 0.1054 | 0.3834 | 0.3970 | 0.0000 | 0.3461 |
| IIT_4_0_2023 E_π[Φ] | 5.2782 | 4.5863 | 4.1230 | 4.0526 | 13.6016 | 2.3227 | 1.2330 | 3.4148 |
| IIT_4_0_2023 TRUE_MACRO strict / lenient % | 0.0 / 0.0 | 0.0 / 0.0 | 6.9 / 25.0 | 6.9 / 25.0 | 0.0 / 0.0 | 90.5 / 90.5 | 86.9 / 86.9 | 5.0 / 29.8 |
| IIT_4_0_2023 dominant micro-complex partition | S + WC | S + WC | none | none | none | WSC | WS | none |
| IIT_4_0_2026 E_π[φ_s] | 0.0000 | 0.0000 | 0.0148 | 0.0148 | 0.0555 | 0.2009 | 0.0000 | 0.0486 |
| IIT_4_0_2026 E_π[Φ] | 5.2782 | 4.5863 | 4.1230 | 4.0526 | 13.6016 | 2.3227 | 1.2330 | 3.4148 |
| IIT_4_0_2026 TRUE_MACRO strict / lenient % | 0.0 / 0.0 | 0.0 / 0.0 | 16.4 / 34.5 | 16.4 / 34.5 | 9.5 / 9.5 | 90.5 / 90.5 | 95.2 / 95.2 | 32.1 / 56.9 |
| IIT_4_0_2026 dominant micro-complex partition | S + WC | S + WC | none | none | none | WSC | WS | none |

Spearman ρ of $\mathbb{E}_\pi[\varphi_s]$ across formalisms:

| | IIT_3_0 | IIT_4_0_2023 | IIT_4_0_2026 |
|---|---|---|---|
| IIT_3_0 | 1.00 | 0.91 | 0.91 |
| IIT_4_0_2023 | 0.91 | 1.00 | 1.00 |
| IIT_4_0_2026 | 0.91 | 1.00 | 1.00 |

Spearman ρ of $\mathbb{E}_\pi[\Phi]$ across formalisms:

| | IIT_3_0 | IIT_4_0_2023 | IIT_4_0_2026 |
|---|---|---|---|
| IIT_3_0 | 1.00 | -0.05 | -0.05 |
| IIT_4_0_2023 | -0.05 | 1.00 | 1.00 |
| IIT_4_0_2026 | -0.05 | 1.00 | 1.00 |

Spearman ρ of strict `TRUE_MACRO` across formalisms:

| | IIT_3_0 | IIT_4_0_2023 | IIT_4_0_2026 |
|---|---|---|---|
| IIT_3_0 | n/a | n/a | n/a |
| IIT_4_0_2023 | n/a | 1.00 | 0.88 |
| IIT_4_0_2026 | n/a | 0.88 | 1.00 |

The two IIT 4.0 versions give identical $\Phi$, $|D|$, $|R|$ and micro-complex partitions. They differ in $\varphi_s$, because 2026 adds the intrinsic-information requirement, and in `TRUE_MACRO`, which depends on $\varphi_s$. Their $\varphi_s$ ranks still agree perfectly (ρ = 1.00).

## Axis 2: distance measures and specification measures ($\mathbb{E}_\pi[\varphi_s]$)

| # | setting | oracy_ring | literacy_moderator | AND | OR | MAJ | XOR | W_AND_NOT_C | NAND |
|---|---|---|---|---|---|---|---|---|---|
| 0 | IIT3/EMD/EMD | 0.0000 | 0.0000 | 0.2292 | 0.2292 | 0.5606 | 0.2430 | 0.1892 | 0.2704 |
| 1 | IIT3/EMD/SUM_SMALL_PHI | 0.0000 | 0.0000 | 0.2368 | 0.2368 | 0.3726 | 0.0428 | 0.2250 | 0.2474 |
| 2 | IIT3/L1/EMD | 0.0000 | 0.0000 | 0.9168 | 0.9168 | 1.8932 | 0.9720 | 0.7570 | 1.0818 |
| 3 | IIT3/L1/SUM_SMALL_PHI | 0.0000 | 0.0000 | 0.4736 | 0.4736 | 0.7453 | 0.0855 | 0.4500 | 0.4948 |
| 4 | IIT3/ENTROPY_DIFFERENCE/EMD | 0.0000 | 0.0000 | 0.8689 | 0.8689 | 1.1494 | 0.9044 | 0.3611 | 0.8845 |
| 5 | IIT3/ENTROPY_DIFFERENCE/SUM_SMALL_PHI | 0.0000 | 0.0000 | 0.4852 | 0.4852 | 0.4823 | 0.2343 | 0.1710 | 0.4512 |
| 6 | IIT3/PSQ2/EMD | 0.0000 | 0.0000 | 1.0777 | 1.0777 | 0.6975 | 0.5765 | 0.3781 | 1.2530 |
| 7 | IIT3/PSQ2/SUM_SMALL_PHI | 0.0000 | 0.0000 | 0.5555 | 0.5555 | 0.4326 | 0.1476 | 0.2487 | 0.5330 |
| 8 | IIT3/MP2Q/SUM_SMALL_PHI | 0.0000 | 0.0000 | 0.2576 | 0.2576 | 0.2702 | 0.0329 | 0.2348 | 0.2810 |
| 9 | IIT3/KLD/SUM_SMALL_PHI | 0.0000 | 0.0000 | 0.2330 | 0.2330 | 0.2686 | 0.0527 | 0.1672 | 0.2272 |
| 10 | IIT3/ID/SUM_SMALL_PHI | 0.0000 | 0.0000 | 0.4031 | 0.4031 | 0.5342 | 0.0632 | 0.3733 | 0.4323 |
| 11 | IIT3/AID/SUM_SMALL_PHI | 0.0000 | 0.0000 | 0.4031 | 0.4031 | 0.5342 | 0.0632 | 0.3733 | 0.4323 |
| 12 | 2026/spec=INTRINSIC_SPECIFICATION | 0.0000 | 0.0000 | 0.0148 | 0.0148 | 0.0555 | 0.2009 | 0.0000 | 0.0486 |
| 13 | 2026/spec=GENERALIZED_INTRINSIC_DIFFERENCE | 0.0000 | 0.0000 | 0.0148 | 0.0148 | 0.0555 | 0.2009 | 0.0000 | 0.0486 |
| 14 | 2026/spec=INTRINSIC_INFORMATION | 0.0000 | 0.0000 | 0.0148 | 0.0148 | 0.0555 | 0.2009 | 0.0000 | 0.0486 |

Spearman ρ of $\mathbb{E}_\pi[\varphi_s]$ across settings:

| | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0: IIT3/EMD/EMD | 1.00 | 0.85 | 1.00 | 0.85 | 0.98 | 0.63 | 0.73 | 0.54 | 0.83 | 0.73 | 0.85 | 0.85 | 0.91 | 0.91 | 0.91 |
| 1: IIT3/EMD/SUM_SMALL_PHI | 0.85 | 1.00 | 0.85 | 1.00 | 0.76 | 0.78 | 0.83 | 0.78 | 0.98 | 0.93 | 1.00 | 1.00 | 0.58 | 0.58 | 0.58 |
| 2: IIT3/L1/EMD | 1.00 | 0.85 | 1.00 | 0.85 | 0.98 | 0.63 | 0.73 | 0.54 | 0.83 | 0.73 | 0.85 | 0.85 | 0.91 | 0.91 | 0.91 |
| 3: IIT3/L1/SUM_SMALL_PHI | 0.85 | 1.00 | 0.85 | 1.00 | 0.76 | 0.78 | 0.83 | 0.78 | 0.98 | 0.93 | 1.00 | 1.00 | 0.58 | 0.58 | 0.58 |
| 4: IIT3/ENTROPY_DIFFERENCE/EMD | 0.98 | 0.76 | 0.98 | 0.76 | 1.00 | 0.61 | 0.63 | 0.46 | 0.71 | 0.68 | 0.76 | 0.76 | 0.96 | 0.96 | 0.96 |
| 5: IIT3/ENTROPY_DIFFERENCE/SUM_SMALL_PHI | 0.63 | 0.78 | 0.63 | 0.78 | 0.61 | 1.00 | 0.85 | 0.95 | 0.76 | 0.90 | 0.78 | 0.78 | 0.53 | 0.53 | 0.53 |
| 6: IIT3/PSQ2/EMD | 0.73 | 0.83 | 0.73 | 0.83 | 0.63 | 0.85 | 1.00 | 0.90 | 0.90 | 0.76 | 0.83 | 0.83 | 0.58 | 0.58 | 0.58 |
| 7: IIT3/PSQ2/SUM_SMALL_PHI | 0.54 | 0.78 | 0.54 | 0.78 | 0.46 | 0.95 | 0.90 | 1.00 | 0.80 | 0.85 | 0.78 | 0.78 | 0.36 | 0.36 | 0.36 |
| 8: IIT3/MP2Q/SUM_SMALL_PHI | 0.83 | 0.98 | 0.83 | 0.98 | 0.71 | 0.76 | 0.90 | 0.80 | 1.00 | 0.85 | 0.98 | 0.98 | 0.56 | 0.56 | 0.56 |
| 9: IIT3/KLD/SUM_SMALL_PHI | 0.73 | 0.93 | 0.73 | 0.93 | 0.68 | 0.90 | 0.76 | 0.85 | 0.85 | 1.00 | 0.93 | 0.93 | 0.51 | 0.51 | 0.51 |
| 10: IIT3/ID/SUM_SMALL_PHI | 0.85 | 1.00 | 0.85 | 1.00 | 0.76 | 0.78 | 0.83 | 0.78 | 0.98 | 0.93 | 1.00 | 1.00 | 0.58 | 0.58 | 0.58 |
| 11: IIT3/AID/SUM_SMALL_PHI | 0.85 | 1.00 | 0.85 | 1.00 | 0.76 | 0.78 | 0.83 | 0.78 | 0.98 | 0.93 | 1.00 | 1.00 | 0.58 | 0.58 | 0.58 |
| 12: 2026/spec=INTRINSIC_SPECIFICATION | 0.91 | 0.58 | 0.91 | 0.58 | 0.96 | 0.53 | 0.58 | 0.36 | 0.56 | 0.51 | 0.58 | 0.58 | 1.00 | 1.00 | 1.00 |
| 13: 2026/spec=GENERALIZED_INTRINSIC_DIFFERENCE | 0.91 | 0.58 | 0.91 | 0.58 | 0.96 | 0.53 | 0.58 | 0.36 | 0.56 | 0.51 | 0.58 | 0.58 | 1.00 | 1.00 | 1.00 |
| 14: 2026/spec=INTRINSIC_INFORMATION | 0.91 | 0.58 | 0.91 | 0.58 | 0.96 | 0.53 | 0.58 | 0.36 | 0.56 | 0.51 | 0.58 | 0.58 | 1.00 | 1.00 | 1.00 |

- **Specification measure under IIT 4.0 2026:** `INTRINSIC_SPECIFICATION`, `GENERALIZED_INTRINSIC_DIFFERENCE` and `INTRINSIC_INFORMATION` give identical results (ρ = 1.00).
- **IIT 3.0 distances:** rankings are measure-sensitive. Pairwise ρ among IIT 3.0 settings ranges from 0.46 to 1.00.
  - `EMD` and `L1` with `ces_measure = EMD` agree exactly in rank (ρ = 1.00).
  - `ID` and `AID` give identical values.
  - With `ces_measure = SUM_SMALL_PHI`, XOR drops below AND for most measures. For example, `EMD/SUM_SMALL_PHI` gives XOR 0.0428 vs AND 0.2368.
- **Across formalisms:** IIT 3.0 settings correlate with IIT 4.0 2026 $\varphi_s$ at ρ = 0.36–0.96.

## Axis 3: PyPhi 2.0 bug audit
- No crash, `KeyError`, `ZeroDivisionError`, negative $\varphi_s$ or silent override failure occurred in any reported run.
- Rejections were explicit and documented:
  - IIT 4.0 rejects classical mechanism distances with `ConfigurationError`.
  - IIT 3.0 rejects `BLD` and `KLM` with `ConfigurationError`.
  - Asymmetric measures with `ces_measure = EMD` raise `ValueError` ("asymmetric and cannot be used as the ground distance for the system-level EMD").
  - `Analysis.big_phi` raises `AttributeError` under IIT 3.0, with a message saying IIT 3.0 has no structure integrated information.
  - `macro.complexes` raises `ValueError` under IIT 3.0, with a message saying the macro framework is not defined for IIT 3.0.
- The non-finite flags in the probe log are NaN placeholders that the script writes after catching those documented `ValueError`s. PyPhi itself returned no NaN.
- No genuinely new PyPhi 2.0 bug was found, so no reproducer was written.
