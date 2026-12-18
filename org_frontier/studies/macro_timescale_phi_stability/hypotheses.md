# Pre-registered Hypotheses — Macro-Timescale Φ Stability (`macro_timescale_phi_stability`)

**Locked before any study code is written or executed.**
- **Date**: 2026-12-17
- **Branch**: `study/dec17-macro-timescale`
- **Engine**: Exact IIT 4.0 PyPhi pinned at `b78d0e342` (`/workspace/obgs-venv/bin/python`, Python 3.13, with one-file stub `graphillion.py` disclosed).
- **Primary question**: When an organizational coordination system with micro-step Markov TPM $P_1$ is observed at coarser reporting/interaction cadences $k \in \{1, 2, 3, 4\}$ ($P_k = P_1^k$), how stable are IIT-4.0 irreducibility ($\Phi_{\text{MIP}}$) and `maximal_complex` membership, can dyadic ($\Phi = 0$) forms emerge as triadic ($\Phi > 0$) at macro timescales, and how does PyPhi handle conditional-independence violations in $P_k$?

## Experimental Design (Pre-registered)

### 1. Micro-step TPMs and Macro-Timescale Construction
For a binary $n$-node system with micro-step state-by-node TPM $T_1 \in [0, 1]^{2^n \times n}$ (little-endian state ordering):
- **Deterministic regime ($\varepsilon = 0$)**: $T_1 \in \{0, 1\}^{2^n \times n}$. Its state-by-state TPM $P_1 = \text{sbn2sbs}(T_1)$ is a permutation/deterministic transition matrix, so $P_k = P_1^k$ is deterministic and **exactly conditionally independent** for every $k \ge 1$.
- **Noisy regime ($\varepsilon = 0.05$)**: Independent bit-flip execution noise at each micro-step, $T_1^{(\varepsilon)} = (1 - \varepsilon) T_1 + \varepsilon (1 - T_1)$. At $k = 1$, $P_1^{(\varepsilon)} = \text{sbn2sbs}(T_1^{(\varepsilon)})$ is conditionally independent. At $k \in \{2, 3, 4\}$, $P_k^{(\varepsilon)} = (P_1^{(\varepsilon)})^k$ is a mixture over intermediate states and generally **violates conditional independence** across nodes.
  - We measure the exact conditional-independence violation of $P_k^{(\varepsilon)}$ via:
    - $T_k^{\text{proj}} = \text{sbs2sbn}(P_k^{(\varepsilon)})$ (exact node-marginal conditional-independence projection),
    - $P_k^{\text{proj}} = \text{sbn2sbs}(T_k^{\text{proj}})$,
    - $\text{CI}_{L_\infty}(P_k) = \max_{s, s'} |P_k[s, s'] - P_k^{\text{proj}}[s, s']|$,
    - $\text{CI}_{\text{TV}}(P_k) = \max_{s} \tfrac{1}{2} \sum_{s'} |P_k[s, s'] - P_k^{\text{proj}}[s, s']|$.
  - We explicitly test PyPhi's `Network(P_k)` under default `VALIDATE_CONDITIONAL_INDEPENDENCE = True`, under `VALIDATE_CONDITIONAL_INDEPENDENCE = False`, and under explicit `T_k^proj = state_by_state2state_by_node(P_k)`, and compute exact IIT-4.0 $\Phi$ and `maximal_complex` on $T_k^{\text{proj}}$ with full disclosure of the CI projection error.

### 2. Fixed Structural Panels (Zero Peeking)
- **Panel A ($n = 3$, 100 forms, labels `W, S, C`)**:
  1. `strict_mediation` (16 forms): $W' = S, C' = S, S' = g(W, C)$ for all 16 two-input Boolean functions $g \in \{0..15\}$.
  2. `cycles` (12 forms): 4 pure/inverted 3-cycles + 8 cycle-with-self-feedback / joint-cycle forms.
  3. `directive_and_peer` (16 forms): 8 one-sided directive forms ($W' = S, C' = g_C(C, S), S' = g_S(W, C)$) + 8 peer-coupled / majority / veto forms.
  4. `sc_canalizing` (24 forms): 24 canonical strongly-connected threshold, canalizing, and mixed-gate 3-node forms (defined purely structurally, no filtering on $\Phi$).
  5. `seeded_random_n3` (32 forms): deterministic seeded (`seed = 20261217`) 3-node Boolean networks (each node a non-constant 2- or 3-input Boolean gate).
- **Panel B ($n = 4$, 32 forms, labels `P0, P1, P2, S` / `W, S1, S2, C`)**:
  1. `cycles_n4` (8 forms): pure 4-cycle, inverted 4-cycle, 4-cycle with self-OR/AND/XOR, bidirectional 4-rings (OR/AND/XOR).
  2. `star_hubs_n4` (8 forms): 3-party + 1-platform directive hubs ($P_i' = S, S' = g(P_0, P_1, P_2)$ for `AND3, OR3, MAJ3, XOR3, NAND3, NOR3, WEIGHTED_211_Q2, VETO_01_NOT2`).
  3. `two_mediator_n4` (8 forms): 2-party + 2-coupled-mediator stacks ($W' = S_1, C' = S_2$, coupled $S_1', S_2'$).
  4. `seeded_random_n4` (8 forms): deterministic seeded (`seed = 20261217`) 4-node strongly-connected Boolean networks.

- All 132 forms are evaluated across $k \in \{1, 2, 3, 4\}$ at $\varepsilon = 0$ (528 evaluations).
- At $\varepsilon = 0.05$, all 100 $n = 3$ forms and a canonical 16-form $n = 4$ subset (4 per family) are evaluated across $k \in \{1, 2, 3, 4\}$ (464 evaluations), plus CI-violation diagnostics on all 132 forms.

### 3. Metrics
For each $(form, \varepsilon, k)$:
- `max_whole_phi`: $\max_{s \in \{0,1\}^n} \Phi_{\text{MIP}}(\text{whole system}, s)$ (exact IIT 4.0 `new_big_phi.sia`).
- `mean_whole_phi`: mean over all $2^n$ states.
- `is_triadic`: `max_whole_phi > 1e-12`.
- `full_core_any_state`: whether the full $n$-node system achieves the maximum $\Phi > 0$ among all subsystems (including ties) in at least one state.
- `modal_mc_subset`: most frequent `maximal_complex` node-subset across states with $\Phi > 0$ (also recording tie counts to avoid silent PyPhi tie-order bias).

## Explicit Controls

- **C1 (Exact algebraic & period-invariance control)**:
  - For the pure 3-cycle at $\varepsilon = 0$: $P_1^3 = I_8 \implies \text{max\_whole\_phi}(k=3) == 0.0$, and $P_1^4 = P_1 \implies \max_s |\Phi(k=4, s) - \Phi(k=1, s)| < 10^{-12}$.
  - For the pure 4-cycle at $\varepsilon = 0$: $P_1^4 = I_{16} \implies \text{max\_whole\_phi}(k=4) == 0.0$.
  - At $k = 1$ (both $\varepsilon = 0$ and $\varepsilon = 0.05$): $\text{CI}_{L_\infty}(P_1) < 10^{-15}$, and `Network(P_1)` matches `Network(T_1)` in exact `sia.phi` to $< 10^{-12}$ on every state.
- **C2 (Null & strict-mediation bipartite decoupling control)**:
  - `strict_mediation:CONST_0` at $\varepsilon = 0$ has `max_whole_phi == 0.0` for all $k \in \{1, 2, 3, 4\}$.
  - `strict_mediation:AND` at $\varepsilon = 0, k = 2$ has $S'' = S$ completely decoupled from $\{W, C\}$ (zero cross-edges in exact CM), yielding `max_whole_phi == 0.0` across all 8 states.

## Pre-registered Hypotheses

- **H1 (Deterministic triadic collapse at macro timescales)**: Across the combined $n = 3$ and $n = 4$ panels at $\varepsilon = 0$, among forms with `is_triadic == True` at $k = 1$, at least **35%** collapse to `is_triadic == False` ($\Phi = 0$) at $k = 2$, and at least **50%** collapse at one or more macro timescales $k \in \{2, 3, 4\}$.
- **H2 (Bipartite hub decoupling vs. cycle periodicity at $\varepsilon = 0$)**:
  - (a) **100%** of $k = 1$-triadic strict-mediation hubs ($n = 3$ `strict_mediation` and $n = 4$ `star_hubs_n4`) collapse to `max_whole_phi == 0.0` at $k = 2$.
  - (b) Pure $n$-cycles ($n = 3, 4$) remain triadic (`max_whole_phi > 0`) for every $k \in \{1, 2, 3, 4\}$ not divisible by $n$, and collapse to $0$ if and only if $n \mid k$.
- **H3 (No deterministic macro-timescale emergence)**: At $\varepsilon = 0$, among all forms across Panel A and Panel B that have `is_triadic == False` ($\Phi = 0$) at $k = 1$, **0%** emerge with `is_triadic == True` ($\Phi > 0$) at any $k \in \{2, 3, 4\}$. (A single verified deterministic emergent form refutes H3.)
- **H4 (Noise dampens collapse and induces monotonic decay)**: Under $\varepsilon = 0.05$ (evaluated on projected $T_k^{\text{proj}}$):
  - (a) Among forms triadic at $k = 1$, the $k = 2$ collapse rate is lower at $\varepsilon = 0.05$ than at $\varepsilon = 0$ by at least **15 percentage points**.
  - (b) Across Panel A ($n = 3$), median `max_whole_phi` decreases strictly monotonically with timescale: $\text{median}\,\Phi(1) > \text{median}\,\Phi(2) > \text{median}\,\Phi(3) > \text{median}\,\Phi(4)$.
- **H5 (Maximal-complex shrinkage & membership drift with $k$)**: Across all $\varepsilon = 0$ forms with `full_core_any_state == True` at $k = 1$, at least **40%** lose full-core membership at $k = 2$; and among forms that remain `is_triadic == True` at $k = 2$, at least **20%** change their modal `maximal_complex` node-subset membership between $k = 1$ and $k = 2$.
- **H6 (Ubiquitous CI violation of $P^k$ under noise & silent PyPhi projection)**: At $\varepsilon = 0.05, k = 2$, across all 132 forms:
  - (a) At least **70%** produce $P_2 = P_1^2$ with $\text{CI}_{L_\infty}(P_2) > 10^{-8}$ and raise `ConditionallyDependentError` in default `pyphi.Network(P_2)`.
  - (b) Passing `state_by_state2state_by_node(P_2)` to `pyphi.Network(...)` (or disabling `VALIDATE_CONDITIONAL_INDEPENDENCE`) silently accepts **100%** of CI-violating TPMs with **0 warnings**, while the median max-row total-variation error $\text{CI}_{\text{TV}}(P_2)$ across CI-violating forms is at least **0.01**.
- **H7 (PyPhi `tpm.py` validation & edge-inference bugs on macro-timescale TPMs)**:
  - (a) Calling `ExplicitTPM(T_2d).conditionally_independent()` on a 2D state-by-node TPM of shape $(2^n, n)$ raises a NumPy broadcast `ValueError` on **100%** of tested forms.
  - (b) `ExplicitTPM(T_k_proj).infer_cm()` (which uses exact `!=` at `pyphi/tpm.py:473`) infers spurious floating-point edges ($0 < \max|\Delta p| < 10^{-12}$) on at least one $\varepsilon = 0.05$ macro-timescale TPM whose exact analytical $k$-step transition has zero dependence on that source node.
