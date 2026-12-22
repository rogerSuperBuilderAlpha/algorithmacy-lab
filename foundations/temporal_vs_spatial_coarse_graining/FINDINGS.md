# Findings: Spatial vs. Temporal Coarse-Graining Duality ($P^\tau$, $\tau \in \{1..5\}$)

## Overview
We evaluate pure temporal coarse-graining ($\mathbb{E}_\pi[\varphi_s^{\mathrm{micro}}(\tau)]$), joint spatiotemporal macro emergence ($\mathbb{E}_\pi[\varphi_s^{\mathrm{macro}}(\tau)]$, $\pi_{\mathrm{TM}}(\tau)$), full CES structure ($\mathbb{E}_\pi[\Phi(\tau)]$, mean $|D(\tau)|$), and conditional-independence breakdown ($\Delta_{\mathrm{CI}}(\tau) = \max_{i,j}|P^\tau_{ij} - P^{\tau,\mathrm{CI}}_{ij}|$) across **6 canonical organizational architectures** and 5 cadences $\tau \in \{1,2,3,4,5\}$ under `IIT_4_0_2026` (`wmayner/pyphi` `main` `929093f0`):
- $n=3$ triads ($\epsilon \in \{0.05, 0.10\}$): `oracy_direct_dyad`, `literacy_moderated_dyad`, `algorithmacy_mediator_and`, `algorithmacy_mediator_maj`, `algorithmacy_mediator_xor`.
- $n=5$ ring ($\epsilon = 0.05$, 20-orbit deduplicated): `XOR_d1_majority_ring_n5`.

## Exact Findings Table ($\epsilon = 0.05$, All 6 Architectures × $\tau \in \{1..5\}$)

| Architecture | $\tau$ | $\Delta_{\mathrm{CI}}$ | $\mathbb{E}_\pi[\varphi_s^{\mathrm{micro}}]$ | $\mathbb{E}_\pi[\varphi_s^{\mathrm{macro}}]$ | $\pi_{\mathrm{TM}}$ | $\mathbb{E}_\pi[\Phi]$ | Mean $|D|$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `oracy_direct_dyad` ($n=3$) | 1 / 2 / 3 / 4 / 5 | **0.0000** all $\tau$ | 0.0000 all $\tau$ | 0.148 / 0.144 / 0.420 / 0.272 / **0.661** | 0.0% all $\tau$ | 5.278 → 3.194 | 3.00 |
| `literacy_moderated_dyad` ($n=3$) | 1 / 2 / 3 / 4 / 5 | 0.000 → 0.145 | 0.0000 all $\tau$ | 0.111 / 0.145 / 0.308 / 0.276 / **0.350** | 0 / 0 / 0 / 0 / **20.6%** | 4.586 → 2.191 | 3.34 → 2.58 |
| `algorithmacy_mediator_and` ($n=3$) | 1 | 0.0000 | 0.01482 | 0.04980 | 16.4% | 4.123 | 3.15 |
| `algorithmacy_mediator_and` ($n=3$) | 2 | 0.0365 | **0.00000** | 0.10174 | 0.0% | **4.166** | 3.15 |
| `algorithmacy_mediator_and` ($n=3$) | 3 | 0.0873 | **0.03028** (2.04×) | 0.06097 | 6.9% | 3.131 | 3.06 |
| `algorithmacy_mediator_and` ($n=3$) | 4 | 0.1074 | **0.00000** | **0.17724** | 0.0% | 2.959 | 3.06 |
| `algorithmacy_mediator_and` ($n=3$) | 5 | 0.1323 | **0.03597** (**2.43×**) | 0.06931 | 6.9% | 2.396 | 3.06 |
| `algorithmacy_mediator_maj` ($n=3$) | 1 | 0.0000 | 0.05550 | 0.08637 | 9.5% | 13.602 | 5.22 |
| `algorithmacy_mediator_maj` ($n=3$) | 2 | 0.0400 | **0.00000** | 0.12653 | **25.0%** | **16.208** | 4.97 |
| `algorithmacy_mediator_maj` ($n=3$) | 3 | 0.0899 | **0.13868** (**2.50×**) | 0.18612 | 0.0% | 10.737 | 4.68 |
| `algorithmacy_mediator_maj` ($n=3$) | 4 | 0.1068 | **0.00000** | **0.25609** | 0.0% | 13.257 | 4.12 |
| `algorithmacy_mediator_maj` ($n=3$) | 5 | 0.1378 | 0.11742 (2.12×) | 0.19323 | 0.0% | 7.384 | 4.68 |
| `algorithmacy_mediator_xor` ($n=3$) | 1 | 0.0000 | **0.20091** | **0.35172** | **90.5%** | **2.323** | 1.90 |
| `algorithmacy_mediator_xor` ($n=3$) | 2 | 0.0333 | **0.00000** | 0.28638 | **90.5%** | 1.462 | 0.91 |
| `algorithmacy_mediator_xor` ($n=3$) | 3 / 4 / 5 | 0.0820 | **0.00000** | **0.00000** | **0.0%** | **0.000** | **0.00** |
| `XOR_d1_majority_ring_n5` ($n=5$) | 1 / 2 / 3 / 4 / 5 | 0.000 → **0.2007** | 0.0000 all $\tau$ | 0.124 / **0.132** / 0.110 / 0.126 / 0.112 | **31.6%** / 25.5% / 1.1% / 6.6% / 0.4% | — | — |

## Key Theoretical Takeaways & Optimal Decision Cadences $\tau^*$
1. **Bipartite Even/Odd Cadence Resonance & Pure Temporal Causal Emergence:** Because the canonical `W-S-C` mediator is a bipartite star (`{W,C} <-> {S}`), **even cadences ($\tau = 2, 4$) decouple the two halves**, collapsing full-triad $\mathbb{E}_\pi[\varphi_s^{\mathrm{micro}}(2k)] = 0.00000$ for ALL three mediators (`AND`, `MAJ`, `XOR`). At **odd cadences**, `AND` and `MAJ` re-couple with strong **pure temporal causal emergence**: $\tau^*_{\mathrm{micro}} = 5$ for `AND` (**2.43×** over $\tau=1$: `0.03597` vs `0.01482`) and $\tau^*_{\mathrm{micro}} = 3$ for `MAJ` (**2.50×** over $\tau=1$: `0.13868` vs `0.05550`).
2. **Deadbeat Parity Collapse of `XOR` at $\tau \ge 3$:** `algorithmacy_mediator_xor` retains its 90.5% macro complex across $\tau = 2$ via spatial coarse-graining even as micro $\varphi_s$ vanishes, then suffers **complete obliteration** ($\varphi_s = 0$, $\Phi = 0$, $|D| = 0$) for all $\tau \ge 3$ (matching its deadbeat $|\lambda_2| = 0$ mixing time). Its optimal decision cadence is strictly $\tau^* = 1$.
3. **SBS vs. SBN & PyPhi 2.0 Bug Watch:** `oracy_direct_dyad` is the only architecture that preserves exact conditional independence ($\Delta_{\mathrm{CI}} = 0$) for all $\tau$; every mediated/coupled system breaks CI immediately at $\tau = 2$ ($\Delta_{\mathrm{CI}} \in [0.033, 0.201]$). Auditing `pyphi.timescale` uncovered an ergonomics/correctness mismatch (`repros/repro_wave100_timescale_sbs_ci_mismatch.py`): `timescale.run_tpm(tpm, 2)` raises `ConditionallyDependentError` advising `dense_time(...)`, which ALSO raises `ConditionallyDependentError` in `Substrate(P2)`; overriding `validate_conditional_independence=False` silently marginalizes `P2` to `state_by_state2state_by_node(P2)` (`max diff = 0.0`) with zero warning.
