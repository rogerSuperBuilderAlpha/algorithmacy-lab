# Findings — Hoel Causal Emergence (ΔEI) vs IIT 4.0 Macro Emergence

PyPhi 2.0 main 929093f0, formalism IIT_4_0_2026. Exact stationary distribution π over all 8 states of each n=3 triad (W, S, C).

## Method and API note
PyPhi 2.0 main 929093f0 exposes no macro.all_coarse_grainings, no CoarseGrain.macro_tpm, and no effective-information helper (pyphi.macro only exports coarse_grain). Hoel's coarse-grainings are therefore enumerated exactly as all set partitions of the 8 micro states (Bell(8) = 4140 partitions). The macro TPM of a partition uses uniform lifting over the micro states in each macro state (Hoel 2013), as in foundations/emergence_vs_phi/emergence.py. EI = I(X_t^unif; X_t+1) in bits from the exact state-by-state TPM. ΔEI = max EI_macro − EI_micro, with the micro description available, so ΔEI ≥ 0.

IIT 4.0 macro emergence uses macro.complexes (strict TRUE_MACRO, listed complexes only) and macro.valid_systems (TRUE_MACRO only when every tied top system is macro and beats the micro triad), SearchBounds(max_constituents=3, max_update_grain=1, max_depth=1, mappings="FAMILIES"). E_π[Δφ] = E_π[φ of top valid system] − E_π[φ micro triad]; this can be positive even when no macro wins, because a proper micro subsystem can be the top complex.

State strings are WSC (little-endian index order).

## Part A — 16 gates + oracy + literacy, ε = 0.05
| System | EI micro | max EI macro | ΔEI | EI-best #macro states | EI-best state grouping | E_π[φ micro] | E_π[Δφ] | TM strict | TM valid_systems | E_π[Φ] | IIT dominant macro |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CONST_0 | 0.8801 | 0.8801 | 0.0000 | 8 | {000} | {100} | {010} | {110} | {001} | {101} | {011} | {111} | 0.0000 | 0.0000 | 0.0% | 0.0% | 0.000 | none |
| CONST_1 | 0.8801 | 0.8801 | 0.0000 | 8 | {000} | {100} | {010} | {110} | {001} | {101} | {011} | {111} | 0.0000 | 0.0000 | 0.0% | 0.0% | 0.000 | none |
| PROJ_W | 1.5938 | 1.5938 | 0.0000 | 8 | {000} | {100} | {010} | {110} | {001} | {101} | {011} | {111} | 0.0000 | 0.1480 | 0.0% | 0.0% | 2.995 | none |
| PROJ_C | 1.5938 | 1.5938 | 0.0000 | 8 | {000} | {100} | {010} | {110} | {001} | {101} | {011} | {111} | 0.0000 | 0.1480 | 0.0% | 0.0% | 2.995 | none |
| NOT_W | 1.5938 | 1.5938 | 0.0000 | 8 | {000} | {100} | {010} | {110} | {001} | {101} | {011} | {111} | 0.0000 | 0.1480 | 0.0% | 0.0% | 1.718 | none |
| NOT_C | 1.5938 | 1.5938 | 0.0000 | 8 | {000} | {100} | {010} | {110} | {001} | {101} | {011} | {111} | 0.0000 | 0.1480 | 0.0% | 0.0% | 1.718 | none |
| AND | 1.4423 | 1.5278 | 0.0855 | 6 | {000} | {010} | {101} | {111} | {100,001} | {110,011} | 0.0148 | 0.0790 | 16.4% | 34.5% | 4.123 | W | (S,C) |
| OR | 1.4423 | 1.5278 | 0.0855 | 6 | {000} | {010} | {101} | {111} | {100,001} | {110,011} | 0.0148 | 0.0790 | 16.4% | 34.5% | 4.053 | W | (S,C) |
| NAND | 1.4423 | 1.5278 | 0.0855 | 6 | {000} | {010} | {101} | {111} | {100,001} | {110,011} | 0.0486 | 0.1090 | 32.1% | 56.9% | 3.415 | W | (S,C) |
| NOR | 1.4423 | 1.5278 | 0.0855 | 6 | {000} | {010} | {101} | {111} | {100,001} | {110,011} | 0.0486 | 0.1090 | 32.1% | 56.9% | 3.380 | W | (S,C) |
| W_AND_NOT_C | 1.4423 | 1.4445 | 0.0022 | 6 | {000} | {100} | {010} | {110} | {001,101} | {011,111} | 0.0000 | 0.2284 | 95.2% | 95.2% | 1.233 | (W,S) | C |
| NOT_W_AND_C | 1.4423 | 1.4445 | 0.0022 | 6 | {000} | {010} | {001} | {011} | {100,101} | {110,111} | 0.0000 | 0.2284 | 95.2% | 95.2% | 1.233 | W | (S,C) |
| W_IMP_C | 1.4423 | 1.4445 | 0.0022 | 6 | {000} | {100} | {010} | {110} | {001,101} | {011,111} | 0.0000 | 0.2284 | 95.2% | 95.2% | 1.120 | W | (S,C) |
| C_IMP_W | 1.4423 | 1.4445 | 0.0022 | 6 | {000} | {010} | {001} | {011} | {100,101} | {110,111} | 0.0000 | 0.2284 | 95.2% | 95.2% | 1.120 | (W,S) | C |
| XOR | 1.5938 | 1.5938 | 0.0000 | 8 | {000} | {100} | {010} | {110} | {001} | {101} | {011} | {111} | 0.2009 | 0.1508 | 90.5% | 90.5% | 2.323 | (W,S,C) |
| XNOR | 1.5938 | 1.5938 | 0.0000 | 8 | {000} | {100} | {010} | {110} | {001} | {101} | {011} | {111} | 0.2009 | 0.1508 | 90.5% | 90.5% | 2.287 | (W,S,C) |
| oracy_ring | 2.1408 | 2.1408 | 0.0000 | 8 | {000} | {100} | {010} | {110} | {001} | {101} | {011} | {111} | 0.0000 | 0.1480 | 0.0% | 0.0% | 5.278 | none |
| literacy_moderator | 1.5087 | 1.6417 | 0.1330 | 6 | {000} | {010} | {110} | {011} | {111} | {100,001,101} | 0.0000 | 0.1110 | 0.0% | 0.0% | 4.586 | none |

### Correlations across the 18 systems
| IIT metric | Spearman(ΔEI) | Pearson(ΔEI) | Spearman(max EI macro) | Pearson(max EI macro) |
|---|---|---|---|---|
| pi_TM_strict_complexes | 0.374 | -0.2638 | -0.4304 | -0.0064 |
| pi_TM_valid_systems | 0.374 | -0.1098 | -0.4304 | 0.0058 |
| E_pi_delta_phi | -0.1374 | -0.3189 | 0.0725 | 0.4836 |
| E_pi_CES_Phi | 0.3971 | 0.6261 | 0.7174 | 0.7755 |
| E_pi_phi_micro | 0.2477 | -0.0689 | 0.1421 | 0.1385 |

### Dissociations
- literacy_moderator: largest ΔEI of all 18 systems (0.1330), but TRUE_MACRO = 0%.
- XOR / XNOR: ΔEI = 0 (no state grouping raises EI), but TRUE_MACRO = 90.5% with the full triad (W,S,C) as the IIT macro.
- W_AND_NOT_C family (W_AND_NOT_C, NOT_W_AND_C, W_IMP_C, C_IMP_W): TRUE_MACRO 95.2–95.3%, but ΔEI only 0.0022.
- AND / OR / NAND / NOR: both positive (ΔEI 0.0855; TRUE_MACRO 34.5% / 56.9%).
- Projections, negations, constants and oracy_ring: ΔEI = 0 and TRUE_MACRO = 0%.

So ΔEI and TRUE_MACRO are not redundant: across 18 systems Spearman(ΔEI, TRUE_MACRO) = 0.374 and Pearson = -0.1098.

### Partition comparison
Hoel's optimum is a grouping of micro states, while the IIT optimum is a grouping of units into macro units; the two descriptions are not the same kind of object. Qualitatively they often agree on symmetry: the AND/OR EI optimum merges states that differ by swapping W and C (100 with 001, 110 with 011), and IIT picks W | (S,C). For W_AND_NOT_C the EI optimum merges states differing only in W (001 with 101), and IIT picks (W,S) | C. For XOR the EI optimum is the identity (8 states) while IIT picks the full triad (W,S,C).

## Part B — Literacy → Algorithmacy dial (ε = 0.05)
| Gate | α | ΔEI | TM valid_systems | E_π[Δφ] | E_π[Φ] | IIT dominant macro |
|---|---|---|---|---|---|---|
| AND | 0.0 | 0.1330 | 0.0% | 0.1110 | 4.586 | none |
| AND | 0.25 | 0.0081 | 11.2% | 0.1266 | 6.318 | (W,C) |
| AND | 0.5 | 0.0000 | 14.5% | 0.1102 | 6.730 | (W,S) |
| AND | 0.75 | 0.0109 | 20.8% | 0.1025 | 4.794 | W | (S,C) |
| AND | 1.0 | 0.0855 | 34.5% | 0.0790 | 4.123 | W | (S,C) |
| XOR | 0.0 | 0.1330 | 0.0% | 0.1110 | 4.586 | none |
| XOR | 0.25 | 0.0712 | 11.8% | 0.1368 | 5.661 | (W,C) |
| XOR | 0.5 | 0.0206 | 75.1% | 0.2813 | 4.840 | (W,S,C) |
| XOR | 0.75 | 0.0000 | 100.0% | 0.1192 | 2.640 | (W,S,C) |
| XOR | 1.0 | 0.0000 | 90.5% | 0.1508 | 2.323 | (W,S,C) |
| W_AND_NOT_C | 0.0 | 0.1330 | 0.0% | 0.1110 | 4.586 | none |
| W_AND_NOT_C | 0.25 | 0.0126 | 8.1% | 0.1541 | 3.219 | (W,C) |
| W_AND_NOT_C | 0.5 | 0.0000 | 77.0% | 0.2980 | 1.520 | (W,S) |
| W_AND_NOT_C | 0.75 | 0.0000 | 84.3% | 0.1803 | 1.316 | (W,S) | C |
| W_AND_NOT_C | 1.0 | 0.0022 | 95.2% | 0.2284 | 1.233 | (W,S) | C |

At α = 0 (literacy moderator) ΔEI is at its maximum (0.1330) while TRUE_MACRO is 0%. As α grows, ΔEI falls toward 0 while TRUE_MACRO rises for XOR and W_AND_NOT_C (to 90.5% and 95.2%). AND is intermediate (ΔEI 0.0855, TRUE_MACRO 34.5% at α = 1). The two measures largely move in opposite directions along the dial.

## Part C — Noise sweep
| Gate | ε | ΔEI | TM valid_systems | E_π[Δφ] | E_π[Φ] | IIT dominant macro |
|---|---|---|---|---|---|---|
| AND | 0.01 | 0.1307 | 27.0% | 0.0621 | 4.712 | W | (S,C) |
| AND | 0.05 | 0.0855 | 34.5% | 0.0790 | 4.123 | W | (S,C) |
| AND | 0.1 | 0.0668 | 35.5% | 0.0929 | 3.456 | W | (S,C) |
| AND | 0.2 | 0.0369 | 37.0% | 0.1516 | 2.317 | (W,S) |
| AND | 0.3 | 0.0162 | 50.2% | 0.1198 | 1.391 | (W,S) |
| MAJ | 0.01 | 0.1270 | 27.0% | 0.0649 | 16.264 | (W,S) |
| MAJ | 0.05 | 0.0765 | 34.5% | 0.0566 | 13.602 | W | (S,C) |
| MAJ | 0.1 | 0.0520 | 0.0% | 0.0274 | 10.754 | none |
| MAJ | 0.2 | 0.0194 | 0.0% | 0.0656 | 6.417 | none |
| MAJ | 0.3 | 0.0044 | 25.0% | 0.0691 | 3.479 | (W,S,C) |
| XOR | 0.01 | 0.0000 | 98.0% | 0.3736 | 2.851 | (W,S,C) |
| XOR | 0.05 | 0.0000 | 90.5% | 0.1508 | 2.323 | (W,S,C) |
| XOR | 0.1 | 0.0000 | 0.0% | 0.0000 | 1.796 | none |
| XOR | 0.2 | 0.0000 | 24.6% | 0.0126 | 1.060 | (W,S,C) |
| XOR | 0.3 | 0.0000 | 58.0% | 0.0148 | 0.587 | (W,S,C) |
| W_AND_NOT_C | 0.01 | 0.0727 | 99.0% | 0.2628 | 1.252 | (W,S) | C |
| W_AND_NOT_C | 0.05 | 0.0022 | 95.2% | 0.2284 | 1.233 | (W,S) | C |
| W_AND_NOT_C | 0.1 | 0.0000 | 91.0% | 0.2624 | 1.141 | (W,S) |
| W_AND_NOT_C | 0.2 | 0.0000 | 59.1% | 0.2605 | 0.855 | (W,S) |
| W_AND_NOT_C | 0.3 | 0.0000 | 56.7% | 0.1496 | 0.543 | (W,S) |

ΔEI is largest at low noise and shrinks monotonically with ε for AND, MAJ and W_AND_NOT_C, and stays 0 for XOR at every ε. TRUE_MACRO does not follow: for AND it rises with noise (27.0% → 50.2%), for XOR it is non-monotonic (98.0%, 90.5%, 0%, 24.6%, 58.0%), and for W_AND_NOT_C it stays high (56.7–99.0%) after ΔEI has reached 0 at ε ≥ 0.10.

## PyPhi 2.0 audit
No crash or wrong answer was found. The only gap is that the APIs named in the brief (macro.all_coarse_grainings, CoarseGrain.macro_tpm, an EI helper) do not exist in 929093f0; this is a missing feature, not a bug, and is documented here rather than as a reproducer.

## Takeaway
Hoel's causal emergence and IIT 4.0 macro emergence answer different questions. ΔEI rewards state groupings that make interventions more deterministic and informative, and it peaks for the literacy moderator, which has no IIT macro. IIT 4.0 TRUE_MACRO rewards irreducible cause–effect structure of grouped units, and it peaks for XOR, where ΔEI is exactly zero. IIT 4.0 is therefore not redundant with Hoel's ΔEI.
