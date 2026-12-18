# Pre-Registered Hypotheses: Stationary Distribution vs. Transient Attractor $\Phi_4$ Landscape ($n = 4$)

**Study ID**: `ergodic_attractor_phi_landscape_n4`  
**Branch**: `study/dec18-attractor-phi-n4`  
**Date**: 2026-12-18  
**Track**: O14 Ergodicity $\times$ Algorithmacy ($n = 4$ Organizational Forms)  
**Pre-registration status**: Committed BEFORE any experimental runs.

---

## 1. Motivation & Core Question

Standard IIT-4.0 evaluations of discrete organizational networks average $\Phi_4(s)$ uniformly over all $2^n$ states ($E_U[\Phi_4]$) or report peak/state-specific values. Yet a real organization running a Markovian coordination rule $P$ does not visit all $2^n$ states equally: its long-run trajectory spends fraction $\pi_s$ of its time in state $s$, where $\pi P = \pi$.

Bridging the lab's O14 Ergodicity track with canonical $n = 4$ organizational forms, this study asks:

1. **Does uniform state averaging systematically overstate or understate realized long-run organizational integration $E_\pi[\Phi_4]$?**
2. **Do monotone consensus rules (`AND`, `OR`) and non-monotone rules (`XOR`) exhibit opposite-sign ergodic gaps $\Delta_{\text{erg}} = E_\pi[\Phi_4] - E_U[\Phi_4]$?**
3. **Does weighting by stationary occupation $\pi$ change which organizational boundary (`WHOLE_4`, `TRIAD_3`, `DYAD_2`, or `NONE`) wins IIT-4.0 exclusion?**

---

## 2. Exact Experimental Design

### 2.1 Grid ($6 \times 4 \times 5 = 120$ Networks)

All networks have $n = 4$ binary nodes $(0, 1, 2, 3)$ representing organizational agents (labeled `(W1, W2, P, C)` in star/ring/tree forms and `(W1, W2, P1, P2)` in dual-hub), evaluated over all $2^4 = 16$ states (PyPhi little-endian convention $\text{idx}(s) = s_0 + 2 s_1 + 4 s_2 + 8 s_3$) and all $\binom{4}{2} + \binom{4}{3} + \binom{4}{4} = 11$ candidate subsets of size $\ge 2$ ($120 \times 16 \times 11 = 21{,}120$ exact `pyphi.new_big_phi.sia` calls).

**6 Canonical Topologies** (directed adjacency matrix `cm[i, j] = 1` iff $i \to j$):
1. **`Mediated_Star`** (6 edges, in-degrees `(1, 1, 3, 1)`): Bidirectional star centered on platform `P` (node 2): $2 \leftrightarrow 0$, $2 \leftrightarrow 1$, $2 \leftrightarrow 3$.
2. **`Peer_Backup_Ring`** (8 edges, in-degrees `(2, 1, 3, 2)`): `Mediated_Star` plus one bidirectional peer link $0 \leftrightarrow 3$ (`W1` $\leftrightarrow$ `C`).
3. **`Dual_Hub`** (10 edges, in-degrees `(2, 2, 3, 3)`): Two hubs `P1` (node 2) and `P2` (node 3) linked to each other ($2 \leftrightarrow 3$) and both linked to `W1` (0) and `W2` (1), with no direct $0 \leftrightarrow 1$ link.
4. **`Hierarchical_Tree`** (6 edges, in-degrees `(1, 2, 2, 1)`): Bidirectional 3-tier chain $0 \leftrightarrow 1 \leftrightarrow 2 \leftrightarrow 3$.
5. **`Directed_Cycle`** (8 edges, in-degrees `(2, 2, 2, 2)`): Sticky directed ring $0 \to 1 \to 2 \to 3 \to 0$ plus self-loops $i \to i$ (so every node has in-degree 2 and all 4 rules are genuinely distinct).
6. **`Complete_AllToAll`** (12 edges, in-degrees `(3, 3, 3, 3)`): Complete loopless directed graph $K_4$ ($i \to j$ for all $i \ne j$).

**4 Local Rules** (for node $j$ with $k_j \ge 1$ inputs $x_{\text{in}}$ and sum $c = \sum x_{\text{in}}$):
- **`AND`**: $f_{\text{AND}}(x_{\text{in}}) = \mathbf{1}[c = k_j]$
- **`OR`**: $f_{\text{OR}}(x_{\text{in}}) = \mathbf{1}[c \ge 1]$
- **`MAJ`**: Symmetric majority $f_{\text{MAJ}}(x_{\text{in}}) = 1$ if $2c > k_j$, $0$ if $2c < k_j$, and $0.5$ if $2c = k_j$ (preserves exact $0 \leftrightarrow 1$ self-duality on even in-degree nodes).
- **`XOR`**: $f_{\text{XOR}}(x_{\text{in}}) = c \bmod 2$.

**5 Noise Levels**: $\varepsilon \in \{0.01, 0.03, 0.05, 0.15, 0.30\}$, with conditionally independent state-by-node probability:
$$p_j(s) = P(X_j(t+1) = 1 \mid s) = \varepsilon + (1 - 2\varepsilon) f_{\text{rule}}(s_{\text{in}(j)}).$$

### 2.2 Exact Markov & IIT-4.0 Metrics

For each network:
- Exact $16 \times 16$ state-by-state Markov matrix $P[s, s'] = \prod_{j=0}^3 [s'_j p_j(s) + (1 - s'_j)(1 - p_j(s))]$. Since $0 < \varepsilon < 0.5$, $P > 0$ entrywise (irreducible and aperiodic), yielding a unique stationary distribution $\pi P = \pi$, $\sum_s \pi_s = 1$.
- Spectral gap $\gamma = 1 - |\lambda_2|$ (where $\lambda_1 = 1 > |\lambda_2| \ge \dots \ge |\lambda_{16}|$), relaxation time $\tau_{\text{rel}} = 1 / \gamma$, exact mixing time $t_{\text{mix}}(1/4) = \min\{t \ge 0 : \max_s \tfrac{1}{2}\|e_s P^t - \pi\|_1 \le 1/4\}$, and stationary entropy $H(\pi) = -\sum_s \pi_s \log_2 \pi_s$.
- Exact $\varepsilon = 0$ recurrent (attractor) set $S_{\text{attr}}$ (union of closed communicating classes of $P(\varepsilon=0)$) vs. transient set $S_{\text{trans}} = S \setminus S_{\text{attr}}$.
- Exact IIT-4.0 integration per state $s$ using `pyphi.new_big_phi.sia` (PyPhi 4.0 `b78d0e342`, stub `graphillion`, default `PRECISION=13`, explicit `cm`):
  - $\Phi_{\text{whole}}(s) = \max(0, \text{sia}_{\{0,1,2,3\}}(s).\phi)$,
  - $\Phi_{\max}(s) = \max_{|M| \ge 2} \max(0, \text{sia}_M(s).\phi)$,
  - Maximal-complex winner class $C^*(s) \in \{\text{WHOLE\_4}, \text{TRIAD\_3}, \text{DYAD\_2}, \text{NONE}\}$ (plus full tie-set tracking within $10^{-12}$).
- Ergodic gap: $\Delta_{\text{erg}}(\max) = E_\pi[\Phi_{\max}] - E_U[\Phi_{\max}]$ and $\Delta_{\text{erg}}(\text{whole}) = E_\pi[\Phi_{\text{whole}}] - E_U[\Phi_{\text{whole}}]$.
- Transient-vs-attractor excess: $E_{\text{trans}}[\Phi_{\max}] - E_{\text{attr}}[\Phi_{\max}]$ (uniform averages over $S_{\text{trans}}$ and $S_{\text{attr}}$).
- Exclusion win-share divergence: $\text{TV}_{\text{win}} = \tfrac{1}{2}\sum_{c} |W_\pi(c) - W_U(c)|$ across the 4 subset classes.

---

## 3. Pre-Registered Controls (C1–C4)

- **C1 (Markov & Stationary Exactness)**: Across all 120 networks, $\max_s |\sum_{s'} P[s, s'] - 1| < 10^{-12}$, $\min P > 0$, $|\sum_s \pi_s - 1| < 10^{-12}$, $\|\pi P - \pi\|_1 < 10^{-12}$, and $\max |P - \text{pyphi.convert.sbn2sbs}(\text{tpm})| < 10^{-12}$.
- **C2 (High-Noise Uniform Convergence $\varepsilon \to 0.5$)**: Across all 6 topologies $\times$ `{AND, XOR}`, at $\varepsilon = 0.499$, $\|\pi - U\|_1 < 10^{-4}$ and $|\Delta_{\text{erg}}(\max)| < 10^{-4}$; at $\varepsilon = 0.5$, $\pi = U$ exactly, $\Phi_{\max}(s) = 0$ for all $s$, and $\Delta_{\text{erg}} = 0$.
- **C3 (Exact `AND` / `OR` Bit-Flip Duality)**: Across all 30 `(topology, ε)` pairs, $\max |P_{\text{OR}}[s, s'] - P_{\text{AND}}[1-s, 1-s']| < 10^{-12}$, $\max |\pi_{\text{OR}}(s) - \pi_{\text{AND}}(1-s)| < 10^{-12}$, and positive-$\Phi$ landscape expectations $E_\pi[\Phi_{\max}]$ and $E_U[\Phi_{\max}]$ agree within $10^{-9}$ (any PyPhi raw `sia.phi` duality break is logged in `results/pyphi_audit.json`).
- **C4 (`MAJ` Self-Duality & $K_4$ Vertex Transitivity)**: Across all 30 `(topology, ε)` pairs for `MAJ`, $\max_s |\pi(s) - \pi(1-s)| < 10^{-12}$; for `Complete_AllToAll` ($K_4$), $\pi(s)$ is constant on each Hamming-weight class (max within-class spread $< 10^{-12}$).

---

## 4. Pre-Registered Falsifiable Hypotheses (H1–H6)

- **H1 (Monotone Attractor Trap — Negative Ergodic Gap for `AND`/`OR`)**: Monotone rules concentrate stationary mass on homogeneous consensus attractors with lower integration than heterogeneous transient states: $\Delta_{\text{erg}}(\max) < 0$ in at least **70%** ($\ge 42 / 60$) of `AND`/`OR` cells, AND pooled mean $\Delta_{\text{erg}}(\max) < -0.02$ bits across all 60 `AND`/`OR` cells.
- **H2 (Non-Monotone `XOR` Opposite-Sign or Elevated Ergodic Gap)**: `XOR` avoids single-consensus trapping and maintains higher realized integration relative to uniform averaging: pooled mean $\Delta_{\text{erg}}(\max)$ for `XOR` exceeds pooled mean $\Delta_{\text{erg}}(\max)$ for `AND`/`OR` by at least **+0.05 bits**, AND $\Delta_{\text{erg}}(\max) \ge -0.01$ in at least **60%** ($\ge 18 / 30$) of `XOR` cells.
- **H3 (Transient-vs-Attractor Excess in Monotone Rules)**: Across `AND`/`OR` networks with both non-empty $S_{\text{attr}}$ and $S_{\text{trans}}$, $E_{\text{trans}}[\Phi_{\max}] > E_{\text{attr}}[\Phi_{\max}]$ in at least **70%** of cells, AND pooled mean $E_{\text{trans}}[\Phi_{\max}] - E_{\text{attr}}[\Phi_{\max}] \ge +0.05$ bits.
- **H4 (Noise-Driven Ergodic Gap Decay)**: Increasing noise $\varepsilon$ flattens $\pi$ toward $U$ and shrinks $|\Delta_{\text{erg}}(\max)|$: across the 24 `(topology, rule)` series, $|\Delta_{\text{erg}}(\max)|_{\varepsilon=0.30} < |\Delta_{\text{erg}}(\max)|_{\varepsilon=0.01}$ in at least **75%** ($\ge 18 / 24$) of series, AND pooled mean $|\Delta_{\text{erg}}(\max)|$ decreases strictly monotonically across $\varepsilon = 0.05 \to 0.15 \to 0.30$.
- **H5 (Spectral Gap Predicts Ergodic Distortion)**: Slower mixing (smaller spectral gap $\gamma = 1 - |\lambda_2|$) amplifies ergodic distortion: across all 120 networks, Spearman rank correlation $\rho(\gamma, |\Delta_{\text{erg}}(\max)|) \le -0.30$ with two-sided $p < 0.01$.
- **H6 (Stationary Weighting Shifts Maximal-Complex Exclusion Winners)**: Weighting by $\pi$ alters which organizational boundary wins exclusion: $\text{TV}_{\text{win}} \ge 0.10$ in at least **40%** ($\ge 48 / 120$) of networks, AND the plurality winning subset class (`WHOLE_4`, `TRIAD_3`, `DYAD_2`, `NONE`) differs between $W_U$ and $W_\pi$ in at least **10%** ($\ge 12 / 120$) of networks.

---

## 5. Mandatory PyPhi 4.0 Upstream Audit Plan

Every run will inspect and log into `results/pyphi_audit.json` (with exact file/line references and minimal reproducers):
1. Exact `AND`/`OR` bit-flip duality breaks in raw `sia.phi` (on both $\Phi > 0$ and $\Phi \le 0$).
2. `ExplicitTPM.infer_cm()` and `sbn2sbs` / `sbs2sbn` round-trip conversion behavior on our $16 \times 4$ / $16 \times 16$ Markov TPMs.
3. Negative `sia.phi` frequency and magnitude across all 21,120 calls.
4. `system_state` tie frequency and any $\Phi$ spread across tied $(cause, effect)$ pairs.
5. `maximal_complex()` silent tie-drops vs. exact all-subset tie sets.
6. `PRECISION` sensitivity ($\text{PRECISION} \in \{6, 9, 13\}$) at low noise $\varepsilon = 0.01$.
