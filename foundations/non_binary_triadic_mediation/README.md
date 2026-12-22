# Beyond Binary: Ternary (q=3) Algorithmic Mediation ({0: Reject, 1: Defer, 2: Approve}, IIT 4.0 2026)

This foundations study extends the canonical $n=3$ triadic coordination spectrum `(W, S, C)` beyond binary units ($q=2$, 8 states) to native **ternary ($q=3$, 27 states)** substrates in PyPhi 2.0 (`Substrate(marginals=..., alphabet=3)`, `IIT_4_0_2026`) across symmetric depolarization noise $\epsilon \in \{0.05, 0.10, 0.15\}$:

1. `ternary_literacy_moderator`: `W'=W, S'=W, C'=S` (unidirectional $W \to S \to C$ moderator)
2. `ternary_consensus_min`: `W'=S, S'=min(W, C), C'=S` (ternary analog of `AND`)
3. `ternary_median_compromise`: `W'=S, S'=(W + C + 1) // 2, C'=S` (round-half-up `Defer` compromise: `0.5->1, 1.5->2`)
4. `ternary_modular_parity`: `W'=S, S'=(W + C) mod 3, C'=S` (ternary analog of `XOR`)

We also evaluate matched $q=2$ binary reference triads (`binary_literacy_moderator`, `binary_consensus_and`, `binary_modular_xor`) at identical $\epsilon$ to measure exact **alphabet-size scaling ($q=2 \to q=3$)**, and document PyPhi 2.0's current `macro.complexes` binary-only limitation and validation-order inconsistency on $q=3$ substrates.

## Key Takeaway
- **Literacy vs Algorithmacy separation holds identically at $q=3$:** `ternary_literacy_moderator` has $\mathbb{E}_\pi[\varphi_s]=0$ across all 27 states, whereas all three reciprocal algorithmic mediators have strictly positive $\mathbb{E}_\pi[\varphi_s]$, peaking at **`0.34821`** for `ternary_modular_parity` at $\epsilon=0.10$ (Goldilocks stochastic resonance).
- **Adding a `Defer` compromise state (`ternary_median_compromise`) yields a 5.0x jump** in micro integration over `ternary_consensus_min` ($0.15977$ vs $0.03186$ at $\epsilon=0.05$, with **90.4%** positive-state mass) and the highest mean distinction count ($|D|=3.71$).
- **Alphabet scaling ($q=2 \to q=3$) is gate-dependent:** consensus (`AND -> min`) **more than doubles (+115%)** in $\mathbb{E}_\pi[\varphi_s]$ and scales **1.51x** in $\mathbb{E}_\pi[\Phi]$ (tracking $\log_2 3 \approx 1.585$), whereas modular parity (`XOR -> mod 3`) is nearly invariant at $\epsilon=0.05$ ($0.20091 \to 0.20063$) and gains **+12.7% to +17.6%** noise resilience at $\epsilon \in \{0.10, 0.15\}$.

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`.
