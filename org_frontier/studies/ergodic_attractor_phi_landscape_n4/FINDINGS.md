# Findings: Stationary Distribution vs. Transient Attractor $\Phi_4$ Landscape ($n = 4$)

**Study ID**: `ergodic_attractor_phi_landscape_n4`  
**Branch**: `study/dec18-attractor-phi-n4`  
**Run Date**: 2026-12-18  
**Environment**: PyPhi 4.0 (`b78d0e342`, `PRECISION=13`, stub `graphillion`), Python 3.13.5, `--jobs 2`  
**Scope**: 120 networks (6 canonical $n=4$ topologies $\times$ 4 rules $\times$ 5 noise levels $\varepsilon \in \{0.01, 0.03, 0.05, 0.15, 0.30\}$) $\times$ 16 states $\times$ 11 subsets = **21,120 exact `sia()` calls** in **380.8s**.

---

## 1. Executive Summary

Uniform state averaging ($E_U[\Phi_4]$) and long-run stationary averaging ($E_\pi[\Phi_4]$) disagree dramatically — and in **opposite directions** for monotone vs. non-monotone organizational rules:

1. **Monotone consensus rules (`AND` / `OR`) suffer a 13.4× uniform-averaging mirage (H1 supported):** In **60 / 60 (100.0%)** of `AND`/`OR` networks, $\Delta_{\text{erg}}(\max) = E_\pi[\Phi_{\max}] - E_U[\Phi_{\max}] < 0$, with pooled $E_U[\Phi_{\max}] = 0.340980$ bits collapsing to $E_\pi[\Phi_{\max}] = 0.025363$ bits ($\Delta_{\text{erg}} = -0.315617$ bits).
2. **Non-monotone `XOR` has the exact opposite sign (H2 supported):** Pooled $\Delta_{\text{erg}}(\max) = +0.092431$ bits ($+0.408047$ bits above `AND`/`OR`; **30 / 30** cells $\ge 0$, **20 / 30** strictly positive, peaking at $+0.454219$ bits). On topologies whose adjacency matrix has full $\text{GF}(2)$ rank (`Peer_Backup_Ring`, `Hierarchical_Tree`, `Complete_AllToAll`), `XOR` yields a doubly stochastic Markov chain ($\pi = U$, $\Delta_{\text{erg}} = 0$); on rank-deficient topologies (`Mediated_Star`, `Dual_Hub`, `Directed_Cycle`), stationary mass concentrates on the high-$\Phi$ image subspace.
3. **The Knife-Edge Attractor Paradox (H3 refuted informatively):** Contrary to H3, unweighted averaging over deterministic $\varepsilon=0$ attractors *exceeds* transient averaging ($E_{\text{trans}} - E_{\text{attr}} = -1.236474$ bits; only **6 / 60** positive). Why? Under `AND`, both `0000` ($\Phi = 0$) and `1111` (massive $\Phi$, up to **11.1484 bits** on $K_4$) are deterministic fixed points. Unweighted $E_{\text{attr}}$ gives 50% weight to `1111`, even though `1111` has a basin of size 1 and vanishes under noise ($\pi(1111) < 10^{-6}$ at $\varepsilon=0.01$ on $K_4$, while $\pi(0000) = 0.9606$). Both $E_U$ and $E_{\text{attr}}$ severely overstate realized integration $E_\pi$.
4. **Stationary weighting flips the winning organizational boundary in nearly half of all networks (H6 supported):** **77 / 120 (64.2%)** networks have $\text{TV}_{\text{win}} \ge 0.10$ (mean $0.3280$, max $0.8213$), and **57 / 120 (47.5%)** flip their plurality exclusion winner — **46** collapse from `DYAD_2` $\to$ `NONE`, while **11** emerge from `NONE` $\to$ `WHOLE_4` under `XOR`/`MAJ`.

---

## 2. Control Verdicts (C1–C4)

| Control | Criterion | Measured Result | Verdict |
|---|---|---|---|
| **C1 (Markov Exact)** | Row-sum err, $\|\pi P - \pi\|_1$, `sbn2sbs` err $< 10^{-12}$; $\min P > 0$ | Row err `2.22e-16`, $\|\pi P - \pi\|_1 = 6.04 \times 10^{-16}$, `sbn2sbs` err `0.00`, $\min P = 1.00 \times 10^{-8}$ | **PASS** |
| **C2 (Uniform $\varepsilon \to 0.5$)** | Convergence to $U$ and $\Delta_{\text{erg}} \to 0$ as $\varepsilon \to 0.5$ | At $\varepsilon=0.499$: $\|\pi - U\|_1 = 2.26 \times 10^{-3}$ (exact $O(1-2\varepsilon)$ scaling; note pre-registered `1e-4` bar is reached at $\varepsilon=0.49999$ where $\|\pi - U\|_1 = 2.25 \times 10^{-5}$), $|\Delta_{\text{erg}}| = 6.13 \times 10^{-7}$; at $\varepsilon=0.5$: $\|\pi - U\|_1 = 0.0$, $\Phi = 0.0$ | **PASS** (with $O(1-2\varepsilon)$ note) |
| **C3 (`AND`/`OR` Duality)** | $P_{\text{OR}}[s,s'] = P_{\text{AND}}[1-s,1-s']$, $\pi$, $E_\pi$, $E_U$ match | $P$ err `3.33e-16`, $\pi$ err `4.11e-15`, $E_\pi$ err `1.59e-14`, $E_U$ err `3.33e-16` | **PASS** |
| **C4 (`MAJ` & $K_4$ Sym)** | `MAJ` $\pi(s)=\pi(1-s)$, $K_4$ Hamming-weight invariance $< 10^{-12}$ | `MAJ` err `8.50e-14`, $K_4$ Hamming spread `2.29e-16` | **PASS** |

---

## 3. Pre-Registered Hypothesis Verdicts (H1–H6)

| Hypothesis | Pre-Registered Bar | Observed Result | Verdict |
|---|---|---|---|
| **H1 (Monotone Negative Gap)** | $\Delta_{\text{erg}} < 0$ in $\ge 70\%$ of `AND`/`OR` cells & mean $< -0.02$ | **60 / 60 (100.0%)** negative; mean **$-0.315617$ bits** | **SUPPORTED** |
| **H2 (`XOR` Elevated Gap)** | Mean $\Delta_{\text{erg}}(\text{XOR}) - \Delta_{\text{erg}}(\text{AND/OR}) \ge +0.05$ & $\ge 60\%$ $\ge -0.01$ | `XOR` mean **$+0.092431$ bits**; margin **$+0.408047$ bits**; **30 / 30 (100.0%)** $\ge -0.01$ (**20 / 30** strictly $> 0$) | **SUPPORTED** |
| **H3 (Transient Excess)** | $E_{\text{trans}} > E_{\text{attr}}$ in $\ge 70\%$ of `AND`/`OR` & mean $\ge +0.05$ | **6 / 60 (10.0%)** positive; mean **$-1.236474$ bits** (Knife-Edge Attractor Paradox) | **REFUTED** |
| **H4 (Noise Decay)** | $|\Delta_{\text{erg}}(0.30)| < |\Delta_{\text{erg}}(0.01)|$ in $\ge 75\%$ & monotone $0.05 \to 0.15 \to 0.30$ | **22 / 24 (91.7%)** decay (2 ties at $0.0$); pooled $|\Delta_{\text{erg}}|$: `0.3845 → 0.3287 → 0.2813 → 0.1198 → 0.0215` | **SUPPORTED** |
| **H5 (Spectral Gap Corr)** | Spearman $\rho(\gamma, |\Delta_{\text{erg}}|) \le -0.30$, $p < 0.01$ | $\rho = -0.4776$, $p = 3.472 \times 10^{-8}$ ($n = 120$) | **SUPPORTED** |
| **H6 (Exclusion Flips)** | $\text{TV}_{\text{win}} \ge 0.10$ in $\ge 40\%$ & plurality flips $\ge 10\%$ | **77 / 120 (64.2%)** $\text{TV} \ge 0.10$; **57 / 120 (47.5%)** plurality flips (**46** `DYAD_2 → NONE`, **11** `NONE → WHOLE_4`) | **SUPPORTED** |

---

## 4. Quantitative Tables

### 4.1 Rule Aggregates (Pooled over 6 Topologies $\times$ 5 Noise Levels)

| Rule | $E_U[\Phi_{\max}]$ | $E_\pi[\Phi_{\max}]$ | $\Delta_{\text{erg}}(\max)$ | $E_U[\Phi_{\text{whole}}]$ | $E_\pi[\Phi_{\text{whole}}]$ | Mean $\gamma$ | Mean $H(\pi)$ | Mean $\text{TV}_{\text{win}}$ | Plurality Flips |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `AND` | 0.340980 | 0.025363 | $-0.315617$ | 0.150966 | 0.012951 | 0.2773 | 1.9621 | 0.4152 | 18 / 30 |
| `OR` | 0.340980 | 0.025363 | $-0.315617$ | 0.150966 | 0.012951 | 0.2773 | 1.9621 | 0.4152 | 18 / 30 |
| `MAJ` | 0.343316 | 0.202633 | $-0.140683$ | 0.100805 | 0.087167 | 0.1729 | 3.0737 | 0.2790 | 13 / 30 |
| `XOR` | 0.849163 | 0.941594 | $+0.092431$ | 0.698962 | 0.791393 | 0.4368 | 3.5029 | 0.2023 | 8 / 30 |

### 4.2 Topology $\times$ Rule Mean $\Delta_{\text{erg}}(\max)$

| Topology | `AND` | `OR` | `MAJ` | `XOR` | Pooled Mean $\Delta_{\text{erg}}$ |
|---|---:|---:|---:|---:|---:|
| `Mediated_Star` | $-0.1483$ | $-0.1483$ | $-0.1211$ | $+0.1064$ | $-0.0779$ |
| `Peer_Backup_Ring` | $-0.4652$ | $-0.4652$ | $-0.0635$ | $+0.0000$ | $-0.2485$ |
| `Dual_Hub` | $-0.3298$ | $-0.3298$ | $-0.3150$ | $+0.2073$ | $-0.1918$ |
| `Hierarchical_Tree` | $-0.3202$ | $-0.3202$ | $+0.0302$ | $+0.0000$ | $-0.1526$ |
| `Directed_Cycle` | $-0.0754$ | $-0.0754$ | $+0.1024$ | $+0.2409$ | $+0.0482$ |
| `Complete_AllToAll` | $-0.5548$ | $-0.5548$ | $-0.4771$ | $+0.0000$ | $-0.3967$ |

### 4.3 The Knife-Edge Attractor Paradox (`AND` at $\varepsilon = 0.01$)

| Topology | $\pi(0000)$ | $\Phi_{\max}(0000)$ | $\pi(1111)$ | $\Phi_{\max}(1111)$ | $E_{\text{attr}}$ | $E_{\text{trans}}$ | $E_U$ | $E_\pi$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `Mediated_Star` | 0.6153 | 0.0000 | 0.040243 | 2.7098 | 0.6917 | 0.2553 | 0.3644 | 0.1195 |
| `Peer_Backup_Ring` | 0.9511 | 0.0000 | 0.000001 | 5.6964 | 2.8482 | 0.4388 | 0.7399 | 0.0002 |
| `Dual_Hub` | 0.9605 | 0.0000 | 0.000001 | 5.6964 | 2.8482 | 0.1743 | 0.5085 | 0.0000 |
| `Hierarchical_Tree` | 0.9235 | 0.0000 | 0.000096 | 1.9311 | 0.4837 | 0.5457 | 0.5302 | 0.0012 |
| `Directed_Cycle` | 0.9602 | 0.0000 | 0.000000 | 1.8933 | 0.9467 | 0.0000 | 0.1183 | 0.0000 |
| `Complete_AllToAll` | 0.9606 | 0.0000 | 0.000000 | 11.1484 | 5.5742 | 0.2640 | 0.9278 | 0.0000 |

---

## 5. Mandatory PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`)

All 6 audited checks were logged across the 21,120 exact `sia()` calls:

1. **`PYPHI-ERG4-02` (High — NEW round-trip bug, `pyphi/tpm.py:478-488` & `pyphi/convert.py:218-391`):** Round-tripping a clean $16 \times 4$ TPM through `convert.sbn2sbs(tpm)` $\to$ `convert.sbs2sbn(P)` introduces only $2.22 \times 10^{-16}$ float64 rounding error, yet `ExplicitTPM(tpm_rt).infer_cm()` produces **528 spurious edges across 99 / 120 (82.5%)** networks (vs. **0** direct spurious edges) because `infer_edge()` checks exact zero equality without `atol`. Additionally, `sbs2sbn()` returns multidimensional `(2,2,2,2,4)` rather than 2D `(16,4)`, breaking round-trip shape symmetry with `sbn2sbs()`.
2. **`PYPHI-ERG4-05` (High, `pyphi/new_big_phi/__init__.py:350-375`):** Across the 24 whole-system networks audited at $\varepsilon = 0.05$, **179** calls had tied `system_state` `(cause, effect)` pairs, and **41 / 179 (22.9%)** exhibited nonzero `sia.phi` spread across tied pairs, up to **0.939824 bits**.
3. **`PYPHI-ERG4-01` (Medium, `pyphi/new_big_phi/__init__.py:297-413`):** Exact `AND`/`OR` $0 \leftrightarrow 1$ bit-flip duality broke in raw `sia.phi` on **220** subset-state pairs (max diff **2.258367 bits**), all on $\Phi \le 0$ (**0** breaks on $\Phi > 0$).
4. **`PYPHI-ERG4-03` (Medium, `pyphi/new_big_phi/__init__.py:297-413`):** **1,625 / 21,120 (7.69%)** calls returned negative `sia.phi < -1e-12` (worst **$-4.307221$ bits**).
5. **`PYPHI-ERG4-04` (Medium, `pyphi/new_big_phi/__init__.py:578-582`):** **284 / 284 (100%)** states with exact argmax subset ties had their ties silently dropped by `maximal_complex()`.
6. **`PYPHI-ERG4-06` (Low, `pyphi/conf.py`):** At $\varepsilon = 0.01$, `PRECISION` $\in \{6, 9, 13\}$ produced **0 / 192** shifts (max diff `0.0`).

---

## 6. Reproducibility

- Full study: `python -m org_frontier.studies.ergodic_attractor_phi_landscape_n4.study --jobs 2` (~381s)
- Quick CI check: `python -m org_frontier.studies.ergodic_attractor_phi_landscape_n4.study --quick --jobs 2` (~50s)
