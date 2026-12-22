# Findings: Human Training and Algorithmic-Literacy Skill Decay (Wave 168, IIT 4.0 2026)

- PyPhi commit: `929093f0d152741ae2c10ad6af809eaf34753a51` (wmayner/pyphi main); formalism IIT_4_0_2026; eps_S = 0.05.
- 90 systems, 4 worker processes; 0 issues, 0 warnings, 0 non-finite values; max stationary residual 1.1e-15.
- At s = 0, DESKILLING_ASYMMETRIC_NOISE and EXPERT_NOVICE_SKILL_GAP are the same system for every gate.

## Q1. DESKILLING_ASYMMETRIC_NOISE: does degrading peer fidelity alone hand causal share and complex control to S?
**Causal share: yes, partly. Complex control: only for some gates.**
- Mean a_S rises steadily: 34.6% (s = 0) -> 36.0% -> 37.7% -> 39.5% -> 41.7% -> 44.1% (s = 1). Mean a_H falls 65.4% -> 55.9%. Every gate follows this: LITERACY 33.3% -> 42.0%, AND/OR 31.9% -> 41.5%, XOR 36.5% -> 46.1%, MAJ 39.1% -> 49.5%.
- Complexes depend on the gate:
  - LITERACY: {W, S, C} stays the leading complex (63.7% at s = 0, 60.3% at s = 1); {W, C} falls from 12.1% to 0% at s = 0.8 and 1.
  - XOR: {W, C} leads at s = 0 to 0.4 (45.3%, 52.6%, 57.1%), then {W, S, C} takes over at s = 0.6 (50.9%) and holds about 60% at s = 0.8 and 1.
  - AND/OR: {W, C} becomes dominant from s = 0.2 (89.7%) through s = 0.6 (88.7%), then drops to 57.0% at s = 1 while {W, S} and {S, C} rise to 19.7% each.
  - MAJ: {W, C} rises to 100% at s = 0.2 and 0.4, then falls to 46.1% at s = 1, with {W, S} and {S, C} at 19.6% each.
- TRUE_MACRO strict rises sharply with deskilling: mean 21.4% at s = 0 to 92.7% at s = 0.4, then 80.5% at s = 1. So the macro description separates {W, C} from S more often even as S gains causal share.
- So peer degradation alone shifts causal share toward S while the org chart stays 50/50, but it does not uniformly give S control of the main complex.

## Q2. EXPERT_NOVICE_SKILL_GAP: does the novice drag the expert into co-option, or create an asymmetric {W, S} complex excluding C?
**Both happen, depending on the gate. The expert W loses share in every gate; the novice C gains share.**
- Mean a_W: 32.7% (s = 0) -> 24.8% (s = 1). Mean a_C: 32.7% -> 34.4%. Mean a_S: 34.6% -> 40.8%. Mean a_H: 65.4% -> 59.2%.
- LITERACY at s = 1: {W, S, C} 58.2%, {W, S} 34.0%, {S, C} 7.9%. The expert-AI complex {W, S} excludes the novice.
- XOR at s = 1: {W, S, C} 49.7%, {W, S} 38.7%, {S, C} 11.5%. Same pattern.
- AND/OR at s = 1: no complex 74.7%; {W, S} 12.9%, {S, C} 9.8%.
- MAJ at s = 1: no complex 76.1%; {S} singleton 16.0%; {W, S} 8.0%.
- At s = 1 the novice C no longer reads W (peer weight 0), so the minimal cm drops the W -> C edge.
- So the gap creates an asymmetric {W, S} complex only for LITERACY and XOR; for AND, OR and MAJ it mostly dissolves complexes.

## Q3. MANUAL_DRILL_RECOVERY: which drill intensity restores {W, C} and a_H > 0.65?
- First s on the grid where a_H > 0.65, by gate: LITERACY 0.6 (66.0%), AND 0.6 (67.0%), OR 0.6 (67.0%), XOR 0.8 (66.5%), MAJ 1.0 (67.8%).
- Mean a_H over gates: 55.3% (s = 0), 57.7%, 60.8%, 64.3% (s = 0.6), 69.0% (s = 0.8), 74.3% (s = 1). The mean first passes 0.65 at s = 0.8.
- Complex boundary from {W, S, C} back to {W, C}: LITERACY is led by {W, S, C} through s = 0.6 (49.1%) and by {W, C} at s = 0.8 (100%) and s = 1 (100%). XOR is led by {W, S, C} through s = 0.4 (55.5%) and by {W, C} from s = 0.6 (55.1%), 74.4% at s = 0.8. AND/OR and MAJ are led by {W, C} already at s = 0.
- Mean {W, C} complex mass: 38.0% (s = 0) -> 64.3% (s = 0.4) -> 91.5% (s = 0.8) -> 90.2% (s = 1). Mean a_S falls 44.7% -> 25.7%.
- So drills restore a_H > 0.65 for the mean at s = 0.8, and the {W, S, C} -> {W, C} switch happens at s = 0.6 for XOR and s = 0.8 for LITERACY.

## Q4. PyPhi 2.0 audit
- 0 exceptions, 0 warnings, 0 NaNs across all 90 systems; stationary residuals all < 1e-12.
- cm = ones vs minimal cm was checked on all 90 systems: no differences in phi_s or Phi. No new bug; no new reproducer.

## Means over 5 gates

| regime | s | phi_s | Phi | TM strict % | a_W % | a_S % | a_C % | a_H % | WC complex % | WSC complex % | WS complex % | SC complex % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DESKILLING_ASYMMETRIC_NOISE | 0 | 0.11828 | 9.5530 | 21.4 | 32.7 | 34.6 | 32.7 | 65.4 | 28.1 | 63.9 | 4.0 | 4.0 |
| DESKILLING_ASYMMETRIC_NOISE | 0.2 | 0.11640 | 7.7605 | 42.8 | 32.0 | 36.0 | 32.0 | 64.0 | 69.4 | 19.3 | 5.6 | 5.6 |
| DESKILLING_ASYMMETRIC_NOISE | 0.4 | 0.10782 | 6.6089 | 92.7 | 31.2 | 37.7 | 31.2 | 62.3 | 70.7 | 16.7 | 6.3 | 6.3 |
| DESKILLING_ASYMMETRIC_NOISE | 0.6 | 0.10202 | 5.6291 | 90.2 | 30.2 | 39.5 | 30.2 | 60.5 | 64.2 | 22.3 | 6.7 | 6.7 |
| DESKILLING_ASYMMETRIC_NOISE | 0.8 | 0.09237 | 4.6200 | 83.0 | 29.2 | 41.7 | 29.2 | 58.3 | 45.3 | 28.4 | 13.1 | 13.1 |
| DESKILLING_ASYMMETRIC_NOISE | 1 | 0.09238 | 4.3026 | 80.5 | 27.9 | 44.1 | 27.9 | 55.9 | 36.7 | 28.5 | 17.4 | 17.4 |
| EXPERT_NOVICE_SKILL_GAP | 0 | 0.11828 | 9.5530 | 21.4 | 32.7 | 34.6 | 32.7 | 65.4 | 28.1 | 63.9 | 4.0 | 4.0 |
| EXPERT_NOVICE_SKILL_GAP | 0.2 | 0.10058 | 7.5879 | 79.6 | 30.9 | 36.4 | 32.8 | 63.6 | 55.4 | 23.0 | 10.2 | 11.4 |
| EXPERT_NOVICE_SKILL_GAP | 0.4 | 0.08493 | 6.0983 | 82.3 | 29.1 | 37.9 | 32.9 | 62.1 | 37.1 | 35.9 | 9.6 | 15.4 |
| EXPERT_NOVICE_SKILL_GAP | 0.6 | 0.06686 | 5.1787 | 82.8 | 27.5 | 39.2 | 33.3 | 60.8 | 6.7 | 60.4 | 10.8 | 18.0 |
| EXPERT_NOVICE_SKILL_GAP | 0.8 | 0.05467 | 4.6871 | 90.1 | 26.0 | 40.2 | 33.8 | 59.8 | 2.1 | 61.9 | 14.3 | 17.6 |
| EXPERT_NOVICE_SKILL_GAP | 1 | 0.04817 | 4.8794 | 50.1 | 24.8 | 40.8 | 34.4 | 59.2 | 0.0 | 22.6 | 21.3 | 7.8 |
| MANUAL_DRILL_RECOVERY | 0 | 0.11284 | 5.0073 | 66.0 | 27.6 | 44.7 | 27.6 | 55.3 | 38.0 | 38.9 | 9.6 | 9.6 |
| MANUAL_DRILL_RECOVERY | 0.2 | 0.11374 | 5.5147 | 70.9 | 28.9 | 42.3 | 28.9 | 57.7 | 43.0 | 35.1 | 9.5 | 9.5 |
| MANUAL_DRILL_RECOVERY | 0.4 | 0.10802 | 6.4251 | 91.5 | 30.4 | 39.2 | 30.4 | 60.8 | 64.3 | 24.0 | 5.9 | 5.9 |
| MANUAL_DRILL_RECOVERY | 0.6 | 0.11170 | 6.7384 | 60.0 | 32.2 | 35.7 | 32.2 | 64.3 | 69.5 | 17.4 | 6.5 | 6.5 |
| MANUAL_DRILL_RECOVERY | 0.8 | 0.10535 | 6.7169 | 47.8 | 34.5 | 31.0 | 34.5 | 69.0 | 91.5 | 8.5 | 0.0 | 0.0 |
| MANUAL_DRILL_RECOVERY | 1 | 0.07825 | 6.4150 | 73.7 | 37.2 | 25.7 | 37.2 | 74.3 | 90.2 | 9.8 | 0.0 | 0.0 |

## Full table

| regime | gate | s | P(W=C) | E_pi[phi_s] | E_pi[Phi] | TM strict % | TM lenient % | a_W % | a_S % | a_C % | a_H % | WC complex % | WSC complex % | WS complex % | SC complex % | no complex % | leading decomposition |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DESKILLING_ASYMMETRIC_NOISE | LITERACY | 0 | 0.758 | 0.14140 | 7.7904 | 0.0 | 0.0 | 33.3 | 33.3 | 33.3 | 66.7 | 12.1 | 63.7 | 12.1 | 12.1 | 0.0 | WSC 63.7; SC 12.1; WS 12.1; WC 12.1 |
| DESKILLING_ASYMMETRIC_NOISE | LITERACY | 0.2 | 0.692 | 0.18679 | 6.0664 | 46.0 | 46.0 | 32.8 | 34.5 | 32.8 | 65.5 | 15.2 | 54.0 | 15.4 | 15.4 | 0.0 | WSC 54.0; WS 15.4; SC 15.4; WC 15.2 |
| DESKILLING_ASYMMETRIC_NOISE | LITERACY | 0.4 | 0.651 | 0.15427 | 4.7393 | 100.0 | 100.0 | 32.0 | 35.9 | 32.0 | 64.1 | 18.3 | 46.8 | 17.4 | 17.4 | 0.0 | WSC 46.8; WC 18.3; SC 17.4; WS 17.4 |
| DESKILLING_ASYMMETRIC_NOISE | LITERACY | 0.6 | 0.626 | 0.12604 | 4.5975 | 100.0 | 100.0 | 31.2 | 37.7 | 31.2 | 62.3 | 21.3 | 41.2 | 18.7 | 18.7 | 0.0 | WSC 41.2; WC 21.3; SC 18.7; WS 18.7 |
| DESKILLING_ASYMMETRIC_NOISE | LITERACY | 0.8 | 0.610 | 0.10805 | 4.1095 | 100.0 | 100.0 | 30.1 | 39.7 | 30.1 | 60.3 | 0.0 | 61.0 | 19.5 | 19.5 | 0.0 | WSC 61.0; SC 19.5; WS 19.5 |
| DESKILLING_ASYMMETRIC_NOISE | LITERACY | 1 | 0.603 | 0.09892 | 3.6797 | 100.0 | 100.0 | 29.0 | 42.0 | 29.0 | 58.0 | 0.0 | 60.3 | 19.9 | 19.9 | 0.0 | WSC 60.3; SC 19.9; WS 19.9 |
| DESKILLING_ASYMMETRIC_NOISE | AND | 0 | 0.789 | 0.11991 | 5.7328 | 21.1 | 21.1 | 34.0 | 31.9 | 34.0 | 68.1 | 28.6 | 71.4 | 0.0 | 0.0 | 0.0 | WSC 71.4; WC 28.6 |
| DESKILLING_ASYMMETRIC_NOISE | AND | 0.2 | 0.720 | 0.09596 | 4.7823 | 32.4 | 32.4 | 33.3 | 33.4 | 33.3 | 66.6 | 89.7 | 5.8 | 2.2 | 2.2 | 0.0 | WC 89.7; WSC 5.8; SC 2.2; WS 2.2 |
| DESKILLING_ASYMMETRIC_NOISE | AND | 0.4 | 0.673 | 0.07779 | 4.0752 | 94.8 | 94.8 | 32.4 | 35.1 | 32.4 | 64.9 | 89.1 | 5.2 | 2.8 | 2.8 | 0.0 | WC 89.1; WSC 5.2; SC 2.8; WS 2.8 |
| DESKILLING_ASYMMETRIC_NOISE | AND | 0.6 | 0.641 | 0.05918 | 3.5073 | 95.3 | 95.3 | 31.6 | 36.9 | 31.6 | 63.1 | 88.7 | 4.7 | 3.3 | 3.3 | 0.0 | WC 88.7; WSC 4.7; SC 3.3; WS 3.3 |
| DESKILLING_ASYMMETRIC_NOISE | AND | 0.8 | 0.620 | 0.03681 | 2.9390 | 88.6 | 88.6 | 30.5 | 39.0 | 30.5 | 61.0 | 57.9 | 4.1 | 19.0 | 19.0 | 0.0 | WC 57.9; SC 19.0; WS 19.0; WSC 4.1 |
| DESKILLING_ASYMMETRIC_NOISE | AND | 1 | 0.606 | 0.02164 | 2.6198 | 88.7 | 88.7 | 29.3 | 41.5 | 29.3 | 58.5 | 57.0 | 3.6 | 19.7 | 19.7 | 0.0 | WC 57.0; SC 19.7; WS 19.7; WSC 3.6 |
| DESKILLING_ASYMMETRIC_NOISE | OR | 0 | 0.789 | 0.11991 | 5.6505 | 21.1 | 21.1 | 34.0 | 31.9 | 34.0 | 68.1 | 28.6 | 71.4 | 0.0 | 0.0 | 0.0 | WSC 71.4; WC 28.6 |
| DESKILLING_ASYMMETRIC_NOISE | OR | 0.2 | 0.720 | 0.09596 | 4.5512 | 32.4 | 32.4 | 33.3 | 33.4 | 33.3 | 66.6 | 89.7 | 5.8 | 2.2 | 2.2 | 0.0 | WC 89.7; WSC 5.8; WS 2.2; SC 2.2 |
| DESKILLING_ASYMMETRIC_NOISE | OR | 0.4 | 0.673 | 0.07779 | 3.7962 | 94.8 | 94.8 | 32.4 | 35.1 | 32.4 | 64.9 | 89.1 | 5.2 | 2.8 | 2.8 | 0.0 | WC 89.1; WSC 5.2; WS 2.8; SC 2.8 |
| DESKILLING_ASYMMETRIC_NOISE | OR | 0.6 | 0.641 | 0.05918 | 3.2173 | 95.3 | 95.3 | 31.6 | 36.9 | 31.6 | 63.1 | 88.7 | 4.7 | 3.3 | 3.3 | 0.0 | WC 88.7; WSC 4.7; WS 3.3; SC 3.3 |
| DESKILLING_ASYMMETRIC_NOISE | OR | 0.8 | 0.620 | 0.03681 | 2.7113 | 88.6 | 88.6 | 30.5 | 39.0 | 30.5 | 61.0 | 57.9 | 4.1 | 19.0 | 19.0 | 0.0 | WC 57.9; WS 19.0; SC 19.0; WSC 4.1 |
| DESKILLING_ASYMMETRIC_NOISE | OR | 1 | 0.606 | 0.02164 | 2.3855 | 88.7 | 88.7 | 29.3 | 41.5 | 29.3 | 58.5 | 57.0 | 3.6 | 19.7 | 19.7 | 0.0 | WC 57.0; SC 19.7; WS 19.7; WSC 3.6 |
| DESKILLING_ASYMMETRIC_NOISE | XOR | 0 | 0.691 | 0.08721 | 8.2036 | 38.8 | 38.8 | 31.7 | 36.5 | 31.7 | 63.4 | 45.3 | 39.3 | 7.7 | 7.7 | 0.0 | WC 45.3; WSC 39.3; WS 7.7; SC 7.7 |
| DESKILLING_ASYMMETRIC_NOISE | XOR | 0.2 | 0.647 | 0.11102 | 6.0137 | 69.2 | 69.2 | 31.1 | 37.9 | 31.1 | 62.1 | 52.6 | 30.8 | 8.3 | 8.3 | 0.0 | WC 52.6; WSC 30.8; SC 8.3; WS 8.3 |
| DESKILLING_ASYMMETRIC_NOISE | XOR | 0.4 | 0.624 | 0.15701 | 4.1933 | 73.9 | 73.9 | 30.3 | 39.4 | 30.3 | 60.6 | 57.1 | 26.1 | 8.4 | 8.4 | 0.0 | WC 57.1; WSC 26.1; SC 8.4; WS 8.4 |
| DESKILLING_ASYMMETRIC_NOISE | XOR | 0.6 | 0.612 | 0.20354 | 3.1837 | 60.1 | 60.1 | 29.4 | 41.3 | 29.4 | 58.7 | 32.4 | 50.9 | 8.3 | 8.3 | 0.0 | WSC 50.9; WC 32.4; SC 8.3; WS 8.3 |
| DESKILLING_ASYMMETRIC_NOISE | XOR | 0.8 | 0.605 | 0.21775 | 2.5268 | 50.0 | 50.0 | 28.3 | 43.5 | 28.3 | 56.5 | 23.0 | 60.5 | 8.2 | 8.2 | 0.0 | WSC 60.5; WC 23.0; SC 8.2; WS 8.2 |
| DESKILLING_ASYMMETRIC_NOISE | XOR | 1 | 0.602 | 0.24553 | 1.8794 | 39.8 | 39.8 | 27.0 | 46.1 | 27.0 | 53.9 | 23.5 | 60.2 | 8.2 | 8.2 | 0.0 | WSC 60.2; WC 23.5; SC 8.2; WS 8.2 |
| DESKILLING_ASYMMETRIC_NOISE | MAJ | 0 | 0.800 | 0.12297 | 20.3878 | 26.0 | 26.0 | 30.4 | 39.1 | 30.4 | 60.9 | 26.0 | 74.0 | 0.0 | 0.0 | 0.0 | WSC 74.0; S + WC 20.0; WC 6.0 |
| DESKILLING_ASYMMETRIC_NOISE | MAJ | 0.2 | 0.732 | 0.09226 | 17.3891 | 33.8 | 33.8 | 29.6 | 40.9 | 29.6 | 59.1 | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | WC 73.2; S + WC 26.8 |
| DESKILLING_ASYMMETRIC_NOISE | MAJ | 0.4 | 0.684 | 0.07224 | 16.2406 | 100.0 | 100.0 | 28.6 | 42.8 | 28.6 | 57.2 | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | WC 68.4; S + WC 31.6 |
| DESKILLING_ASYMMETRIC_NOISE | MAJ | 0.6 | 0.650 | 0.06216 | 13.6396 | 100.0 | 100.0 | 27.5 | 44.9 | 27.5 | 55.1 | 89.7 | 10.3 | 0.0 | 0.0 | 0.0 | WC 54.7; S + WC 35.0; WSC 10.3 |
| DESKILLING_ASYMMETRIC_NOISE | MAJ | 0.8 | 0.625 | 0.06240 | 10.8135 | 87.6 | 87.6 | 26.4 | 47.2 | 26.4 | 52.8 | 87.6 | 12.4 | 0.0 | 0.0 | 0.0 | WC 50.2; S + WC 37.5; WSC 12.4 |
| DESKILLING_ASYMMETRIC_NOISE | MAJ | 1 | 0.609 | 0.07419 | 10.9487 | 85.2 | 85.2 | 25.2 | 49.5 | 25.2 | 50.5 | 46.1 | 14.8 | 19.6 | 19.6 | 0.0 | WC 46.1; SC 19.6; WS 19.6; WSC 14.8 |
| EXPERT_NOVICE_SKILL_GAP | LITERACY | 0 | 0.758 | 0.14140 | 7.7904 | 0.0 | 0.0 | 33.3 | 33.3 | 33.3 | 66.7 | 12.1 | 63.7 | 12.1 | 12.1 | 0.0 | WSC 63.7; SC 12.1; WS 12.1; WC 12.1 |
| EXPERT_NOVICE_SKILL_GAP | LITERACY | 0.2 | 0.735 | 0.16006 | 6.2628 | 41.0 | 41.0 | 31.6 | 34.9 | 33.4 | 65.0 | 0.0 | 59.0 | 14.9 | 26.1 | 0.0 | WSC 59.0; SC 26.1; WS 14.9 |
| EXPERT_NOVICE_SKILL_GAP | LITERACY | 0.4 | 0.725 | 0.15645 | 5.2262 | 83.4 | 83.4 | 29.9 | 36.5 | 33.7 | 63.5 | 0.0 | 56.1 | 16.6 | 27.3 | 0.0 | WSC 56.1; SC 27.3; WS 16.6 |
| EXPERT_NOVICE_SKILL_GAP | LITERACY | 0.6 | 0.727 | 0.13073 | 4.5822 | 100.0 | 100.0 | 28.2 | 37.8 | 34.0 | 62.2 | 0.0 | 54.8 | 17.4 | 27.8 | 0.0 | WSC 54.8; SC 27.8; WS 17.4 |
| EXPERT_NOVICE_SKILL_GAP | LITERACY | 0.8 | 0.739 | 0.11905 | 4.0616 | 100.0 | 100.0 | 26.7 | 38.8 | 34.5 | 61.3 | 0.0 | 55.3 | 17.1 | 27.6 | 0.0 | WSC 55.3; SC 27.6; WS 17.1 |
| EXPERT_NOVICE_SKILL_GAP | LITERACY | 1 | 0.767 | 0.12098 | 4.0191 | 100.0 | 100.0 | 25.6 | 39.4 | 35.0 | 60.6 | 0.0 | 58.2 | 34.0 | 7.9 | 0.0 | WSC 58.2; WS 34.0; SC 7.9 |
| EXPERT_NOVICE_SKILL_GAP | AND | 0 | 0.789 | 0.11991 | 5.7328 | 21.1 | 21.1 | 34.0 | 31.9 | 34.0 | 68.1 | 28.6 | 71.4 | 0.0 | 0.0 | 0.0 | WSC 71.4; WC 28.6 |
| EXPERT_NOVICE_SKILL_GAP | AND | 0.2 | 0.767 | 0.07833 | 4.8801 | 100.0 | 100.0 | 31.8 | 33.9 | 34.4 | 66.1 | 86.3 | 5.7 | 5.8 | 2.2 | 0.0 | WC 86.3; WS 5.8; WSC 5.7; SC 2.2 |
| EXPERT_NOVICE_SKILL_GAP | AND | 0.4 | 0.761 | 0.04879 | 3.7266 | 95.1 | 95.1 | 29.9 | 35.4 | 34.7 | 64.6 | 81.5 | 4.7 | 6.3 | 2.6 | 4.9 | WC 81.5; WS 6.3; none 4.9; WSC 4.7 |
| EXPERT_NOVICE_SKILL_GAP | AND | 0.6 | 0.767 | 0.02685 | 2.9113 | 94.7 | 94.7 | 28.1 | 36.8 | 35.1 | 63.2 | 10.8 | 66.3 | 6.4 | 11.3 | 5.3 | WSC 66.3; SC 11.3; WC 10.8; WS 6.4 |
| EXPERT_NOVICE_SKILL_GAP | AND | 0.8 | 0.787 | 0.01204 | 2.3887 | 94.4 | 94.4 | 26.4 | 37.9 | 35.7 | 62.1 | 0.0 | 67.9 | 15.7 | 10.8 | 5.6 | WSC 67.9; WS 15.7; SC 10.8; none 5.6 |
| EXPERT_NOVICE_SKILL_GAP | AND | 1 | 0.821 | 0.00473 | 2.1701 | 25.3 | 25.3 | 25.0 | 38.6 | 36.4 | 61.4 | 0.0 | 2.5 | 12.9 | 9.8 | 74.7 | none 74.7; WS 12.9; SC 9.8; WSC 2.5 |
| EXPERT_NOVICE_SKILL_GAP | OR | 0 | 0.789 | 0.11991 | 5.6505 | 21.1 | 21.1 | 34.0 | 31.9 | 34.0 | 68.1 | 28.6 | 71.4 | 0.0 | 0.0 | 0.0 | WSC 71.4; WC 28.6 |
| EXPERT_NOVICE_SKILL_GAP | OR | 0.2 | 0.767 | 0.07833 | 4.8801 | 100.0 | 100.0 | 31.8 | 33.9 | 34.4 | 66.1 | 86.3 | 5.7 | 5.8 | 2.2 | 0.0 | WC 86.3; WS 5.8; WSC 5.7; SC 2.2 |
| EXPERT_NOVICE_SKILL_GAP | OR | 0.4 | 0.761 | 0.04879 | 3.7266 | 95.1 | 95.1 | 29.9 | 35.4 | 34.7 | 64.6 | 81.5 | 4.7 | 6.3 | 2.6 | 4.9 | WC 81.5; WS 6.3; none 4.9; WSC 4.7 |
| EXPERT_NOVICE_SKILL_GAP | OR | 0.6 | 0.767 | 0.02685 | 2.9113 | 94.7 | 94.7 | 28.1 | 36.8 | 35.1 | 63.2 | 10.8 | 66.3 | 6.4 | 11.3 | 5.3 | WSC 66.3; SC 11.3; WC 10.8; WS 6.4 |
| EXPERT_NOVICE_SKILL_GAP | OR | 0.8 | 0.787 | 0.01204 | 2.3887 | 94.4 | 94.4 | 26.4 | 37.9 | 35.7 | 62.1 | 0.0 | 67.9 | 15.7 | 10.8 | 5.6 | WSC 67.9; WS 15.7; SC 10.8; none 5.6 |
| EXPERT_NOVICE_SKILL_GAP | OR | 1 | 0.821 | 0.00473 | 2.1701 | 25.3 | 25.3 | 25.0 | 38.6 | 36.4 | 61.4 | 0.0 | 2.5 | 12.9 | 9.8 | 74.7 | none 74.7; WS 12.9; SC 9.8; WSC 2.5 |
| EXPERT_NOVICE_SKILL_GAP | XOR | 0 | 0.691 | 0.08721 | 8.2036 | 38.8 | 38.8 | 31.7 | 36.5 | 31.7 | 63.4 | 45.3 | 39.3 | 7.7 | 7.7 | 0.0 | WC 45.3; WSC 39.3; WS 7.7; SC 7.7 |
| EXPERT_NOVICE_SKILL_GAP | XOR | 0.2 | 0.685 | 0.11211 | 5.3585 | 63.5 | 63.5 | 30.3 | 38.3 | 31.4 | 61.7 | 10.9 | 44.8 | 24.5 | 19.9 | 0.0 | WSC 44.8; WS 24.5; SC 19.9; WC 10.9 |
| EXPERT_NOVICE_SKILL_GAP | XOR | 0.4 | 0.689 | 0.12976 | 3.8779 | 45.2 | 45.2 | 28.7 | 39.9 | 31.4 | 60.1 | 0.0 | 43.8 | 18.7 | 37.5 | 0.0 | WSC 43.8; SC 37.5; WS 18.7 |
| EXPERT_NOVICE_SKILL_GAP | XOR | 0.6 | 0.699 | 0.13090 | 2.9588 | 42.0 | 42.0 | 27.3 | 41.2 | 31.6 | 58.9 | 0.0 | 44.1 | 16.1 | 39.8 | 0.0 | WSC 44.1; SC 39.8; WS 16.1 |
| EXPERT_NOVICE_SKILL_GAP | XOR | 0.8 | 0.718 | 0.12442 | 2.4002 | 78.9 | 78.9 | 25.9 | 42.0 | 32.0 | 58.0 | 0.0 | 45.8 | 15.3 | 38.8 | 0.0 | WSC 45.8; SC 38.8; WS 15.3 |
| EXPERT_NOVICE_SKILL_GAP | XOR | 1 | 0.748 | 0.11040 | 2.2664 | 100.0 | 100.0 | 24.9 | 42.5 | 32.6 | 57.5 | 0.0 | 49.7 | 38.7 | 11.5 | 0.0 | WSC 49.7; WS 38.7; SC 11.5 |
| EXPERT_NOVICE_SKILL_GAP | MAJ | 0 | 0.800 | 0.12297 | 20.3878 | 26.0 | 26.0 | 30.4 | 39.1 | 30.4 | 60.9 | 26.0 | 74.0 | 0.0 | 0.0 | 0.0 | WSC 74.0; S + WC 20.0; WC 6.0 |
| EXPERT_NOVICE_SKILL_GAP | MAJ | 0.2 | 0.780 | 0.07407 | 16.5577 | 93.4 | 93.4 | 28.8 | 40.9 | 30.2 | 59.1 | 93.4 | 0.0 | 0.0 | 6.6 | 0.0 | WC 71.3; S + WC 22.0; SC 6.6 |
| EXPERT_NOVICE_SKILL_GAP | MAJ | 0.4 | 0.775 | 0.04085 | 13.9340 | 92.8 | 92.8 | 27.3 | 42.4 | 30.3 | 57.6 | 22.5 | 70.3 | 0.0 | 7.2 | 0.0 | WSC 70.3; S + WC 22.5; SC 7.2 |
| EXPERT_NOVICE_SKILL_GAP | MAJ | 0.6 | 0.784 | 0.01895 | 12.5298 | 82.6 | 82.6 | 25.8 | 43.6 | 30.6 | 56.4 | 11.9 | 70.7 | 7.7 | 0.0 | 0.0 | WSC 70.7; S + WC 11.9; S 9.8; WS 7.7 |
| EXPERT_NOVICE_SKILL_GAP | MAJ | 0.8 | 0.805 | 0.00577 | 12.1964 | 83.1 | 83.1 | 24.5 | 44.4 | 31.1 | 55.6 | 10.5 | 72.6 | 7.9 | 0.0 | 0.0 | WSC 72.6; S + WC 10.5; S 9.0; WS 7.9 |
| EXPERT_NOVICE_SKILL_GAP | MAJ | 1 | 0.840 | 0.00000 | 13.7712 | 0.0 | 0.0 | 23.6 | 44.8 | 31.6 | 55.2 | 0.0 | 0.0 | 8.0 | 0.0 | 76.1 | none 76.1; S 16.0; WS 8.0 |
| MANUAL_DRILL_RECOVERY | LITERACY | 0 | 0.765 | 0.14184 | 4.2871 | 67.6 | 67.6 | 28.4 | 43.2 | 28.4 | 56.8 | 0.0 | 76.5 | 11.7 | 11.7 | 0.0 | WSC 76.5; WS 11.7; SC 11.7 |
| MANUAL_DRILL_RECOVERY | LITERACY | 0.2 | 0.707 | 0.13803 | 4.5451 | 74.2 | 74.2 | 29.7 | 40.7 | 29.7 | 59.3 | 0.0 | 70.7 | 14.7 | 14.7 | 0.0 | WSC 70.7; SC 14.7; WS 14.7 |
| MANUAL_DRILL_RECOVERY | LITERACY | 0.4 | 0.668 | 0.14771 | 4.9126 | 100.0 | 100.0 | 31.3 | 37.5 | 31.3 | 62.5 | 20.3 | 46.5 | 16.6 | 16.6 | 0.0 | WSC 46.5; WC 20.3; WS 16.6; SC 16.6 |
| MANUAL_DRILL_RECOVERY | LITERACY | 0.6 | 0.648 | 0.17792 | 5.5407 | 100.0 | 100.0 | 33.0 | 34.0 | 33.0 | 66.0 | 15.6 | 49.1 | 17.6 | 17.6 | 0.0 | WSC 49.1; WS 17.6; SC 17.6; WC 15.6 |
| MANUAL_DRILL_RECOVERY | LITERACY | 0.8 | 0.646 | 0.13304 | 5.3468 | 88.5 | 88.5 | 35.4 | 29.2 | 35.4 | 70.7 | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | WC 100.0 |
| MANUAL_DRILL_RECOVERY | LITERACY | 1 | 0.674 | 0.08754 | 5.2210 | 92.4 | 92.4 | 38.3 | 23.4 | 38.3 | 76.6 | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | WC 100.0 |
| MANUAL_DRILL_RECOVERY | AND | 0 | 0.776 | 0.01886 | 3.2445 | 76.3 | 76.3 | 28.6 | 42.8 | 28.6 | 57.3 | 53.9 | 14.0 | 11.2 | 11.2 | 9.8 | WC 53.9; WSC 14.0; SC 11.2; WS 11.2 |
| MANUAL_DRILL_RECOVERY | AND | 0.2 | 0.725 | 0.03479 | 3.2970 | 80.5 | 80.5 | 30.0 | 40.0 | 30.0 | 60.0 | 53.0 | 12.2 | 13.8 | 13.8 | 7.3 | WC 53.0; WS 13.8; SC 13.8; WSC 12.2 |
| MANUAL_DRILL_RECOVERY | AND | 0.4 | 0.690 | 0.06449 | 3.9421 | 100.0 | 100.0 | 31.7 | 36.7 | 31.7 | 63.3 | 90.0 | 4.6 | 2.7 | 2.7 | 0.0 | WC 90.0; WSC 4.6; WS 2.7; SC 2.7 |
| MANUAL_DRILL_RECOVERY | AND | 0.6 | 0.670 | 0.09336 | 4.3671 | 43.0 | 43.0 | 33.5 | 33.0 | 33.5 | 67.0 | 88.4 | 6.2 | 2.7 | 2.7 | 0.0 | WC 88.4; WSC 6.2; SC 2.7; WS 2.7 |
| MANUAL_DRILL_RECOVERY | AND | 0.8 | 0.667 | 0.10804 | 3.9660 | 33.3 | 33.3 | 36.1 | 27.7 | 36.1 | 72.3 | 91.6 | 8.4 | 0.0 | 0.0 | 0.0 | WC 91.6; WSC 8.4 |
| MANUAL_DRILL_RECOVERY | AND | 1 | 0.690 | 0.08623 | 3.6637 | 66.8 | 66.8 | 39.2 | 21.7 | 39.2 | 78.3 | 89.3 | 10.7 | 0.0 | 0.0 | 0.0 | WC 89.3; WSC 10.7 |
| MANUAL_DRILL_RECOVERY | OR | 0 | 0.776 | 0.01886 | 3.1113 | 76.3 | 76.3 | 28.6 | 42.8 | 28.6 | 57.3 | 53.9 | 14.0 | 11.2 | 11.2 | 9.8 | WC 53.9; WSC 14.0; WS 11.2; SC 11.2 |
| MANUAL_DRILL_RECOVERY | OR | 0.2 | 0.725 | 0.03479 | 3.1308 | 80.5 | 80.5 | 30.0 | 40.0 | 30.0 | 60.0 | 53.0 | 12.2 | 13.8 | 13.8 | 7.3 | WC 53.0; SC 13.8; WS 13.8; WSC 12.2 |
| MANUAL_DRILL_RECOVERY | OR | 0.4 | 0.690 | 0.06449 | 3.6728 | 100.0 | 100.0 | 31.7 | 36.7 | 31.7 | 63.3 | 90.0 | 4.6 | 2.7 | 2.7 | 0.0 | WC 90.0; WSC 4.6; WS 2.7; SC 2.7 |
| MANUAL_DRILL_RECOVERY | OR | 0.6 | 0.670 | 0.09336 | 4.1179 | 43.0 | 43.0 | 33.5 | 33.0 | 33.5 | 67.0 | 88.4 | 6.2 | 2.7 | 2.7 | 0.0 | WC 88.4; WSC 6.2; WS 2.7; SC 2.7 |
| MANUAL_DRILL_RECOVERY | OR | 0.8 | 0.667 | 0.10804 | 3.9660 | 33.3 | 33.3 | 36.1 | 27.7 | 36.1 | 72.3 | 91.6 | 8.4 | 0.0 | 0.0 | 0.0 | WC 91.6; WSC 8.4 |
| MANUAL_DRILL_RECOVERY | OR | 1 | 0.690 | 0.08623 | 3.6637 | 66.8 | 66.8 | 39.2 | 21.7 | 39.2 | 78.3 | 89.3 | 10.7 | 0.0 | 0.0 | 0.0 | WC 89.3; WSC 10.7 |
| MANUAL_DRILL_RECOVERY | XOR | 0 | 0.769 | 0.33185 | 2.5752 | 23.1 | 23.1 | 26.7 | 46.7 | 26.7 | 53.3 | 16.9 | 76.9 | 3.1 | 3.1 | 0.0 | WSC 76.9; WC 16.9; WS 3.1; SC 3.1 |
| MANUAL_DRILL_RECOVERY | XOR | 0.2 | 0.701 | 0.28903 | 3.1781 | 29.9 | 29.9 | 27.9 | 44.1 | 27.9 | 55.9 | 19.7 | 70.1 | 5.1 | 5.1 | 0.0 | WSC 70.1; WC 19.7; WS 5.1; SC 5.1 |
| MANUAL_DRILL_RECOVERY | XOR | 0.4 | 0.647 | 0.19173 | 3.8244 | 57.3 | 57.3 | 29.5 | 41.0 | 29.5 | 59.0 | 30.0 | 55.5 | 7.2 | 7.2 | 0.0 | WSC 55.5; WC 30.0; SC 7.2; WS 7.2 |
| MANUAL_DRILL_RECOVERY | XOR | 0.6 | 0.609 | 0.11029 | 5.0479 | 74.4 | 74.4 | 31.3 | 37.5 | 31.3 | 62.5 | 55.1 | 25.6 | 9.6 | 9.6 | 0.0 | WC 55.1; WSC 25.6; SC 9.6; WS 9.6 |
| MANUAL_DRILL_RECOVERY | XOR | 0.8 | 0.584 | 0.07472 | 4.6556 | 51.3 | 51.3 | 33.2 | 33.5 | 33.2 | 66.5 | 74.4 | 25.6 | 0.0 | 0.0 | 0.0 | WC 74.4; WSC 25.6 |
| MANUAL_DRILL_RECOVERY | XOR | 1 | 0.570 | 0.04505 | 4.3139 | 78.2 | 78.2 | 35.3 | 29.4 | 35.3 | 70.6 | 72.6 | 27.4 | 0.0 | 0.0 | 0.0 | WC 72.6; WSC 27.4 |
| MANUAL_DRILL_RECOVERY | MAJ | 0 | 0.783 | 0.05280 | 11.8185 | 86.9 | 86.9 | 25.9 | 48.3 | 25.9 | 51.7 | 65.1 | 13.1 | 10.9 | 10.9 | 0.0 | WC 65.1; WSC 13.1; WS 10.9; SC 10.9 |
| MANUAL_DRILL_RECOVERY | MAJ | 0.2 | 0.735 | 0.07205 | 13.4224 | 89.4 | 89.4 | 26.8 | 46.5 | 26.8 | 53.5 | 89.4 | 10.6 | 0.0 | 0.0 | 0.0 | WC 62.9; S + WC 26.5; WSC 10.6 |
| MANUAL_DRILL_RECOVERY | MAJ | 0.4 | 0.701 | 0.07168 | 15.7734 | 100.0 | 100.0 | 28.0 | 44.0 | 28.0 | 56.0 | 91.1 | 8.9 | 0.0 | 0.0 | 0.0 | WC 61.2; S + WC 29.9; WSC 8.9 |
| MANUAL_DRILL_RECOVERY | MAJ | 0.6 | 0.680 | 0.08359 | 14.6183 | 39.5 | 39.5 | 29.5 | 41.0 | 29.5 | 59.0 | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | WC 68.0; S + WC 32.0 |
| MANUAL_DRILL_RECOVERY | MAJ | 0.8 | 0.674 | 0.10290 | 15.6503 | 32.6 | 32.6 | 31.5 | 37.0 | 31.5 | 63.0 | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | WC 67.4; S + WC 32.6 |
| MANUAL_DRILL_RECOVERY | MAJ | 1 | 0.694 | 0.08618 | 15.2127 | 64.5 | 64.5 | 33.9 | 32.2 | 33.9 | 67.8 | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | WC 69.4; S + WC 30.6 |

## Figure
results/fig112_human_training_and_algorithmic_literacy_skill_decay.png: 3 x 5 panels (rows = regimes), columns E_pi[phi_s], a_S/a_H, a_W/a_C, complex masses ({W, C}, {W, S, C}, none), and TRUE_MACRO strict.
