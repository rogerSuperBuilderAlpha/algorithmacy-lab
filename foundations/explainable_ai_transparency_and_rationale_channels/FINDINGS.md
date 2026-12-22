# Findings: Explainable-AI Transparency and Rationale Channels (Wave 167, IIT 4.0 2026)

- PyPhi commit: `929093f0d152741ae2c10ad6af809eaf34753a51` (wmayner/pyphi main); formalism IIT_4_0_2026; eps = 0.05.
- 60 systems, 4 worker processes, 524 s; 0 issues, 0 warnings, 0 non-finite values; max stationary residual 1.5e-15.

## Q1. FAITHFUL_RATIONALE_CHANNEL: does a faithful disagreement rationale restore {W, C} and lower a_S?
**It lowers a_S and raises human share, but {W, C} comes back only weakly, and R takes a little more share itself.**
- Mean a_S: 36.9% (x = 0) -> 32.4% -> 29.2% -> 26.6% (x = 1). Mean a_H: 48.9% -> 56.1%. Every gate moves the same way.
- Mean a_R rises 14.2% -> 17.2%, so R absorbs about 3 points of the 10-point drop in a_S. The combined a_S + a_R falls 51.1% -> 43.9%.
- {W, C} complex mass: 0% at x = 0, then 9.8% (x = 0.33), 9.0% (x = 0.67), 7.4% (x = 1). It never becomes the leading complex in any gate; the best is MAJ at x = 0.67 (15.5%) and AND/OR at x = 0.33 (14.7%).
- Instead the full complex {W, S, R, C} appears: mean 19.7% at x = 0.33 and 14.6% at x = 1. {W, S, C} stays the leading complex for LITERACY and XOR (55.3% and 68.2% at x = 1).
- Mean E_pi[phi_s]: 0 at x = 0, peaking at 0.04103 at x = 0.67. Mean E_pi[Phi] rises 6.69 -> 18.82.

## Q2. POST_HOC_RATIONALIZATION: replacing faithful R with post-hoc S-paraphrasing
**As x goes from 0 to 1, a_S + a_R rises, a_H falls, {W, C} shrinks, and "no complex" becomes dominant.**
- Mean a_S + a_R: 45.3% (x = 0) -> 47.1% -> 49.6% -> 52.6% (x = 1). Mean a_H: 54.7% -> 47.4%. a_S rises 23.0% -> 30.7% while a_R stays near 22%.
- Mean {W, C} complex mass: 18.5% -> 27.2% (x = 0.33) -> 18.6% -> 9.9%. Mean "no complex" mass: 42.5% -> 71.6%.
- XOR is the clearest case: {W, C} is 5.6% at x = 0, 51.5% at x = 0.33, 27.8% at x = 0.67, 11.6% at x = 1. So partial post-hoc mixing restores {W, C} for XOR, but full paraphrasing removes it.
- At x = 1, AND and OR are identical (no complex 75.7%, WC 9.8%).
- Note: at x = 0 this regime is not the same system as FAITHFUL at x = 0, because here humans follow S only when S == R, and bypass otherwise.
- E_pi[Phi] is very large in this regime, especially MAJ: 376.8, 389.8, 1517.6, 1811.5 at x = 0, 0.33, 0.67, 1 (largest single-state Phi 2536.22). These are finite values returned by PyPhi with phi_s near 0 and no complex in those states; they are reported as computed.

## Q3. COUNTERFACTUAL_CHALLENGE_EXPLANATION: does showing the counterfactual restore human agency?
**No. Human share falls and the combined AI + rationale share rises; {W, C} never appears.**
- Mean a_H: 40.6% (x = 0) -> 39.6% -> 38.6% -> 37.8% (x = 1). Mean a_S + a_R: 59.4% -> 62.2%. a_S falls 46.8% -> 36.9% but a_R rises 12.5% -> 25.3%.
- {W, C} complex mass is 0% at every x and every gate.
- Integration does not collapse: mean E_pi[phi_s] rises 0 -> 0.04227. AND and OR keep phi_s = 0 at every x. The full complex appears for XOR (23.4%) and MAJ (24.6%) at x = 1. For LITERACY the leading complex stays {W, S, C} (76.1% at x = 1).
- x = 0 here differs from x = 0 in the faithful regime (for example MAJ Phi 12.73 vs 14.50): R' = 1 - S instead of XNOR(W, C), so R is a different node even though nobody follows it.

## Q4. PyPhi 2.0 audit
- 0 exceptions, 0 warnings, 0 NaNs across all 60 systems; stationary residuals all < 1e-12.
- cm = ones vs minimal cm was checked on all 60 systems. 17 systems differ, all with phi_s unchanged and only Phi changed: . This matches the known cm over-specification issue (Bug #28, repro_wave107_cm_overspecification_changes_phi.py). No new bug; no new reproducer. All reported values use the minimal cm.

## Means over 5 gates

| regime | x | phi_s | Phi | TM strict % | a_S % | a_R % | a_S+a_R % | a_H % | WC complex % | FULL % | no complex % |
|---|---|---|---|---|---|---|---|---|---|---|---|
| FAITHFUL_RATIONALE_CHANNEL | 0 | 0.00000 | 6.6935 | 28.5 | 36.9 | 14.2 | 51.1 | 48.9 | 0.0 | 0.0 | 50.4 |
| FAITHFUL_RATIONALE_CHANNEL | 0.33 | 0.03892 | 10.1965 | 27.3 | 32.4 | 15.6 | 48.0 | 52.0 | 9.8 | 19.7 | 27.9 |
| FAITHFUL_RATIONALE_CHANNEL | 0.67 | 0.04103 | 12.7803 | 25.2 | 29.2 | 16.5 | 45.7 | 54.3 | 9.0 | 16.7 | 26.9 |
| FAITHFUL_RATIONALE_CHANNEL | 1 | 0.03886 | 18.8165 | 16.5 | 26.6 | 17.2 | 43.9 | 56.1 | 7.4 | 14.6 | 23.5 |
| POST_HOC_RATIONALIZATION | 0 | 0.03450 | 126.2390 | 37.1 | 23.0 | 22.3 | 45.3 | 54.7 | 18.5 | 12.6 | 42.5 |
| POST_HOC_RATIONALIZATION | 0.33 | 0.01930 | 120.7475 | 30.2 | 25.5 | 21.7 | 47.1 | 52.9 | 27.2 | 7.4 | 49.6 |
| POST_HOC_RATIONALIZATION | 0.67 | 0.02630 | 345.8785 | 18.1 | 27.9 | 21.7 | 49.6 | 50.4 | 18.6 | 8.0 | 58.9 |
| POST_HOC_RATIONALIZATION | 1 | 0.02182 | 406.7709 | 14.5 | 30.7 | 22.0 | 52.6 | 47.4 | 9.9 | 8.4 | 71.6 |
| COUNTERFACTUAL_CHALLENGE_EXPLANATION | 0 | 0.00000 | 5.3961 | 27.9 | 46.8 | 12.5 | 59.4 | 40.6 | 0.0 | 0.0 | 50.4 |
| COUNTERFACTUAL_CHALLENGE_EXPLANATION | 0.33 | 0.01606 | 4.8744 | 21.6 | 43.8 | 16.7 | 60.5 | 39.6 | 0.0 | 0.0 | 44.2 |
| COUNTERFACTUAL_CHALLENGE_EXPLANATION | 0.67 | 0.04362 | 3.8620 | 19.4 | 40.2 | 21.1 | 61.4 | 38.6 | 0.0 | 10.5 | 40.9 |
| COUNTERFACTUAL_CHALLENGE_EXPLANATION | 1 | 0.04227 | 4.5226 | 29.7 | 36.9 | 25.3 | 62.2 | 37.8 | 0.0 | 9.6 | 39.5 |

## Full table

| regime | gate | x | P(W=C) | E_pi[phi_s] | E_pi[Phi] | TM strict % | TM lenient % | a_W % | a_S % | a_R % | a_C % | a_S+a_R % | a_H % | WC complex % | FULL WSRC % | no complex % | leading decomposition |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FAITHFUL_RATIONALE_CHANNEL | LITERACY | 0 | 0.905 | 0.00000 | 5.2603 | 9.5 | 9.5 | 24.3 | 36.2 | 15.2 | 24.3 | 51.4 | 48.6 | 0.0 | 0.0 | 9.5 | WSC 90.5; none 9.5 |
| FAITHFUL_RATIONALE_CHANNEL | LITERACY | 0.33 | 0.876 | 0.08311 | 6.6498 | 26.4 | 26.4 | 25.8 | 32.0 | 16.5 | 25.8 | 48.5 | 51.5 | 6.5 | 28.1 | 0.0 | WSC 53.0; WSRC 28.1; WC 6.5; RC + WS 6.2 |
| FAITHFUL_RATIONALE_CHANNEL | LITERACY | 0.67 | 0.864 | 0.05981 | 9.2854 | 16.0 | 16.0 | 27.0 | 28.6 | 17.4 | 27.0 | 46.1 | 53.9 | 3.6 | 20.2 | 0.0 | WSC 60.2; WSRC 20.2; WRC 6.0; RC + WS 5.0 |
| FAITHFUL_RATIONALE_CHANNEL | LITERACY | 1 | 0.840 | 0.05126 | 11.4370 | 16.0 | 16.0 | 27.9 | 26.0 | 18.2 | 27.9 | 44.3 | 55.7 | 6.7 | 17.3 | 0.0 | WSC 55.3; WSRC 17.3; WRC 12.7; WC 6.7 |
| FAITHFUL_RATIONALE_CHANNEL | AND | 0 | 0.905 | 0.00000 | 5.3715 | 16.4 | 34.5 | 24.9 | 35.3 | 14.9 | 24.9 | 50.2 | 49.8 | 0.0 | 0.0 | 83.6 | none 83.6; WSC 6.9; WS 4.8; SC 4.8 |
| FAITHFUL_RATIONALE_CHANNEL | AND | 0.33 | 0.882 | 0.02064 | 6.4084 | 24.7 | 24.7 | 26.4 | 31.1 | 16.2 | 26.4 | 47.3 | 52.7 | 14.7 | 25.2 | 41.2 | none 41.2; WSRC 25.2; WC 14.7; WSC 8.9 |
| FAITHFUL_RATIONALE_CHANNEL | AND | 0.67 | 0.868 | 0.03741 | 8.8573 | 25.5 | 25.5 | 27.6 | 27.9 | 16.8 | 27.6 | 44.8 | 55.2 | 10.9 | 19.7 | 38.2 | none 38.2; WSRC 19.7; WSC 16.6; WC 10.9 |
| FAITHFUL_RATIONALE_CHANNEL | AND | 1 | 0.840 | 0.04527 | 11.0855 | 8.5 | 8.5 | 28.7 | 25.3 | 17.3 | 28.7 | 42.7 | 57.3 | 7.1 | 17.2 | 30.7 | none 30.7; WSC 24.7; WSRC 17.2; WRC 12.3 |
| FAITHFUL_RATIONALE_CHANNEL | OR | 0 | 0.905 | 0.00000 | 5.3568 | 16.4 | 34.5 | 24.9 | 35.3 | 14.9 | 24.9 | 50.2 | 49.8 | 0.0 | 0.0 | 83.6 | none 83.6; WSC 6.9; SC 4.8; WS 4.8 |
| FAITHFUL_RATIONALE_CHANNEL | OR | 0.33 | 0.882 | 0.02064 | 6.4180 | 24.7 | 24.7 | 26.4 | 31.1 | 16.2 | 26.4 | 47.3 | 52.7 | 14.7 | 25.2 | 41.2 | none 41.2; WSRC 25.2; WC 14.7; WSC 8.9 |
| FAITHFUL_RATIONALE_CHANNEL | OR | 0.67 | 0.868 | 0.03741 | 8.7245 | 25.5 | 25.5 | 27.6 | 27.9 | 16.8 | 27.6 | 44.8 | 55.2 | 10.9 | 19.7 | 38.2 | none 38.2; WSRC 19.7; WSC 16.6; WC 10.9 |
| FAITHFUL_RATIONALE_CHANNEL | OR | 1 | 0.840 | 0.04527 | 10.6784 | 16.0 | 16.0 | 28.7 | 25.3 | 17.3 | 28.7 | 42.7 | 57.3 | 7.1 | 17.2 | 30.7 | none 30.7; WSC 24.7; WSRC 17.2; WRC 12.3 |
| FAITHFUL_RATIONALE_CHANNEL | XOR | 0 | 0.905 | 0.00000 | 2.9771 | 90.5 | 90.5 | 25.0 | 37.3 | 12.7 | 25.0 | 50.0 | 50.0 | 0.0 | 0.0 | 9.5 | WSC 90.5; none 9.5 |
| FAITHFUL_RATIONALE_CHANNEL | XOR | 0.33 | 0.864 | 0.01132 | 6.8445 | 39.1 | 39.1 | 26.7 | 32.2 | 14.3 | 26.7 | 46.5 | 53.5 | 0.0 | 0.0 | 0.0 | WSC 86.4; WSR 5.3; SRC 5.3; WS 1.5 |
| FAITHFUL_RATIONALE_CHANNEL | XOR | 0.67 | 0.850 | 0.01739 | 11.7572 | 35.0 | 35.0 | 28.0 | 28.7 | 15.3 | 28.0 | 44.0 | 56.0 | 4.0 | 5.9 | 0.0 | WSC 69.9; WRC 9.3; WSRC 5.9; SRC 5.1 |
| FAITHFUL_RATIONALE_CHANNEL | XOR | 1 | 0.840 | 0.01323 | 21.3671 | 24.4 | 24.4 | 28.9 | 26.3 | 16.0 | 28.9 | 42.3 | 57.7 | 4.7 | 4.5 | 0.0 | WSC 68.2; WRC 14.7; WC 4.7; WSRC 4.5 |
| FAITHFUL_RATIONALE_CHANNEL | MAJ | 0 | 0.905 | 0.00000 | 14.5019 | 9.5 | 9.5 | 23.2 | 40.3 | 13.2 | 23.2 | 53.5 | 46.5 | 0.0 | 0.0 | 65.5 | none 65.5; WSC 25.0; WS 4.8; SC 4.8 |
| FAITHFUL_RATIONALE_CHANNEL | MAJ | 0.33 | 0.895 | 0.05891 | 24.6620 | 21.6 | 21.6 | 24.7 | 35.8 | 14.9 | 24.7 | 50.7 | 49.3 | 13.0 | 19.9 | 56.9 | none 56.9; WSRC 19.9; WC 11.1; RC + S 4.3 |
| FAITHFUL_RATIONALE_CHANNEL | MAJ | 0.67 | 0.883 | 0.05310 | 25.2773 | 24.1 | 24.1 | 25.6 | 32.7 | 16.1 | 25.6 | 48.8 | 51.2 | 15.5 | 17.9 | 57.9 | none 57.9; WSRC 17.9; WC 12.4; S + WR 4.3 |
| FAITHFUL_RATIONALE_CHANNEL | MAJ | 1 | 0.840 | 0.03927 | 39.5147 | 17.6 | 17.6 | 26.3 | 30.2 | 17.2 | 26.3 | 47.4 | 52.6 | 11.4 | 16.6 | 56.0 | none 56.0; WSRC 16.6; WC 11.4; S + WRC 8.0 |
| POST_HOC_RATIONALIZATION | LITERACY | 0 | 0.858 | 0.01005 | 83.0124 | 21.2 | 21.2 | 26.8 | 23.2 | 23.1 | 26.8 | 46.3 | 53.7 | 10.3 | 3.4 | 49.1 | none 49.1; WSC 18.7; WC 10.3; WRC 4.3 |
| POST_HOC_RATIONALIZATION | LITERACY | 0.33 | 0.859 | 0.00650 | 65.7064 | 21.5 | 21.5 | 26.5 | 25.0 | 21.9 | 26.5 | 46.9 | 53.1 | 9.9 | 2.2 | 51.8 | none 51.8; WSC 19.4; WC 9.9; WS 4.2 |
| POST_HOC_RATIONALIZATION | LITERACY | 0.67 | 0.866 | 0.01075 | 56.1956 | 16.3 | 16.3 | 25.7 | 27.1 | 21.4 | 25.7 | 48.5 | 51.5 | 17.8 | 4.5 | 58.6 | none 58.6; WC 17.8; WRC 8.2; WSRC 4.5 |
| POST_HOC_RATIONALIZATION | LITERACY | 1 | 0.877 | 0.01427 | 61.1743 | 17.0 | 17.0 | 24.6 | 29.7 | 21.2 | 24.6 | 50.9 | 49.1 | 10.3 | 8.1 | 68.2 | none 68.2; WC 10.3; WSRC 8.1; SC 4.4 |
| POST_HOC_RATIONALIZATION | AND | 0 | 0.873 | 0.03080 | 77.2775 | 19.4 | 19.4 | 27.7 | 23.1 | 21.6 | 27.7 | 44.7 | 55.3 | 35.8 | 13.3 | 43.6 | none 43.6; WC 35.8; WSRC 13.3; WR 2.3 |
| POST_HOC_RATIONALIZATION | AND | 0.33 | 0.870 | 0.02600 | 59.5323 | 19.4 | 19.4 | 27.1 | 24.6 | 21.2 | 27.1 | 45.9 | 54.2 | 38.0 | 10.5 | 45.9 | none 45.9; WC 38.0; WSRC 10.5; WRC 1.6 |
| POST_HOC_RATIONALIZATION | AND | 0.67 | 0.876 | 0.02618 | 41.5818 | 11.8 | 11.8 | 25.8 | 26.8 | 21.6 | 25.8 | 48.4 | 51.6 | 22.4 | 6.0 | 56.7 | none 56.7; WC 22.4; WRC 9.1; WSRC 6.0 |
| POST_HOC_RATIONALIZATION | AND | 1 | 0.888 | 0.01528 | 39.2261 | 15.6 | 15.6 | 23.6 | 29.4 | 23.3 | 23.6 | 52.7 | 47.3 | 9.8 | 5.2 | 75.7 | none 75.7; WC 9.8; WSRC 5.2; WSR 4.1 |
| POST_HOC_RATIONALIZATION | OR | 0 | 0.814 | 0.03292 | 78.8533 | 23.5 | 23.5 | 27.0 | 20.9 | 25.1 | 27.0 | 46.0 | 54.0 | 13.0 | 11.1 | 59.5 | none 59.5; WC 13.0; WSRC 11.1; WSC 6.3 |
| POST_HOC_RATIONALIZATION | OR | 0.33 | 0.867 | 0.01360 | 74.5711 | 18.1 | 18.1 | 25.7 | 23.4 | 25.1 | 25.7 | 48.5 | 51.5 | 13.4 | 4.6 | 68.3 | none 68.3; WC 13.4; WSRC 4.6; RC 4.3 |
| POST_HOC_RATIONALIZATION | OR | 0.67 | 0.881 | 0.00405 | 54.1892 | 16.4 | 16.4 | 24.6 | 25.9 | 25.0 | 24.6 | 50.9 | 49.1 | 10.3 | 4.9 | 71.6 | none 71.6; WC 10.3; WSRC 4.9; WR 4.2 |
| POST_HOC_RATIONALIZATION | OR | 1 | 0.888 | 0.01528 | 33.9832 | 15.6 | 15.6 | 23.6 | 29.4 | 23.3 | 23.6 | 52.7 | 47.3 | 9.8 | 5.2 | 75.7 | none 75.7; WC 9.8; WSRC 5.2; WSR 4.1 |
| POST_HOC_RATIONALIZATION | XOR | 0 | 0.644 | 0.07877 | 15.2770 | 93.9 | 93.9 | 29.7 | 20.3 | 20.3 | 29.7 | 40.6 | 59.4 | 5.6 | 26.6 | 3.1 | WRC 30.7; WSC 30.7; WSRC 26.6; WC 5.6 |
| POST_HOC_RATIONALIZATION | XOR | 0.33 | 0.777 | 0.03621 | 14.1325 | 75.2 | 75.2 | 27.9 | 25.3 | 18.8 | 27.9 | 44.2 | 55.8 | 51.5 | 14.3 | 18.4 | WC 51.5; none 18.4; WSRC 14.3; WSC 11.1 |
| POST_HOC_RATIONALIZATION | XOR | 0.67 | 0.837 | 0.07425 | 59.8115 | 32.6 | 32.6 | 25.8 | 28.7 | 19.6 | 25.8 | 48.3 | 51.7 | 27.8 | 19.9 | 39.7 | none 39.7; WC 27.8; WSRC 19.9; WRC 6.2 |
| POST_HOC_RATIONALIZATION | XOR | 1 | 0.875 | 0.05061 | 87.9712 | 23.0 | 23.0 | 23.7 | 31.1 | 21.5 | 23.7 | 52.6 | 47.4 | 11.6 | 18.6 | 61.9 | none 61.9; WSRC 18.6; WC 11.6; SC 3.3 |
| POST_HOC_RATIONALIZATION | MAJ | 0 | 0.849 | 0.01995 | 376.7746 | 27.6 | 27.6 | 25.5 | 27.4 | 21.6 | 25.5 | 49.0 | 51.0 | 27.7 | 8.4 | 57.2 | none 57.2; WC 25.8; WSRC 8.4; RC + S 3.1 |
| POST_HOC_RATIONALIZATION | MAJ | 0.33 | 0.875 | 0.01422 | 389.7952 | 16.9 | 16.9 | 24.9 | 29.0 | 21.2 | 24.9 | 50.2 | 49.8 | 23.4 | 5.3 | 63.5 | none 63.5; WC 21.8; WSRC 5.3; S + WR 3.3 |
| POST_HOC_RATIONALIZATION | MAJ | 0.67 | 0.885 | 0.01627 | 1517.6146 | 13.2 | 13.2 | 24.0 | 31.1 | 20.9 | 24.0 | 52.0 | 48.0 | 14.7 | 4.5 | 68.1 | none 68.1; WC 14.7; WSRC 4.5; RC + S 3.1 |
| POST_HOC_RATIONALIZATION | MAJ | 1 | 0.893 | 0.01366 | 1811.4997 | 1.4 | 1.4 | 22.9 | 33.7 | 20.5 | 22.9 | 54.3 | 45.7 | 7.8 | 4.6 | 76.2 | none 76.2; S 9.2; WC 7.8; WSRC 4.6 |
| COUNTERFACTUAL_CHALLENGE_EXPLANATION | LITERACY | 0 | 0.905 | 0.00000 | 4.2049 | 9.5 | 9.5 | 20.9 | 45.7 | 12.4 | 20.9 | 58.1 | 41.9 | 0.0 | 0.0 | 9.5 | WSC 90.5; none 9.5 |
| COUNTERFACTUAL_CHALLENGE_EXPLANATION | LITERACY | 0.33 | 0.820 | 0.03370 | 4.2076 | 18.0 | 18.0 | 20.3 | 42.4 | 17.0 | 20.3 | 59.4 | 40.6 | 0.0 | 0.0 | 0.0 | WSC 82.0; WS 9.0; SC 9.0 |
| COUNTERFACTUAL_CHALLENGE_EXPLANATION | LITERACY | 0.67 | 0.778 | 0.06488 | 3.9517 | 22.2 | 22.2 | 19.7 | 38.8 | 21.8 | 19.7 | 60.6 | 39.4 | 0.0 | 0.0 | 0.0 | WSC 77.8; SC 11.1; WS 11.1 |
| COUNTERFACTUAL_CHALLENGE_EXPLANATION | LITERACY | 1 | 0.761 | 0.06899 | 4.3561 | 12.0 | 12.0 | 19.2 | 35.4 | 26.2 | 19.2 | 61.6 | 38.4 | 0.0 | 0.0 | 0.0 | WSC 76.1; WS 12.0; SC 12.0 |
| COUNTERFACTUAL_CHALLENGE_EXPLANATION | AND | 0 | 0.905 | 0.00000 | 3.9296 | 16.4 | 34.5 | 20.8 | 45.6 | 12.9 | 20.8 | 58.5 | 41.5 | 0.0 | 0.0 | 83.6 | none 83.6; WSC 6.9; WS 4.8; SC 4.8 |
| COUNTERFACTUAL_CHALLENGE_EXPLANATION | AND | 0.33 | 0.789 | 0.00000 | 4.0024 | 19.8 | 42.4 | 20.2 | 42.4 | 17.1 | 20.2 | 59.5 | 40.5 | 0.0 | 0.0 | 75.2 | none 75.2; WS 10.6; SC 10.6; WSC 3.7 |
| COUNTERFACTUAL_CHALLENGE_EXPLANATION | AND | 0.67 | 0.746 | 0.00000 | 3.7992 | 23.5 | 51.3 | 19.9 | 38.8 | 21.5 | 19.9 | 60.2 | 39.8 | 0.0 | 0.0 | 70.4 | none 70.4; SC 12.7; WS 12.7; WSC 4.2 |
| COUNTERFACTUAL_CHALLENGE_EXPLANATION | AND | 1 | 0.744 | 0.00000 | 3.6904 | 25.6 | 56.3 | 19.6 | 35.5 | 25.4 | 19.6 | 60.9 | 39.1 | 0.0 | 0.0 | 68.4 | none 68.4; SC 9.9; WS 9.9; WSC 6.0 |
| COUNTERFACTUAL_CHALLENGE_EXPLANATION | OR | 0 | 0.905 | 0.00000 | 3.9296 | 16.4 | 34.5 | 20.8 | 45.6 | 12.9 | 20.8 | 58.5 | 41.5 | 0.0 | 0.0 | 83.6 | none 83.6; WSC 6.9; SC 4.8; WS 4.8 |
| COUNTERFACTUAL_CHALLENGE_EXPLANATION | OR | 0.33 | 0.789 | 0.00000 | 4.0024 | 19.8 | 42.4 | 20.2 | 42.4 | 17.1 | 20.2 | 59.5 | 40.5 | 0.0 | 0.0 | 75.2 | none 75.2; WS 10.6; SC 10.6; WSC 3.7 |
| COUNTERFACTUAL_CHALLENGE_EXPLANATION | OR | 0.67 | 0.746 | 0.00000 | 3.7992 | 23.5 | 51.3 | 19.9 | 38.8 | 21.5 | 19.9 | 60.2 | 39.8 | 0.0 | 0.0 | 70.4 | none 70.4; WS 12.7; SC 12.7; WSC 4.2 |
| COUNTERFACTUAL_CHALLENGE_EXPLANATION | OR | 1 | 0.744 | 0.00000 | 3.8210 | 25.6 | 56.3 | 19.6 | 35.5 | 25.4 | 19.6 | 60.9 | 39.1 | 0.0 | 0.0 | 68.4 | none 68.4; WS 9.9; SC 9.9; WSC 6.0 |
| COUNTERFACTUAL_CHALLENGE_EXPLANATION | XOR | 0 | 0.905 | 0.00000 | 2.1910 | 90.5 | 90.5 | 19.1 | 48.7 | 13.1 | 19.1 | 61.7 | 38.3 | 0.0 | 0.0 | 9.5 | WSC 90.5; none 9.5 |
| COUNTERFACTUAL_CHALLENGE_EXPLANATION | XOR | 0.33 | 0.769 | 0.01797 | 1.9245 | 30.7 | 30.7 | 18.8 | 45.4 | 17.1 | 18.8 | 62.5 | 37.5 | 0.0 | 0.0 | 23.1 | WSC 76.9; none 23.1 |
| COUNTERFACTUAL_CHALLENGE_EXPLANATION | XOR | 0.67 | 0.703 | 0.07819 | 1.4116 | 3.3 | 3.3 | 18.3 | 41.4 | 21.9 | 18.3 | 63.4 | 36.6 | 0.0 | 26.4 | 29.7 | WSC 43.8; none 29.7; WSRC 26.4 |
| COUNTERFACTUAL_CHALLENGE_EXPLANATION | XOR | 1 | 0.683 | 0.06941 | 1.8845 | 36.8 | 36.8 | 17.9 | 37.7 | 26.6 | 17.9 | 64.2 | 35.8 | 0.0 | 23.4 | 31.7 | WSC 44.8; none 31.7; WSRC 23.4 |
| COUNTERFACTUAL_CHALLENGE_EXPLANATION | MAJ | 0 | 0.905 | 0.00000 | 12.7253 | 6.7 | 6.7 | 20.0 | 48.6 | 11.5 | 20.0 | 60.1 | 39.9 | 0.0 | 0.0 | 65.5 | none 65.5; WSC 25.0; WS 3.3; SC 3.3 |
| COUNTERFACTUAL_CHALLENGE_EXPLANATION | MAJ | 0.33 | 0.753 | 0.02863 | 10.2352 | 19.5 | 19.5 | 19.3 | 46.5 | 14.9 | 19.3 | 61.4 | 38.6 | 0.0 | 0.0 | 47.5 | none 47.5; WSC 27.8; SC 9.8; WS 9.8 |
| COUNTERFACTUAL_CHALLENGE_EXPLANATION | MAJ | 0.67 | 0.676 | 0.07503 | 6.3485 | 24.5 | 24.5 | 18.7 | 43.5 | 19.0 | 18.7 | 62.6 | 37.4 | 0.0 | 25.9 | 34.1 | none 34.1; WSRC 25.9; WS 12.2; SC 12.2 |
| COUNTERFACTUAL_CHALLENGE_EXPLANATION | MAJ | 1 | 0.660 | 0.07295 | 8.8613 | 48.5 | 48.5 | 18.3 | 40.4 | 23.0 | 18.3 | 63.4 | 36.6 | 0.0 | 24.6 | 29.0 | none 29.0; WSRC 24.6; WSC 12.3; WS 12.0 |

## Figure
results/fig111_explainable_ai_transparency_and_rationale_channels.png: 3 x 5 panels (rows = regimes), columns E_pi[phi_s], a_S + a_R and a_H, a_S and a_R, {W, C} and full complex mass, and stacked complex decompositions.
