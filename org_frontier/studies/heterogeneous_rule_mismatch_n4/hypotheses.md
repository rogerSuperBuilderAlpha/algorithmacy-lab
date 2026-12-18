# Pre-registered Hypotheses: Heterogeneous Rule Mismatch (n = 4)

**Study:** `org_frontier/studies/heterogeneous_rule_mismatch_n4`  
**Branch:** `study/dec18-heterogeneous-rules-n4`  
**Date:** 2026-12-18  
**Engine:** Exact IIT 4.0 via pinned PyPhi (`1.2.1.dev1470+gb78d0e342`), `pyphi.new_big_phi.sia()`, `PROGRESS_BARS = False`, `PARALLEL = False`.

---

## 1. System Definition

We study an `n = 4` binary recurrent network with nodes ordered `(0: H1, 1: H2, 2: A, 3: O)`, representing two human agents (`H1, H2`) coupled to an algorithmic aggregator (`A`) and organizational outcome (`O`).

### 1.1 Fixed Recurrent Ring-Plus-Chords Topology

Every node has in-degree `k_i in {2, 3}` and no self-loops (`CM[i, i] = 0`):

- **Recurrent ring:** `H1 -> H2 -> A -> O -> H1`
- **Cross-subsystem chords:** `H1 -> A`, `H2 -> O`, `A -> H1`, `O -> H2`, `O -> A`, `A -> H2`

Exact parent sets `pa(i)` and degrees:

| Node | Index | Role | Parents `pa(i)` | `d_in` | `d_out` | Rule |
|---|---|---|---|---|---|---|
| `H1` | 0 | Human 1 | `{A, O}` | 2 | 2 | `r_H` |
| `H2` | 1 | Human 2 | `{H1, A, O}` | 3 | 2 | `r_H` |
| `A` | 2 | Algorithm | `{H1, H2, O}` | 3 | 3 | `r_A` |
| `O` | 3 | Outcome | `{H2, A}` | 2 | 3 | `r_A` |

Total directed edges: `10` (out of `12` possible off-diagonal edges). Because `{H1, H2}` have out-degree `(2, 2)` while `{A, O}` have out-degree `(3, 3)`, the two subsystems are **structurally non-isomorphic**, enabling a genuine test of directional rule-assignment asymmetry (`(r_H, r_A)` vs `(r_A, r_H)`).

### 1.2 Mechanism Rules and TPM

Human nodes `{H1, H2}` run rule `r_H in {AND, OR, MAJ, XOR}`, and algorithmic/outcome nodes `{A, O}` run rule `r_A in {AND, OR, MAJ, XOR}`. For node `i` with `k = |pa(i)|` and parent sum `s = sum_{j in pa(i)} x_j`:

- `AND(x) = 1.0` if `s == k` else `0.0`
- `OR(x) = 1.0` if `s >= 1` else `0.0`
- `XOR(x) = 1.0` if `s mod 2 == 1` else `0.0`
- `MAJ(x) = 1.0` if `2s > k`, `0.0` if `2s < k`, and `0.5` if `2s == k` (unbiased tie on `k = 2` nodes; deterministic strict majority on `k = 3` nodes)

With coupling strength `c in (0, 1]` and channel noise `eps in [0, 0.5]`, the state-by-node TPM is:

```
p_i(1 | x) = 0.5 + (1 - 2 * eps) * c * (f_i(x) - 0.5)
```

### 1.3 Experimental Design

1. **Main 16-pair sweep:** All `4 x 4 = 16` ordered pairs `(r_H, r_A) in {AND, OR, MAJ, XOR}^2` × `c in {0.5, 1.0}` at `eps = 0.05` (**32 networks**).
2. **Corner noise sweeps:** `eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}` at `c = 1.0` for 7 pairs — 3 homogeneous `(XOR, XOR)`, `(AND, AND)`, `(MAJ, MAJ)` and 4 maximally mismatched `(XOR, AND)`, `(AND, XOR)`, `(XOR, MAJ)`, `(MAJ, XOR)` (**42 evaluations**, 35 new beyond the main grid; **67 unique networks** total).
3. **Exact evaluation:** For every network and all `2^4 = 16` states, evaluate exact `pyphi.new_big_phi.sia()` across all `11` multi-node candidate subsystems (sizes 2, 3, 4; `176` calls/network, `11,792` sweep `sia()` calls). Raw `sia.phi` is logged alongside clamped `Phi = max(0.0, sia.phi)`. For each state, the winning complex is the multi-node subsystem maximizing clamped `Phi` (ties broken by largest cardinality, then lexicographically; if max clamped `Phi == 0`, no winning complex).

### 1.4 Controls

- **C1 (Null control):** At `eps = 0.50`, `p_i(1 | x) = 0.5` identically for all `i, x`; exact clamped `Phi == 0.0` across all states and subsystems on all 7 corner pairs.
- **C2 (Node-relabeling invariance):** Under a fixed non-trivial node permutation `pi = (2, 3, 0, 1)` (and `(1, 0, 3, 2)`) on 4 representative networks at `c = 1.0, eps = 0.05` (`(XOR, XOR)`, `(AND, AND)`, `(MAJ, MAJ)`, `(XOR, AND)`), compare both raw `sia.phi` and clamped `max(0, sia.phi)` across all `16 x 11 = 176` state-subsystem pairs per network (`704` pairs total). Report both raw and clamped exact invariance rates and max absolute discrepancy.
- **C3 (Analytic CM exactness & PyPhi purity):** Verify `pyphi.tpm.infer_cm(tpm)` equals the analytic `CM` identically across all `c > 0, eps < 0.5` networks, and verify `0/77` installed PyPhi `.py` files have been modified (disclosing the unused `graphillion.py` stub in `FINDINGS.md`).

---

## 2. Pre-registered Quantitative Hypotheses (H1–H6)

- **H1 (Homogeneous diagonal vs. heterogeneous off-diagonal `Phi_4`):** Across the 16 `(r_H, r_A)` pairs at `c = 1.0, eps = 0.05`, the mean full-system 4-node integration `mean_state(Phi_4)` on the homogeneous diagonal (`r_H == r_A`, 4 pairs) will exceed the mean on the heterogeneous off-diagonal (`r_H != r_A`, 12 pairs) by at least `+0.15` bits (i.e., `mean_diag(Phi_4) - mean_offdiag(Phi_4) >= 0.15`).
- **H2 (`(XOR, AND)` vs. `(AND, XOR)` directional asymmetry):** At `c = 1.0, eps = 0.05`, assigning the non-monotone `XOR` rule to the higher-out-degree algorithmic/outcome pair `{A, O}` (`(AND, XOR)`) will yield strictly higher mean 4-node integration `Phi_4` than assigning `XOR` to the lower-out-degree human pair `{H1, H2}` (`(XOR, AND)`), with `Phi_4(AND, XOR) - Phi_4(XOR, AND) >= 0.05` bits.
- **H3 (Human `{H1, H2}` vs. AI `{A, O}` inclusion under rule mismatch):** Across the 12 heterogeneous off-diagonal pairs at `c = 1.0, eps = 0.05`, mean AI-subsystem node inclusion rate (fraction of states in which `A` or `O` belongs to the winning complex, averaged over `{A, O}`) will exceed mean human-subsystem node inclusion rate (averaged over `{H1, H2}`) by at least `+5.0` percentage points, driven by the higher out-degree of `{A, O}`.
- **H4 (Full-system `{H1, H2, A, O}` win rates across the 16 rule pairs):** At `c = 1.0, eps = 0.05`, the homogeneous `(XOR, XOR)` pair will achieve the highest full-system 4-node win rate (`>= 75%` of the 16 states), whereas at least `6` of the `12` heterogeneous pairs will have full-system win rates `<= 25%`, fragmenting into 2- or 3-node sub-complexes.
- **H5 (Noise monotonicity on homogeneous vs. mixed corners):** Across the 6 noise levels `eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}` at `c = 1.0`, mean `Phi_4` will be monotonically non-increasing in `eps` (tolerance `1e-9`) on all 3 homogeneous corners `(XOR, XOR)`, `(AND, AND)`, `(MAJ, MAJ)`, while at least `1` of the 4 mixed corners will exhibit a non-monotonic noise-induced bump (`Phi_4(eps_k) > Phi_4(eps_{k-1}) + 1e-4`) due to reachability or transition-smoothing effects between mismatched rules.
- **H6 (PyPhi 4.0 upstream defects):** Running the full study and PyPhi 4.0 audit suite (`results/pyphi_audit.json`) will reproduce at least `7` of the `11` catalogued PyPhi 4.0 upstream defects (including negative raw `sia.phi`, `conditionally_independent` 2D SBN crash, `cut_matrices` asymmetry, `StateUnreachableError` pickle doubling, and `1e-9` ghost-edge sensitivity) with exact `file:line` references.
