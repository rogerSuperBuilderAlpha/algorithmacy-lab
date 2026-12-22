# Findings: Dual-AI Competition and Model Switching (Wave 164, IIT 4.0 2026)

- PyPhi commit: `929093f0d152741ae2c10ad6af809eaf34753a51` (wmayner/pyphi main); formalism IIT_4_0_2026; eps = 0.05.
- 60 systems, 4 worker processes; 0 issues, 0 warnings, 0 non-finite values; max stationary residual 1.8e-15.
- At p = 0 the HOMOGENEOUS_DUOPOLY and FACTIONAL_AI_ALIGNMENT systems are identical (same monopoly baseline) for every gate.

## Q1. HOMOGENEOUS_DUOPOLY: does a 50/50 split across two identical AIs reduce total AI share?
**No. The total AI share goes up, and humans are slightly more co-opted than under the monopoly.**
- Mean a_AI (a_S1 + a_S2): 47.4% at p = 0 -> 48.9% (p = 0.25) -> 50.1% (p = 0.5) -> 52.2% (p = 1). Mean a_H falls 52.6% -> 47.8%.
- Every gate rises: LITERACY 45.5% -> 50.0%; AND and OR 45.1% -> 50.8%; XOR 50.0% -> 54.5%; MAJ 51.4% -> 55.1%. At p = 1, a_S1 = a_S2 in every gate.
- Caveat on reading a_S2: at p = 0, S2 has no outgoing edge, yet it still carries 10.8-16.7% of causal share (mean 12.6%). Splitting the actual-causation account by direction for HOMOGENEOUS_DUOPOLY LITERACY at p = 0 shows S2 gets 0 effect-direction share but a cause-direction share equal to S1's: S2's share comes from S2 being an effect (a readout) of W and C, not from S2 steering anyone. So a_AI at p = 0 already counts an unused AI, and part of the rise to p = 1 is S2 becoming a real driver.
- Integration rises: mean E_pi[phi_s] 0.00000 -> 0.09844 (LITERACY 0 -> 0.20903, XOR 0 -> 0.23213). At p = 1 the full complex {W, S1, S2, C} holds 70.6% (LITERACY) and 78.4% (XOR) of stationary mass; AND/OR only 2.0%, MAJ 13.2%. Mean TRUE_MACRO strict falls 26.7% -> 7.2%.

## Q2. FACTIONAL_AI_ALIGNMENT at p = 1 (W on S1, C on S2): unified, fractured, or collapsed?
**It depends on the gate. None of the three outcomes holds for all gates.**
- LITERACY: partly unified, partly fractured: full complex {W, S1, S2, C} 59.6%, and {W, S1} + {S2, C} 40.4%.
- XOR: unified: full complex 90.5%, no complex 9.5%; but TRUE_MACRO strict is 0.
- AND and OR: mostly collapsed: no complex 78.1%; {W, S1} 8.6% and {S2, C} 8.6% separately; {W, S1} + {S2, C} together only 4.5%.
- MAJ: mostly collapsed: no complex 65.6%; {S1} + {S2} 15.2%; {W, S1} + {S2, C} 7.2%.
- Causal shares at p = 1 stay near the monopoly: mean a_AI 48.8% vs 47.4% at p = 0; a_H 51.2% vs 52.6%. Mean E_pi[Phi] drops from 12.43 at p = 0.5 to 5.46 at p = 1.

## Q3. COMPETITIVE_DISAGREEMENT_AND_ARBITRATION at p = 0.5: does maximal competition restore human agency?
**No. It destroys integration of the 4-node system while the AI share stays dominant or rises.**
- E_pi[phi_s] = 0.00000 for every gate at every p in this regime: with one AI inverted, the whole (W, S1, S2, C) system is reducible in every state.
- Mean E_pi[Phi] falls from 6.28 (p = 0) to 2.07 (p = 0.5), the lowest mean in the sweep, and recovers to 3.95 at p = 1 (humans follow only the inverted S2).
- Mean a_H: 52.8% (p = 0) -> 50.9% (p = 0.5); a_AI 47.2% -> 49.1%. No gate gains human share at p = 0.5.
- The full complex never appears (0% at every p). At p = 0.5 the leading configurations are {W, S1, C} 60.4% for LITERACY; no complex 44.7% with {W, S1} and {S1, C} 23.1% each for AND/OR; no complex 46.2% with {W, S1, C} and {W, S2, C} 26.9% each for XOR; no complex 36.4% for MAJ.
- Mean TRUE_MACRO strict rises to 49.1% at p = 0.5.

## Q4. PyPhi 2.0 audit
- 0 exceptions, 0 warnings, 0 NaNs across all 60 systems; stationary residuals all < 1e-12.
- cm = ones vs minimal cm was checked on all 60 systems. 11 systems differ, all with phi_s unchanged and only Phi changed: HOMOGENEOUS_DUOPOLY MAJ p = 0 (dPhi 4.09); FACTIONAL OR p = 0.25 (0.21) and p = 0.5 (0.24); FACTIONAL XOR p = 0.25 (0.18) and p = 0.5 (0.13); FACTIONAL MAJ p = 0 (4.09), 0.25 (7.69), 0.5 (7.48), 1 (0.73); COMPETITIVE MAJ p = 0 (0.68) and p = 1 (0.61). This is the known cm over-specification issue (Bug #28, repro_wave107_cm_overspecification_changes_phi.py). No new bug; no new reproducer. All reported values use the minimal cm.

## Means over 5 gates

| regime | p | phi_s | Phi | TM strict % | a_S1 % | a_S2 % | a_AI % | a_H % | FULL % | no complex % |
|---|---|---|---|---|---|---|---|---|---|---|
| HOMOGENEOUS_DUOPOLY | 0 | 0.00000 | 9.7235 | 26.7 | 34.8 | 12.6 | 47.4 | 52.6 | 0.0 | 50.4 |
| HOMOGENEOUS_DUOPOLY | 0.25 | 0.02185 | 11.8792 | 23.0 | 32.4 | 16.4 | 48.9 | 51.1 | 0.0 | 51.7 |
| HOMOGENEOUS_DUOPOLY | 0.5 | 0.04611 | 12.9342 | 32.2 | 30.2 | 19.9 | 50.1 | 49.9 | 0.0 | 52.6 |
| HOMOGENEOUS_DUOPOLY | 1 | 0.09844 | 16.3102 | 7.2 | 26.1 | 26.1 | 52.2 | 47.8 | 33.3 | 54.6 |
| FACTIONAL_AI_ALIGNMENT | 0 | 0.00000 | 9.7235 | 26.7 | 34.8 | 12.6 | 47.4 | 52.6 | 0.0 | 50.4 |
| FACTIONAL_AI_ALIGNMENT | 0.25 | 0.02262 | 11.4432 | 51.3 | 32.8 | 16.5 | 49.3 | 50.7 | 0.0 | 43.3 |
| FACTIONAL_AI_ALIGNMENT | 0.5 | 0.05017 | 12.4306 | 49.8 | 30.9 | 20.0 | 50.9 | 49.1 | 3.3 | 44.3 |
| FACTIONAL_AI_ALIGNMENT | 1 | 0.09046 | 5.4559 | 30.6 | 24.4 | 24.4 | 48.8 | 51.2 | 30.9 | 46.2 |
| COMPETITIVE_DISAGREEMENT_AND_ARBITRATION | 0 | 0.00000 | 6.2799 | 26.9 | 35.1 | 12.1 | 47.2 | 52.8 | 0.0 | 50.4 |
| COMPETITIVE_DISAGREEMENT_AND_ARBITRATION | 0.25 | 0.00000 | 4.6712 | 25.4 | 31.1 | 17.3 | 48.5 | 51.5 | 0.0 | 47.4 |
| COMPETITIVE_DISAGREEMENT_AND_ARBITRATION | 0.5 | 0.00000 | 2.0699 | 49.1 | 24.6 | 24.4 | 49.1 | 50.9 | 0.0 | 42.3 |
| COMPETITIVE_DISAGREEMENT_AND_ARBITRATION | 1 | 0.00000 | 3.9517 | 34.7 | 12.9 | 34.1 | 47.0 | 53.0 | 0.0 | 49.1 |

## Full table

| regime | gate | p | E_pi[phi_s] | E_pi[Phi] | TM strict % | TM lenient % | a_W % | a_S1 % | a_S2 % | a_C % | a_AI % | a_H % | FULL % | no complex % | dominant decomposition |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HOMOGENEOUS_DUOPOLY | LITERACY | 0 | 0.00000 | 5.2877 | 9.5 | 9.5 | 27.3 | 33.6 | 11.9 | 27.3 | 45.5 | 54.5 | 0.0 | 9.5 | WS1C 90.5; none 9.5 |
| HOMOGENEOUS_DUOPOLY | LITERACY | 0.25 | 0.04709 | 5.8989 | 12.0 | 12.0 | 26.6 | 31.3 | 15.5 | 26.6 | 46.8 | 53.2 | 0.0 | 12.0 | WS1C 88.0; none 12.0 |
| HOMOGENEOUS_DUOPOLY | LITERACY | 0.5 | 0.10191 | 6.6669 | 50.5 | 50.5 | 26.0 | 29.1 | 18.9 | 26.0 | 47.9 | 52.1 | 0.0 | 14.1 | WS1C 85.9; none 14.1 |
| HOMOGENEOUS_DUOPOLY | LITERACY | 1 | 0.20903 | 7.6884 | 2.5 | 29.4 | 25.0 | 25.0 | 25.0 | 25.0 | 50.0 | 50.0 | 70.6 | 29.4 | WS1S2C 70.6; none 29.4 |
| HOMOGENEOUS_DUOPOLY | AND | 0 | 0.00000 | 4.4801 | 16.4 | 34.5 | 27.5 | 34.2 | 10.8 | 27.5 | 45.1 | 54.9 | 0.0 | 83.6 | none 83.6; WS1C 6.9; S1C 4.8; WS1 4.8 |
| HOMOGENEOUS_DUOPOLY | AND | 0.25 | 0.00373 | 4.7075 | 10.7 | 26.4 | 26.6 | 32.0 | 14.7 | 26.6 | 46.7 | 53.3 | 0.0 | 84.0 | none 84.0; WS1 5.6; S1C 5.6; WS1C 4.8 |
| HOMOGENEOUS_DUOPOLY | AND | 0.5 | 0.00599 | 5.1039 | 14.6 | 28.4 | 25.9 | 29.8 | 18.4 | 25.9 | 48.2 | 51.8 | 0.0 | 84.0 | none 84.0; WS1 6.2; S1C 6.2; WS1C 3.6 |
| HOMOGENEOUS_DUOPOLY | AND | 1 | 0.00600 | 5.1864 | 11.5 | 23.0 | 24.6 | 25.4 | 25.4 | 24.6 | 50.8 | 49.2 | 2.0 | 83.2 | none 83.2; WS1S2 6.0; S1S2C 6.0; WS1S2C 2.0 |
| HOMOGENEOUS_DUOPOLY | OR | 0 | 0.00000 | 4.5083 | 16.4 | 34.5 | 27.5 | 34.2 | 10.8 | 27.5 | 45.1 | 54.9 | 0.0 | 83.6 | none 83.6; WS1C 6.9; S1C 4.8; WS1 4.8 |
| HOMOGENEOUS_DUOPOLY | OR | 0.25 | 0.00373 | 4.9346 | 10.7 | 26.4 | 26.6 | 32.0 | 14.7 | 26.6 | 46.7 | 53.3 | 0.0 | 84.0 | none 84.0; S1C 5.6; WS1 5.6; WS1C 4.8 |
| HOMOGENEOUS_DUOPOLY | OR | 0.5 | 0.00599 | 5.0691 | 14.6 | 28.4 | 25.9 | 29.8 | 18.4 | 25.9 | 48.2 | 51.8 | 0.0 | 84.0 | none 84.0; WS1 6.2; S1C 6.2; WS1C 3.6 |
| HOMOGENEOUS_DUOPOLY | OR | 1 | 0.00600 | 5.1864 | 11.5 | 23.0 | 24.6 | 25.4 | 25.4 | 24.6 | 50.8 | 49.2 | 2.0 | 83.2 | none 83.2; S1S2C 6.0; WS1S2 6.0; WS1S2C 2.0 |
| HOMOGENEOUS_DUOPOLY | XOR | 0 | 0.00000 | 2.9771 | 90.5 | 90.5 | 25.0 | 37.3 | 12.7 | 25.0 | 50.0 | 50.0 | 0.0 | 9.5 | WS1C 90.5; none 9.5 |
| HOMOGENEOUS_DUOPOLY | XOR | 0.25 | 0.03901 | 3.7468 | 80.4 | 80.4 | 24.3 | 34.4 | 16.9 | 24.3 | 51.3 | 48.7 | 0.0 | 11.2 | WS1C 88.8; none 11.2 |
| HOMOGENEOUS_DUOPOLY | XOR | 0.5 | 0.08615 | 4.4374 | 79.3 | 79.3 | 23.8 | 31.8 | 20.6 | 23.8 | 52.4 | 47.6 | 0.0 | 12.4 | WS1C 87.6; none 12.4 |
| HOMOGENEOUS_DUOPOLY | XOR | 1 | 0.23213 | 5.4834 | 8.2 | 8.2 | 22.7 | 27.3 | 27.3 | 22.7 | 54.5 | 45.5 | 78.4 | 13.3 | WS1S2C 78.4; none 13.3; WS2C 4.1; WS1C 4.1 |
| HOMOGENEOUS_DUOPOLY | MAJ | 0 | 0.00000 | 31.3643 | 1.0 | 1.0 | 24.3 | 34.6 | 16.7 | 24.3 | 51.4 | 48.6 | 0.0 | 65.5 | none 65.5; WS1C 25.0; S1 + S2 8.5; S2 + WS1 0.5 |
| HOMOGENEOUS_DUOPOLY | MAJ | 0.25 | 0.01571 | 40.1083 | 1.4 | 1.4 | 23.6 | 32.3 | 20.4 | 23.6 | 52.7 | 47.3 | 0.0 | 67.4 | none 67.4; WS1C 21.2; S1 + S2 10.0; S1C + S2 0.7 |
| HOMOGENEOUS_DUOPOLY | MAJ | 0.5 | 0.03051 | 43.3938 | 1.8 | 1.8 | 23.1 | 30.5 | 23.3 | 23.1 | 53.8 | 46.2 | 0.0 | 68.2 | none 68.2; WS1C 18.9; S1 + S2 11.0; S1C + S2 0.9 |
| HOMOGENEOUS_DUOPOLY | MAJ | 1 | 0.03905 | 58.0067 | 2.2 | 2.2 | 22.5 | 27.5 | 27.5 | 22.5 | 55.1 | 44.9 | 13.2 | 63.7 | none 63.7; WS1S2C 13.2; S1 + S2 11.8; WS1C 4.5 |
| FACTIONAL_AI_ALIGNMENT | LITERACY | 0 | 0.00000 | 5.2877 | 9.5 | 9.5 | 27.3 | 33.6 | 11.9 | 27.3 | 45.5 | 54.5 | 0.0 | 9.5 | WS1C 90.5; none 9.5 |
| FACTIONAL_AI_ALIGNMENT | LITERACY | 0.25 | 0.04907 | 6.1093 | 98.2 | 98.2 | 26.7 | 31.6 | 15.6 | 26.2 | 47.2 | 52.8 | 0.0 | 0.0 | WS1C 74.8; S1C 12.7; S2C + WS1 10.6; WS1 1.8 |
| FACTIONAL_AI_ALIGNMENT | LITERACY | 0.5 | 0.11362 | 6.4635 | 100.0 | 100.0 | 26.1 | 29.6 | 19.0 | 25.4 | 48.5 | 51.5 | 0.0 | 0.0 | WS1C 70.6; S2C + WS1 16.0; S1C 13.4 |
| FACTIONAL_AI_ALIGNMENT | LITERACY | 1 | 0.17650 | 3.0872 | 94.9 | 94.9 | 26.7 | 23.3 | 23.3 | 26.7 | 46.6 | 53.4 | 59.6 | 0.0 | WS1S2C 59.6; S2C + WS1 40.4 |
| FACTIONAL_AI_ALIGNMENT | AND | 0 | 0.00000 | 4.4801 | 16.4 | 34.5 | 27.5 | 34.2 | 10.8 | 27.5 | 45.1 | 54.9 | 0.0 | 83.6 | none 83.6; WS1C 6.9; S1C 4.8; WS1 4.8 |
| FACTIONAL_AI_ALIGNMENT | AND | 0.25 | 0.00367 | 4.6379 | 30.1 | 30.1 | 26.6 | 32.5 | 14.7 | 26.2 | 47.2 | 52.8 | 0.0 | 68.6 | none 68.6; S2C + WS1 14.4; S1C 7.6; WS1 5.7 |
| FACTIONAL_AI_ALIGNMENT | AND | 0.5 | 0.00504 | 4.7803 | 27.9 | 27.9 | 25.7 | 30.6 | 18.5 | 25.2 | 49.0 | 50.9 | 2.0 | 71.8 | none 71.8; S1S2C 17.5; WS1 6.7; WS1S2C 2.0 |
| FACTIONAL_AI_ALIGNMENT | AND | 1 | 0.00034 | 3.5474 | 19.5 | 19.5 | 26.7 | 23.3 | 23.3 | 26.7 | 46.5 | 53.5 | 0.2 | 78.1 | none 78.1; S2C 8.6; WS1 8.6; S2C + WS1 4.5 |
| FACTIONAL_AI_ALIGNMENT | OR | 0 | 0.00000 | 4.5083 | 16.4 | 34.5 | 27.5 | 34.2 | 10.8 | 27.5 | 45.1 | 54.9 | 0.0 | 83.6 | none 83.6; WS1C 6.9; S1C 4.8; WS1 4.8 |
| FACTIONAL_AI_ALIGNMENT | OR | 0.25 | 0.00367 | 4.7459 | 30.1 | 30.1 | 26.6 | 32.5 | 14.7 | 26.2 | 47.2 | 52.8 | 0.0 | 68.6 | none 68.6; S2C + WS1 14.4; S1C 7.6; WS1 5.7 |
| FACTIONAL_AI_ALIGNMENT | OR | 0.5 | 0.00504 | 4.7837 | 27.9 | 27.9 | 25.7 | 30.6 | 18.5 | 25.2 | 49.0 | 50.9 | 2.0 | 71.8 | none 71.8; S1S2C 17.5; WS1 6.7; WS1S2C 2.0 |
| FACTIONAL_AI_ALIGNMENT | OR | 1 | 0.00034 | 3.5144 | 19.5 | 19.5 | 26.7 | 23.3 | 23.3 | 26.7 | 46.5 | 53.5 | 0.2 | 78.1 | none 78.1; WS1 8.6; S2C 8.6; S2C + WS1 4.5 |
| FACTIONAL_AI_ALIGNMENT | XOR | 0 | 0.00000 | 2.9771 | 90.5 | 90.5 | 25.0 | 37.3 | 12.7 | 25.0 | 50.0 | 50.0 | 0.0 | 9.5 | WS1C 90.5; none 9.5 |
| FACTIONAL_AI_ALIGNMENT | XOR | 0.25 | 0.04081 | 2.8470 | 80.2 | 80.2 | 24.3 | 34.8 | 17.0 | 24.0 | 51.7 | 48.2 | 0.0 | 11.4 | WS1C 88.6; none 11.4 |
| FACTIONAL_AI_ALIGNMENT | XOR | 0.5 | 0.09794 | 3.7925 | 69.5 | 69.5 | 23.6 | 32.4 | 20.8 | 23.2 | 53.1 | 46.9 | 0.0 | 13.3 | WS1C 86.7; none 13.3 |
| FACTIONAL_AI_ALIGNMENT | XOR | 1 | 0.26788 | 1.5973 | 0.0 | 0.0 | 24.8 | 25.2 | 25.2 | 24.8 | 50.4 | 49.6 | 90.5 | 9.5 | WS1S2C 90.5; none 9.5 |
| FACTIONAL_AI_ALIGNMENT | MAJ | 0 | 0.00000 | 31.3643 | 1.0 | 1.0 | 24.3 | 34.6 | 16.7 | 24.3 | 51.4 | 48.6 | 0.0 | 65.5 | none 65.5; WS1C 25.0; S1 + S2 8.5; S2 + WS1 0.5 |
| FACTIONAL_AI_ALIGNMENT | MAJ | 0.25 | 0.01586 | 38.8761 | 17.8 | 17.8 | 23.0 | 32.8 | 20.4 | 23.8 | 53.2 | 46.8 | 0.0 | 67.8 | none 67.8; WS1C 16.4; S1 + S2 10.2; S1C 4.2 |
| FACTIONAL_AI_ALIGNMENT | MAJ | 0.5 | 0.02923 | 42.3333 | 23.5 | 23.5 | 21.8 | 31.2 | 23.5 | 23.5 | 54.8 | 45.2 | 12.2 | 64.6 | none 64.6; WS1S2C 12.2; S1 + S2 11.8; S2C 5.0 |
| FACTIONAL_AI_ALIGNMENT | MAJ | 1 | 0.00720 | 15.5330 | 19.2 | 19.2 | 23.2 | 26.9 | 26.9 | 23.2 | 53.7 | 46.3 | 4.0 | 65.6 | none 65.6; S1 + S2 15.2; S2C + WS1 7.2; S2C 4.0 |
| COMPETITIVE_DISAGREEMENT_AND_ARBITRATION | LITERACY | 0 | 0.00000 | 5.2877 | 9.5 | 9.5 | 27.3 | 33.6 | 11.9 | 27.3 | 45.5 | 54.5 | 0.0 | 9.5 | WS1C 90.5; none 9.5 |
| COMPETITIVE_DISAGREEMENT_AND_ARBITRATION | LITERACY | 0.25 | 0.00000 | 4.0322 | 48.3 | 48.3 | 26.7 | 29.8 | 16.8 | 26.7 | 46.6 | 53.4 | 0.0 | 32.9 | WS1C 67.1; none 32.9 |
| COMPETITIVE_DISAGREEMENT_AND_ARBITRATION | LITERACY | 0.5 | 0.00000 | 2.1945 | 39.6 | 39.6 | 26.2 | 23.8 | 23.8 | 26.2 | 47.7 | 52.3 | 0.0 | 39.6 | WS1C 60.4; none 39.6 |
| COMPETITIVE_DISAGREEMENT_AND_ARBITRATION | LITERACY | 1 | 0.00000 | 4.0781 | 9.5 | 9.5 | 27.3 | 11.9 | 33.6 | 27.3 | 45.5 | 54.5 | 0.0 | 9.5 | WS2C 90.5; none 9.5 |
| COMPETITIVE_DISAGREEMENT_AND_ARBITRATION | AND | 0 | 0.00000 | 4.4801 | 16.4 | 34.5 | 27.5 | 34.2 | 10.8 | 27.5 | 45.1 | 54.9 | 0.0 | 83.6 | none 83.6; WS1C 6.9; S1C 4.8; WS1 4.8 |
| COMPETITIVE_DISAGREEMENT_AND_ARBITRATION | AND | 0.25 | 0.00000 | 3.1746 | 31.5 | 45.3 | 27.0 | 30.4 | 15.6 | 27.0 | 46.0 | 54.0 | 0.0 | 57.9 | none 57.9; S1C 18.5; WS1 18.5; WS1C 4.2 |
| COMPETITIVE_DISAGREEMENT_AND_ARBITRATION | AND | 0.5 | 0.00000 | 1.5297 | 48.7 | 66.5 | 26.9 | 23.2 | 23.2 | 26.9 | 46.3 | 53.7 | 0.0 | 44.7 | none 44.7; WS1 23.1; S1C 23.1; WS1C 7.9 |
| COMPETITIVE_DISAGREEMENT_AND_ARBITRATION | AND | 1 | 0.00000 | 3.8745 | 32.1 | 56.9 | 27.7 | 12.4 | 32.2 | 27.7 | 44.6 | 55.3 | 0.0 | 67.9 | none 67.9; WS2C 22.6; S2C 4.8; WS2 4.8 |
| COMPETITIVE_DISAGREEMENT_AND_ARBITRATION | OR | 0 | 0.00000 | 4.5083 | 16.4 | 34.5 | 27.5 | 34.2 | 10.8 | 27.5 | 45.1 | 54.9 | 0.0 | 83.6 | none 83.6; WS1C 6.9; WS1 4.8; S1C 4.8 |
| COMPETITIVE_DISAGREEMENT_AND_ARBITRATION | OR | 0.25 | 0.00000 | 2.9097 | 31.5 | 45.3 | 27.0 | 30.4 | 15.6 | 27.0 | 46.0 | 54.0 | 0.0 | 57.9 | none 57.9; WS1 18.5; S1C 18.5; WS1C 4.2 |
| COMPETITIVE_DISAGREEMENT_AND_ARBITRATION | OR | 0.5 | 0.00000 | 1.5796 | 47.4 | 65.2 | 26.9 | 23.2 | 23.2 | 26.9 | 46.3 | 53.7 | 0.0 | 44.7 | none 44.7; S1C 23.1; WS1 23.1; WS1C 7.9 |
| COMPETITIVE_DISAGREEMENT_AND_ARBITRATION | OR | 1 | 0.00000 | 3.8689 | 32.1 | 56.9 | 27.7 | 12.4 | 32.2 | 27.7 | 44.6 | 55.3 | 0.0 | 67.9 | none 67.9; WS2C 22.6; WS2 4.8; S2C 4.8 |
| COMPETITIVE_DISAGREEMENT_AND_ARBITRATION | XOR | 0 | 0.00000 | 2.9771 | 90.5 | 90.5 | 25.0 | 37.3 | 12.7 | 25.0 | 50.0 | 50.0 | 0.0 | 9.5 | WS1C 90.5; none 9.5 |
| COMPETITIVE_DISAGREEMENT_AND_ARBITRATION | XOR | 0.25 | 0.00000 | 1.9175 | 6.0 | 6.0 | 25.1 | 32.1 | 17.8 | 25.1 | 49.9 | 50.1 | 0.0 | 37.0 | WS1C 63.0; none 37.0 |
| COMPETITIVE_DISAGREEMENT_AND_ARBITRATION | XOR | 0.5 | 0.00000 | 0.8197 | 53.8 | 53.8 | 24.9 | 25.1 | 25.1 | 24.9 | 50.1 | 49.9 | 0.0 | 46.2 | none 46.2; WS1C 26.9; WS2C 26.9 |
| COMPETITIVE_DISAGREEMENT_AND_ARBITRATION | XOR | 1 | 0.00000 | 2.5968 | 90.5 | 90.5 | 25.0 | 12.7 | 37.3 | 25.0 | 50.0 | 50.0 | 0.0 | 9.5 | WS2C 90.5; none 9.5 |
| COMPETITIVE_DISAGREEMENT_AND_ARBITRATION | MAJ | 0 | 0.00000 | 14.1461 | 1.5 | 1.5 | 24.9 | 36.1 | 14.2 | 24.9 | 50.3 | 49.7 | 0.0 | 65.5 | none 65.5; WS1C 25.0; S1 + S2 8.0; S2 + WS1 0.8 |
| COMPETITIVE_DISAGREEMENT_AND_ARBITRATION | MAJ | 0.25 | 0.00000 | 11.3218 | 10.0 | 48.4 | 23.1 | 32.9 | 20.9 | 23.1 | 53.8 | 46.2 | 0.0 | 51.3 | none 51.3; S1 + S2 21.7; WS1C 17.0; S2 + WS1 5.0 |
| COMPETITIVE_DISAGREEMENT_AND_ARBITRATION | MAJ | 0.5 | 0.00000 | 4.2260 | 55.6 | 84.2 | 22.6 | 27.8 | 27.0 | 22.6 | 54.9 | 45.1 | 0.0 | 36.4 | none 36.4; WS1C 25.5; S1 + S2C 12.3; S1 + WS2 12.3 |
| COMPETITIVE_DISAGREEMENT_AND_ARBITRATION | MAJ | 1 | 0.00000 | 5.3401 | 9.5 | 56.9 | 25.0 | 14.8 | 35.2 | 25.0 | 50.0 | 50.0 | 0.0 | 90.5 | none 90.5; S1 + S2C 4.8; S1 + WS2 4.8 |

## Figure
results/fig108_dual_ai_competition_and_model_switching.png: 3 x 5 panels (rows = regimes), columns E_pi[phi_s], a_AI/a_H, a_S1/a_S2, full complex mass, and stacked complex decompositions.
