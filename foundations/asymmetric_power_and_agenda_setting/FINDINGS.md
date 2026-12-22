# Findings — Asymmetric Human Power, Principal-Agent Hierarchy & Agenda-Setting

PyPhi 2.0 main 929093f0, IIT_4_0_2026, ε = 0.05, nodes (M, S, W). 75 systems, minimal cm.

## Definitions
- noise: p_noisy = (1 - 2 eps) p + eps, eps = 0.05
- gates: LITERACY: 0.5 M + 0.5 W; AND: M and W; OR: M or W; XOR: M xor W; MAJ: majority(M, S, W)
- INPUT_BIAS: P(S'=1) = (1-p) g + p M; M' = S; W' = S (before noise)
- COMPLIANCE_ASYMMETRY: S' = g; W' = S; P(M'=1) = (1-p) S + p M (before noise)
- DUAL_CHANNEL_BOSS: S' = g; P(M'=1) = (1-p) S + p M; P(W'=1) = (1-p) S + p M (before noise)
- TM_strict: macro.complexes listed top complex is macro and beats micro triad
- TM_lenient: strict, or unresolved tie whose best record is macro and beats micro triad
- delta_phi: phi of top valid_systems candidate minus micro triad phi
- dominant_partition: pi-weighted most frequent macro.complexes outcome label
- dominant_complex: pi-weighted most frequent exclusion-cascade complex from Substrate.complexes
- actual_shares: stationary-weighted actual.account, alpha split equally over mechanism nodes
- cm: exact minimal connectivity inferred from the TPM; sensitivity run with cm = ones at p = 1

## Answers
**Q1 — INPUT_BIAS (megaphone).** At p = 1, S is a pure relay of M, and all five gates become the same system. Strict TRUE_MACRO falls to 0% and E_π[φ_s] to 0. The dominant partition is MICRO:M|S and the exclusion-cascade complex is MS. So algorithmic co-option in the macro sense is eliminated. But causal share is not handed to M: (α_M, α_S, α_W) = (0.335, 0.494, 0.171). S keeps the largest share, 0.494, because it relays M to both humans. M's share rises only from 0.253–0.273 at p = 0 to 0.335. Partial bias, however, creates strong co-option: at p = 0.25 strict TRUE_MACRO is 100% (LITERACY), 98.4% (AND/OR) and 95.3% (MAJ). XOR drops to 35.9% at p = 0.25, then reaches 100% at p = 0.5 and 70.9% at p = 0.75.

**Q2 — COMPLIANCE_ASYMMETRY (algorithmic management).** As p → 1, α_M rises, α_S falls, and α_W stays near 0.22–0.27. At p = 1:
- LITERACY: (0.429, 0.307, 0.264), strict TRUE_MACRO 100%, dominant MACRO:SW, complex SW.
- AND/OR: (0.432, 0.303, 0.264), TRUE_MACRO 0%.
- XOR: (0.428, 0.356, 0.216), TRUE_MACRO 0%, partition MICRO:S|W.
- MAJ: (0.365, 0.391, 0.244), TRUE_MACRO 29.7%.
- E_π[φ_s] = 0 at p = 1 for all gates.
Manager autonomy therefore intensifies co-option for LITERACY (9.5% → 94.7% → 94.0% → 78.3% → 100%) and raises MAJ at the end (9.5% → 29.7%). It removes co-option for AND/OR (16.4% → 0%) and XOR (90.5% → 18.0% → 63.9% → 58.6% → 0%). The effect depends on the gate.

**Q3 — DUAL_CHANNEL_BOSS.** Direct M → W authority dissolves the algorithmic triad only at p = 1. There S has no outgoing edges: M' = M and W' = M. The exclusion-cascade complex is M alone (M 90.5% / S 9.5% for MAJ, because of S's self-loop), the partition is MICRO:M, TRUE_MACRO is 0%, and α_S falls to 0.154–0.249 while α_M reaches 0.501–0.574. At p = 0.75 the triad is not dissolved: strict TRUE_MACRO is 92.6% (LITERACY), 64.9% (XOR) and 31.5% (AND/OR), though MAJ is already 0%. Partial boss authority raises co-option for LITERACY (100% at p = 0.25).

**Q4 — PyPhi 2.0 audit and cm check.** 0 recorded exceptions, warnings or anomalies across 75 minimal-cm systems and 15 cm = ones runs. At p = 1, cm = ones leaves E_π[φ_s] and strict TRUE_MACRO unchanged in all 15 cases. E_π[Φ] changes in 3 cases: COMPLIANCE MAJ (−0.0129), DUAL OR (−0.0058) and DUAL MAJ (−0.0847). State-level Φ differs by up to 2.625 (DUAL MAJ). This matches the known cm-overspecification behaviour (repro_wave107_cm_overspecification_changes_phi), so no new bug and no new reproducer.

## Strict TRUE_MACRO mass
| Regime | Gate | p=0.0 | p=0.25 | p=0.5 | p=0.75 | p=1.0 |
|---|---|---|---|---|---|---|
| INPUT_BIAS | LITERACY | 9.5% | 100.0% | 90.5% | 90.5% | 0.0% |
| INPUT_BIAS | AND | 16.4% | 98.4% | 97.1% | 92.6% | 0.0% |
| INPUT_BIAS | OR | 16.4% | 98.4% | 97.1% | 92.6% | 0.0% |
| INPUT_BIAS | XOR | 90.5% | 35.9% | 100.0% | 70.9% | 0.0% |
| INPUT_BIAS | MAJ | 9.5% | 95.2% | 95.2% | 40.2% | 0.0% |
| COMPLIANCE_ASYMMETRY | LITERACY | 9.5% | 94.7% | 94.0% | 78.3% | 100.0% |
| COMPLIANCE_ASYMMETRY | AND | 16.4% | 23.8% | 14.7% | 10.7% | 0.0% |
| COMPLIANCE_ASYMMETRY | OR | 16.4% | 23.8% | 14.7% | 10.7% | 0.0% |
| COMPLIANCE_ASYMMETRY | XOR | 90.5% | 18.0% | 63.9% | 58.6% | 0.0% |
| COMPLIANCE_ASYMMETRY | MAJ | 9.5% | 6.0% | 8.0% | 12.1% | 29.8% |
| DUAL_CHANNEL_BOSS | LITERACY | 9.5% | 100.0% | 90.7% | 92.6% | 0.0% |
| DUAL_CHANNEL_BOSS | AND | 16.4% | 28.9% | 28.2% | 31.5% | 0.0% |
| DUAL_CHANNEL_BOSS | OR | 16.4% | 28.9% | 28.2% | 31.5% | 0.0% |
| DUAL_CHANNEL_BOSS | XOR | 90.5% | 29.1% | 51.3% | 64.9% | 0.0% |
| DUAL_CHANNEL_BOSS | MAJ | 9.5% | 7.3% | 8.0% | 0.0% | 0.0% |

## Lenient TRUE_MACRO mass
| Regime | Gate | p=0.0 | p=0.25 | p=0.5 | p=0.75 | p=1.0 |
|---|---|---|---|---|---|---|
| INPUT_BIAS | LITERACY | 9.5% | 100.0% | 90.5% | 90.5% | 0.0% |
| INPUT_BIAS | AND | 34.5% | 98.4% | 97.1% | 92.6% | 0.0% |
| INPUT_BIAS | OR | 34.5% | 98.4% | 97.1% | 92.6% | 0.0% |
| INPUT_BIAS | XOR | 90.5% | 35.9% | 100.0% | 70.9% | 0.0% |
| INPUT_BIAS | MAJ | 9.5% | 95.2% | 95.2% | 40.2% | 0.0% |
| COMPLIANCE_ASYMMETRY | LITERACY | 9.5% | 94.7% | 94.0% | 78.3% | 100.0% |
| COMPLIANCE_ASYMMETRY | AND | 34.5% | 23.8% | 14.7% | 10.7% | 0.0% |
| COMPLIANCE_ASYMMETRY | OR | 34.5% | 23.8% | 14.7% | 10.7% | 0.0% |
| COMPLIANCE_ASYMMETRY | XOR | 90.5% | 18.0% | 63.9% | 58.6% | 0.0% |
| COMPLIANCE_ASYMMETRY | MAJ | 9.5% | 6.0% | 8.0% | 12.1% | 29.8% |
| DUAL_CHANNEL_BOSS | LITERACY | 9.5% | 100.0% | 90.7% | 92.6% | 0.0% |
| DUAL_CHANNEL_BOSS | AND | 34.5% | 28.9% | 28.2% | 31.5% | 0.0% |
| DUAL_CHANNEL_BOSS | OR | 34.5% | 28.9% | 28.2% | 31.5% | 0.0% |
| DUAL_CHANNEL_BOSS | XOR | 90.5% | 29.1% | 51.3% | 64.9% | 0.0% |
| DUAL_CHANNEL_BOSS | MAJ | 9.5% | 7.3% | 8.0% | 0.0% | 0.0% |

## E_π[φ_s]
| Regime | Gate | p=0.0 | p=0.25 | p=0.5 | p=0.75 | p=1.0 |
|---|---|---|---|---|---|---|
| INPUT_BIAS | LITERACY | 0.1672 | 0.1210 | 0.0780 | 0.0377 | 0.0000 |
| INPUT_BIAS | AND | 0.0148 | 0.0221 | 0.0302 | 0.0173 | 0.0000 |
| INPUT_BIAS | OR | 0.0148 | 0.0221 | 0.0302 | 0.0173 | 0.0000 |
| INPUT_BIAS | XOR | 0.2009 | 0.2194 | 0.1345 | 0.0570 | 0.0000 |
| INPUT_BIAS | MAJ | 0.0555 | 0.0667 | 0.0780 | 0.0390 | 0.0000 |
| COMPLIANCE_ASYMMETRY | LITERACY | 0.1672 | 0.1569 | 0.1350 | 0.0646 | 0.0000 |
| COMPLIANCE_ASYMMETRY | AND | 0.0148 | 0.0088 | 0.0067 | 0.0057 | 0.0000 |
| COMPLIANCE_ASYMMETRY | OR | 0.0148 | 0.0088 | 0.0067 | 0.0057 | 0.0000 |
| COMPLIANCE_ASYMMETRY | XOR | 0.2009 | 0.2515 | 0.1117 | 0.0505 | 0.0000 |
| COMPLIANCE_ASYMMETRY | MAJ | 0.0555 | 0.0346 | 0.0311 | 0.0000 | 0.0000 |
| DUAL_CHANNEL_BOSS | LITERACY | 0.1672 | 0.1350 | 0.1265 | 0.0553 | 0.0000 |
| DUAL_CHANNEL_BOSS | AND | 0.0148 | 0.0185 | 0.0257 | 0.0263 | 0.0000 |
| DUAL_CHANNEL_BOSS | OR | 0.0148 | 0.0185 | 0.0257 | 0.0263 | 0.0000 |
| DUAL_CHANNEL_BOSS | XOR | 0.2009 | 0.2110 | 0.1139 | 0.0724 | 0.0000 |
| DUAL_CHANNEL_BOSS | MAJ | 0.0555 | 0.0252 | 0.0000 | 0.0000 | 0.0000 |

## E_π[Φ]
| Regime | Gate | p=0.0 | p=0.25 | p=0.5 | p=0.75 | p=1.0 |
|---|---|---|---|---|---|---|
| INPUT_BIAS | LITERACY | 4.3884 | 3.6874 | 3.3907 | 3.1609 | 2.9954 |
| INPUT_BIAS | AND | 4.1230 | 3.5269 | 3.1326 | 3.0602 | 2.9954 |
| INPUT_BIAS | OR | 4.0526 | 3.4553 | 3.1377 | 3.0634 | 2.9954 |
| INPUT_BIAS | XOR | 2.3227 | 2.6379 | 2.2351 | 2.4649 | 2.9954 |
| INPUT_BIAS | MAJ | 13.6016 | 8.0144 | 5.9124 | 4.2708 | 2.9954 |
| COMPLIANCE_ASYMMETRY | LITERACY | 4.3884 | 5.0014 | 6.2664 | 4.9997 | 2.7146 |
| COMPLIANCE_ASYMMETRY | AND | 4.1230 | 3.2297 | 3.2364 | 2.9928 | 3.1345 |
| COMPLIANCE_ASYMMETRY | OR | 4.0526 | 3.2297 | 3.2364 | 2.9928 | 3.0649 |
| COMPLIANCE_ASYMMETRY | XOR | 2.3227 | 2.8389 | 3.3848 | 2.9267 | 2.4925 |
| COMPLIANCE_ASYMMETRY | MAJ | 13.6016 | 13.4351 | 14.5787 | 13.8296 | 7.2637 |
| DUAL_CHANNEL_BOSS | LITERACY | 4.3884 | 5.6372 | 11.2586 | 9.4685 | 2.8087 |
| DUAL_CHANNEL_BOSS | AND | 4.1230 | 3.2899 | 5.1445 | 5.7244 | 3.0848 |
| DUAL_CHANNEL_BOSS | OR | 4.0526 | 3.2899 | 5.1445 | 5.7244 | 3.0848 |
| DUAL_CHANNEL_BOSS | XOR | 2.3227 | 3.8032 | 6.0637 | 4.7770 | 2.4511 |
| DUAL_CHANNEL_BOSS | MAJ | 13.6016 | 12.6655 | 17.1714 | 14.4455 | 15.9619 |

## Causal shares α_M/α_S/α_W
| Regime | Gate | p=0.0 | p=0.25 | p=0.5 | p=0.75 | p=1.0 |
|---|---|---|---|---|---|---|
| INPUT_BIAS | LITERACY | 0.273/0.454/0.273 | 0.288/0.462/0.250 | 0.303/0.472/0.225 | 0.319/0.482/0.199 | 0.335/0.494/0.171 |
| INPUT_BIAS | AND | 0.273/0.453/0.273 | 0.288/0.462/0.250 | 0.303/0.471/0.225 | 0.319/0.482/0.199 | 0.335/0.494/0.171 |
| INPUT_BIAS | OR | 0.273/0.453/0.273 | 0.288/0.462/0.250 | 0.303/0.471/0.225 | 0.319/0.482/0.199 | 0.335/0.494/0.171 |
| INPUT_BIAS | XOR | 0.253/0.494/0.253 | 0.276/0.494/0.230 | 0.298/0.494/0.208 | 0.317/0.494/0.189 | 0.335/0.494/0.171 |
| INPUT_BIAS | MAJ | 0.254/0.492/0.254 | 0.270/0.491/0.240 | 0.288/0.490/0.222 | 0.310/0.490/0.200 | 0.335/0.494/0.171 |
| COMPLIANCE_ASYMMETRY | LITERACY | 0.273/0.454/0.273 | 0.308/0.425/0.267 | 0.351/0.393/0.256 | 0.386/0.353/0.260 | 0.429/0.307/0.264 |
| COMPLIANCE_ASYMMETRY | AND | 0.273/0.453/0.273 | 0.316/0.422/0.261 | 0.363/0.387/0.251 | 0.399/0.342/0.260 | 0.432/0.303/0.264 |
| COMPLIANCE_ASYMMETRY | OR | 0.273/0.453/0.273 | 0.316/0.422/0.261 | 0.363/0.387/0.251 | 0.399/0.342/0.260 | 0.432/0.303/0.264 |
| COMPLIANCE_ASYMMETRY | XOR | 0.253/0.494/0.253 | 0.297/0.459/0.244 | 0.338/0.425/0.237 | 0.378/0.391/0.231 | 0.428/0.356/0.216 |
| COMPLIANCE_ASYMMETRY | MAJ | 0.254/0.492/0.254 | 0.285/0.472/0.243 | 0.320/0.448/0.233 | 0.341/0.419/0.240 | 0.365/0.391/0.244 |
| DUAL_CHANNEL_BOSS | LITERACY | 0.273/0.454/0.273 | 0.351/0.388/0.262 | 0.419/0.332/0.249 | 0.486/0.254/0.260 | 0.574/0.154/0.273 |
| DUAL_CHANNEL_BOSS | AND | 0.273/0.453/0.273 | 0.362/0.381/0.257 | 0.436/0.320/0.244 | 0.495/0.247/0.259 | 0.555/0.171/0.274 |
| DUAL_CHANNEL_BOSS | OR | 0.273/0.453/0.273 | 0.362/0.381/0.257 | 0.436/0.320/0.244 | 0.495/0.247/0.259 | 0.555/0.171/0.274 |
| DUAL_CHANNEL_BOSS | XOR | 0.253/0.494/0.253 | 0.333/0.420/0.247 | 0.395/0.363/0.242 | 0.447/0.305/0.248 | 0.502/0.245/0.253 |
| DUAL_CHANNEL_BOSS | MAJ | 0.254/0.492/0.254 | 0.322/0.439/0.239 | 0.381/0.389/0.230 | 0.436/0.325/0.239 | 0.501/0.249/0.251 |

## Human alignment P_π(M = W)
| Regime | Gate | p=0.0 | p=0.25 | p=0.5 | p=0.75 | p=1.0 |
|---|---|---|---|---|---|---|
| INPUT_BIAS | LITERACY | 0.905 | 0.905 | 0.905 | 0.905 | 0.905 |
| INPUT_BIAS | AND | 0.905 | 0.905 | 0.905 | 0.905 | 0.905 |
| INPUT_BIAS | OR | 0.905 | 0.905 | 0.905 | 0.905 | 0.905 |
| INPUT_BIAS | XOR | 0.905 | 0.905 | 0.905 | 0.905 | 0.905 |
| INPUT_BIAS | MAJ | 0.905 | 0.905 | 0.905 | 0.905 | 0.905 |
| COMPLIANCE_ASYMMETRY | LITERACY | 0.905 | 0.839 | 0.802 | 0.773 | 0.744 |
| COMPLIANCE_ASYMMETRY | AND | 0.905 | 0.854 | 0.821 | 0.771 | 0.617 |
| COMPLIANCE_ASYMMETRY | OR | 0.905 | 0.854 | 0.821 | 0.771 | 0.617 |
| COMPLIANCE_ASYMMETRY | XOR | 0.905 | 0.842 | 0.759 | 0.653 | 0.500 |
| COMPLIANCE_ASYMMETRY | MAJ | 0.905 | 0.868 | 0.840 | 0.795 | 0.664 |
| DUAL_CHANNEL_BOSS | LITERACY | 0.905 | 0.817 | 0.815 | 0.852 | 0.905 |
| DUAL_CHANNEL_BOSS | AND | 0.905 | 0.839 | 0.828 | 0.854 | 0.905 |
| DUAL_CHANNEL_BOSS | OR | 0.905 | 0.839 | 0.828 | 0.854 | 0.905 |
| DUAL_CHANNEL_BOSS | XOR | 0.905 | 0.801 | 0.757 | 0.798 | 0.905 |
| DUAL_CHANNEL_BOSS | MAJ | 0.905 | 0.854 | 0.840 | 0.858 | 0.905 |

## Dominant macro partition / dominant exclusion-cascade complex
| Regime | Gate | p=0.0 | p=0.25 | p=0.5 | p=0.75 | p=1.0 |
|---|---|---|---|---|---|---|
| INPUT_BIAS | LITERACY | MICRO:M|S|W / MSW | MACRO:M|SW / MS | MACRO:M|SW / MS | MACRO:M|SW / MS | MICRO:M|S / MS |
| INPUT_BIAS | AND | none / none | MACRO:MS|W / MS | MACRO:MS / MS | MACRO:MS / MS | MICRO:M|S / MS |
| INPUT_BIAS | OR | none / none | MACRO:MS|W / MS | MACRO:MS / MS | MACRO:MS / MS | MICRO:M|S / MS |
| INPUT_BIAS | XOR | MACRO:MSW / MSW | MICRO:M|SW / MSW | MACRO:M|SW / MSW | MACRO:M|SW / MS | MICRO:M|S / MS |
| INPUT_BIAS | MAJ | none / none | MACRO:MS / MS | MACRO:MS / MS | MICRO:M|S / MS | MICRO:M|S / MS |
| COMPLIANCE_ASYMMETRY | LITERACY | MICRO:M|S|W / MSW | MACRO:MS|W / MSW | MACRO:MS / MSW | MACRO:MS|W / SW | MACRO:SW / SW |
| COMPLIANCE_ASYMMETRY | AND | none / none | MICRO:M / M | MICRO:M / M | MICRO:M / M | MICRO:S|W / SW |
| COMPLIANCE_ASYMMETRY | OR | none / none | MICRO:M / M | MICRO:M / M | MICRO:M / M | MICRO:S|W / SW |
| COMPLIANCE_ASYMMETRY | XOR | MACRO:MSW / MSW | MICRO:MS|W / MSW | MACRO:MS / MSW | MACRO:MS / SW | MICRO:S|W / SW |
| COMPLIANCE_ASYMMETRY | MAJ | none / none | MICRO:M / M | MICRO:M / M | MICRO:M / M | MICRO:M / M |
| DUAL_CHANNEL_BOSS | LITERACY | MICRO:M|S|W / MSW | MACRO:M|SW / MSW | MACRO:MS|W / MSW | MACRO:MS / MS | MICRO:M / M |
| DUAL_CHANNEL_BOSS | AND | none / none | MICRO:M / M | MICRO:M / M | MICRO:M / M | MICRO:M / M |
| DUAL_CHANNEL_BOSS | OR | none / none | MICRO:M / M | MICRO:M / M | MICRO:M / M | MICRO:M / M |
| DUAL_CHANNEL_BOSS | XOR | MACRO:MSW / MSW | MICRO:M|S|W / MSW | MACRO:MS / MSW | MACRO:MS / MSW | MICRO:M / M |
| DUAL_CHANNEL_BOSS | MAJ | none / none | MICRO:M / M | MICRO:M / M | MICRO:M / M | MICRO:M / M |

## cm = ones vs minimal cm at p = 1
| Regime | Gate | minimal cm edges | E[φ_s] minimal → ones | E[Φ] minimal → ones | ΔE[Φ] | max state ΔΦ | Δ TM strict |
|---|---|---|---|---|---|---|---|
| INPUT_BIAS | LITERACY | 3 | 0.0000 → 0.0000 | 2.9954 → 2.9954 | +0.0000 | 0.0000 | +0.0000 |
| INPUT_BIAS | AND | 3 | 0.0000 → 0.0000 | 2.9954 → 2.9954 | +0.0000 | 0.0000 | +0.0000 |
| INPUT_BIAS | OR | 3 | 0.0000 → 0.0000 | 2.9954 → 2.9954 | +0.0000 | 0.0000 | +0.0000 |
| INPUT_BIAS | XOR | 3 | 0.0000 → 0.0000 | 2.9954 → 2.9954 | +0.0000 | 0.0000 | +0.0000 |
| INPUT_BIAS | MAJ | 3 | 0.0000 → 0.0000 | 2.9954 → 2.9954 | +0.0000 | 0.0000 | +0.0000 |
| COMPLIANCE_ASYMMETRY | LITERACY | 4 | 0.0000 → 0.0000 | 2.7146 → 2.7146 | +0.0000 | 0.0000 | +0.0000 |
| COMPLIANCE_ASYMMETRY | AND | 4 | 0.0000 → 0.0000 | 3.1345 → 3.1345 | +0.0000 | 0.0000 | +0.0000 |
| COMPLIANCE_ASYMMETRY | OR | 4 | 0.0000 → 0.0000 | 3.0649 → 3.0649 | +0.0000 | 0.0000 | +0.0000 |
| COMPLIANCE_ASYMMETRY | XOR | 4 | 0.0000 → 0.0000 | 2.4925 → 2.4925 | +0.0000 | 0.0000 | +0.0000 |
| COMPLIANCE_ASYMMETRY | MAJ | 5 | 0.0000 → 0.0000 | 7.2637 → 7.2508 | -0.0129 | 0.5423 | +0.0000 |
| DUAL_CHANNEL_BOSS | LITERACY | 4 | 0.0000 → 0.0000 | 2.8087 → 2.8087 | +0.0000 | 0.0000 | +0.0000 |
| DUAL_CHANNEL_BOSS | AND | 4 | 0.0000 → 0.0000 | 3.0848 → 3.0848 | +0.0000 | 0.0000 | +0.0000 |
| DUAL_CHANNEL_BOSS | OR | 4 | 0.0000 → 0.0000 | 3.0848 → 3.0791 | -0.0058 | 1.1729 | +0.0000 |
| DUAL_CHANNEL_BOSS | XOR | 4 | 0.0000 → 0.0000 | 2.4511 → 2.4511 | +0.0000 | 1.3195 | +0.0000 |
| DUAL_CHANNEL_BOSS | MAJ | 5 | 0.0000 → 0.0000 | 15.9619 → 15.8772 | -0.0847 | 2.6252 | +0.0000 |
