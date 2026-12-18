# Pre-Registered Hypotheses: Algorithmic Delegation (Principal–Agent–Algorithm–Monitor, n = 4)

**Study:** `org_frontier/studies/algorithmic_delegation_principal_agent_n4/`  
**Branch:** `study/dec18-principal-agent-n4`  
**Date:** 2026-12-18  
**Instrument:** PyPhi 4.0 (`b78d0e342`, exact whole-system `sia`, stub `graphillion` disclosed)  

---

## 1. Research Question

When a Principal (`Pr`) delegates coordination with an Agent (`Ag`) to an Algorithmic Intermediary (`Al`) under an Audit Monitor (`Mo`), when does the 4-node governance system integrate as a whole (`{Pr, Ag, Al, Mo}`) or as an accountable delegation triad (`{Pr, Ag, Al}`), versus fracturing into **agent–algorithm capture** (`{Ag, Al}` / `{Ag, Al, Mo}`, excluding the principal) or **surveillance-without-agent** (`{Pr, Al, Mo}`, excluding the worker/agent)?

---

## 2. Formal 4-Node Model (`Pr = 0, Ag = 1, Al = 2, Mo = 3`)

State $s = (s_{\text{Pr}}, s_{\text{Ag}}, s_{\text{Al}}, s_{\text{Mo}}) \in \{0, 1\}^4$ (little-endian LOLI indexing, 16 states, 11 subsets with $|S| \ge 2$). Conditionally independent binary updates with noise channel $\varepsilon \in [0, 0.5]$:
$$P(X_{i,t+1} = 1 \mid s) = (1 - 2\varepsilon)\,p_i^{\text{raw}}(s) + \varepsilon.$$

Binary aggregation rules $r \in \{\text{AND}, \text{MAJ}, \text{XOR}\}$:
- 2-input: $f_{\text{AND}}(u,v) = uv$, $f_{\text{MAJ}}(u,v) = \tfrac{u+v}{2}$, $f_{\text{XOR}}(u,v) = (u+v) \bmod 2$.
- 3-input: $f_{\text{AND}}(u,v,w) = uvw$, $f_{\text{MAJ}}(u,v,w) = \mathbb{I}(u+v+w \ge 2)$, $f_{\text{XOR}}(u,v,w) = (u+v+w) \bmod 2$.

Parameters:
- **Incentive alignment** $a \in \{\text{Aligned}, \text{Misaligned}, \text{Gaming}\}$
- **Delegation weight** $d \in [0, 1]$
- **Monitoring / audit strength** $m \in [0, 1]$
- **Audit topology** $\tau \in \{\text{OneWay\_Passive\_Audit}, \text{TwoWay\_Sanction\_Audit}, \text{Principal\_Mediated\_Audit}\}$

Raw update equations:
1. **Monitor `Mo` (all topologies):**
   $$p_{\text{Mo}}^{\text{raw}}(s) = (1 - m)\cdot 0.5 + m \cdot f_r(s_{\text{Ag}}, s_{\text{Al}})$$
2. **Algorithm `Al`:**
   - Base: $g_{\text{Al}}(s) = (1 - d)\cdot 0.5 + d \cdot f_r(s_{\text{Pr}}, s_{\text{Ag}})$.
   - `OneWay_Passive_Audit` & `Principal_Mediated_Audit`: $p_{\text{Al}}^{\text{raw}}(s) = g_{\text{Al}}(s)$.
   - `TwoWay_Sanction_Audit`:
     $$p_{\text{Al}}^{\text{raw}}(s) = (1 - d)\big[(1-m)\cdot 0.5 + m\,s_{\text{Mo}}\big] + d\big[(1-m)\,f_r(s_{\text{Pr}}, s_{\text{Ag}}) + m\,f_r(s_{\text{Pr}}, s_{\text{Ag}}, s_{\text{Mo}})\big].$$
3. **Principal `Pr`:**
   - Base: $g_{\text{Pr}}(s) = (1 - d)\,s_{\text{Ag}} + d\,s_{\text{Al}}$.
   - `OneWay_Passive_Audit` & `TwoWay_Sanction_Audit`: $p_{\text{Pr}}^{\text{raw}}(s) = g_{\text{Pr}}(s)$.
   - `Principal_Mediated_Audit`:
     $$p_{\text{Pr}}^{\text{raw}}(s) = (1 - d)\big[(1-m)\,s_{\text{Ag}} + m\,f_r(s_{\text{Ag}}, s_{\text{Mo}})\big] + d\big[(1-m)\,s_{\text{Al}} + m\,f_r(s_{\text{Al}}, s_{\text{Mo}})\big].$$
4. **Agent `Ag`:**
   - Base by alignment $a$:
     - `Aligned`: $g_{\text{Ag}}^{\text{Aligned}}(s) = (1 - d)\,s_{\text{Pr}} + d\,s_{\text{Al}}$.
     - `Misaligned` (Hidden Action): $g_{\text{Ag}}^{\text{Misaligned}}(s) = (1 - d)\,(1 - s_{\text{Pr}}) + d\,f_r(1 - s_{\text{Pr}}, s_{\text{Al}})$.
     - `Gaming` (Goodhart / Metric-Gaming): $g_{\text{Ag}}^{\text{Gaming}}(s) = (1 - d)\,s_{\text{Ag}} + d\,s_{\text{Al}}$.
   - `OneWay_Passive_Audit` & `Principal_Mediated_Audit`: $p_{\text{Ag}}^{\text{raw}}(s) = g_{\text{Ag}}^{(a)}(s)$.
   - `TwoWay_Sanction_Audit`:
     $$p_{\text{Ag}}^{\text{raw}}(s) = (1 - m)\,g_{\text{Ag}}^{(a)}(s) + m\,f_r(s_{\text{Al}}, s_{\text{Mo}}).$$

---

## 3. Experimental Slices

- **Slice A (Main Factorial, $\varepsilon = 0.05$):** 3 alignments $\times$ 3 audit topologies $\times$ 3 rules $\times$ $d \in \{0.0, 0.50, 1.0\}$ $\times$ $m \in \{0.0, 0.50, 1.0\}$ (243 cells; 189 unique networks after deduplicating $m = 0$).
- **Slice B (Fine Delegation & Monitoring Sweep, $\varepsilon = 0.05$):** $d \in \{0.0, 0.25, 0.50, 0.75, 1.0\} \times m \in \{0.0, 0.25, 0.50, 0.75, 1.0\}$ on `Aligned` and `Gaming` under `TwoWay_Sanction_Audit` and `Principal_Mediated_Audit` for `XOR` and `AND`.
- **Slice C (Noise Sweep):** $\varepsilon \in \{0.0, 0.02, 0.05, 0.10, 0.20, 0.50\}$ on 12 canonical configurations (3 alignments $\times$ 2 active audit topologies $\times$ 2 rules `XOR, AND` at $d = 0.50, m = 0.50$).
- **PyPhi Upstream Audit Suite:** Exact logging across all `sia` evaluations plus targeted probes for negative `sia.phi`, permutation/duality symmetry breaks ($\Phi \le 0$ and $\Phi > 0$), `system_state` ties, `maximal_complex()` tie drops, `infer_cm()` spurious edges, `cm=None` slowdown, `PRECISION` sensitivity ($\{4, 6, 8, 12\}$), and `StateUnreachableError` pickling / `VALIDATE_SUBSYSTEM_STATES = False` behavior.

---

## 4. Quantitative Controls (C1–C4)

- **C1 (Decoupled Monitor at $m = 0$):** Across all 27 unique $m = 0$ networks in Slice A, every subset containing `Mo` must have $\Phi_4 \le 10^{-12}$ on 100% of states (0 positive complexes containing `Mo`).
- **C2 (Pure Noise Floor at $\varepsilon = 0.50$):** Across all 12 networks at $\varepsilon = 0.50$ in Slice C ($12 \times 16 \times 11 = 2{,}112$ `sia` calls), 100% must return $\Phi_4 \le 10^{-12}$.
- **C3 (Bit-Flip Duality on Self-Dual `MAJ`):** Under `Aligned` + `MAJ`, the TPM satisfies $\text{TPM}[\bar{s}] = 1 - \text{TPM}[s]$ to $< 10^{-15}$. On all positive-$\Phi$ states ($\Phi_4 > 10^{-9}$), $|\Phi_4(s) - \Phi_4(\bar{s})| < 10^{-6}$.
- **C4 (Exact `Pr ↔ Ag` Swap Symmetry at `Aligned`, $m = 0$):** Under `Aligned` at $m = 0$ across all $d \in \{0.0, 0.50, 1.0\}$ and all 3 rules, swapping `Pr ↔ Ag` leaves the TPM identical to $< 10^{-15}$. On all positive-$\Phi$ states, $|\Phi_4(s) - \Phi_4(\pi(s))| < 10^{-6}$.

---

## 5. Pre-Registered Falsifiable Hypotheses (H1–H6)

- **H1 (Passive Audit Exclusion):** Under `OneWay_Passive_Audit` with $m > 0$ in Slice A, `Mo`-containing subsets will win exclusion on **0.0%** of positive-$\Phi$ states, and pooled `mean_phi_pos(WHOLE_4)` will equal **0.000000 bits**.
- **H2 (Aligned Delegation Triadic Integration):** Under `Aligned` at $m = 0$ and $d \in \{0.50, 1.0\}$, `{Pr, Ag, Al}` achieves strictly positive mean $\Phi_4$ across all 3 rules, `XOR` yields at least **2.0$\times$ higher** pooled `mean_phi_pos({Pr, Ag, Al})` than `AND` and `MAJ`, and `{Pr, Ag, Al}` wins exclusion on **$> 50\%$** of positive-$\Phi$ states at $d = 1.0$ under `XOR`.
- **H3 (Gaming Induces Agent–Algorithm Capture & Principal Exclusion):** Comparing `Gaming` vs `Aligned` across all Slice A cells with $d \ge 0.50$, `Gaming` reduces Principal `Pr` inclusion in the winning complex by at least **25 percentage points** and drives agent–algorithm capture (`{Ag, Al}` or `{Ag, Al, Mo}` winning without `Pr`) above **50%** of positive-$\Phi$ states.
- **H4 (Principal-Mediated Audit vs Two-Way Sanction Audit):** Across Slice A cells with $d \ge 0.50, m \ge 0.50$, `Principal_Mediated_Audit` (`Mo → Pr → Al`) achieves strictly higher pooled `mean_phi_pos(WHOLE_4)` and higher `WHOLE_4` win rate than `TwoWay_Sanction_Audit` (`Mo ↔ Ag, Al`), while `TwoWay_Sanction_Audit` yields a higher `{Ag, Al, Mo}` win rate than `Principal_Mediated_Audit` by at least **10 percentage points**.
- **H5 (Misaligned Hidden Action Fractures Whole-System Integration):** Across matched $(d \ge 0.50, m \ge 0.50)$ cells under `Principal_Mediated_Audit` and `TwoWay_Sanction_Audit` in Slice A, `Misaligned` lowers pooled `mean_phi_pos(WHOLE_4)` by at least **15%** relative to `Aligned` and increases the share of dyadic ($|S| = 2$) winning complexes.
- **H6 (Monotonic Noise Decay):** Across the 12 noise-sweep series ($\varepsilon \in \{0.0, 0.02, 0.05, 0.10, 0.20, 0.50\}$) in Slice C, mean top-complex $\Phi_4$ decays monotonically ($\Phi(\varepsilon_{k+1}) \le \Phi(\varepsilon_k) + 10^{-6}$) in at least **10 / 12 (83.3%)** of series and drops by **$> 70\%$** from $\varepsilon = 0.02$ to $\varepsilon = 0.20$.
