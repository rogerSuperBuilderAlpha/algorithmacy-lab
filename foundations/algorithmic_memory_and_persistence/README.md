# Algorithmic Memory, Self-Loops & Stateful Mediators (IIT 4.0 2026)

This foundations study evaluates how algorithmic memory and self-loop persistence affect triadic macro causal emergence (`pyphi.macro.complexes`), full CES ($\mathbb{E}_\pi[\Phi]$, $|D|$), and actual causation share (`S%`, `pyphi.actual.account`) on $n=3$ `(W, S, C)` organizations (`W'=S, C'=S`, `IIT_4_0_2026`):

- **Part A (6 Discrete Stateless vs Stateful Gates, $\epsilon \in \{0.02, 0.05, 0.10, 0.15\}$):** `stateless_and`, `stateful_maj_3`, `stateless_xor`, `stateful_parity_3` ($W \oplus S \oplus C$), `stateful_sticky_or` ($S \lor (W \land C)$), and `stateful_veto_memory` ($(W \land \neg C) \oplus S$).
- **Part B (Continuous Self-Loop Persistence Dial $p_{\text{keep}} \in \{0.0, 0.10, \dots, 0.90\}$ at $\epsilon=0.05$):** For `AND`, `XOR`, and `W_AND_NOT_C`, $S$ retains $S_t$ with probability $p_{\text{keep}}$ and updates via $f(W, C)$ with probability $1 - p_{\text{keep}}$ (with channel noise $\epsilon=0.05$ and `cm[S,S]=1` for $p_{\text{keep}}>0$).

## Key Takeaway
- **Stateful parity rescues macro emergence at moderate noise:** at $\epsilon=0.10$, `stateless_xor` collapses to **0.0%** `TRUE_MACRO` mass, whereas `stateful_parity_3` sustains **82.0%** (`S%` rises from 49.4% to **74.2%**). `stateful_veto_memory` reaches **98.0%** ($epsilon=0.02$) and **95.3%** ($epsilon=0.05$) `TRUE_MACRO` mass from zero micro integration.
- **Critical Memory Cliff ($p_{\text{keep}}^* \approx 0.50\text{–}0.60$):** Moderate self-loop inertia **amplifies** macro $\varphi_s$ to a peak (**0.4054** at $p_{\text{keep}}=0.60$ for `XOR`; **0.3012** at $p_{\text{keep}}=0.50$ for `W_AND_NOT_C`; **10.081** full-CES $\Phi$ at $p_{\text{keep}}=0.50$ for `AND`), before triggering a sharp **collapse cliff** above $p_{\text{keep}}^*$ (`XOR`: 73.9% -> **5.6%** at $p_{\text{keep}}=0.70$; `W_AND_NOT_C`: 85.0% -> **6.1%** at $p_{\text{keep}}=0.60$; all 3 -> **0.0%** at $p_{\text{keep}}=0.90$).
- **Bureaucratic Silo Divergence:** Mediator actual causation share `S%` rises **monotonically** from 45–49% ($p=0$) to **65%** ($p=0.90$) even after macro emergence has collapsed to 0%.

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`.
