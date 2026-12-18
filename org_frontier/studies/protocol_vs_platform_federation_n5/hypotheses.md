# Pre-Registered Hypotheses: Protocol Federation vs. Walled-Garden Platform Interoperability (n = 5)

**Study directory**: `org_frontier/studies/protocol_vs_platform_federation_n5/`  
**Branch**: `study/dec18-protocol-federation-n5`  
**Date**: 2026-12-18  
**PyPhi runtime**: IIT 4.0 (`pyphi.new_big_phi.sia`, pinned commit `b78d0e342`; `graphillion` stub disclosed)

## 1. System Model

We model a 5-node federated communication system:
- `0: U1` (User 1)
- `1: S1` (Instance / Server 1)
- `2: R` (Shared Protocol Relay, e.g., ActivityPub/ATProto relay)
- `3: S2` (Instance / Server 2)
- `4: U2` (User 2)

### Propagation Rules
For any input tuple $x$, we evaluate three binary message-propagation rules $g \in \{\text{AND}, \text{XOR}, \text{MAJ}\}$:
- `AND(x)`: $1$ if all inputs are $1$, else $0$.
- `XOR(x)`: $(\sum x) \bmod 2$.
- `MAJ(x)`: $1$ if $\sum x > |x|/2$, $0$ if $\sum x < |x|/2$, and $0.5$ on exact even-arity ties (symmetric diffusion voter).

With baseline channel noise $\varepsilon = 0.05$, every deterministic probability $q \in [0, 1]$ maps to $(1 - 2\varepsilon) q + \varepsilon$ so all $2^5 = 32$ states are strictly reachable.

### Parameterized Architectures
Two coupling parameters $f \in [0, 1]$ (relay-mediated federation `S1 <-> R <-> S2`) and $p \in [0, 1]$ (direct peer-server federation `S1 <-> S2`) govern the exact state-by-node TPM (mirror-symmetric under $\sigma: (U_1, S_1, R, S_2, U_2) \leftrightarrow (U_2, S_2, R, S_1, U_1)$):
- **$U_1$**: $q(U_1' = 1) = g(U_1, S_1)$
- **$S_1$**: $q(S_1' = 1) = (1-f)(1-p)\,g(U_1, S_1) + f(1-p)\,g(U_1, R) + (1-f)p\,g(U_1, S_2) + fp\,g(U_1, R, S_2)$
- **$R$**: $q(R' = 1) = f\,g(S_1, S_2) + (1-f)\,R$
- **$S_2$**: $q(S_2' = 1) = (1-f)(1-p)\,g(U_2, S_2) + f(1-p)\,g(U_2, R) + (1-f)p\,g(U_2, S_1) + fp\,g(U_2, R, S_1)$
- **$U_2$**: $q(U_2' = 1) = g(U_2, S_2)$

We always construct the exact sparse connectivity matrix `cm` from the non-zero structural edges of $(f, p)$.

### Parameter Grid (33 Core Systems + 3 High-Noise Controls)
Across all 3 rules (`AND`, `XOR`, `MAJ`) at $\varepsilon = 0.05$, we evaluate 11 architecture points (33 core systems, $33 \times 32 = 1{,}056$ system-states):
1. **Walled Garden**: $(f, p) = (0.0, 0.0)$
2. **Relay-Mediated Federation** ($p = 0.0$): $f \in \{0.25, 0.50, 0.75, 1.0\}$
3. **Direct Peer Federation** ($f = 0.0$): $p \in \{0.25, 0.50, 0.75, 1.0\}$
4. **Hybrid Federation**: $(f, p) \in \{(0.50, 0.50), (1.0, 1.0)\}$

Plus 3 high-noise collapse controls at $(f, p) = (1.0, 1.0), \varepsilon = 0.50$ across all 3 rules.

## 2. Structural Controls

- **C1 (Walled-Garden `R`-Decoupled Control)**: At $(f = 0, p = 0)$ across all 3 rules (96 states), $\Phi_5 = 0.0$, `R` inclusion $= 0.0\%$, and cross-instance $\{U_1, U_2\}$ co-inclusion $= 0.0\%$.
- **C2 (Mirror-Symmetry Control)**: Under $\sigma = (4, 3, 2, 1, 0)$, every untied positive-$\Phi$ subset evaluation across all 33 core systems satisfies $|\Phi(s, M) - \Phi(\sigma(s), \sigma(M))| \le 10^{-10}$.
- **C3 (High-Noise Collapse Control)**: At $\varepsilon = 0.50$, $(f = 1.0, p = 1.0)$, $\max(0, \Phi) = 0.0$ (within $10^{-12}$) across all 32 states and all strongly connected subsets for all 3 rules.

## 3. Falsifiable Pre-Registered Hypotheses

- **H1 (Walled-Garden Silo Fracturing)**: At $(f = 0, p = 0)$, $100\%$ of positive-$\Phi$ states fracture exclusively into local $\{U_1, S_1\}$ and/or $\{S_2, U_2\}$ islands, with $0.0\%$ cross-instance $\{U_1, U_2\}$ co-inclusion and $0.0\%$ relay `R` inclusion across all 3 rules.
- **H2 (Relay-Mediated Infrastructure Capture vs. Full 5-Node Integration)**: Across the relay-mediated sweep ($p = 0, f \in \{0.25, 0.50, 0.75, 1.0\}$), infrastructure-only capture (maximal complex $\subseteq \{S_1, R, S_2\}$, excluding both users) exceeds unique 5-node $\{U_1, S_1, R, S_2, U_2\}$ wins on at least 2 of the 3 rules.
- **H3 (Direct Peer Federation Beats Relay-Mediated Federation on User Co-Inclusion)**: Matched across coupling strengths $c \in \{0.25, 0.50, 0.75, 1.0\}$, direct peer federation $(f = 0, p = c)$ achieves strictly higher mean cross-instance user co-inclusion $\{U_1, U_2\}$ than relay-mediated federation $(f = c, p = 0)$ on at least 2 of the 3 rules.
- **H4 (Parity `XOR` Dominance in Cross-Instance Integration)**: Across all 10 federated architecture cells ($f > 0$ or $p > 0$), `XOR` achieves strictly higher mean cross-instance user co-inclusion $\{U_1, U_2\}$ AND strictly higher mean whole-network $\max(0, \Phi)$ (for the maximal connected component containing both users: $\{U_1, S_1, S_2, U_2\}$ when $f=0$, $\{U_1, S_1, R, S_2, U_2\}$ when $f>0$) than both `AND` and `MAJ`.
- **H5 (Mirror Symmetry on $\Phi > 0$ vs. Breaks on $\Phi \le 0$ and `maximal_complex()`)**: Across all 33 mirror-symmetric core systems, positive-$\Phi$ subset evaluations obey $(U_1, S_1) \leftrightarrow (U_2, S_2)$ mirror symmetry on $\ge 99\%$ of untied positive pairs, while (a) raw negative `sia.phi` evaluations break mirror symmetry on $> 0$ pairs and (b) `pyphi.new_big_phi.maximal_complex()` exhibits deterministic directional bias on exact mirror-tied states.
- **H6 (PyPhi 4.0 Upstream `n = 5` Sparse-CM & Mirror-Tie Audit)**: On $n = 5$ federated systems, (a) omitting `cm` (`Network(tpm, cm=None)`) causes a $\ge 5\times$ wall-time slowdown on sparse walled-garden or direct-peer topologies compared to passing the exact sparse `cm`, and (b) at least 3 distinct, empirically grounded PyPhi 4.0 upstream bugs/ergonomics issues with exact `file:line` references are documented in `results/pyphi_audit.json`.
