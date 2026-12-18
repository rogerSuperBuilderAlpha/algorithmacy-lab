# Pre-Registered Hypotheses: Automated Container Port & Vessel Dispatch Triad (`algorithmic_maritime_port_dispatch_n4`)

**Study slug**: `algorithmic_maritime_port_dispatch_n4`  
**Date pre-registered**: 2026-12-18 (committed prior to running any PyPhi experiments)  
**Branch**: `study/dec18-port-dispatch-n4`  
**Environment**: Exact IIT 4.0 via `/workspace/obgs-venv/bin/python` (PyPhi pinned `b78d0e342`; unused `graphillion` stub present in `site-packages`; `site-packages/pyphi/` unmodified, 77 `.py` files pre-run SHA-256 `cefe174c4b2a5828138a52d5a1f3d8bd39575ba248944625003c5bbd7a970b52`).

---

## 1. System Model (`n = 4`)

We model an automated container terminal as a 4-node binary causal network with nodes:

- **`0: V` — Vessel / Carrier** (berth arrival & stowage-change call)
- **`1: C` — Crane / Dockworker Crew** (quay-crane & yard handling mode)
- **`2: T` — Terminal Operating System AI (TOS)** (algorithmic berth/yard/gate dispatcher)
- **`3: D` — Drayage / Trucking Dispatcher** (gate appointment & chassis dispatch)

### Control Parameters
- **TOS automation** $a \in \{0.00, 0.25, 0.50, 0.75, 1.00\}$: degree to which the Terminal Operating System AI (`T`) mediates vessel–drayage coordination and treats the crane crew (`C`) as a downstream actuator rather than an upstream sensor.
- **Direct crew–dispatcher floor radio** $f \in \{0.00, 0.25, 0.50, 0.75, 1.00\}$: strength of the direct bidirectional voice/radio channel `C <-> D` bypassing the TOS AI.
- **Logic rule** $R \in \{\text{AND}, \text{XOR}, \text{MAJ}\}$ for multi-input aggregation:
  - $\text{AND}(x_1, \dots, x_k) = \prod_j x_j$
  - $\text{XOR}(x_1, \dots, x_k) = (\sum_j x_j) \bmod 2$
  - $\text{MAJ}(x_1, \dots, x_k) = 1$ if $\sum_j x_j > k/2$, $0$ if $\sum_j x_j < k/2$, and $0.5$ on exact ties ($\sum_j x_j = k/2$ for even $k$).
- **Symmetric execution noise** $\varepsilon$: baseline $\varepsilon = 0.05$ for the 75-cell main grid ($5 \times 5 \times 3$).

### Pre-Noise Transition Probabilities $p_i^{\text{det}} = P(X_i(t+1)=1 \mid V, C, T, D)$
$$
\begin{aligned}
p_V^{\text{det}} &= (1 - a)\, C + a\, R(T, D) \\
p_C^{\text{det}} &= (1 - f)\big[(1 - a)\, V + a\, T\big] + f\, D \\
p_T^{\text{det}} &= (1 - a)\, R(V, C, D) + a\, R(V, D) \\
p_D^{\text{det}} &= (1 - f)\big[(1 - a)\, R(V, C) + a\, R(V, T)\big] + f\, C
\end{aligned}
$$
With symmetric noise $\varepsilon \in [0, 0.5]$, each node's conditional probability is:
$$p_i = (1 - \varepsilon)\, p_i^{\text{det}} + \varepsilon\, (1 - p_i^{\text{det}}).$$
The explicit connectivity matrix `cm` encodes exact nonzero causal dependencies derived from the analytical equations (no ghost edges in main runs).

### Experimental Design & Controls
1. **Main grid**: 5 × 5 × 3 = 75 cells at $\varepsilon = 0.05$, evaluating all 16 states and all 11 multi-node subsystems (sizes 2, 3, 4) per cell using exact `pyphi.new_big_phi.sia`.
2. **Noise sweep**: $\varepsilon \in \{0.01, 0.05, 0.15, 0.30, 0.50\}$ across 4 corner regimes $(a, f) \in \{(0,0), (1,0), (0.5,0.5), (1,1)\}$ × 3 rules (60 cells, 48 distinct from main grid).
3. **Deterministic anchors**: $\varepsilon = 0.00$ at the same 4 regimes × 3 rules (12 cells).
4. **Controls**:
   - **C1 (`C` decoupled)**: replace `C` with an independent fair coin ($p_C = 0.5$) and marginalize `C` out of `V, T, D` updates. Pass criterion: `C` inclusion is `0.0%` and whole-system clamped $\Phi_4 = 0.0$ across all states and rules.
   - **C2 (Node relabeling invariance on positive states)**: permute node labels $(V, C, T, D) \mapsto (D, T, C, V)$ and verify exact $\Phi$ invariance ($|\Delta\Phi| < 10^{-9}$) on all positive-$\Phi$ subsystems and winning-complex set invariance across representative cells and all 3 rules.
   - **C3 ($\varepsilon = 0.50$ noise collapse)**: verify $\Phi = 0.0$ across all 16 states and all subsystems at $\varepsilon = 0.50$.

---

## 2. Pre-Registered Falsifiable Hypotheses

- **H1 (Automation Expulsion of Crew)**: At full TOS automation without floor radio ($a = 1.0, f = 0.0, \varepsilon = 0.05$), dockworker crew `C` has `0.0%` inclusion in the winning complex across all 3 logic rules (`AND`, `XOR`, `MAJ`), and the automated triad `{V, T, D}` is a winning complex on at least `75%` of positive-$\Phi$ states in every rule.
- **H2 (Floor Radio Restores Crew via Islanding, Not 4-Node Re-integration)**: At full TOS automation with full floor radio ($a = 1.0, f = 1.0, \varepsilon = 0.05$), crew `C` inclusion rises to `100%` of positive-$\Phi$ states across all 3 rules, while unique 4-node `{V, C, T, D}` complex wins remain strictly below `25%` of positive-$\Phi$ states in every rule.
- **H3 (Hybrid Interior Peak for Whole-System Integration)**: Over the 75-cell main grid ($\varepsilon = 0.05$), the maximum mean clamped whole-system $\Phi_4 = \text{mean}(\max(0, \Phi_4))$ occurs at an interior hybrid point ($0 < a < 1$ and $0 < f < 1$) rather than at any of the four extreme corners $(a, f) \in \{(0,0), (0,1), (1,0), (1,1)\}$ for at least 2 of the 3 logic rules.
- **H4 (Logic-Rule Ordering of Whole-System Integration)**: Averaged over all 25 $(a, f)$ cells of the main grid ($\varepsilon = 0.05$), mean clamped whole-system $\Phi_4$ strictly satisfies $\text{XOR} > \text{AND} > \text{MAJ}$.
- **H5 (Monotonic Noise Decay & Collapse)**: Across the noise sweep $\varepsilon \in \{0.01, 0.05, 0.15, 0.30, 0.50\}$ at the 4 tested regimes $\{(0,0), (1,0), (0.5,0.5), (1,1)\}$, mean clamped $\Phi_4$ is monotonically non-increasing in $\varepsilon$ (within $10^{-9}$) for all 12 `(regime, rule)` trajectories and collapses to `0.0` at $\varepsilon = 0.50$.
- **H6 (PyPhi 4.0 Upstream Audit & Integrity)**: Active instrumentation of PyPhi 4.0 (`b78d0e342`) during this study empirically reproduces at least 5 distinct upstream PyPhi 4.0 bugs, edge cases, or performance bottlenecks—each documented with exact `file:line` locations and minimal self-contained reproducers in `results/pyphi_audit.json`—while all 77 files in `site-packages/pyphi/` remain byte-for-byte unmodified (identical SHA-256 before and after).
