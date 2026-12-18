# Findings: Algorithmic Supply Chain & Auto-Replenishment Triad (n = 4)

**Study:** `org_frontier/studies/algorithmic_supply_chain_inventory_bullwhip_n4/`  
**Date:** 2026-12-18  
**Scale:** 147 cells (75 main grid + 60 noise sweep + 12 deterministic anchors), **28,929 exact IIT 4.0 `sia()` calls** (24,689 grid + 4,240 controls), runtime **105.80 s** (`--jobs 2`).  
**PyPhi integrity:** Pinned `b78d0e342`; SHA-256 across all 77 `pyphi/**/*.py` files verified identical before and after the run (`cefe174c4b2a5828138a52d5a1f3d8bd39575ba248944625003c5bbd7a970b52`). Unused `graphillion` stub present at `site-packages/graphillion.py` and never called by whole-system `sia()`.

---

## 1. Executive Summary & Hypothesis Verdicts

We tested how an automated demand-forecasting and auto-replenishment AI (`A`) reshapes causal coordination among an Upstream Supplier (`S`), Regional Distributor (`D`), and Retail Buyer (`B`) across 5×5 combinations of auto-replenishment autonomy $a \in \{0, 0.25, 0.50, 0.75, 1\}$ and manual distributor buffer override $m \in \{0, 0.25, 0.50, 0.75, 1\}$ under three decision rules (`AND`, `XOR`, `MAJ`).

| Hypothesis | Verdict | Exact Quantitative Evidence (traced to `results/summary.json` & `results/grid_results.csv`) |
|---|---|---|
| **H1** Auto-replenishment sidelines `D` and gives `{S,A,B}` 100% unique wins at $(a=1, m=0, \varepsilon=0.05)$ | **REFUTED** | `D` is excluded `0.0%` across all 3 rules, **but** `{S,A,B}` wins `100.0%` (8/8) only under `XOR`. Under `AND` (`14.29%`, 2/14) and `MAJ` (`0.0%`, 0/12), the winning complex collapses further to the 2-node `{A,B}` dyad, expelling supplier `S` as well. |
| **H2** Full manual override $(a=1, m=1, \varepsilon=0.05)$ restores `D` inclusion $> 50\%$ across all 3 rules | **SUPPORTED** | `D` any-winner (and strict) inclusion recovers to **`84.62%`** (`AND`, 11/13), **`100.0%`** (`XOR`, 8/8), and **`66.67%`** (`MAJ`, 6/9). |
| **H3** Full override $(a=1, m=1, \varepsilon=0.05)$ achieves $\ge 50\%$ unique 4-node wins in at least one rule | **SUPPORTED** | `XOR` achieves **`100.0%`** (8/8) unique 4-node `{S,D,A,B}` wins ($\bar{\Phi}_4^+ = 0.436225$ bits; `1.000000` bits at $\varepsilon=0.0$). `AND` and `MAJ` remain at `0.0%` (dominated by the `{D,A}` override dyad). |
| **H4** Main-grid mean clamped $\bar{\Phi}_4^+$ strictly orders `XOR > AND > MAJ` | **SUPPORTED** | **`XOR` (0.069137 bits) > `AND` (0.037084 bits) > `MAJ` (0.001026 bits)** across the 75-cell main grid ($\varepsilon = 0.05$). |
| **H5** Monotonic noise decay to `0.0` across $\varepsilon \in \{0.01, 0.05, 0.15, 0.30, 0.50\}$ on both strongly-connected anchors | **SUPPORTED** | **6/6 curves** decay monotonically to `0.0` at $\varepsilon = 0.50$ (all within tolerance $10^{-9}$). |
| **H6** Reproduce $\ge 6$ distinct upstream PyPhi 4.0 issues in `results/pyphi_audit.json` | **SUPPORTED** | **10/11 probes reproduced**, including a **critical** new positive-`sia.phi` relabeling-flip bug (`PYPHI-SC-11`) caught directly by our `C2` control. |

---

## 2. Controls (`C1`, `C2`, `C3`)

- **C1 (White-Noise & Disconnected Null) — PASS:** Across all 12 cells at $\varepsilon = 0.50$, maximum clamped $\Phi_4^+ = 0.0$ and `0` positive states exist. The disconnected 4-node independent-copy network also yields $\Phi_4^+ = 0.0$ on all 16/16 states.
- **C2 (Node-Relabeling Invariance, $\pi = (2,0,3,1)$ across 192 states) — PARTIAL / CAUGHT CRITICAL PYPHI BUG:**
  - Whole-system 4-node clamped $\Phi_4^+$ is invariant to machine precision across all **192/192 states** (`max |ΔΦ_4^+| = 2.22e-16`).
  - Winning multi-node subsystem sets match on **190/192 states**, failing the pre-registered 100% criterion on **2/192 states**: `full_auto_full_override` `MAJ` ($a=1.0, m=1.0, \varepsilon=0.05$) at states `(1,0,1,0)` and `(0,1,0,1)`.
  - Direct verification confirmed our TPM permutation is exact and traced the mismatch to **PyPhi 4.0 itself (`PYPHI-SC-11`)**: on subsystem `{A,B}`, two specified effect states `(0,1)` and `(1,0)` tie identically at $II_e = 0.8357144752469913$. Under node order `(A,B)`, `new_big_phi.sia()` selects the first tied effect state and returns **`-0.281769` bits** (not a complex); under the isomorphic relabeled order `(B,A)`, it selects the other tied state and returns **`+0.387447` bits** (a positive winning complex — a **`0.669216`-bit jump** from pure node numbering). Separately, `207` raw negative `sia.phi` calls showed relabeling asymmetries up to `1.111812` bits.
- **C3 (Feedforward-Sink Boundary) — PASS:** At $(a=1.0, m=0.0)$ (`D` has `0` outgoing edges to `{S,A,B}`) and $(a=0.0, m=0.0)$ (`A` has `0` outgoing edges to `{S,D,B}`), exact $\Phi_4^+ = 0.0$ on 16/16 states across all 3 rules.

---

## 3. Core Supply-Chain Dynamics

### 3.1 Automation Without Override Triggers Dyadic Collapse Under Consensus & Majority
Along the zero-override slice ($m = 0.0, \varepsilon = 0.05$), increasing auto-replenishment autonomy $a \in \{0.0, 0.25, 0.50, 0.75, 1.0\}$ drives Regional Distributor `D` inclusion monotonically to zero in every rule:
- **`AND`:** `71.43% -> 60.00% -> 26.67% -> 0.00% -> 0.00%`
- **`XOR`:** `100.00% -> 100.00% -> 50.00% -> 0.00% -> 0.00%`
- **`MAJ`:** `66.67% -> 57.14% -> 28.57% -> 7.14% -> 0.00%`

Yet the structure that survives at $(a=1.0, m=0.0)$ depends sharply on the decision rule. Under discrepancy-amplifying `XOR` (bullwhip parity), the three active nodes `{S, A, B}` form a genuine irreducible triad on `100%` (8/8) of positive states. Under conservative `AND` (`14.29%`) and threshold `MAJ` (`0.0%`), the system collapses to the downstream retail-AI dyad `{A, B}`, leaving the upstream supplier `S` outside the dominant complex.

### 3.2 Manual Override Has a Sharp Authority Threshold
At full auto-replenishment ($a = 1.0, \varepsilon = 0.05$), raising manual distributor override $m \in \{0.0, 0.25, 0.50, 0.75, 1.0\}$ shows that **token override ($m = 0.25$) accomplishes nothing**—`D` inclusion remains `0.0%` in all three rules:
- **`AND` `D` inclusion:** `0.00% -> 0.00% -> 28.57% -> 57.14% -> 84.62%` ($\bar{\Phi}_4^+$: `0.0 -> 0.014196 -> 0.064674 -> 0.086695 -> 0.086841`)
- **`XOR` `D` inclusion:** `0.00% -> 0.00% -> 0.00% -> 66.67% -> 100.00%` ($\bar{\Phi}_4^+$: `0.0 -> 0.014187 -> 0.037209 -> 0.286384 -> 0.436225`)
- **`MAJ` `D` inclusion:** `0.00% -> 0.00% -> 16.67% -> 54.55% -> 66.67%` ($\bar{\Phi}_4^+$: `0.0 -> 0.0 -> 0.010371 -> 0.0 -> 0.0`)

Only when distributor override crosses $m \ge 0.75$ does `D` reliably re-enter the winning complex. Under `AND` and `MAJ`, however, the new winning complex at $(1.0, 1.0)$ is the **`{D, A}` control dyad** (distributor + AI negotiating the forecast), not a 4-node supply chain. Only `XOR` binds all four actors into a unique 4-node complex `{S, D, A, B}` (`100%` of positive states).

### 3.3 Interior Peaks, Noise Decay, and Deterministic Anchors
- **Main-grid peaks ($\varepsilon = 0.05$):** `XOR` peaks at $(a=1.0, m=1.0)$ (`0.436225` bits); `AND` peaks strictly in the hybrid interior at $(a=0.75, m=0.75)$ (`0.088899` bits, `13.33%` unique 4-node wins); `MAJ` peaks at $(a=0.50, m=1.00)$ (`0.015288` bits, `7.14%` unique 4-node wins).
- **Noise sweep ($\varepsilon \in \{0.01, 0.05, 0.15, 0.30, 0.50\}$):**
  - `full_auto_full_override` `AND`: `0.108420 -> 0.086841 -> 0.046677 -> 0.013959 -> 0.0`
  - `full_auto_full_override` `XOR`: `0.487673 -> 0.436225 -> 0.297553 -> 0.109540 -> 0.0`
  - `full_auto_full_override` `MAJ`: `0.0 -> 0.0 -> 0.0 -> 0.0 -> 0.0`
  - `hybrid_balanced` `AND`: `0.064242 -> 0.058795 -> 0.032551 -> 0.010012 -> 0.0`
  - `hybrid_balanced` `XOR`: `0.115221 -> 0.103155 -> 0.071719 -> 0.028417 -> 0.0`
  - `hybrid_balanced` `MAJ`: `0.0 -> 0.0 -> 0.0 -> 0.0 -> 0.0`
- **Deterministic anchors ($\varepsilon = 0.0$):** Unreachable states appear on all boundary anchors (7–12 unreachable states per network), while `hybrid_balanced` has 16/16 reachable states. At `full_auto_full_override` `XOR`, all 8 reachable states form a unique 4-node complex with exact $\Phi_4 = 1.000000$ bits.

---

## 4. Upstream PyPhi 4.0 Audit (`results/pyphi_audit.json`)

Ten of eleven empirical probes reproduced real upstream PyPhi 4.0 bugs, performance hazards, or API inconsistencies (with exact `file:line` citations and minimal reproducers in `results/pyphi_audit.json`):

1. **`PYPHI-SC-11` (Critical, `pyphi/new_big_phi/__init__.py:297-413`):** `new_big_phi.sia()` flips **positive** `phi` and complex existence from `-0.281769` to `+0.387447` bits (`0.669216`-bit jump) under pure node relabeling `perm = (2,0,3,1)` on `full_auto_full_override` `MAJ` `{A,B}` because tied maximal $II_e$ states (`0.835714475`) are broken in arbitrary node-index order.
2. **`PYPHI-SC-01` (High, `pyphi/new_big_phi/__init__.py:297-413`):** `4,454 / 24,689` (`18.04%`) grid `sia()` calls returned negative `phi` (min `-1.539244` bits on `MAJ` at `a=1.0, m=1.0, eps=0.01`), with `207` C2 raw-negative relabeling asymmetries up to `1.111812` bits.
3. **`PYPHI-SC-02` (High, `pyphi/network.py:58-75`):** `Network(tpm, cm=None)` defaults to an all-ones dense 16-edge CM vs the exact 8-edge CM, causing a **`21.904x` slowdown** and **`0.896237`-bit** `sia.phi` drift.
4. **`PYPHI-SC-03` (High, `pyphi/tpm.py:478-488`):** `ExplicitTPM.infer_cm()` uses exact float equality; a single `+1e-9` entry perturbation injects `2` false ghost edges and slows `sia()` by **`21.811x`**.
5. **`PYPHI-SC-04` (High, `pyphi/convert.py:218-275`):** `sbn2sbs -> sbs2sbn` round-trip drift (`2.22e-16`) mutates `infer_cm()` on **`58 / 75`** main-grid networks, injecting **`170` false edges**.
6. **`PYPHI-SC-05` (Medium, `pyphi/new_big_phi/__init__.py:578-582`):** `maximal_complex()` returns 1-node singletons on `45 / 192` states and flips winning complexes under node relabeling on `20 / 192` states.
7. **`PYPHI-SC-06` (Medium, `pyphi/tpm.py:329-347`):** `ExplicitTPM(tpm).conditionally_independent()` raises `ValueError` (`operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)`) on valid 2D state-by-node TPMs.
8. **`PYPHI-SC-07` (Low, `pyphi/new_big_phi/__init__.py:519-526`):** `NullPhiStructure` lacks `.node_indices`.
9. **`PYPHI-SC-08` (Low, `pyphi/exceptions.py:13-19`):** `StateUnreachableError` duplicates its message on pickle round-trip (`The state The state ... cannot be reached ... cannot be reached ...`), reproduced both in unit probe and live during `ProcessPoolExecutor` execution on deterministic anchors.
10. **`PYPHI-SC-10` (Low, `pyphi/jsonify.py:186-188`):** `jsonify.dumps(sia)` emits `7` `PyPhiWarning` messages and silently drops fields.
*(Probe `PYPHI-SC-09` — `PRECISION=6` vs `13` on hybrid_balanced — showed `0` flips and `0.0` max diff on this system.)*
