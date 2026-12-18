# More Connections Don't Always Mean Less Integration: It Depends on the Rule

**Study**: [`org_frontier/studies/sparse_vs_dense_clique_n4/`](../../org_frontier/studies/sparse_vs_dense_clique_n4/)  
**Date**: 2026-12-18  
**Method**: Exact IIT 4.0 (`pyphi.new_big_phi.sia()`), 95 unique 4-node networks, 16,720 `sia()` calls  

---

## The Question

Integrated information theory says a system needs its parts to both differ and connect. It also suggests a system can be *too* connected: if every part reads the same inputs, the parts become redundant and integration can fall.

We tested that idea directly. We took four binary nodes and wired them seven ways, from the sparsest loop to the fully connected clique:

1. a directed 4-cycle (4 edges),
2. a bidirectional ring (8),
3. a chorded ring (10),
4. a bidirectional wheel (12),
5. the complete clique minus one directed edge (11),
6. the complete loopless clique `K_4` (12),
7. the complete clique plus self-loops `K_4+` (16).

Each node updated by one of five rules (`AND`, `XOR`, `MAJ`, `THRESH_2`, `THRESH_3`), with 5% noise. We computed exact $\Phi$ for every group of 2, 3, or 4 nodes in every state.

One design note: on four nodes, the bidirectional wheel is the same graph as `K_4`. We kept both as a built-in consistency check, and they matched exactly.

---

## What Happened

**There is no single density rule. Where integration peaks depends on how each node combines its inputs.**

Whole-system $\Phi_4$ in bits (mean over 16 states, 5% noise):

| Topology | AND | XOR | MAJ | THRESH_2 | THRESH_3 |
|---|---:|---:|---:|---:|---:|
| directed 4-cycle | **1.508465** | 1.508465 | **1.508465** | 0.000000 | 0.000000 |
| bidirectional ring | 0.182093 | 0.115111 | 0.160897 | 0.182093 | 0.000000 |
| chorded ring | 0.182093 | 0.115397 | 0.119579 | 0.000000 | 0.000000 |
| `K_4` minus one edge | 0.091046 | 0.654337 | 0.158807 | 0.080546 | 0.000000 |
| complete clique `K_4` | 0.518736 | **3.016929** | 0.476421 | **0.476421** | **0.518736** |
| clique + self-loops `K_4+` | 0.518736 | 0.057875 | 0.000000 | 0.000000 | 0.000000 |

1. **The sparsest loop wins for copying rules.** In the directed cycle each node has exactly one input, so `AND`, `XOR`, and `MAJ` all just copy it. All three give `1.508465` bits, and the full four-node system wins in all 16 states.
2. **The complete clique wins for parity.** With `XOR`, `K_4` reaches `3.016929` bits, twice the directed cycle and the highest value in the whole grid. The rings in between are the low point (about `0.115` bits).
3. **Self-loops, not extra links, cause the collapse.** Adding a self-loop to every node of `K_4` drops `XOR` from `3.016929` to `0.057875` bits (a 98.1% drop) and drops `MAJ` and both threshold rules to zero. `AND` stays at `0.518736`.
4. **Thresholds need enough inputs.** In the directed cycle, `THRESH_2` and `THRESH_3` can never fire, so every $\Phi$ is zero (H2 supported).

Of six pre-registered hypotheses, three held (`H2`, `H4`, `H6`) and three did not (`H1`, `H3`, `H5`). `H1`, the prediction that every rule peaks at sparse or intermediate density, held only for `AND` and `MAJ`. `H5`, smooth decay with noise, failed on 3 of 12 curves, which rise from zero noise to 1% noise because some states cannot be reached under deterministic updates.

---

## PyPhi 4.0 Upstream Audit (9/10 Defects Reproduced)

Running against pinned PyPhi `1.2.1.dev1470+gb78d0e342`, with all 77 `site-packages/pyphi/**/*.py` files verified unchanged, reproduced 9 of 10 known upstream defects, including:
- `1,223 / 16,720` negative raw `sia.phi` values (minimum `-3.883057` bits),
- `98 / 5,280` raw asymmetries under symmetry relabelings of `K_4`, up to `0.414094` bits, while the clamped values stayed invariant in all `5,280` checks,
- `infer_cm()` dropping 22 wired edges in 5 of 35 networks where threshold rules make those edges inert,
- a `1e-9` ghost edge that shifts raw $\Phi$ by up to `0.357366` bits,
- `maximal_complex()` returning 16 singletons, 127 `NullPhiStructure` errors, and 90 winner flips under reversal across 320 states.

Full numbers are in [`FINDINGS.md`](../../org_frontier/studies/sparse_vs_dense_clique_n4/FINDINGS.md).
