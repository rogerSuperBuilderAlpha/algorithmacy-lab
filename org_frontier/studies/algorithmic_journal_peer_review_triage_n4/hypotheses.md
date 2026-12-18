# Pre-Registered Hypotheses: Algorithmic Journal Peer Review & Desk-Reject Triage Triad (n = 4)

**Study directory:** `org_frontier/studies/algorithmic_journal_peer_review_triage_n4/`  
**Branch:** `study/dec18-peer-review-n4`  
**Pre-registration status:** Committed prior to running any PyPhi code.

## 1. System Definition

We model an academic journal's manuscript triage and peer-review workflow as a 4-node binary dynamical network $X = (U, E, A, R)$:

- **`0: U` (Author):** Submits manuscript, revises, and responds to editorial/referee decisions.
- **`1: E` (Handling Editor):** Manages desk triage, referee assignment, and final publication disposition.
- **`2: A` (Automated Desk-Reject / Integrity Screener):** Algorithmic screening for scope, plagiarism, papermill signatures, and novelty.
- **`3: R` (Peer Referee):** Independent domain expert providing substantive evaluation and review recommendation.

### Control Parameters

- **Desk-triage automation** $a \in \{0.0, 0.25, 0.50, 0.75, 1.0\}$: degree to which the handling editor delegates desk screening to the automated screener $A$.
- **Editorial/referee override & feedback** $r \in \{0.0, 0.25, 0.50, 0.75, 1.0\}$: degree to which peer refereeing and human editorial override remain coupled into the decision and screener calibration loop.
- **Local update rule** $\text{rule} \in \{\text{AND}, \text{XOR}, \text{MAJ}\}$ on a tuple of $k \in \{2, 3\}$ binary inputs:
  - $\text{AND}(b_1, \dots, b_k) = \mathbb{1}[\sum b_j = k]$
  - $\text{XOR}(b_1, \dots, b_k) = (\sum b_j) \bmod 2$
  - $\text{MAJ}(b_1, \dots, b_k) = \mathbb{1}[\sum b_j \ge \lceil k/2 \rceil]$ (so $k = 2$ is inclusive OR and $k = 3$ is exact 2-of-3 majority).
- **Symmetric execution noise** $\varepsilon$: after computing the clean next-state probability $p_i(x; a, r) \in [0, 1]$, we apply
  $$P(X_i(t+1) = 1 \mid x(t) = x) = (1 - \varepsilon) p_i(x; a, r) + \varepsilon (1 - p_i(x; a, r)).$$

### Regime Corner Rules & Bilinear Mixture

Four institutional corners define the deterministic base updates $f^{(a,r)}_i(x) \in \{0, 1\}$:

1. **Manual desk handling $(a = 0, r = 0)$ — dyad $\{U, E\}$:**
   - $f^{(0,0)}_U = \text{rule}(U, E)$, $f^{(0,0)}_E = \text{rule}(U, E)$, $f^{(0,0)}_A = A$, $f^{(0,0)}_R = R$.
2. **Automated desk-reject without override $(a = 1, r = 0)$ — dyad $\{E, A\}$:**
   - $f^{(1,0)}_U = U$, $f^{(1,0)}_E = \text{rule}(E, A)$, $f^{(1,0)}_A = \text{rule}(E, A)$, $f^{(1,0)}_R = R$.
3. **Traditional peer review $(a = 0, r = 1)$ — triad $\{U, E, R\}$:**
   - $f^{(0,1)}_U = \text{rule}(U, E, R)$, $f^{(0,1)}_E = \text{rule}(U, E, R)$, $f^{(0,1)}_A = A$, $f^{(0,1)}_R = \text{rule}(U, E, R)$.
4. **Human-in-the-loop peer review with automated integrity screening $(a = 1, r = 1)$ — full 4-node $\{U, E, A, R\}$:**
   - $f^{(1,1)}_U = \text{rule}(U, E, R)$ (author revises from editor and referee feedback)
   - $f^{(1,1)}_E = \text{rule}(E, A, R)$ (editor integrates screener flag and referee report)
   - $f^{(1,1)}_A = \text{rule}(U, E, A)$ (screener evaluates manuscript and editor calibration)
   - $f^{(1,1)}_R = \text{rule}(U, A, R)$ (referee evaluates manuscript and screener integrity flag)

For general $(a, r) \in [0, 1]^2$, each node's clean next-state probability is the bilinear convex mixture:
$$p_i(x; a, r) = (1-a)(1-r) f^{(0,0)}_i(x) + a(1-r) f^{(1,0)}_i(x) + (1-a)r f^{(0,1)}_i(x) + a r f^{(1,1)}_i(x).$$

The explicit connectivity matrix $\text{CM}$ sets $\text{CM}[j, i] = 1$ iff $p_i(x; a, r)$ depends on $x_j$ for at least one state $x \in \{0, 1\}^4$.

## 2. Experimental Sweep

1. **Main grid:** $5 \times 5 \times 3 = 75$ cells ($a, r \in \{0.0, 0.25, 0.50, 0.75, 1.0\}$, $\text{rule} \in \{\text{AND}, \text{XOR}, \text{MAJ}\}$, $\varepsilon = 0.05$).
2. **Noise sweep:** 4 anchor corners $(a, r) \in \{(0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0)\} \times 3$ rules $\times \varepsilon \in \{0.01, 0.05, 0.15, 0.30, 0.50\}$ (48 additional non-main-grid networks; 12 curves total when combined with $\varepsilon = 0.0$ and $\varepsilon = 0.05$).
3. **Deterministic corners:** 4 anchor corners $\times 3$ rules at $\varepsilon = 0.0$ (12 networks; evaluated on all reachable states).

For every reachable state of every network, we evaluate all 11 multi-node subsystems ($|S| \ge 2$) with exact `pyphi.new_big_phi.sia()`, clamping negative raw `sia.phi` values to `0.0` for IIT 4.0 $\Phi_s$ complex selection while logging every raw value for the PyPhi 4.0 upstream audit. A subsystem uniquely wins a state if it is the sole maximizer of clamped $\Phi_s > 10^{-12}$ (ties within $10^{-12}$ are recorded as ties; states with $\max \Phi_s \le 10^{-12}$ have no positive complex). Actor inclusion rates are computed over all positive-$\Phi$ states (and also reported over all reachable states).

## 3. Pre-Registered Hypotheses (H1–H6)

- **H1 (Automated desk-reject expulsion):** At $(a = 1.0, r = 0.0, \varepsilon = 0.05)$, the algorithmic-editorial dyad $\{E, A\}$ uniquely wins the maximal complex in $100.0\%$ ($16/16$) of states across all three rules (`AND`, `XOR`, `MAJ`), expelling Author $U$ and Peer Referee $R$ to $0.0\%$ inclusion and yielding mean clamped $\Phi_4 = 0.0$ bits.
- **H2 (Editorial/referee override recovery):** At $(a = 1.0, r = 1.0, \varepsilon = 0.05)$, restoring full editorial/referee override recovers both Author $U$ and Peer Referee $R$ to $\ge 50.0\%$ inclusion in the maximal complex (among positive-$\Phi$ states) across all three rules (`AND`, `XOR`, `MAJ`).
- **H3 (Rule-dependent 4-node integration vs fracture):** At $(a = 1.0, r = 1.0, \varepsilon = 0.05)$, `XOR` achieves $\ge 80.0\%$ unique 4-node $\{U, E, A, R\}$ maximal-complex wins, whereas `AND` and `MAJ` each achieve $< 50.0\%$ unique 4-node wins.
- **H4 (Global rule ordering and zero-override expulsion gradient):** Across the 75-cell main grid ($\varepsilon = 0.05$), mean clamped 4-node $\Phi_4$ strictly orders `XOR > AND > MAJ`, and along the zero-override edge ($r = 0.0$), Author $U$ inclusion falls monotonically from $100.0\%$ at $a = 0.0$ to $0.0\%$ at $a = 1.0$ in all three rules.
- **H5 (Monotonic noise decay):** Across all 12 noise-sweep curves ($4$ anchor corners $\times 3$ rules, $\varepsilon \in \{0.0, 0.01, 0.05, 0.15, 0.30, 0.50\}$), mean clamped maximal-complex $\Phi$ decays monotonically with $\varepsilon$ (tolerance $10^{-9}$) to $0.0$ at $\varepsilon = 0.50$.
- **H6 (PyPhi 4.0 upstream audit):** Running exact IIT 4.0 `sia()` and targeted diagnostic probes on this study's networks reproduces at least 6 distinct PyPhi 4.0 upstream defects (with exact `file:line` locations in pinned PyPhi `b78d0e342`), including negative raw `sia.phi`, node-relabeling raw `sia.phi` asymmetries, `sbn2sbs -> sbs2sbn` float-drift mutation of `ExplicitTPM.infer_cm()`, `Network(tpm, cm=None)` dense-CM slowdown, `NullPhiStructure` missing `.node_indices`, `ExplicitTPM.conditionally_independent()` error, `StateUnreachableError` pickle message doubling, and `_cut_matrices(4, symmetric=True)` asymmetry.

## 4. Controls (C1–C3)

- **C1 (Decoupled null):** Fully decoupled 4-node self-copy network ($\text{CM} = I_4$, $\varepsilon = 0.05$): all $11 \times 16 = 176$ multi-node `sia()` calls yield clamped $\Phi = 0.0$ bits ($\max |\Phi_{\text{clamped}}| \le 10^{-12}$).
- **C2 (Node-relabeling invariance):** Under exact node-order reversal $(U, E, A, R) \to (R, A, E, U)$ on $(a = 1.0, r = 1.0, \varepsilon = 0.05)$ across all three rules (48 states $\times 11$ subsystems $= 528$ pairs), verify exact TPM isomorphism ($\max |\Delta \text{TPM}| = 0.0$), test clamped $\Phi_4$ and subsystem clamped $\Phi$ invariance (tolerance $10^{-9}$), and record any raw or clamped `sia.phi` relabeling asymmetries as upstream PyPhi 4.0 findings.
- **C3 (Maximum-noise collapse):** At $\varepsilon = 0.50$ across all 4 anchor corners $\times 3$ rules ($12 \times 11 \times 16 = 2,112$ `sia()` calls), every clamped $\Phi = 0.0$ bits ($\max |\Phi_{\text{clamped}}| \le 10^{-12}$).
