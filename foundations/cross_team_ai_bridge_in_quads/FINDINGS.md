# Findings: Cross-Team AI Bridge in Quads (W, S, C, D)

Wave 205. PyPhi 2.0 main 929093f0, IIT_4_0_2026, eps = 0.05 on all nodes, noisy(p) = (1-2eps) p + eps, the same as (1-eps) p + eps (1-p). Node order W, S, C, D: (W, C) = Team 1, S = shared AI, D = Team 2. Exact minimal cm inferred from each TPM. 60 exact 4-node systems: 3 architectures x 4 S gates (AND, OR, XOR, MAJORITY) x b in {0, 0.25, 0.5, 0.75, 1.0}. Row field x is b.

- Baseline (b = 0): p_W = 0.5 C + 0.5 S; p_C = 0.5 W + 0.5 S; p_S = g(W, S, C); p_D = D.
- ai_only_bridge: p_D = (1-b) D + b S; p_S = (1-0.5 b) g + 0.5 b D; p_W = 0.5 C + 0.5 S; p_C = 0.5 W + 0.5 S.
- direct_human_liaison_bridge: p_D = (1-b) D + b C; p_C = (1-0.5 b)(0.5 W + 0.5 S) + 0.5 b D; p_W = 0.5 C + 0.5 S; p_S = g.
- hybrid_ai_and_liaison_bridge: p_D = (1-b) D + 0.5 b S + 0.5 b C; p_S = (1-0.25 b) g + 0.25 b D; p_C = (1-0.25 b)(0.5 W + 0.5 S) + 0.25 b D; p_W = 0.5 C + 0.5 S.
MAJORITY = MAJ(W, S, C). alpha_H = alpha_W + alpha_C + alpha_D.

Cross-check, confirmed for all 4 gates (same stationary distribution, complexes, phi_s and Phi): at b = 0 the three architectures are identical.

Complex mass note: one state can hold more than one complex, for example singleton D together with {W, S, C}, so column sums can exceed 100%. E_pi[phi_s] is phi_s of the whole 4-node system (W, S, C, D).

Figure: fig149 (next free index >= 149 at run time; fig148 belongs to another study).

## Findings

**Baseline (b = 0): D is isolated.** Singleton D is a complex in 100% of states, alongside {W, S, C} (64.0%) or {W, C} (32.1%). The whole 4-node system has mean E_phi_s = 0.00000, because D is disconnected. Mean shares aW 26.0%, aS 27.9%, aC 26.0%, aD 20.1%; P(W=C) 0.767; P(W=D) 0.500; mean E_Phi 11.75.

**Any bridge makes the whole 4-node system integrated, but {W, S, C, D} never becomes a complex.** In all 60 systems, {W, S, C, D} has 0% mass. Bridging raises whole-system phi_s from 0 to a small positive value, while the complexes stay split into smaller groups.

**AI-only bridge: S gains share and pairs with D; Team 1 settles on {W, C}.** Mean E_phi_s goes 0.00000 -> 0.01657 -> 0.03312 -> 0.04280 -> 0.03980, peaking at b = 0.75. Mean aS rises 27.9% -> 35.5%, and mean aH falls 72.1% -> 64.5%. Mean {S, D} rises to 87.0% at b = 1, and singleton D falls to 0%. Mean {W, C} rises 32.1% -> 87.0%, while {W, S, C} falls 64.0% -> 13.0%. Mean P(W=D) rises 0.500 -> 0.790. Mean E_Phi rises to 521.62 at b = 0.5, then falls to 335.66 at b = 1; the large values come mostly from MAJORITY (1242.58 at b = 1).

**Direct human liaison bridge: the liaison C gains share and pairs with D.** Mean E_phi_s goes 0.00000 -> 0.01603 -> 0.03200 -> 0.04097 -> 0.03687, peaking at b = 0.75. Mean aC rises 26.0% -> 32.7%; mean aS falls 27.9% -> 25.6%; mean aH stays near 74% (72.1% -> 74.4%). Mean {C, D} reaches 90.7% at b = 1, and mean {W, C} falls to 0%. Mean P(W=C) falls 0.767 -> 0.690, while P(W=D) rises 0.500 -> 0.790. Mean E_Phi peaks at 124.41 at b = 0.5.

**Hybrid AI and liaison bridge: the highest whole-system phi_s at full coupling, with {S, C, D} appearing.** Mean E_phi_s rises steadily 0.00000 -> 0.01614 -> 0.03194 -> 0.04770 -> 0.05316. At b = 1 it is the highest of the three architectures (0.05316 vs 0.03980 AI-only and 0.03687 liaison). Mean {S, C, D} is 40.9% at b = 1 (AND, OR and MAJORITY), with {S, D} 24.9% and {C, D} 14.0%. Up to b = 0.75, singleton D remains a complex in about 99-100% of states. Mean P(W=D) rises 0.500 -> 0.803, the highest of the three. Mean E_Phi reaches 575.80 at b = 1. Empty-complex mass is 0% in every system.

**PyPhi 2.0 audit:** 60/60 systems completed; 0 exceptions, 0 warnings, 0 non-finite values; max stationary residual 1.98e-15. cm = ones vs minimal cm on all 60 systems: phi_s identical everywhere; Phi differs in 1 system, hybrid XOR at b = 0.75 (delta Phi 2.284). cm = None is the all-ones matrix in all 60 systems and gives the same single Phi difference, with phi_s unchanged. This is the known cm over-specification sensitivity (Bug #28: Phi changes, phi_s unchanged), already reproduced in repros/repro_wave107_cm_overspecification_changes_phi.py. No new bug; no reproducer written.

## Means over 4 gates

ai_only_bridge
b  aW aS aC aD aH PWC PWD phi Phi WSCD WSC WCD WC SD CD D empty
0.0  26.0 27.9 26.0 20.1 72.1 0.767 0.500 0.00000 11.75 0.0 64.0 0.0 32.1 0.0 0.0 100.0 0.0
0.25  24.7 29.8 24.7 20.9 70.2 0.754 0.704 0.01657 189.93 0.0 21.4 0.0 73.6 0.0 0.0 100.0 0.0
0.5  23.4 31.3 23.4 22.0 68.7 0.750 0.752 0.03312 521.62 0.0 15.7 0.0 79.3 52.6 0.0 47.4 0.0
0.75  23.2 33.2 23.2 20.3 66.8 0.746 0.775 0.04280 516.90 0.0 14.2 0.0 82.1 77.7 0.0 22.3 0.0
1.0  23.2 35.5 23.2 18.1 64.5 0.736 0.790 0.03980 335.66 0.0 13.0 0.0 87.0 87.0 0.0 0.0 0.0
direct_human_liaison_bridge
b  aW aS aC aD aH PWC PWD phi Phi WSCD WSC WCD WC SD CD D empty
0.0  26.0 27.9 26.0 20.1 72.1 0.767 0.500 0.00000 11.75 0.0 64.0 0.0 32.1 0.0 0.0 100.0 0.0
0.25  24.6 26.8 27.5 21.1 73.2 0.741 0.687 0.01603 45.44 0.0 12.0 0.0 74.2 0.0 1.0 99.0 0.0
0.5  23.2 25.4 29.1 22.3 74.6 0.730 0.737 0.03200 124.41 0.0 11.7 0.0 68.2 0.0 10.2 89.8 0.0
0.75  22.7 25.5 30.7 21.1 74.5 0.717 0.765 0.04097 123.75 0.0 11.3 0.0 7.5 0.0 80.2 19.8 0.0
1.0  22.4 25.6 32.7 19.4 74.4 0.690 0.790 0.03687 78.82 0.0 9.3 0.0 0.0 0.0 90.7 0.0 0.0
hybrid_ai_and_liaison_bridge
b  aW aS aC aD aH PWC PWD phi Phi WSCD WSC WCD WC SD CD D empty
0.0  26.0 27.9 26.0 20.1 72.1 0.767 0.500 0.00000 11.75 0.0 64.0 0.0 32.1 0.0 0.0 100.0 0.0
0.25  24.5 28.5 26.4 20.5 71.5 0.749 0.697 0.01614 115.14 0.0 27.0 0.0 61.4 0.0 0.0 100.0 0.0
0.5  23.0 28.9 26.7 21.4 71.1 0.744 0.747 0.03194 242.76 0.0 12.8 0.0 76.2 0.0 0.0 100.0 0.0
0.75  22.2 29.2 27.1 21.5 70.8 0.740 0.777 0.04770 494.17 0.0 13.1 0.0 71.3 0.0 0.7 99.3 0.0
1.0  22.2 30.3 27.9 19.6 69.7 0.732 0.803 0.05316 575.80 0.0 13.1 0.0 28.0 24.9 14.0 0.0 0.0

## All 60 systems

### ai_only_bridge

| gate | b | aW | aS | aC | aD | aH | P(W=C) | P(W=D) | E_phi_s | E_Phi | dominant complex | complexes (mass %) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AND | 0.0 | 26.7 | 25.0 | 26.7 | 21.6 | 75.0 | 0.789 | 0.500 | 0.00000 | 7.492 | D + WSC | D 100.0, WSC 71.4, WC 28.6 |
| AND | 0.25 | 25.1 | 27.6 | 25.1 | 22.2 | 72.4 | 0.773 | 0.722 | 0.01799 | 23.537 | D + WC | D 100.0, WC 79.6, WSC 18.3, SC 1.1, WS 1.1 |
| AND | 0.5 | 23.6 | 29.6 | 23.6 | 23.2 | 70.4 | 0.767 | 0.767 | 0.03597 | 54.996 | SD + WC | WC 88.4, SD 64.0, D 36.0, WSC 9.2, SC 1.2, WS 1.2 |
| AND | 0.75 | 23.4 | 31.8 | 23.4 | 21.4 | 68.2 | 0.760 | 0.787 | 0.04556 | 56.020 | SD + WC | WC 89.8, SD 85.1, D 14.9, WSC 10.2 |
| AND | 1.0 | 23.5 | 34.4 | 23.5 | 18.6 | 65.6 | 0.747 | 0.798 | 0.03969 | 43.026 | SD + WC | SD 89.6, WC 89.6, WSC 10.4 |
| OR | 0.0 | 26.7 | 25.0 | 26.7 | 21.6 | 75.0 | 0.789 | 0.500 | 0.00000 | 7.410 | D + WSC | D 100.0, WSC 71.4, WC 28.6 |
| OR | 0.25 | 25.1 | 27.6 | 25.1 | 22.2 | 72.4 | 0.773 | 0.722 | 0.01799 | 23.537 | D + WC | D 100.0, WC 79.6, WSC 18.3, SC 1.1, WS 1.1 |
| OR | 0.5 | 23.6 | 29.6 | 23.6 | 23.2 | 70.4 | 0.767 | 0.767 | 0.03597 | 54.996 | SD + WC | WC 88.4, SD 64.0, D 36.0, WSC 9.2, SC 1.2, WS 1.2 |
| OR | 0.75 | 23.4 | 31.8 | 23.4 | 21.4 | 68.2 | 0.760 | 0.787 | 0.04556 | 56.020 | SD + WC | WC 89.8, SD 85.1, D 14.9, WSC 10.2 |
| OR | 1.0 | 23.5 | 34.4 | 23.5 | 18.6 | 65.6 | 0.747 | 0.798 | 0.03969 | 43.638 | SD + WC | SD 89.6, WC 89.6, WSC 10.4 |
| XOR | 0.0 | 25.4 | 29.2 | 25.4 | 20.1 | 70.8 | 0.691 | 0.500 | 0.00000 | 9.963 | D + WC | D 100.0, WC 45.3, WSC 39.3, SC 7.7, WS 7.7 |
| XOR | 0.25 | 24.7 | 30.8 | 24.7 | 19.8 | 69.2 | 0.684 | 0.636 | 0.01236 | 17.915 | D + WC | D 100.0, WC 47.5, WSC 36.9, SC 7.8, WS 7.8 |
| XOR | 0.5 | 23.8 | 32.3 | 23.8 | 20.2 | 67.7 | 0.685 | 0.690 | 0.02468 | 30.603 | D + WC | D 95.6, WC 48.1, WSC 36.6, SC 7.6, WS 7.6, SD 4.4 |
| XOR | 0.75 | 23.6 | 34.4 | 23.6 | 18.4 | 65.6 | 0.687 | 0.724 | 0.03645 | 24.765 | SD + WC | D 53.1, WC 48.8, SD 46.9, WSC 36.3, SC 7.5, WS 7.5 |
| XOR | 1.0 | 23.4 | 36.3 | 23.4 | 16.9 | 63.7 | 0.685 | 0.749 | 0.04687 | 13.391 | SD + WC | SD 69.0, WC 69.0, WSC 31.0 |
| MAJORITY | 0.0 | 25.2 | 32.4 | 25.2 | 17.1 | 67.6 | 0.800 | 0.500 | 0.00000 | 22.147 | D + WSC | D 100.0, WSC 74.0, WC 26.0, S 20.0 |
| MAJORITY | 0.25 | 23.8 | 33.1 | 23.8 | 19.4 | 66.9 | 0.786 | 0.736 | 0.01795 | 694.724 | D + WC | D 100.0, WC 87.6, S 21.4, WSC 12.4 |
| MAJORITY | 0.5 | 22.5 | 33.7 | 22.5 | 21.4 | 66.4 | 0.782 | 0.783 | 0.03584 | 1945.886 | SD + WC | WC 92.2, SD 78.0, D 22.0, WSC 7.8, S 5.6 |
| MAJORITY | 0.75 | 22.5 | 34.9 | 22.5 | 20.2 | 65.1 | 0.776 | 0.803 | 0.04364 | 1930.806 | SD + WC | WC 100.0, SD 93.9, D 6.1 |
| MAJORITY | 1.0 | 22.5 | 36.8 | 22.5 | 18.2 | 63.2 | 0.766 | 0.814 | 0.03296 | 1242.582 | SD + WC | SD 100.0, WC 100.0 |

### direct_human_liaison_bridge

| gate | b | aW | aS | aC | aD | aH | P(W=C) | P(W=D) | E_phi_s | E_Phi | dominant complex | complexes (mass %) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AND | 0.0 | 26.7 | 25.0 | 26.7 | 21.6 | 75.0 | 0.789 | 0.500 | 0.00000 | 7.492 | D + WSC | D 100.0, WSC 71.4, WC 28.6 |
| AND | 0.25 | 25.1 | 24.1 | 28.3 | 22.4 | 75.9 | 0.764 | 0.709 | 0.01740 | 32.547 | D + WC | D 100.0, WC 88.9, WSC 6.6, SC 2.7, WS 1.9 |
| AND | 0.5 | 23.6 | 22.9 | 30.1 | 23.4 | 77.1 | 0.754 | 0.759 | 0.03477 | 97.787 | D + WC | D 93.5, WC 82.7, WSC 7.1, CD 6.5, SC 3.8, WS 3.5 |
| AND | 0.75 | 23.1 | 22.8 | 32.0 | 22.0 | 77.2 | 0.742 | 0.786 | 0.04370 | 81.597 | CD | CD 84.6, WS 18.3, D 15.4, WC 7.9, WSC 7.6 |
| AND | 1.0 | 22.9 | 22.5 | 34.7 | 19.9 | 77.5 | 0.718 | 0.807 | 0.03715 | 39.455 | CD | CD 92.9, WS 19.9, WSC 7.1 |
| OR | 0.0 | 26.7 | 25.0 | 26.7 | 21.6 | 75.0 | 0.789 | 0.500 | 0.00000 | 7.410 | D + WSC | D 100.0, WSC 71.4, WC 28.6 |
| OR | 0.25 | 25.1 | 24.1 | 28.3 | 22.4 | 75.9 | 0.764 | 0.709 | 0.01740 | 32.547 | D + WC | D 100.0, WC 88.9, WSC 6.6, SC 2.7, WS 1.9 |
| OR | 0.5 | 23.6 | 22.9 | 30.1 | 23.4 | 77.1 | 0.754 | 0.759 | 0.03477 | 97.366 | D + WC | D 93.5, WC 82.7, WSC 7.1, CD 6.5, SC 3.8, WS 3.5 |
| OR | 0.75 | 23.1 | 22.8 | 32.0 | 22.0 | 77.2 | 0.742 | 0.786 | 0.04370 | 81.597 | CD | CD 84.6, WS 18.3, D 15.4, WC 7.9, WSC 7.6 |
| OR | 1.0 | 22.9 | 22.5 | 34.7 | 19.9 | 77.5 | 0.718 | 0.807 | 0.03715 | 39.455 | CD | CD 92.9, WS 19.9, WSC 7.1 |
| XOR | 0.0 | 25.4 | 29.2 | 25.4 | 20.1 | 70.8 | 0.691 | 0.500 | 0.00000 | 9.963 | D + WC | D 100.0, WC 45.3, WSC 39.3, SC 7.7, WS 7.7 |
| XOR | 0.25 | 24.3 | 28.1 | 26.8 | 20.8 | 71.9 | 0.663 | 0.615 | 0.01167 | 40.936 | D + WSC | D 100.0, WSC 34.8, WS 31.5, WC 25.4, SC 8.3 |
| XOR | 0.5 | 23.1 | 26.7 | 28.0 | 22.2 | 73.3 | 0.647 | 0.661 | 0.02270 | 124.517 | D + WSC | D 76.5, WS 40.7, WSC 32.5, CD 23.5, WC 14.0, SC 12.8 |
| XOR | 0.75 | 22.2 | 27.0 | 29.2 | 21.6 | 73.0 | 0.629 | 0.694 | 0.03276 | 127.804 | CD + WS | CD 65.9, WS 65.9, D 34.1, WSC 30.1, SC 4.0 |
| XOR | 1.0 | 21.1 | 27.5 | 30.4 | 21.0 | 72.5 | 0.596 | 0.729 | 0.04062 | 97.770 | CD + WS | CD 77.2, WS 77.2, WSC 22.8 |
| MAJORITY | 0.0 | 25.2 | 32.4 | 25.2 | 17.1 | 67.6 | 0.800 | 0.500 | 0.00000 | 22.147 | D + WSC | D 100.0, WSC 74.0, WC 26.0, S 20.0 |
| MAJORITY | 0.25 | 24.0 | 30.8 | 26.7 | 18.5 | 69.2 | 0.775 | 0.716 | 0.01766 | 75.737 | D + WC | D 96.0, WC 93.8, S 22.5, WS 6.2, CD 4.0 |
| MAJORITY | 0.5 | 22.8 | 29.1 | 28.0 | 20.2 | 70.9 | 0.765 | 0.768 | 0.03577 | 177.984 | D + WC | D 95.8, WC 93.7, S 23.5, WS 6.3, CD 4.2 |
| MAJORITY | 0.75 | 22.4 | 29.3 | 29.5 | 18.8 | 70.7 | 0.753 | 0.795 | 0.04372 | 203.987 | CD | CD 85.7, S 21.5, D 14.3, WC 14.3, WS 5.4 |
| MAJORITY | 1.0 | 22.4 | 29.9 | 31.1 | 16.7 | 70.1 | 0.727 | 0.818 | 0.03255 | 138.609 | CD | CD 100.0, S 25.7, WS 4.0 |

### hybrid_ai_and_liaison_bridge

| gate | b | aW | aS | aC | aD | aH | P(W=C) | P(W=D) | E_phi_s | E_Phi | dominant complex | complexes (mass %) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AND | 0.0 | 26.7 | 25.0 | 26.7 | 21.6 | 75.0 | 0.789 | 0.500 | 0.00000 | 7.492 | D + WSC | D 100.0, WSC 71.4, WC 28.6 |
| AND | 0.25 | 24.9 | 26.2 | 27.1 | 21.8 | 73.8 | 0.770 | 0.717 | 0.01753 | 27.577 | D + WC | D 100.0, WC 87.6, WSC 7.3, WS 3.1, SC 2.0 |
| AND | 0.5 | 23.2 | 27.0 | 27.3 | 22.5 | 73.0 | 0.765 | 0.767 | 0.03474 | 60.135 | D + WC | D 100.0, WC 86.1, WSC 8.1, WS 3.6, SC 2.2 |
| AND | 0.75 | 22.3 | 27.6 | 27.7 | 22.4 | 72.5 | 0.760 | 0.794 | 0.05204 | 101.156 | D + WC | D 98.7, WC 83.2, WSC 8.8, SC 4.1, WS 3.9, CD 1.3 |
| AND | 1.0 | 22.3 | 28.6 | 28.8 | 20.3 | 71.4 | 0.752 | 0.818 | 0.05683 | 95.148 | SCD | SCD 50.7, WC 32.1, SD 29.6, WSC 9.2, CD 4.0, WS 4.0, SC 3.9 |
| OR | 0.0 | 26.7 | 25.0 | 26.7 | 21.6 | 75.0 | 0.789 | 0.500 | 0.00000 | 7.410 | D + WSC | D 100.0, WSC 71.4, WC 28.6 |
| OR | 0.25 | 24.9 | 26.2 | 27.1 | 21.8 | 73.8 | 0.770 | 0.717 | 0.01753 | 27.577 | D + WC | D 100.0, WC 87.6, WSC 7.3, WS 3.1, SC 2.0 |
| OR | 0.5 | 23.2 | 27.0 | 27.3 | 22.5 | 73.0 | 0.765 | 0.767 | 0.03474 | 60.135 | D + WC | D 100.0, WC 86.1, WSC 8.1, WS 3.6, SC 2.2 |
| OR | 0.75 | 22.3 | 27.6 | 27.7 | 22.4 | 72.5 | 0.760 | 0.794 | 0.05204 | 101.156 | D + WC | D 98.7, WC 83.2, WSC 8.8, SC 4.1, WS 3.9, CD 1.3 |
| OR | 1.0 | 22.3 | 28.6 | 28.8 | 20.3 | 71.4 | 0.752 | 0.818 | 0.05683 | 95.148 | SCD | SCD 50.7, WC 32.1, SD 29.6, WSC 9.2, CD 4.0, WS 4.0, SC 3.9 |
| XOR | 0.0 | 25.4 | 29.2 | 25.4 | 20.1 | 70.8 | 0.691 | 0.500 | 0.00000 | 9.963 | D + WC | D 100.0, WC 45.3, WSC 39.3, SC 7.7, WS 7.7 |
| XOR | 0.25 | 24.5 | 29.7 | 26.1 | 19.8 | 70.3 | 0.675 | 0.626 | 0.01189 | 35.609 | D + WSC | D 100.0, WSC 36.0, WC 34.9, WS 25.3, SC 3.8 |
| XOR | 0.5 | 23.4 | 29.9 | 26.5 | 20.2 | 70.1 | 0.670 | 0.678 | 0.02329 | 69.026 | D + WC | D 100.0, WC 40.0, WSC 35.2, WS 21.2, SC 3.7 |
| XOR | 0.75 | 22.7 | 30.2 | 27.0 | 20.2 | 69.8 | 0.667 | 0.714 | 0.03522 | 98.319 | D + WS | D 100.0, WS 35.7, WSC 34.6, WC 26.3, SC 3.4 |
| XOR | 1.0 | 22.6 | 31.3 | 27.4 | 18.7 | 68.7 | 0.659 | 0.751 | 0.04616 | 80.127 | CD + WS | WS 48.5, CD 46.1, WSC 33.7, SD 17.7, WC 17.7 |
| MAJORITY | 0.0 | 25.2 | 32.4 | 25.2 | 17.1 | 67.6 | 0.800 | 0.500 | 0.00000 | 22.147 | D + WSC | D 100.0, WSC 74.0, WC 26.0, S 20.0 |
| MAJORITY | 0.25 | 23.7 | 32.1 | 25.6 | 18.6 | 67.9 | 0.782 | 0.728 | 0.01762 | 369.797 | D + WSC | D 100.0, WSC 57.5, WC 35.4, S 21.8, WS 7.1 |
| MAJORITY | 0.5 | 22.3 | 31.7 | 25.8 | 20.2 | 68.3 | 0.778 | 0.779 | 0.03497 | 781.726 | D + WC | D 100.0, WC 92.6, S 22.2, WS 7.4 |
| MAJORITY | 0.75 | 21.6 | 31.7 | 26.0 | 20.8 | 68.3 | 0.774 | 0.805 | 0.05151 | 1676.050 | D + WC | D 100.0, WC 92.4, S 22.6, WS 7.6 |
| MAJORITY | 1.0 | 21.6 | 32.6 | 26.6 | 19.2 | 67.4 | 0.767 | 0.827 | 0.05282 | 2032.761 | SCD | SCD 62.2, WC 30.0, SD 22.9, S 7.1, SC 5.8, CD 1.9, WS 1.9 |
