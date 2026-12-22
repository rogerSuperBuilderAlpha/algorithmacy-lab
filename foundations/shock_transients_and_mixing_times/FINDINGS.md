# Findings: Non-Stationary Shock Transients, Spectral Mixing Times & `pyphi.dynamics` Trajectory Analysis

## Overview
We evaluate exact state-level macro causal emergence (`pyphi.macro.complexes`, `IIT_4_0_2026`, `wmayner/pyphi` `main` `929093f0`), exact Markov spectral gaps $1 - |\lambda_2|$, spectral mixing times $\tau_{\mathrm{mix}} = -1/\ln|\lambda_2|$, 5% TV mixing horizons $t_{95}$, and exact discrete-time shock propagation $p^{(t)} = p^{(0)} P^t$ ($t = 0, \dots, 25$) across 15 canonical organizational systems:
- **Family A ($n=3$, $\epsilon = 0.05$):** `oracy_direct_dyad`, `literacy_moderated_dyad`, `algorithmacy_mediator_and`, `algorithmacy_mediator_maj`, `algorithmacy_mediator_xor`.
- **Family B ($n=5$, $\epsilon \in \{0.05, 0.10\}$, orbit-deduplicated):** `majority_ring_n5` (`XOR_d0` undoped MAJ, `AND_d1`, `XOR_d1`, `XOR_d3_spl (1,2,4)`, `XOR_d5`).

## Exact Findings Table

| Family | System | $\epsilon$ | $|\lambda_2|$ | Gap $1-|\lambda_2|$ | $\tau_{\mathrm{mix}}$ | $t_{95}(0^n)$ | $M_{\mathrm{TM}}(\pi)$ | Peak $M_{\mathrm{TM}}(t\ge 1)$ | Overshoot ($t\ge 1$) | Best Shock ($t\ge 1$) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| A ($n=3$) | `oracy_direct_dyad` | 0.05 | 0.9000 | 0.1000 | 9.49 | 26 | 0.0% | 0.0% | 0.0× | — |
| A ($n=3$) | `literacy_moderated_dyad` | 0.05 | 0.9000 | 0.1000 | 9.49 | 24 | 0.0% | 0.0% | 0.0× | — |
| A ($n=3$) | `algorithmacy_mediator_and` | 0.05 | 0.9000 | 0.1000 | 9.49 | 20 | 16.4% | **95.2%** | **5.82×** | `all_one` (@t=1) |
| A ($n=3$) | `algorithmacy_mediator_maj` | 0.05 | 0.9438 | 0.0562 | 17.28 | 41 | 9.5% | 9.5% | 1.00× | `all_zero` (@t=1) |
| A ($n=3$) | `algorithmacy_mediator_xor` | 0.05 | **0.0000** | **1.0000** | **0.05** | **3** | **90.5%** | 90.5% | 1.00× | `all_zero` (@t=1) |
| B ($n=5$) | `XOR_d0` (undoped MAJ) | 0.05 | 0.9883 | 0.0117 | **85.09** | 199 | 0.0% | 0.0% | 0.0× | — |
| B ($n=5$) | `AND_d1` | 0.05 | 0.9850 | 0.0150 | 66.31 | 111 | 11.2% | **95.2%** | **8.51×** | `alternating_shock` (@t=1) |
| B ($n=5$) | `XOR_d1` | 0.05 | 0.9755 | 0.0245 | 40.24 | 88 | 31.6% | 91.6% | 2.90× | `alternating_shock` (@t=1) |
| B ($n=5$) | `XOR_d3_spl` (1,2,4) | 0.05 | 0.8879 | 0.1121 | 8.41 | 23 | **55.7%** | **99.1%** | 1.78× | `all_one` (@t=1) |
| B ($n=5$) | `XOR_d5` (pure XOR) | 0.05 | 0.7551 | 0.2449 | **3.56** | 12 | 0.0% | 0.0% | 0.0× | — |
| B ($n=5$) | `XOR_d0` (undoped MAJ) | 0.10 | 0.9509 | 0.0491 | 19.87 | 48 | 15.5% | 16.7% | 1.08× | `alternating_shock` (@t=2) |
| B ($n=5$) | `AND_d1` | 0.10 | 0.9404 | 0.0596 | 16.28 | 31 | 20.1% | **83.3%** | **4.14×** | `alternating_shock` (@t=1) |
| B ($n=5$) | `XOR_d1` | 0.10 | 0.9168 | 0.0832 | 11.52 | 28 | 36.1% | 76.1% | 2.11× | `alternating_shock` (@t=1) |
| B ($n=5$) | `XOR_d3_spl` (1,2,4) | 0.10 | 0.7662 | 0.2338 | 3.76 | 11 | **48.2%** | **96.6%** | 2.01× | `alternating_shock` (@t=1) |
| B ($n=5$) | `XOR_d5` (pure XOR) | 0.10 | 0.5515 | 0.4485 | **1.68** | 6 | 0.0% | 0.0% | 0.0× | — |

## Key Theoretical Takeaways
1. **Deadbeat Spectral Mixing in the Parity Mediator (`n=3`):** `algorithmacy_mediator_xor` has $|\lambda_2| = 0.0000$ ($\gamma = 1.0000$, $t_{95} = 3$ steps) — it flushes arbitrary initial shocks in 3 steps while maintaining 90.5% stationary `TRUE_MACRO` probability. By contrast, `algorithmacy_mediator_and` mixes slowly ($\tau_{\mathrm{mix}} = 9.49$, $t_{95} = 20$) and exhibits a **5.82× dynamical overshoot** ($95.2\%$ at $t=1$ vs $16.4\%$ stationary) after an `all_one` shock.
2. **XOR Doping Collapses Mixing Time 24× (and Opens a Transient Macro Window):** On the $n=5$ majority ring at $\epsilon = 0.05$, undoped `MAJ` is metastably locked ($\tau_{\mathrm{mix}} = 85.09$, $t_{95} = 199$). Progressive XOR doping collapses $\tau_{\mathrm{mix}}$ monotonically: $85.09 \to 40.24 \to 8.41 \to 3.56$ (24× speedup; 12× at $\epsilon = 0.10$). Meanwhile, weakly doped rings (`AND_d1` at $\epsilon = 0.05$) show massive **8.51× dynamical shock overshoot** ($95.2\%$ at $t=1$ vs $11.2\%$ stationary) that decays over $>25$ steps, whereas `XOR_d3_spl` combines fast relaxation ($\tau_{\mathrm{mix}} = 8.41$) with both high stationary ($55.7\%$) and near-unity transient ($99.1\%$) macro emergence.

## `pyphi.dynamics` & `TrajectoryAnalysis` Audit (2 PyPhi 2.0 Bugs Found)
Simulated 25-step organizational trajectories via `pyphi.dynamics.simulate` (including mediator clamping `clamp={"S": 1}`), analyzed with `pyphi.analysis.analyze_trajectory` (`compute="sia"` and `"ces"`), `to_pandas()`, and step-by-step `pyphi.actual.account`. Two PyPhi 2.0 bugs were uncovered and logged with standalone reproducer `repros/repro_wave96_dynamics_2d_tpm_and_trajectory_save.py`:
1. **`pyphi.dynamics.{simulate,settle,mean_dynamics}` 2D TPM crash:** Passing a standard 2D state-by-node TPM `(2**N, N)` raises `IndexError: too many indices for array: array is 2-dimensional, but 3 were indexed` (whereas `Substrate` and N-D TPMs succeed).
2. **`TrajectoryAnalysis.save(..., format="json")` unconditional parquet requirement:** Raises `MissingOptionalDependenciesError: Please re-install PyPhi with pyphi[parquet]` even when `format="json"` is explicitly requested.
