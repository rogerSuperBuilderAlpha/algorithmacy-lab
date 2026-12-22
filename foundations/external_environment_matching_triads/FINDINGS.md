# Findings: The Internal-Cooption vs. External-Responsiveness Pareto Trade-Off

**Wave 103A** | PyPhi `2.0.0rc5.dev206+g929093f0` | `pyphi.matching` / `IIT_4_0_2026` | Exact perceptual matching & internal stationary macro emergence (6 triads × $epsilon in {0.05, 0.10}$, 6.3s total).

## Summary Table

| Triad | $epsilon$ | $mathcal{M}_{	ext{corr}}$ ($k=2,	au=1$) | $mathcal{M}_{	ext{corr}}$ ($k=2,	au=2$) | $mathcal{M}_{	ext{bias}}$ ($k=2,	au=1$) | $mathbb{E}[Phi_{	ext{corr}}]$ | $mathbb{E}[Phi_{	ext{iid}}]$ | Internal $pi_{	ext{TM}}$ | Internal $mathbb{E}_pi[arphi_s^{	ext{mac}}]$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `oracy_direct_dyad` | 0.05 | +0.2575 | +0.2371 | +0.1249 | 2.6399 | 2.2774 | 0.0% | 0.1480 |
| `oracy_direct_dyad` | 0.10 | +0.2161 | +0.1806 | +0.1048 | 2.3422 | 2.0058 | 0.0% | 0.3040 |
| `literacy_moderated_dyad` | 0.05 | +0.1698 | +0.2816 | +0.3899 | 3.6067 | 3.0694 | 0.0% | 0.1110 |
| `literacy_moderated_dyad` | 0.10 | +0.1540 | +0.1753 | +0.2230 | 3.0258 | 2.6126 | 0.0% | 0.2280 |
| `algorithmacy_mediator_and` | 0.05 | +0.3237 | +0.3210 | +0.4044 | 1.7945 | 1.2153 | 16.4% | 0.0498 |
| `algorithmacy_mediator_and` | 0.10 | +0.2701 | +0.2423 | +0.3360 | 1.6565 | 1.1232 | 18.0% | 0.0887 |
| `algorithmacy_mediator_maj` | 0.05 | **+1.6068** | **+1.0870** | **+0.6566** | **10.7524** | **7.4414** | 9.5% | 0.0864 |
| `algorithmacy_mediator_maj` | 0.10 | **+1.3291** | **+0.7931** | **+0.5420** | **9.8278** | **6.7916** | 0.0% | 0.1414 |
| `algorithmacy_mediator_xor` | 0.05 | +0.2763 | +0.1610 | **-0.1160** | 2.3466 | 1.6977 | 90.5% | **0.3517** |
| `algorithmacy_mediator_xor` | 0.10 | +0.2291 | +0.1230 | **-0.0951** | 2.1387 | 1.5508 | 0.0% | **0.3091** |
| `algorithmacy_mediator_veto` | 0.05 | **-0.1783** | **-0.0365** | **-0.2006** | **0.6844** | **0.7736** | **95.2%** | 0.2284 |
| `algorithmacy_mediator_veto` | 0.10 | **-0.1490** | **-0.0363** | **-0.1677** | **0.6305** | **0.7145** | **91.0%** | 0.2624 |

## Key Findings & Pareto Ranking

1. **Overwhelming External-Matching Champion (`algorithmacy_mediator_maj`):**
   - Achieves $mathcal{M}_{	ext{corr}} = +1.6068$ ($epsilon=0.05$) and $+1.3291$ ($epsilon=0.10$) — **5× higher than `AND` and 5.8× higher than `XOR`** — plus #1 biased-world matching ($+0.6566$) and richest triggered CES ($mathbb{E}[Phi_{	ext{corr}}] = 10.75$ vs $mathbb{E}[Phi_{	ext{iid}}] = 7.44$, $DeltaPhi = +3.31$).
   - Yet internal macro emergence is weak ($pi_{	ext{TM}} = 9.5%$ at $epsilon=0.05$, $0.0%$ at $epsilon=0.10$).

2. **Internal Macro Champion = Pure External Anti-Matcher (`algorithmacy_mediator_veto`, `W_AND_NOT_C`):**
   - Dominates internal macro emergence at both noise levels ($pi_{	ext{TM}} = 95.2%$ at $epsilon=0.05$ and $91.0%$ at $epsilon=0.10$).
   - Yet is **strictly anti-matched to structured external worlds** ($mathcal{M}_{	ext{corr}} = -0.1783 / -0.1490$, $mathcal{M}_{	ext{bias}} = -0.2006 / -0.1677$) and is the **only triad whose triggered $Phi$ is lower in a structured world than in i.i.d. noise** ($0.684 < 0.774$). Because `W & ~C` activates on asymmetric disagreement `(1,0)` — rare in coherent worlds ($0.075$) but common in noise ($0.25$) — veto-mediated internal co-option actively decouples the organization from external reality.

3. **Pareto Knee with Biased-World Fragility (`algorithmacy_mediator_xor`):**
   - At $epsilon=0.05$, `XOR` sits at the Pareto knee ($pi_{	ext{TM}} = 90.5%$, $mathcal{M}_{	ext{corr}} = +0.2763$), tracking symmetric correlation while flipping to **anti-matching** on biased consensus worlds ($mathcal{M}_{	ext{bias}} = -0.1160$). At $epsilon=0.10$, its internal macro emergence collapses to $0.0%$, dropping it off the Pareto frontier.

4. **Pareto Frontier (Internal $pi_{	ext{TM}}$ vs. External $mathcal{M}_{	ext{corr}}$):**
   - **$epsilon = 0.05$:** `MAJ` $	o$ `AND` $	o$ `XOR` $	o$ `VETO` (both `oracy_direct_dyad` and `literacy_moderated_dyad` are strictly Pareto-dominated).
   - **$epsilon = 0.10$:** `MAJ` $	o$ `AND` $	o$ `VETO` (clean 3-point trade-off from pure external responsiveness to pure internal co-option).
