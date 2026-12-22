# Findings: Algorithmic Memory, Self-Loops & Stateful Mediators (IIT 4.0 2026)

- **PyPhi commit:** `929093f0d152741ae2c10ad6af809eaf34753a51` (`wmayner/pyphi` `main`)
- **Formalism:** `IIT_4_0_2026`

## Part A: Discrete Stateless vs Stateful Mediators ($epsilon in {0.02, 0.05, 0.10, 0.15}$)

| Gate | $\epsilon$ | $\mathbb{E}_\pi[\varphi_s^{\text{micro}}]$ | $\mathbb{E}_\pi[\varphi_s^{\text{macro}}]$ | `TM` | $\pi_{\text{TM}}$ | $\mathbb{E}_\pi[\Phi]$ | Mean $|D|$ | `S%` (0.05) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `stateless_and` | 0.02 | 0.0056 | 0.0148 | 4/8 | 3.9% | 4.560 | 3.21 | — |
| `stateless_and` | 0.05 | 0.0148 | 0.0498 | 5/8 | 16.4% | 4.123 | 3.15 | 45.3% |
| `stateless_and` | 0.10 | 0.0325 | 0.0887 | 4/8 | 18.0% | 3.456 | 3.07 | — |
| `stateless_and` | 0.15 | 0.0534 | 0.1633 | 2/8 | 17.2% | 2.856 | 2.99 | — |
| `stateful_maj_3` | 0.02 | 0.0219 | 0.0348 | 4/8 | 3.9% | 15.564 | 5.38 | — |
| `stateful_maj_3` | 0.05 | 0.0555 | 0.0864 | 4/8 | 9.5% | 13.602 | 5.22 | 56.1% |
| `stateful_maj_3` | 0.10 | 0.1140 | 0.1414 | 0/8 | 0.0% | 10.754 | 4.96 | — |
| `stateful_maj_3` | 0.15 | 0.1758 | 0.2342 | 0/8 | 0.0% | 8.380 | 4.74 | — |
| `stateless_xor` | 0.02 | 0.0840 | 0.4021 | 4/8 | 96.1% | 2.708 | 1.96 | — |
| `stateless_xor` | 0.05 | 0.2009 | 0.3517 | 4/8 | 90.5% | 2.323 | 1.90 | 49.4% |
| `stateless_xor` | 0.10 | 0.3091 | 0.3091 | 0/8 | 0.0% | 1.796 | 1.82 | — |
| `stateless_xor` | 0.15 | 0.2351 | 0.2351 | 0/8 | 0.0% | 1.385 | 1.75 | — |
| `stateful_parity_3` | 0.02 | 0.0840 | 0.3841 | 4/8 | 96.1% | 1.213 | 1.96 | — |
| `stateful_parity_3` | 0.05 | 0.2009 | 0.3139 | 4/8 | 90.5% | 1.051 | 1.91 | 74.2% |
| `stateful_parity_3` | 0.10 | 0.3091 | 0.3309 | 4/8 | **82.0%** | 0.823 | 1.82 | — |
| `stateful_parity_3` | 0.15 | 0.2351 | 0.2351 | 0/8 | 0.0% | 0.638 | 1.75 | — |
| `stateful_sticky_or` | 0.02 | 0.0000 | 0.0032 | 2/8 | 0.3% | 4.703 | 3.88 | — |
| `stateful_sticky_or` | 0.05 | 0.0000 | 0.0184 | 2/8 | 1.5% | 4.310 | 3.73 | 56.4% |
| `stateful_sticky_or` | 0.10 | 0.0000 | 0.0645 | 2/8 | 4.5% | 3.606 | 3.49 | — |
| `stateful_sticky_or` | 0.15 | 0.0000 | 0.1090 | 0/8 | 0.0% | 2.884 | 3.30 | — |
| `stateful_veto_memory` | 0.02 | 0.0000 | 0.2569 | 6/8 | **98.0%** | 1.372 | 1.94 | — |
| `stateful_veto_memory` | 0.05 | 0.0000 | 0.2520 | 6/8 | **95.3%** | 1.205 | 1.87 | 71.3% |
| `stateful_veto_memory` | 0.10 | 0.0000 | 0.1947 | 4/8 | 23.8% | 0.971 | 1.76 | — |
| `stateful_veto_memory` | 0.15 | 0.0000 | 0.2925 | 0/8 | 0.0% | 0.780 | 1.68 | — |

## Part B: Critical Self-Loop Persistence Cliff ($p_{\text{keep}} \in [0, 0.90]$, $\epsilon=0.05$)
- **`XOR` + inertia:** $\mathbb{E}_\pi[\varphi_s^{\text{macro}}]$ rises from `0.3517` ($p=0$) to peak **`0.4054`** at $p_{\text{keep}}=0.60$ (`73.9%` `TRUE_MACRO` mass), then collapses to **`5.6%`** (`0.1622`) at $p_{\text{keep}}=0.70$ and **`0.0%`** at $p_{\text{keep}}=0.90$ ($p_{\text{keep}}^* \approx 0.60$).
- **`W_AND_NOT_C` + inertia:** $\mathbb{E}_\pi[\varphi_s^{\text{macro}}]$ peaks at **`0.3012`** at $p_{\text{keep}}=0.50$ (`85.0%` `TRUE_MACRO` mass, zero micro $\varphi_s$), then collapses to **`6.1%`** (`0.1412`) at $p_{\text{keep}}=0.60$ and **`0.0%`** at $p_{\text{keep}}=0.90$ ($p_{\text{keep}}^* \approx 0.50$).
- **`AND` + inertia:** micro $\varphi_s$ (`0.0595`) and full-CES $\Phi$ (**`10.081`**, 2.45x stateless `AND`) both peak at $p_{\text{keep}}=0.50$, while `TRUE_MACRO` mass falls to `0.0%` for $p_{\text{keep}} \ge 0.80$ (with a single-state resonant spike `32.4%` at $p_{\text{keep}}=0.70$).
- **Monotonic Actual-Causation Takeover:** Across all three gates, `S%` increases monotonically from `45.3%–49.4%` ($p=0$) to `64.8%–65.1%` ($p=0.90$), demonstrating that excessive algorithmic self-persistence converts emergent triadic mediation into a self-referential silo with high local actual causation but zero macro emergence.
