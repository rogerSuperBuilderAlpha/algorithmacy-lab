# Pre-Registered Hypotheses: Adversarial Multi-Agent Debate vs Independent Judge (n = 4)

**Study ID:** `multi_agent_debate_vs_judge_n4`  
**Branch:** `study/dec18-debate-vs-judge-n4`  
**Date:** 2026-12-18  
**Status:** Pre-registered BEFORE running any PyPhi computation.

## 1. Research Question

Does structured multi-agent AI debate genuinely boost whole-system causal integration ($\Phi_s$) and human judge agency, or does strong inter-AI debate coupling lock the AI debaters $\{A_1, A_2\}$ into an autonomous sub-complex that marginalizes the human judge $H$?

## 2. Formal Causal Architecture ($n = 4$)

We model a 4-node binary Markov network with node indices:

- `0: H` — Human Judge
- `1: A1` — AI Agent 1
- `2: A2` — AI Agent 2
- `3: O` — Decision Outcome

### Update Mechanisms

For state $s = (H, A_1, A_2, O) \in \{0, 1\}^4$ (little-endian LOLI state indexing matching PyPhi):

1. **Decision Outcome $O$ (Judge renders ruling):**
   $$p_{\text{raw}, O}(s) = H$$
2. **Human Judge $H$ (aggregates both AI arguments and prior outcome):**
   $$p_{\text{raw}, H}(s) = \text{rule}(A_1, A_2, O), \quad \text{rule} \in \{\text{XOR}, \text{MAJ}, \text{AND}\}$$
   where $\text{XOR}(a,b,c) = (a + b + c) \bmod 2$, $\text{MAJ}(a,b,c) = \mathbb{I}[a + b + c \ge 2]$, and $\text{AND}(a,b,c) = \mathbb{I}[a = b = c = 1]$.
3. **AI Agents $A_1, A_2$ (debate coupling $d \in [0, 1]$ and judge feedback $f \in [0, 1]$):**
   Let channel weights be:
   - If $d + f \le 1$: $w_d = d$, $w_f = f$, $w_O = 1 - d - f$.
   - If $d + f > 1$: $w_d = \frac{d}{d + f}$, $w_f = \frac{f}{d + f}$, $w_O = 0$.

   For $A_1$ (and symmetrically $A_2$ under $A_1 \leftrightarrow A_2$):
   $$p_{\text{raw}, A_1}(s) = w_d \cdot c_{\text{deb}}(A_1, A_2) + w_f \cdot H + w_O \cdot O$$
   where the debate regime specifies $c_{\text{deb}}$:
   - **`independent` ($A_1 \perp A_2$):** $d = 0$ baseline ($w_d = 0$).
   - **`adversarial` (contrarian / mutually inhibitory debate):** $c_{\text{deb}}(A_1, A_2) = 1 - A_2$ for $A_1$, and $1 - A_1$ for $A_2$.
   - **`cooperative` (sycophantic / mutually reinforcing consensus):** $c_{\text{deb}}(A_1, A_2) = A_2$ for $A_1$, and $A_1$ for $A_2$.
   - **`adversarial_xor` (dialectical XOR debate sensitivity check):** $c_{\text{deb}}(A_1, A_2) = A_1 \oplus A_2$ for both $A_1$ and $A_2$.

4. **Symmetric Depolarization Noise $\varepsilon \in [0, 0.5)$:**
   $$P(s'_i = 1 \mid s) = (1 - \varepsilon) \, p_{\text{raw}, i}(s) + \varepsilon \, (1 - p_{\text{raw}, i}(s))$$

### Experimental Grid

- **Main Grid ($\varepsilon = 0.05$):**
  - `independent`: $d = 0.0$, $f \in \{0.0, 0.25, 0.50, 0.75, 1.0\}$, $\text{rule} \in \{\text{XOR}, \text{MAJ}, \text{AND}\}$ (15 networks).
  - `adversarial` and `cooperative`: $d \in \{0.25, 0.50, 0.75, 1.0\}$, $f \in \{0.0, 0.25, 0.50, 0.75, 1.0\}$, $\text{rule} \in \{\text{XOR}, \text{MAJ}, \text{AND}\}$ (120 networks).
- **Dialectical XOR Debate Sensitivity ($\varepsilon = 0.05$):**
  - `adversarial_xor`: $d \in \{0.50, 1.0\}$, $f \in \{0.0, 0.50, 1.0\}$, $\text{rule} \in \{\text{XOR}, \text{MAJ}, \text{AND}\}$ (18 networks).
- **Noise Sweep ($\varepsilon \in \{0.0, 0.02, 0.05, 0.10, 0.20\}$):**
  - Key corners $(d, f) \in \{(0.0, 0.5), (1.0, 0.0), (1.0, 1.0)\}$ across `independent` / `adversarial` / `cooperative` and all 3 rules (45 configurations; deduplicated against main grid).

### Exact IIT-4.0 Observables

Using pinned PyPhi 4.0 (`b78d0e342`), `pyphi.new_big_phi.sia()`, `PROGRESS_BARS = False`, `PARALLEL = False`:
- Full 4-node integration $\Phi_4$ (clamped $\max(0, \text{sia.phi})$ and raw `sia.phi`).
- Winning complex $C^*(s) = \arg\max_{|M| \ge 2} \Phi_s(M, s)$ over all 11 candidate subsets of size $\ge 2$ (with strict tie tracking), winning $\Phi^*(s)$, and MIP cut partitions.
- Node inclusion probabilities $P(H \in C^*)$, $P(A_1 \in C^*)$, $P(A_2 \in C^*)$, $P(O \in C^*)$, autonomous AI dyad lock-in rate $P(C^* = \{A_1, A_2\})$, and full-system complex win rate $P(C^* = \{H, A_1, A_2, O\})$.

## 3. Pre-Registered Falsifiable Hypotheses (H1–H6)

- **H1 (Autonomous Debate Lock-In at $d = 1, f = 0$):** At $(d = 1.0, f = 0.0, \varepsilon = 0.05)$, both `adversarial` and `cooperative` collapse full 4-node integration ($\Phi_4 = 0.0$) and lock the winning complex onto the autonomous AI dyad $\{A_1, A_2\}$ in $> 75\%$ of states across all rules, driving human judge inclusion $P(H \in C^*) < 25\%$.
- **H2 (Adversarial Over Cooperative Integration Advantage):** Across the main debate grid ($d > 0, \varepsilon = 0.05$), `adversarial` ($1 - A_2$) yields strictly higher mean full-system $\Phi_4$ than `cooperative` ($A_2$) under every judge rule (`XOR`, `MAJ`, `AND`).
- **H3 (Debate vs Independent Parallel Advisors):** Moderate-to-strong `adversarial` debate ($d \in \{0.25, 0.50, 0.75\}$) at positive judge feedback ($f \ge 0.50, \varepsilon = 0.05$) achieves both higher mean $\Phi_4$ and higher human judge inclusion $P(H \in C^*)$ than `independent` parallel advisors ($d = 0.0$) at the same $f$.
- **H4 (Judge Feedback Rescues Human Inclusion):** At strong debate ($d = 1.0, \varepsilon = 0.05$), raising judge feedback from $f = 0.0$ to $f = 1.0$ monotonically increases human judge inclusion $P(H \in C^*)$ and lifts full-system $\Phi_4 > 0$ in at least two of the three judge rules for both `adversarial` and `cooperative`.
- **H5 (Judge Rule Hierarchy):** Across the main debate grid ($d > 0, \varepsilon = 0.05$), mean full-system $\Phi_4$ follows the strict ordering $\text{XOR} > \text{MAJ} > \text{AND}$ in both `adversarial` and `cooperative` regimes.
- **H6 (Noise Regularization & Clamped Relabeling Invariance):** Modest noise ($\varepsilon = 0.05$ vs $\varepsilon = 0.0$) eliminates all `StateUnreachableError` failures while maintaining nonzero mean winning $\Phi^*$, and clamping negative raw `sia.phi` to $0.0$ yields exact $A_1 \leftrightarrow A_2$ relabeling invariance ($\max |\Delta \Phi_{\text{clamped}}| < 10^{-9}$) even when raw PyPhi `sia.phi` exhibits tie-breaking asymmetries.

## 4. Controls (C1–C3)

- **C1 (Null / Feedforward Control):** Both a disconnected 4-node network ($P = 0.5$) and a strictly feedforward DAG ($A_1, A_2 \to H \to O$ with no feedback edges) yield $\Phi_4 = 0.0$ across all 16 states.
- **C2 (Node-Relabeling Symmetry Control $A_1 \leftrightarrow A_2$):** Permuting node indices $1 \leftrightarrow 2$ leaves the TPM invariant and preserves clamped $\Phi_s$ within $10^{-9}$ across all tested networks, while recording every raw unclamped PyPhi `sia.phi` asymmetry.
- **C3 (Analytical Boundary & Equivalence Verification):** Every TPM has shape $(16, 4)$ with entries in $[0, 1]$, matches closed-form deterministic limits at $(d, f) \in \{(0,0), (0,1), (1,0), (1,1)\}$ at $\varepsilon = 0$, and satisfies $\max |\text{TPM}_{\text{adv}} - \text{TPM}_{\text{coop}}| = 0.0$ at $d = 0.0$.

## 5. PyPhi 4.0 Upstream Defect Audit Plan (Read-Only)

Without modifying any file inside `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` (verified via pre/post SHA-256 hash check of all PyPhi source files), we will audit and log exact `file:line` locations and minimal reproducers for:
1. Negative raw `sia.phi` values returned by `pyphi.new_big_phi.sia()`.
2. Raw $A_1 \leftrightarrow A_2$ node-relabeling asymmetries in `sia.phi`.
3. `StateUnreachableError` failures at $\varepsilon = 0.0$, pickle-doubling of exception args, and `VALIDATE_SUBSYSTEM_STATES = False` bypass in `_backward_tpm`.
4. `_cut_matrices(4, symmetric=True)` asymmetry in `partition.py`.
5. `NullSystemIrreducibilityAnalysis.to_json()` `KeyError: '_ties'` and `jsonify.dumps(sia)` tie-dropping warnings.
6. Dead-code `if partitions == "GENERAL":` branch in `new_big_phi/__init__.py`.
7. `import pyphi` `FileNotFoundError` on `__pyphi_cache__/config` when the parent directory does not yet exist.
8. `copy.deepcopy(Subsystem)` stripping `ExplicitTPM` subclassing.
9. Explicit disclosure of the unused `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` stub in `FINDINGS.md`.
