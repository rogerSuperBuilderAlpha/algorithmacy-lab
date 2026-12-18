# Pre-registered Hypotheses: Coarse-Graining and Causal Emergence ($n = 4 \to n = 3$)

**Study:** `org_frontier/studies/coarse_graining_causal_emergence_n4/`  
**Date:** 2026-12-18  
**Branch:** `study/dec18-coarse-grain-projection-n4`  
**Status:** Pre-registered prior to executing any PyPhi computations.

---

## 1. Research Question

In Integrated Information Theory (IIT 4.0), can an organizational system with redundant AI mediators exhibit **exact causal emergence** ($\Phi_{\text{macro}} > \Phi_{\text{micro}}$) when two micro-level AI sub-agents $(A_1, A_2)$ are causally coarse-grained into a single macro-level AI intermediary $A_{\text{macro}}$? And how does the choice of coarse-graining map (`OR`, `AND`, `XOR`), update rule (`AND`, `XOR`, `MAJ`), coupling strength $c$, and channel noise $\epsilon$ govern (a) the emergence gap $\Delta\Phi = \Phi_{\text{macro}} - \Phi_{\text{micro}}$ and (b) whether the human principal $H$ remains inside the winning integrated complex?

---

## 2. Exact Mathematical Specification

### 2.1 Micro-System ($n = 4$)

Nodes in PyPhi little-endian order: $(0: H,\; 1: A_1,\; 2: A_2,\; 3: O)$, where $H$ is the human principal, $A_1, A_2$ are two symmetric AI sub-agents mediating between $H$ and organizational outcome $O$.

For each update rule $r \in \{\text{AND}, \text{XOR}, \text{MAJ}\}$ on 3 binary inputs $(u, v, w)$:
- $\text{AND}(u, v, w) = u \land v \land w$
- $\text{XOR}(u, v, w) = (u + v + w) \bmod 2$
- $\text{MAJ}(u, v, w) = \mathbf{1}[u + v + w \ge 2]$

The deterministic coupled target functions $f_i(H, A_1, A_2, O)$ are:
- $f_H(H, A_1, A_2, O) = O$ (closed outcome-to-human feedback; no direct $H \to O$ edge)
- $f_{A_1}(H, A_1, A_2, O) = r(H, A_1, A_2)$
- $f_{A_2}(H, A_1, A_2, O) = r(H, A_2, A_1)$ (symmetric twin mediator)
- $f_O(H, A_1, A_2, O) = r(A_1, A_2, O)$

Given coupling $c \in [0, 1]$ and symmetric binary channel noise $\epsilon \in [0, 0.5]$, each node $i$'s next-state activation probability given micro-state $s = (H, A_1, A_2, O) \in \{0, 1\}^4$ is:
$$p_i^{\text{clean}}(s) = (1 - c)\, s_i + c\, f_i(s)$$
$$T_{\text{micro}}(s, i) = P(s'_i = 1 \mid s) = (1 - \epsilon)\, p_i^{\text{clean}}(s) + \epsilon\, (1 - p_i^{\text{clean}}(s))$$

By conditional independence across micro-nodes, the $16 \times 16$ micro state-by-state TPM is:
$$P_{\text{micro}}(s' \mid s) = \prod_{i=0}^{3} T_{\text{micro}}(s, i)^{s'_i}\,(1 - T_{\text{micro}}(s, i))^{1 - s'_i}$$

### 2.2 Exact Coarse-Graining ($n = 4 \to n = 3$)

For each micro network, we construct three exact $n = 3$ macro networks on $(0: H,\; 1: A_{\text{macro}},\; 2: O)$ by lumping $(A_1, A_2) \mapsto A_{\text{macro}} = \phi(A_1, A_2)$ under:
- **`OR`**: $\phi_{\text{OR}}(A_1, A_2) = A_1 \lor A_2$ (fiber sizes $1$ for $0$, $3$ for $1$)
- **`AND`**: $\phi_{\text{AND}}(A_1, A_2) = A_1 \land A_2$ (fiber sizes $3$ for $0$, $1$ for $1$)
- **`XOR`**: $\phi_{\text{XOR}}(A_1, A_2) = A_1 \oplus A_2$ (fiber sizes $2$ for $0$, $2$ for $1$)

Let $M_\phi(H, A_1, A_2, O) = (H, \phi(A_1, A_2), O)$ and $M_\phi^{-1}(m) = \{s \in \{0,1\}^4 : M_\phi(s) = m\}$. Under uniform micro-state conditioning:
$$P_{\text{macro}}(m' \mid m) = \frac{1}{|M_\phi^{-1}(m)|} \sum_{s \in M_\phi^{-1}(m)} \sum_{s' \in M_\phi^{-1}(m')} P_{\text{micro}}(s' \mid s)$$
The macro state-by-node TPM $T_{\text{macro}}(m, j)$ ($8 \times 3$, passed to `pyphi.Network`) is the exact marginal:
$$T_{\text{macro}}(m, j) = \sum_{m' : m'_j = 1} P_{\text{macro}}(m' \mid m), \quad j \in \{H, A_{\text{macro}}, O\}$$
We also log the conditional-independence residual $\max_{m, m'} |P_{\text{macro}}(m' \mid m) - \prod_j P(m'_j \mid m)|$ for every macro network.

### 2.3 Evaluation Grid & Exact IIT 4.0 Observables

- **Main coupling $\times$ rule sweep ($\epsilon = 0.05$):** $c \in \{0.0, 0.25, 0.5, 0.75, 1.0\} \times r \in \{\text{AND}, \text{XOR}, \text{MAJ}\}$ ($15$ micro + $45$ macro networks).
- **Corner noise sweep:** $c \in \{0.5, 1.0\} \times r \in \{\text{AND}, \text{XOR}, \text{MAJ}\} \times \epsilon \in \{0.0, 0.01, 0.05, 0.15, 0.30, 0.50\}$ ($30$ additional unique micro + $90$ additional unique macro networks).
- **Total unique networks:** $45$ micro ($n = 4$) + $135$ macro ($n = 3$) = $180$ networks ($12,240$ primary exact `sia()` calls, plus C2 relabeling checks).
- **Engine:** `/workspace/obgs-venv/bin/python`, pinned unmodified PyPhi `b78d0e342`, `pyphi.new_big_phi.sia()`, `PROGRESS_BARS = False`, `PARALLEL = False`, max `--jobs 2`.
- **Winning complex per state $s$:** Maximize clamped $\max(0, \text{sia.phi})$ over all subsets $S$ with $|S| \ge 2$ (11 subsets for $n = 4$; 4 subsets for $n = 3$), breaking ties by larger $|S|$ then lexicographic node tuple. We also record full-system $\Phi_{\text{full}}$ and raw (unclamped) `sia.phi` counts/minima.
- **Human inclusion $\text{Inc}_H$:** Fraction of states with winning $\Phi > 10^{-9}$ whose winning complex contains node $H$ (0 if no state has winning $\Phi > 10^{-9}$).

---

## 3. Pre-registered Hypotheses (H1–H6)

- **H1 (Causal Emergence under Redundancy-Preserving Maps):** At $c = 1.0, \epsilon = 0.05$, exact causal emergence ($\Delta\Phi = \Phi_{\text{macro}} - \Phi_{\text{micro}} > 0.05$ bits on mean winning-complex $\Phi$) occurs under at least one redundancy-preserving macro-mapping (`OR` or `AND`) for `AND` or `MAJ` micro-rules, while failing to emerge ($\Delta\Phi \le 0$) on the `XOR` micro-rule under both `OR` and `AND` lumping.
- **H2 (Human Inclusion under Coarse-Graining):** At $c = 1.0, \epsilon = 0.05$, lumping $(A_1, A_2)$ via `OR` or `AND` yields $\text{Inc}_H(\text{macro}) \ge \text{Inc}_H(\text{micro})$ for all three micro-rules under the best of `OR`/`AND`, with a strictly positive gain of at least $+10$ percentage points ($\ge 0.10$) on at least one micro-rule.
- **H3 (Micro vs Macro Rule Ordering):** At $c = 1.0, \epsilon = 0.05$, the micro ($n = 4$) mean winning $\Phi$ ordering satisfies $\Phi_{\text{micro}}(\text{XOR}) > \Phi_{\text{micro}}(\text{MAJ}) > \Phi_{\text{micro}}(\text{AND})$, whereas coarse-graining under `OR` or `AND` breaks this ordering so that either $\Phi_{\text{macro}}(\text{MAJ}) > \Phi_{\text{macro}}(\text{XOR})$ or $\Phi_{\text{macro}}(\text{AND}) > \Phi_{\text{macro}}(\text{XOR})$.
- **H4 (Noise Dependence of the Emergence Gap):** At $c = 1.0$, for every `(rule, macro_map)` pair that exhibits positive causal emergence ($\Delta\Phi > 0.05$ at any $\epsilon$), $\Delta\Phi(\epsilon)$ achieves its maximum in the low-to-moderate noise regime $\epsilon \in \{0.0, 0.01, 0.05\}$ and decays monotonically to $0$ over $\epsilon \in \{0.05, 0.15, 0.30, 0.50\}$, with $|\Delta\Phi(\epsilon = 0.50)| < 10^{-9}$ for all rules and mappings.
- **H5 (Parity `XOR` Macro-Lumping Destroys Integration on Redundant Rules):** Because $A_1$ and $A_2$ share identical coupled targets ($f_{A_1} = f_{A_2}$), lumping via $\phi_{\text{XOR}}(A_1, A_2) = A_1 \oplus A_2$ collapses synchronized states $(0,0)$ and $(1,1)$ into macro-state $0$, reducing integration severely on `AND` and `MAJ`: at $c = 1.0, \epsilon = 0.05$, $\Phi_{\text{macro}}^{\text{XOR}} < 0.5 \cdot \max(\Phi_{\text{macro}}^{\text{OR}}, \Phi_{\text{macro}}^{\text{AND}})$ for both `AND` and `MAJ`.
- **H6 (PyPhi 4.0 Upstream Defects Audit):** Executing the full micro + macro sweep, $\epsilon = 0.0$ deterministic corners, and C2 relabeling invariance checks on unmodified PyPhi 4.0 (`b78d0e342`, `0/77` files modified) will reproduce at least **6 distinct upstream PyPhi 4.0 defects** logged in `results/pyphi_audit.json` with exact `file:line` references and live empirical counts.

---

## 4. Controls (C1–C3)

- **C1 (Maximal Noise Null):** At $\epsilon = 0.50$, every micro ($n = 4$) and macro ($n = 3$) network has $\max_s \Phi_{\text{win}}(s) < 10^{-9}$ bits.
- **C2 (Node-Relabeling Invariance):** Permuting node indices and correspondingly permuting the TPM and state must preserve $\Phi_{\text{win}}$ (and $\Phi_{\text{full}}$) on both raw and clamped outputs within $10^{-9}$ bits. Any discrepancy is logged as a C2 failure / upstream PyPhi defect with exact permutation, state, and raw vs clamped delta.
- **C3 (Upstream Integrity):** `0/77` Python files in the installed `pyphi` package differ from pinned commit `b78d0e342d37175cbd55cf35a6d52ae035b4c50f`. The unused `graphillion.py` stub in `site-packages` is explicitly disclosed in `FINDINGS.md`.
