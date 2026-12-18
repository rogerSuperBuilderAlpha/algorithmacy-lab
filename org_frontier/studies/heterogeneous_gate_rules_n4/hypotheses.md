# Pre-Registered Hypotheses: Heterogeneous Node Logic Rules in Algorithmic Organizations (n = 4)

- **Study path:** `org_frontier/studies/heterogeneous_gate_rules_n4/`
- **Branch:** `study/dec18-heterogeneous-rule-triad-n4`
- **Date:** 2026-12-18
- **Status:** Pre-registered prior to executing any PyPhi computation.

## 1. Research Question

Previous 4-node studies in `algorithmacy-lab` assigned a **uniform** logic rule (`AND`, `XOR`, or `MAJ`) to all nodes in an organization. Real algorithmic organizations are **heterogeneous**: a contrastive/adversarial algorithm (`XOR`) may be embedded inside an otherwise consensus-gated (`AND`) or majority-averaging (`MAJ`) human-institutional organization, or a single human may act contrastively while the algorithm and institution average or gate.

This study asks two foundational questions:
1. **Sufficiency & scaling:** Is a single `XOR` node inside an otherwise `AND` or `MAJ` organization sufficient to lift whole-organization integrated information (`Φ_4`), and does `Φ_4` scale monotonically with the count of `XOR` nodes `k ∈ {0, 1, 2, 3, 4}`?
2. **Positional asymmetry:** On an asymmetric, strongly connected 4-node organizational graph, does it matter **which** organizational actor holds the `XOR` rule (central hub `H` or `A` vs. mediated peripheral counterparty `C` or institutional rule `I`)?

## 2. Causal Model

### 2.1 Nodes and Fixed Strongly Connected Graph

Four binary nodes `(H, A, C, I) ∈ {0, 1}^4` represent:
- `H` (index 0): **Human** decision-maker (self-memory, high broadcast reach)
- `A` (index 1): **Algorithm** (stateless central router/scorer, no self-loop)
- `C` (index 2): **Counterparty** (mediated peripheral actor with self-memory)
- `I` (index 3): **Institutional Rule** (rule-updating actor with self-memory)

Every node receives **exactly 3 distinct inputs** so that `AND`, `XOR`, and `MAJ` are strictly distinct on every node (avoiding 2-input `MAJ == AND` degeneracy):

| Node | Index | Inputs (in-degree = 3) | Feeds (out-degree) | Self-loop | Structural Role |
|---|---:|---|---|---:|---|
| `H` | 0 | `(H, A, I)` | `H, A, C, I` (4) | Yes | Human hub with memory |
| `A` | 1 | `(H, C, I)` | `H, C, I` (3) | No | Stateless algorithmic hub |
| `C` | 2 | `(C, H, A)` | `A, C` (2) | Yes | Mediated peripheral counterparty |
| `I` | 3 | `(I, H, A)` | `H, A, I` (3) | Yes | Institutional rule actor |

Connectivity matrix `CM` (`CM[i, j] = 1` iff node `i` feeds node `j`):
```
      H A C I
  H [ 1 1 1 1 ]
  A [ 1 0 1 1 ]
  C [ 0 1 1 0 ]
  I [ 1 1 0 1 ]
```

Because the four `(out-degree, self-loop)` signatures—`(4,1)`, `(3,0)`, `(2,1)`, `(3,1)`—are pairwise distinct, the graph has a **trivial automorphism group** (size 1) and is strongly connected (every node reaches every other node in at most 2 steps).

### 2.2 Node Logic Rules and Noise Channel

Each node `v ∈ {H, A, C, I}` independently takes a rule `r_v ∈ {AND, XOR, MAJ}` applied to its 3 inputs `(x_1, x_2, x_3)`:
- `AND(x_1, x_2, x_3) = 1` iff `x_1 + x_2 + x_3 == 3`, else `0`
- `XOR(x_1, x_2, x_3) = (x_1 + x_2 + x_3) mod 2`
- `MAJ(x_1, x_2, x_3) = 1` iff `x_1 + x_2 + x_3 >= 2`, else `0`

With independent binary flip noise `eps ∈ [0, 0.5]`, node `v`'s conditional transition probability is:
```
P(v_{t+1} = 1 | s_t) = (1 - eps) * f_v(s_t) + eps * (1 - f_v(s_t))
```

### 2.3 Experimental Grid (111 Unique 4-Node Networks)

1. **Main heterogeneous sweep (`eps = 0.05`):** All `3^4 = 81` rule tuples `(r_H, r_A, r_C, r_I) ∈ {AND, XOR, MAJ}^4`.
2. **Noise sweep (`eps ∈ {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`):** 6 focal rule tuples × 6 noise levels = 36 cells (30 new networks beyond the 6 already in the `eps = 0.05` sweep, totaling **111 unique 4-node networks**):
   - Homogeneous corners: `(AND, AND, AND, AND)`, `(XOR, XOR, XOR, XOR)`, `(MAJ, MAJ, MAJ, MAJ)`
   - Single-XOR-injection corners: `(XOR, AND, AND, AND)`, `(AND, XOR, AND, AND)`, `(MAJ, XOR, MAJ, MAJ)`

### 2.4 Exact IIT 4.0 Measurement

For every unique network and every reachable state `s ∈ {0, 1}^4`, we compute exact IIT 4.0 `pyphi.new_big_phi.sia(Subsystem(net, s, subset))` across all `11` multi-node subsets (`|subset| ∈ {2, 3, 4}`), recording raw `sia.phi` and clamped `phi_clamped = max(0.0, float(sia.phi))`. Metrics per network:
- `mean_phi4`: mean clamped `Φ_4` of `{H, A, C, I}` over reachable states.
- `unique_4node_rate`: fraction of positive-`Φ` states where `{H, A, C, I}` is the unique winning complex (tolerance `1e-12`).
- `strict_inclusion[v]`: fraction of positive-`Φ` states where node `v` appears in every winning complex.

## 3. Pre-Registered Hypotheses

- **H1 (Homogeneous Baseline Ordering):** At `eps = 0.05`, `mean_phi4(XOR^4) > mean_phi4(AND^4) > mean_phi4(MAJ^4)`, with `unique_4node_rate(XOR^4) >= 0.75` and `unique_4node_rate(MAJ^4) <= 0.25`.
- **H2 (Monotonic Scaling by XOR Count `k`):** Across all 81 rule tuples at `eps = 0.05`, group-mean `mean_phi4` increases strictly with `k = count(XOR) ∈ {0, 1, 2, 3, 4}` (`mean(0) < mean(1) < mean(2) < mean(3) < mean(4)`), and Spearman rank correlation `ρ(k, mean_phi4) >= 0.70`.
- **H3 (Single-XOR Injection Sufficiency):** At `eps = 0.05`, replacing a single node with `XOR` strictly increases `mean_phi4` relative to the homogeneous baseline for at least 3/4 sites in `AND^4` and at least 3/4 sites in `MAJ^4`, and at least one single-XOR injection in `AND^4` or `MAJ^4` achieves `>= 2.0×` its homogeneous baseline `mean_phi4`.
- **H4 (Positional Asymmetry — Hub vs. Peripheral XOR):** At `eps = 0.05`, placing a single `XOR` on a central hub (`H` or `A`) yields strictly higher `mean_phi4` than placing it on the mediated peripheral Counterparty `C` in both the `AND` and `MAJ` backgrounds (`max(Φ_4(XOR_H), Φ_4(XOR_A)) > Φ_4(XOR_C)`), and across all 81 networks the marginal mean `mean_phi4` when `r_A = XOR` exceeds that when `r_C = XOR` by at least `10%`.
- **H5 (Noise Decay Across Focal Corners):** Across the 6 noise-sweep corners on `eps ∈ {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`, `mean_phi4 == 0.0` at `eps = 0.50` for 6/6 corners, and `mean_phi4` is monotonically non-increasing for `eps >= 0.01` on at least 5/6 corners.
- **H6 (PyPhi 4.0 Upstream Software Audit):** Running exact IIT 4.0 across all 111 networks plus targeted upstream probes reproduces at least 7 distinct empirically grounded PyPhi 4.0 (`b78d0e342`) defects (negative raw `sia.phi`, C2 relabeling asymmetries, `infer_cm()` false edges, `cm=None` slowdown/drift, `1e-9` ghost-edge slowdown, `maximal_complex()` defects, `conditionally_independent()` false negatives, `StateUnreachableError` pickle doubling, `_cut_matrices(4, symmetric=True)` asymmetry, `NullPhiStructure`) with zero on-disk modifications to `site-packages/pyphi/`.

## 4. Pre-Registered Controls

- **C1 (TPM, Topology & Uniqueness Control):** Analytic TPM matches exact `AND`/`XOR`/`MAJ` truth tables at `eps = 0.0` and `(1-eps)*f + eps*(1-f)` to `< 1e-12` at `eps = 0.05`; `CM` is strongly connected with trivial automorphism group (size 1); all 81 main-grid TPMs are pairwise distinct.
- **C2 (Node-Relabeling Permutation Invariance Control):** Reversing node labels `(H, A, C, I) -> (I, C, A, H)` on the 6 focal corners at `eps = 0.05` across all 16 states × 11 multi-node subsets (`1,056` paired `sia()` calls) checks clamped `Φ` invariance and records any raw or clamped PyPhi asymmetries.
- **C3 (Maximal-Noise Null & Site-Packages Integrity Control):** At `eps = 0.50`, all 6 focal corners yield exact `0.0` clamped `Φ` across all 16 states × 11 subsets; combined SHA-256 across all 77 `site-packages/pyphi/**/*.py` files is unchanged before and after execution.
