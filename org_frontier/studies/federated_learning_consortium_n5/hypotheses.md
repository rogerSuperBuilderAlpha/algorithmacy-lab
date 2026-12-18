# Pre-Registered Hypotheses: Cross-Institutional Federated Learning Consortium (n = 5)

**Study directory**: `org_frontier/studies/federated_learning_consortium_n5/`  
**Branch**: `study/dec18-federated-learning-n5`  
**Date**: 2026-12-18  
**PyPhi runtime**: IIT 4.0 (`pyphi.new_big_phi.sia`, pinned commit `b78d0e342`; `graphillion` stub disclosed)

## 1. System Model

We model a 5-node cross-institutional federated learning consortium:
- `0: H1` (Hospital / Client 1)
- `1: H2` (Hospital / Client 2)
- `2: A` (Central Aggregator)
- `3: P` (Differential-Privacy Accountant / Clipping Gate)
- `4: U` (Downstream Model User / Clinical Consumer)

### Propagation Rules
For any input tuple $x$, we evaluate three binary update-aggregation rules $g \in \{\text{AND}, \text{XOR}, \text{MAJ}\}$:
- `AND(x)`: $1$ if all inputs are $1$, else $0$.
- `XOR(x)`: $(\sum x) \bmod 2$.
- `MAJ(x)`: $1$ if $\sum x > |x|/2$, $0$ if $\sum x < |x|/2$, and $0.5$ on exact even-arity ties (symmetric diffusion voter).

With baseline channel noise $\varepsilon = 0.05$, every deterministic probability $q \in [0, 1]$ maps to $(1 - 2\varepsilon) q + \varepsilon$ so all $2^5 = 32$ states are strictly reachable.

### Parameterized Architectures
Two governance parameters govern the exact state-by-node TPM, strictly mirror-symmetric under the hospital-swap permutation $\sigma = (1, 0, 2, 3, 4)$ ($H_1 \leftrightarrow H_2$):
- $dp \in [0, 1]$: **differential-privacy / clipping bottleneck strength** (how heavily `P` gates `A` and clips raw hospital gradients).
- $v \in [0, 1]$: **peer cross-silo & downstream user-validation feedback** (how strongly `H1` and `H2` incorporate peer hospital states and clinical user `U` feedback).

Exact node transition probabilities (before $\varepsilon$-noise):
- **$H_1$**: $q(H_1' = 1) = (1 - v)\,g(H_1, A) + v\,g(A, H_2, U)$
- **$H_2$**: $q(H_2' = 1) = (1 - v)\,g(H_2, A) + v\,g(A, H_1, U)$
- **$A$**: $q(A' = 1) = (1 - dp)\,g(H_1, H_2) + dp\,g(A, P)$
- **$P$**: $q(P' = 1) = (1 - dp)\,P + dp\,g(A, P)$
- **$U$**: $q(U' = 1) = g(A, U)$

We always construct the exact sparse connectivity matrix `cm` from the non-zero structural edges of $(dp, v)$.

### Structural Regimes
- At $v = 0.0$, `U` has only the incoming edge `A -> U` (plus `U -> U`) and no outgoing edges to $\{H_1, H_2, A, P\}$, providing an exact **`U`-decoupled control**.
- At $dp = 0.0$, `P` is isolated (`P -> P` only); at $dp = 1.0$, $\{A, P\}$ forms a closed 2-node accounting loop with no incoming edges from $\{H_1, H_2, U\}$.
- For $dp \in (0, 1)$ and $v > 0$, all 5 nodes $\{H_1, H_2, A, P, U\}$ form a single strongly connected component.

### Parameter Grid (36 Core Systems + 3 High-Noise Collapse Controls = 39 Systems)
Across all 3 rules (`AND`, `XOR`, `MAJ`) at $\varepsilon = 0.05$, we evaluate a complete $4 \times 3$ rectangular grid (12 cells $\times 3 = 36$ core systems, $36 \times 32 = 1{,}152$ core system-states):
- $dp \in \{0.0, 0.25, 0.50, 1.0\}$
- $v \in \{0.0, 0.50, 1.0\}$

Plus **3 high-noise collapse controls** at $(dp = 0.50, v = 1.0, \varepsilon = 0.50)$ across `AND`, `XOR`, and `MAJ` (96 control system-states).

## 2. Structural Controls

- **C1 (`U`-Decoupled Control, $v = 0.0$)**: Across all 12 systems with $v = 0.0$ (384 system-states), downstream user `U` inclusion $= 0.0\%$ and $\max(0, \Phi_5) = 0.0$ (within $10^{-12}$).
- **C2 ($H_1 \leftrightarrow H_2$ Mirror-Symmetry Control)**: Across all 36 core systems, under $\sigma = (1, 0, 2, 3, 4)$, every untied positive-$\Phi$ subset evaluation satisfies $|\Phi(s, M) - \Phi(\sigma(s), \sigma(M))| \le 10^{-10}$ (any ULP-level tie-breaking deviation is logged as a PyPhi audit finding).
- **C3 (High-Noise Collapse Control, $\varepsilon = 0.50$)**: At $(dp = 0.50, v = 1.0, \varepsilon = 0.50)$, $\max(0, \Phi) = 0.0$ (within $10^{-12}$) across all 32 states and all strongly connected subsets of size $\ge 2$ for all 3 rules.

## 3. Falsifiable Pre-Registered Hypotheses

- **H1 (Full Privacy-Bottleneck `{A, P}` Capture)**: At full DP clipping with no validation ($dp = 1.0, v = 0.0$), $100\%$ of positive-$\Phi$ states across all 3 rules (`AND`, `XOR`, `MAJ`) are captured exclusively by the aggregator-accountant dyad $\{A, P\}$, with $0.0\%$ inclusion for `H1`, `H2`, and `U`.
- **H2 (Partial DP Bottleneck Traps Integration Internally Without Validation)**: Across the partial-bottleneck, no-validation cells ($dp \in \{0.25, 0.50\}, v = 0.0$), internal capture (maximal complex $\subseteq \{A, P\}$ or $\subseteq \{H_1, H_2, A\}$, excluding both 4-node $\{H_1, H_2, A, P\}$ integration and downstream user `U`) accounts for $> 50\%$ of positive-$\Phi$ states on at least 2 of the 3 rules.
- **H3 (Peer/User Validation Unlocks 5-Node Consortium Integration)**: Across the 4 interior strongly connected cells ($dp \in \{0.25, 0.50\}, v \in \{0.50, 1.0\}$), peer cross-silo and user-validation feedback ($v > 0$) unlocks unique 5-node $\{H_1, H_2, A, P, U\}$ maximal-complex wins ($> 0$ states) on at least 2 of the 3 rules, and strictly increases mean downstream user `U` inclusion relative to $v = 0.0$ on all 3 rules.
- **H4 (Parity `XOR` Dominance in 5-Node Integration and User Inclusion)**: Across the 4 interior 5-node cells ($dp \in \{0.25, 0.50\}, v \in \{0.50, 1.0\}$), `XOR` achieves strictly higher mean $\max(0, \Phi_5)$ AND strictly higher mean downstream user `U` inclusion than both `AND` and `MAJ`.
- **H5 ($H_1 \leftrightarrow H_2$ Mirror Symmetry on $\Phi > 0$ vs. Breaks on $\Phi \le 0$ and `maximal_complex()`)**: Across all 36 core systems, untied positive-$\Phi$ subset evaluations obey hospital-swap symmetry $\sigma = (1, 0, 2, 3, 4)$ on $\ge 99\%$ of pairs, while (a) raw negative `sia.phi` evaluations break mirror symmetry on $> 0$ pairs and (b) `pyphi.new_big_phi.maximal_complex()` exhibits deterministic directional bias on exact mirror-tied states.
- **H6 (PyPhi 4.0 Upstream `n = 5` Audit)**: On $n = 5$ federated learning consortium systems, (a) omitting `cm` (`Network(tpm, cm=None)`) causes a $\ge 5\times$ wall-time slowdown on sparse decoupled topologies relative to passing the exact sparse `cm`, and (b) at least 3 distinct, empirically grounded PyPhi 4.0 upstream bugs, numerical/tie-breaking quirks, or API ergonomics issues with exact `file:line` references and minimal reproducers are logged in `results/pyphi_audit.json`.
