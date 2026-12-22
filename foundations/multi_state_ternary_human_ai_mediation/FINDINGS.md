# Findings: Multi-State Ternary Human-AI Mediation (Wave 161, IIT 4.0 2026)

- PyPhi commit: `929093f0d152741ae2c10ad6af809eaf34753a51` (wmayner/pyphi main)
- Formalism: IIT_4_0_2026; eps = 0.05; 40 systems (20 ternary, 20 binary); 0 issues, 0 warnings, 0 non-finite values; max stationary residual < 1e-12 (largest 3.5e-15).
- Runtime: the benchmark ternary system took about 0.23 s for its first `analyze(compute="full")` call and 0.06-0.08 s per later state; a full ternary system (27 states x analyze full + SIA, complexes, macro attempt, full-cm check, plus 729 transitions for actual causation) took 5-14 s; binary systems took 0.9-2.4 s. The whole sweep took 53 s with 4 worker processes.

## Q1. Does ternary {0, 1, 2} change the co-option curve as m: 0 -> 1?
- **S's causal share alpha_S is almost unchanged by the alphabet.** Mean over the 4 gates, ternary vs binary: m = 0: 20.0% vs 20.6%; m = 0.25: 27.9% vs 28.1%; m = 0.5: 35.1% vs 35.1%; m = 0.75: 41.1% vs 40.5%; m = 1: 47.8% vs 47.4%. Both rise monotonically. The largest per-gate gap is TERNARY_CONSENSUS_ABSTAIN vs AND at m = 0 (13.2% vs 15.6%).
- **At m = 0 both alphabets give the direct human dyad:** phi_s = 0 and {W, C} is the only complex in 100% of the stationary mass, for every gate.
- **Integration E_pi[phi_s] changes, but depends on the gate.** At m = 1, ternary AVERAGE 0.13719 vs LITERACY 0.10424; MAJORITY_WITH_SELF 0.05079 vs MAJ 0.02739; MOD3_PARITY 0.13719 vs XOR 0.10424; CONSENSUS_ABSTAIN 0.02238 vs AND 0.00708. At intermediate m, though, CONSENSUS_ABSTAIN is lower than AND (m = 0.5: 0.07533 vs 0.09208; m = 0.75: 0.04498 vs 0.06589). MOD3_PARITY peaks at m = 0.75 with phi_s = 0.28209, the highest value in the sweep (binary XOR at m = 0.75: 0.12312).
- **FULL {W, S, C} complex mass** is generally a bit lower in ternary at intermediate m (mean at m = 0.5: 48.1% ternary vs 75.7% binary), mainly because ternary CONSENSUS_ABSTAIN collapses early (4.6% at m = 0.5), and higher at m = 1 (62.4% vs 55.5%).
- TRUE_MACRO cannot be compared: PyPhi 2.0 macro analysis is binary-only.

## Q2. Does TERNARY_CONSENSUS_ABSTAIN suppress co-option?
- **It suppresses integration and the full complex, but not S's causal share.**
- FULL complex mass for CONSENSUS_ABSTAIN: 0%, 72.2%, 4.6%, 8.0%, 28.2% at m = 0, 0.25, 0.5, 0.75, 1. In contrast, AVERAGE gives 65.4%, 69.5%, 83.5%, 93.5% at m = 0.25 to 1, and MOD3_PARITY gives 23.1%, 37.5%, 72.7%, 93.5%. At m = 1, 66.3% of the stationary mass of CONSENSUS_ABSTAIN has no complex at all (the neutral state S = 1 with W = C = 1 carries most of it).
- phi_s at m = 1: CONSENSUS_ABSTAIN 0.02238 vs AVERAGE 0.13719 and MOD3_PARITY 0.13719.
- alpha_S at m = 1: CONSENSUS_ABSTAIN 46.2%, AVERAGE 46.4%, MOD3_PARITY 49.8%. So abstention removes S from the integrated whole without removing S's share of actual causation; only MOD3_PARITY pushes alpha_S slightly higher.
- The binary counterpart AND shows the same collapse (FULL 6.6%, no complex 88.6% at m = 1), so this is a property of consensus-type gates, not of the neutral state alone. The neutral state does make it start earlier: at m = 0.5 ternary CONSENSUS_ABSTAIN already has FULL 4.6%, while binary AND still has 84.0%.

## Q3. Side by side with binary counterparts
- TERNARY_AVERAGE vs LITERACY: phi_s higher in ternary at every m > 0 (at m = 1: 0.13719 vs 0.10424); FULL complex mass slightly lower (93.5% vs 95.1% at m = 1); alpha_S within 1 point.
- TERNARY_CONSENSUS_ABSTAIN vs AND: the collapse comes earlier in ternary (m = 0.5), but at m = 1 ternary keeps more of the full complex (28.2% vs 6.6%) and higher phi_s (0.02238 vs 0.00708).
- TERNARY_MOD3_PARITY vs XOR: phi_s is more than doubled at m = 0.75 (0.28209 vs 0.12312); FULL complex mass lower at m = 0.25-0.75 (37.5% vs 55.9% at m = 0.5), nearly equal at m = 1 (93.5% vs 95.1%).
- TERNARY_MAJORITY_WITH_SELF vs MAJ: Phi much larger in ternary (30.0 vs 20.0 at m = 0.25; 18.1 vs 15.2 at m = 1); at m = 1 ternary keeps more full-complex mass (34.6% vs 25.0%) and less empty mass (58.9% vs 70.1%).
- At m = 1, TERNARY_AVERAGE and TERNARY_MOD3_PARITY have identical phi_s (0.13719), just as binary LITERACY and XOR do (0.10424). At m = 0 the S-memory gates (MAJORITY family) are the only ones with an {S} singleton complex ({S} + {W, C}: ternary 66.7%, binary 50.0%).

## Q4. PyPhi 2.0 non-binary audit
- `Substrate(marginals=..., alphabet=3)`, `analyze(compute="sia"/"full")`, `Substrate.complexes` and `actual.account` all ran natively on the 27-state ternary systems: no exceptions, no warnings, no NaNs.
- A 2-D TPM is rejected for multi-valued units with a clear error; the factored form (marginals) or the explicit-alphabet joint array is required.
- `pyphi.macro.complexes` raises `ValueError: the substrate must be binary; got alphabet sizes (3, 3, 3)` (pyphi/macro/tpm.py:979), or `each history entry must be a binary universe state of length 3; got (1, 2, 1)` (pyphi/macro/tpm.py:1077) for states containing a 2. This is the known limitation and validation-order inconsistency already reproduced in `repros/repro_wave98_macro_nonbinary_validation_order.py` and documented by the earlier ternary study `non_binary_triadic_mediation`. No new reproducer was written.
- cm = ones vs minimal cm: Phi differs while phi_s is unchanged in 3 systems: TERNARY_MAJORITY_WITH_SELF m = 0.75 (delta Phi 1.086) and m = 1 (3.163), and binary MAJ m = 1 (2.162). This matches the known cm over-specification issue (Bug #28, repro_wave107). All reported values use the minimal cm.
- Default cm when none is passed is all ones.

## Tables

| kind | gate | m | P(W=C) | E_pi[phi_s] | E_pi[Phi] | TM strict % | TM lenient % | FULL WSC % | WC complex % | no complex % | S in some complex % | dominant complex | a_W % | a_S % | a_C % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ternary | TERNARY_AVERAGE | 0.00 | 0.333 | 0.00000 | 5.8923 | n/a | n/a | 0.0 | 100.0 | 0.0 | 0.0 | WC (100.0) | 42.6 | 14.9 | 42.6 |
| ternary | TERNARY_AVERAGE | 0.25 | 0.715 | 0.09923 | 9.3220 | n/a | n/a | 65.4 | 34.6 | 0.0 | 65.4 | WSC (65.4) | 37.1 | 25.8 | 37.1 |
| ternary | TERNARY_AVERAGE | 0.50 | 0.793 | 0.13830 | 10.9032 | n/a | n/a | 69.5 | 29.9 | 0.0 | 70.1 | WSC (69.5) | 33.2 | 33.5 | 33.2 |
| ternary | TERNARY_AVERAGE | 0.75 | 0.835 | 0.14111 | 7.9815 | n/a | n/a | 83.5 | 0.0 | 0.9 | 99.1 | WSC (83.5) | 30.3 | 39.4 | 30.3 |
| ternary | TERNARY_AVERAGE | 1.00 | 0.935 | 0.13719 | 5.4865 | n/a | n/a | 93.5 | 0.0 | 1.7 | 98.3 | WSC (93.5) | 26.8 | 46.4 | 26.8 |
| ternary | TERNARY_CONSENSUS_ABSTAIN | 0.00 | 0.333 | 0.00000 | 5.4641 | n/a | n/a | 0.0 | 100.0 | 0.0 | 0.0 | WC (100.0) | 43.4 | 13.2 | 43.4 |
| ternary | TERNARY_CONSENSUS_ABSTAIN | 0.25 | 0.755 | 0.08342 | 6.2375 | n/a | n/a | 72.2 | 27.8 | 0.0 | 72.2 | WSC (72.2) | 39.3 | 21.4 | 39.3 |
| ternary | TERNARY_CONSENSUS_ABSTAIN | 0.50 | 0.839 | 0.07533 | 5.8114 | n/a | n/a | 4.6 | 95.1 | 0.0 | 4.9 | WC (95.1) | 34.4 | 31.1 | 34.4 |
| ternary | TERNARY_CONSENSUS_ABSTAIN | 0.75 | 0.875 | 0.04498 | 4.5921 | n/a | n/a | 8.0 | 84.6 | 5.1 | 10.3 | WC (84.6) | 30.9 | 38.2 | 30.9 |
| ternary | TERNARY_CONSENSUS_ABSTAIN | 1.00 | 0.935 | 0.02238 | 5.5449 | n/a | n/a | 28.2 | 0.0 | 66.3 | 33.7 | none (66.3) | 26.9 | 46.2 | 26.9 |
| ternary | TERNARY_MOD3_PARITY | 0.00 | 0.333 | 0.00000 | 5.7355 | n/a | n/a | 0.0 | 100.0 | 0.0 | 0.0 | WC (100.0) | 37.6 | 24.9 | 37.6 |
| ternary | TERNARY_MOD3_PARITY | 0.25 | 0.507 | 0.04225 | 7.0934 | n/a | n/a | 23.1 | 76.9 | 0.0 | 23.1 | WC (76.9) | 34.6 | 30.7 | 34.6 |
| ternary | TERNARY_MOD3_PARITY | 0.50 | 0.629 | 0.14111 | 10.0724 | n/a | n/a | 37.5 | 52.3 | 0.0 | 47.7 | WC (52.3) | 31.6 | 36.8 | 31.6 |
| ternary | TERNARY_MOD3_PARITY | 0.75 | 0.727 | 0.28209 | 4.8964 | n/a | n/a | 72.7 | 0.0 | 2.4 | 97.6 | WSC (72.7) | 28.5 | 43.1 | 28.5 |
| ternary | TERNARY_MOD3_PARITY | 1.00 | 0.935 | 0.13719 | 2.6210 | n/a | n/a | 93.5 | 0.0 | 6.5 | 93.5 | WSC (93.5) | 25.1 | 49.8 | 25.1 |
| ternary | TERNARY_MAJORITY_WITH_SELF | 0.00 | 0.333 | 0.00000 | 8.9433 | n/a | n/a | 0.0 | 100.0 | 0.0 | 66.7 | S + WC (66.7) | 36.5 | 27.0 | 36.5 |
| ternary | TERNARY_MAJORITY_WITH_SELF | 0.25 | 0.761 | 0.12096 | 30.0057 | n/a | n/a | 73.0 | 27.0 | 0.0 | 96.9 | WSC (73.0) | 33.2 | 33.5 | 33.2 |
| ternary | TERNARY_MAJORITY_WITH_SELF | 0.50 | 0.846 | 0.14055 | 29.4508 | n/a | n/a | 80.6 | 19.4 | 0.0 | 96.0 | WSC (80.6) | 30.5 | 38.9 | 30.5 |
| ternary | TERNARY_MAJORITY_WITH_SELF | 0.75 | 0.887 | 0.07945 | 29.7779 | n/a | n/a | 6.5 | 93.0 | 0.0 | 17.8 | WC (82.2) | 28.2 | 43.5 | 28.2 |
| ternary | TERNARY_MAJORITY_WITH_SELF | 1.00 | 0.935 | 0.05079 | 18.1093 | n/a | n/a | 34.6 | 0.0 | 58.9 | 41.1 | none (58.9) | 25.6 | 48.9 | 25.6 |
| binary | LITERACY | 0.00 | 0.500 | 0.00000 | 2.3485 | 0.0 | 0.0 | 0.0 | 100.0 | 0.0 | 0.0 | WC (100.0) | 42.6 | 14.7 | 42.6 |
| binary | LITERACY | 0.25 | 0.797 | 0.08180 | 7.3864 | 95.0 | 95.0 | 74.6 | 25.4 | 0.0 | 74.6 | WSC (74.6) | 37.2 | 25.6 | 37.2 |
| binary | LITERACY | 0.50 | 0.849 | 0.08478 | 9.7009 | 0.0 | 0.0 | 77.4 | 7.5 | 0.0 | 92.5 | WSC (77.4) | 33.3 | 33.3 | 33.3 |
| binary | LITERACY | 0.75 | 0.879 | 0.09207 | 6.3832 | 86.7 | 86.7 | 87.9 | 0.0 | 0.0 | 100.0 | WSC (87.9) | 30.7 | 38.6 | 30.7 |
| binary | LITERACY | 1.00 | 0.951 | 0.10424 | 4.8143 | 4.9 | 4.9 | 95.1 | 0.0 | 4.9 | 95.1 | WSC (95.1) | 27.3 | 45.5 | 27.3 |
| binary | AND | 0.00 | 0.500 | 0.00000 | 3.3715 | 0.0 | 0.0 | 0.0 | 100.0 | 0.0 | 0.0 | WC (100.0) | 42.2 | 15.6 | 42.2 |
| binary | AND | 0.25 | 0.819 | 0.08665 | 4.7707 | 80.2 | 80.2 | 79.1 | 20.9 | 0.0 | 79.1 | WSC (79.1) | 38.6 | 22.9 | 38.6 |
| binary | AND | 0.50 | 0.879 | 0.09208 | 6.6861 | 96.1 | 96.1 | 84.0 | 16.0 | 0.0 | 84.0 | WSC (84.0) | 34.2 | 31.7 | 34.2 |
| binary | AND | 0.75 | 0.905 | 0.06589 | 4.7652 | 92.7 | 92.7 | 7.8 | 86.7 | 3.9 | 9.5 | WC (86.7) | 31.1 | 37.9 | 31.1 |
| binary | AND | 1.00 | 0.951 | 0.00708 | 4.4850 | 4.9 | 23.3 | 6.6 | 0.0 | 88.6 | 11.4 | none (88.6) | 27.3 | 45.4 | 27.3 |
| binary | XOR | 0.00 | 0.500 | 0.00000 | 3.6571 | 0.0 | 0.0 | 0.0 | 100.0 | 0.0 | 0.0 | WC (100.0) | 37.5 | 24.9 | 37.5 |
| binary | XOR | 0.25 | 0.663 | 0.04612 | 6.0137 | 82.3 | 82.3 | 42.1 | 57.9 | 0.0 | 42.1 | WC (57.9) | 34.6 | 30.8 | 34.6 |
| binary | XOR | 0.50 | 0.778 | 0.06130 | 11.6113 | 83.8 | 83.8 | 55.9 | 33.0 | 0.0 | 67.0 | WSC (55.9) | 31.7 | 36.6 | 31.7 |
| binary | XOR | 0.75 | 0.866 | 0.12312 | 7.1349 | 96.2 | 96.2 | 86.6 | 9.6 | 0.0 | 90.4 | WSC (86.6) | 29.0 | 41.9 | 29.0 |
| binary | XOR | 1.00 | 0.951 | 0.10424 | 2.6400 | 95.1 | 95.1 | 95.1 | 0.0 | 4.9 | 95.1 | WSC (95.1) | 25.1 | 49.7 | 25.1 |
| binary | MAJ | 0.00 | 0.500 | 0.00000 | 6.9067 | 0.0 | 0.0 | 0.0 | 100.0 | 0.0 | 50.0 | S + WC (50.0) | 36.3 | 27.4 | 36.3 |
| binary | MAJ | 0.25 | 0.822 | 0.08725 | 20.0388 | 79.6 | 79.6 | 79.6 | 20.4 | 0.0 | 97.4 | WSC (79.6) | 33.4 | 33.1 | 33.4 |
| binary | MAJ | 0.50 | 0.885 | 0.09356 | 25.0057 | 96.9 | 96.9 | 85.4 | 14.6 | 0.0 | 96.9 | WSC (85.4) | 30.6 | 38.8 | 30.6 |
| binary | MAJ | 0.75 | 0.915 | 0.07182 | 22.9376 | 95.0 | 95.0 | 5.0 | 95.0 | 0.0 | 13.4 | WC (86.6) | 28.3 | 43.5 | 28.3 |
| binary | MAJ | 1.00 | 0.951 | 0.02739 | 15.2230 | 4.9 | 4.9 | 25.0 | 0.0 | 70.1 | 29.9 | none (70.1) | 25.4 | 49.2 | 25.4 |

### Side-by-side

## TERNARY_AVERAGE vs LITERACY

| m | ternary phi_s | binary phi_s | ternary Phi | binary Phi | ternary a_S % | binary a_S % | ternary FULL % | binary FULL % | binary TM strict % | ternary WC % | binary WC % | ternary none % | binary none % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.00000 | 0.00000 | 5.8923 | 2.3485 | 14.9 | 14.7 | 0.0 | 0.0 | 0.0 | 100.0 | 100.0 | 0.0 | 0.0 |
| 0.25 | 0.09923 | 0.08180 | 9.3220 | 7.3864 | 25.8 | 25.6 | 65.4 | 74.6 | 95.0 | 34.6 | 25.4 | 0.0 | 0.0 |
| 0.50 | 0.13830 | 0.08478 | 10.9032 | 9.7009 | 33.5 | 33.3 | 69.5 | 77.4 | 0.0 | 29.9 | 7.5 | 0.0 | 0.0 |
| 0.75 | 0.14111 | 0.09207 | 7.9815 | 6.3832 | 39.4 | 38.6 | 83.5 | 87.9 | 86.7 | 0.0 | 0.0 | 0.9 | 0.0 |
| 1.00 | 0.13719 | 0.10424 | 5.4865 | 4.8143 | 46.4 | 45.5 | 93.5 | 95.1 | 4.9 | 0.0 | 0.0 | 1.7 | 4.9 |

## TERNARY_CONSENSUS_ABSTAIN vs AND

| m | ternary phi_s | binary phi_s | ternary Phi | binary Phi | ternary a_S % | binary a_S % | ternary FULL % | binary FULL % | binary TM strict % | ternary WC % | binary WC % | ternary none % | binary none % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.00000 | 0.00000 | 5.4641 | 3.3715 | 13.2 | 15.6 | 0.0 | 0.0 | 0.0 | 100.0 | 100.0 | 0.0 | 0.0 |
| 0.25 | 0.08342 | 0.08665 | 6.2375 | 4.7707 | 21.4 | 22.9 | 72.2 | 79.1 | 80.2 | 27.8 | 20.9 | 0.0 | 0.0 |
| 0.50 | 0.07533 | 0.09208 | 5.8114 | 6.6861 | 31.1 | 31.7 | 4.6 | 84.0 | 96.1 | 95.1 | 16.0 | 0.0 | 0.0 |
| 0.75 | 0.04498 | 0.06589 | 4.5921 | 4.7652 | 38.2 | 37.9 | 8.0 | 7.8 | 92.7 | 84.6 | 86.7 | 5.1 | 3.9 |
| 1.00 | 0.02238 | 0.00708 | 5.5449 | 4.4850 | 46.2 | 45.4 | 28.2 | 6.6 | 4.9 | 0.0 | 0.0 | 66.3 | 88.6 |

## TERNARY_MOD3_PARITY vs XOR

| m | ternary phi_s | binary phi_s | ternary Phi | binary Phi | ternary a_S % | binary a_S % | ternary FULL % | binary FULL % | binary TM strict % | ternary WC % | binary WC % | ternary none % | binary none % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.00000 | 0.00000 | 5.7355 | 3.6571 | 24.9 | 24.9 | 0.0 | 0.0 | 0.0 | 100.0 | 100.0 | 0.0 | 0.0 |
| 0.25 | 0.04225 | 0.04612 | 7.0934 | 6.0137 | 30.7 | 30.8 | 23.1 | 42.1 | 82.3 | 76.9 | 57.9 | 0.0 | 0.0 |
| 0.50 | 0.14111 | 0.06130 | 10.0724 | 11.6113 | 36.8 | 36.6 | 37.5 | 55.9 | 83.8 | 52.3 | 33.0 | 0.0 | 0.0 |
| 0.75 | 0.28209 | 0.12312 | 4.8964 | 7.1349 | 43.1 | 41.9 | 72.7 | 86.6 | 96.2 | 0.0 | 9.6 | 2.4 | 0.0 |
| 1.00 | 0.13719 | 0.10424 | 2.6210 | 2.6400 | 49.8 | 49.7 | 93.5 | 95.1 | 95.1 | 0.0 | 0.0 | 6.5 | 4.9 |

## TERNARY_MAJORITY_WITH_SELF vs MAJ

| m | ternary phi_s | binary phi_s | ternary Phi | binary Phi | ternary a_S % | binary a_S % | ternary FULL % | binary FULL % | binary TM strict % | ternary WC % | binary WC % | ternary none % | binary none % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.00000 | 0.00000 | 8.9433 | 6.9067 | 27.0 | 27.4 | 0.0 | 0.0 | 0.0 | 100.0 | 100.0 | 0.0 | 0.0 |
| 0.25 | 0.12096 | 0.08725 | 30.0057 | 20.0388 | 33.5 | 33.1 | 73.0 | 79.6 | 79.6 | 27.0 | 20.4 | 0.0 | 0.0 |
| 0.50 | 0.14055 | 0.09356 | 29.4508 | 25.0057 | 38.9 | 38.8 | 80.6 | 85.4 | 96.9 | 19.4 | 14.6 | 0.0 | 0.0 |
| 0.75 | 0.07945 | 0.07182 | 29.7779 | 22.9376 | 43.5 | 43.5 | 6.5 | 5.0 | 95.0 | 93.0 | 95.0 | 0.0 | 0.0 |
| 1.00 | 0.05079 | 0.02739 | 18.1093 | 15.2230 | 48.9 | 49.2 | 34.6 | 25.0 | 4.9 | 0.0 | 0.0 | 58.9 | 70.1 |

## Mean over 4 gates per m

| kind | m | phi_s | Phi | a_S % | FULL % | TM strict % |
|---|---|---|---|---|---|---|
| ternary | 0.00 | 0.00000 | 6.5088 | 20.0 | 0.0 | n/a |
| ternary | 0.25 | 0.08647 | 13.1646 | 27.9 | 58.4 | n/a |
| ternary | 0.50 | 0.12382 | 14.0595 | 35.1 | 48.1 | n/a |
| ternary | 0.75 | 0.13691 | 11.8120 | 41.1 | 42.7 | n/a |
| ternary | 1.00 | 0.08689 | 7.9404 | 47.8 | 62.4 | n/a |
| binary | 0.00 | 0.00000 | 4.0709 | 20.6 | 0.0 | 0.0 |
| binary | 0.25 | 0.07545 | 9.5524 | 28.1 | 68.9 | 84.3 |
| binary | 0.50 | 0.08293 | 13.2510 | 35.1 | 75.7 | 69.2 |
| binary | 0.75 | 0.08823 | 10.3052 | 40.5 | 46.8 | 92.7 |
| binary | 1.00 | 0.06074 | 6.7906 | 47.4 | 55.5 | 27.4 |


## Figure
results/fig105_multi_state_ternary_human_ai_mediation.png: 2 x 4 panels (top ternary, bottom binary), columns E_pi[phi_s], E_pi[Phi], alpha_S, FULL complex mass, vs m.
