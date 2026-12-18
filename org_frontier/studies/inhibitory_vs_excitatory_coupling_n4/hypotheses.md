# Pre-Registered Hypotheses: Excitatory Consensus vs. Inhibitory Devil's-Advocate Dissent in Signed Directed Triads (n = 4)

- **Study path**: `org_frontier/studies/inhibitory_vs_excitatory_coupling_n4/`
- **Branch**: `study/dec18-inhibitory-excitatory-n4`
- **Date**: 2026-12-18
- **Instrument**: Exact IIT 4.0 `pyphi.new_big_phi.sia()` (PyPhi pinned `1.2.1.dev1470+gb78d0e342`), evaluated across all 11 multi-node subsets (6 pairs, 4 triples, 1 full 4-node system) $\times$ 16 binary states.
- **Pre-registration commitment**: This file is committed alone (Commit 1) before any PyPhi code is written or executed.

---

## 1. Research Question

Two humans (`H1`, `H2`), an algorithm (`A`), and a shared outcome (`O`) coordinate on a fixed, strongly connected directed graph. Some links are **excitatory** (a source's "yes" pushes its target toward "yes"); others are **inhibitory** (a source's "yes" pushes its target toward "no"), i.e. the source's input is NOT-inverted before the target's gate is evaluated. Inhibitory links model *devil's-advocate dissent*: a party whose role is to contradict.

Does the **sign structure** of the links—in particular whether the number of inhibitory links on the 4-cycle is even (a *balanced* cycle) or odd (a *frustrated* cycle)—change whole-system integrated information ($\Phi_4$)? Is `XOR` invariant to sign inversion (a gauge symmetry of parity)? Does inhibitory dissent rescue `MAJ` from zero-$\Phi$ collapse?

---

## 2. Distinct Causal Model (Signed Directed Coupling on a Fixed Topology)

Four binary nodes $s = (h_1, h_2, a, o) \in \{0, 1\}^4$ ordered `(H1, H2, A, O)` (indices `0, 1, 2, 3`).

### Fixed topology (8 directed edges; each node has in-degree 2 and out-degree 2)
- **4-cycle** $C_4$: `H1 -> H2 -> A -> O -> H1` (edges $e_1 = $ `H1->H2`, $e_2 = $ `H2->A`, $e_3 = $ `A->O`, $e_4 = $ `O->H1`).
- **Cross-links** (always excitatory): `H1 -> A`, `A -> H1`, `H2 -> O`, `O -> H2`.
- Incoming edges per target: `H1` $\leftarrow$ {`O` (cycle), `A` (cross)}; `H2` $\leftarrow$ {`H1` (cycle), `O` (cross)}; `A` $\leftarrow$ {`H2` (cycle), `H1` (cross)}; `O` $\leftarrow$ {`A` (cycle), `H2` (cross)}.

### Parameters
1. **Number of inhibitory cycle edges** $k \in \{0, 1, 2, 3, 4\}$: the first $k$ cycle edges in the fixed order $(e_1, e_2, e_3, e_4)$ carry sign $-1$; all other edges carry sign $+1$. The 4-cycle sign product is $(-1)^k$: $k \in \{0, 2, 4\}$ are **balanced** (even), $k \in \{1, 3\}$ are **frustrated** (odd, devil's-advocate cycles).
2. **Inhibition strength** $\text{inh} \in \{0.0, 0.50, 1.0\}$: for an edge with sign $\sigma_e \in \{+1, -1\}$ carrying source value $x$, the effective input is
   $$\tilde{x}_e = x \quad (\sigma_e = +1), \qquad \tilde{x}_e = (1 - \text{inh})\, x + \text{inh}\,(1 - x) \quad (\sigma_e = -1).$$
   $\text{inh} = 0$: inhibitory edges act excitatory (sign has no effect); $\text{inh} = 0.5$: the inhibitory edge becomes an uninformative constant $0.5$ (functionally cut); $\text{inh} = 1$: full NOT inversion.
3. **Gate rule** $\text{rule} \in \{\text{AND}, \text{XOR}, \text{MAJ}\}$ applied to a node's two effective inputs $(u, v) \in [0, 1]^2$:
   - `AND`: $u \cdot v$
   - `XOR`: $u + v - 2uv$
   - `MAJ`: $\tfrac{1}{2}(u + v)$
4. **Channel noise** $\varepsilon \in \{0.0, 0.01, 0.05, 0.15, 0.30, 0.50\}$: $P(i' = 1 \mid s) = (1 - 2\varepsilon)\, g_{\text{rule}}(\tilde{x}_{\text{cyc}(i)}, \tilde{x}_{\text{cross}(i)}) + \varepsilon$.

### Analytical connectivity matrix (CM)
`cm[src, dst] = 1` iff `src -> dst` is one of the 8 edges **and** the edge is not functionally cut, i.e. not (inhibitory **and** $\text{inh} = 0.5$). No self-loops. (At $\text{inh} = 0.5$ the functionally cut edges are excluded, so CM is checked against functional dependence only for $\text{inh} \neq 0.5$.)

### Experimental grid
- **Main grid**: $5\ (k) \times 3\ (\text{inh}) \times 3\ (\text{rule}) = 45$ networks at $\varepsilon = 0.05$.
- **Noise sweep**: $\varepsilon \in \{0.0, 0.01, 0.05, 0.15, 0.30, 0.50\}$ across 4 corners:
  1. All-excitatory consensus: $(k = 0, \text{inh} = 1.0)$
  2. Single devil's-advocate edge (frustrated): $(k = 1, \text{inh} = 1.0)$
  3. Balanced double inhibition: $(k = 2, \text{inh} = 1.0)$
  4. Partial inhibition, single edge: $(k = 1, \text{inh} = 0.5)$
  $\times 3$ rules $= 72$ corner-noise cells (60 additional unique networks beyond the 12 overlapping $\varepsilon = 0.05$ cells), for **105 unique 4-node networks** total.

---

## 3. Pre-Registered Hypotheses (H1–H6)

All $\Phi$ comparisons use clamped $\Phi = \max(0.0, \text{raw } \text{sia.phi})$ while logging every negative raw `sia.phi` for the PyPhi 4.0 upstream audit. A subset uniquely wins a state if it achieves the strictly highest clamped $\Phi > 10^{-9}$ among all 11 multi-node subsets (ties within $10^{-9}$ are recorded as ties, not unique wins).

- **H1 (`XOR` sign-gauge invariance)**: At $\text{inh} = 1.0$, $\varepsilon = 0.05$, `XOR` is invariant to edge-sign inversion: for every $k \in \{1, 2, 3, 4\}$, the multiset of clamped $\Phi$ values over all 11 subsets $\times$ 16 states equals that of $k = 0$ (within $10^{-9}$ after sorting), and mean clamped $\Phi_4$ is identical across all five $k$. (Rationale: complementing one XOR input complements the XOR output, so sign flips can be absorbed by relabeling node values.)
- **H2 (Odd-cycle frustration collapses `AND` and `MAJ`)**: At $\text{inh} = 1.0$, $\varepsilon = 0.05$, frustrated odd cycles have strictly lower mean clamped $\Phi_4$ than all-excitatory consensus: for both `AND` and `MAJ`, $\Phi_4(k{=}1) < \Phi_4(k{=}0)$ and $\Phi_4(k{=}3) < \Phi_4(k{=}0)$.
- **H3 (Inhibitory dissent rescues `MAJ`)**: At $\text{inh} = 1.0$, $\varepsilon = 0.05$, `MAJ` all-excitatory consensus ($k = 0$) has mean clamped $\Phi_4 \le 10^{-9}$, and at least one inhibitory $k \in \{1, 2, 3, 4\}$ raises `MAJ` mean clamped $\Phi_4$ strictly above $10^{-9}$.
- **H4 (Main-grid rule ordering & even/odd balance effect)**: Across the 45-cell main grid ($\varepsilon = 0.05$), mean clamped $\Phi_4$ strictly orders `XOR > AND > MAJ`; and for `AND` and `MAJ` at $\text{inh} = 1.0$, the mean of $\Phi_4$ over balanced inhibitory counts $k \in \{2, 4\}$ strictly exceeds the mean over frustrated counts $k \in \{1, 3\}$.
- **H5 (Monotonic noise decay)**: Across all 12 corner $\times$ rule noise curves ($\varepsilon \in \{0.0, 0.01, 0.05, 0.15, 0.30, 0.50\}$), mean winning-complex clamped $\Phi$ decays monotonically (non-increasing within $10^{-9}$) to `0.0` bits at $\varepsilon = 0.50$.
- **H6 (PyPhi 4.0 upstream software-engineering audit)**: Running this study against pinned PyPhi `1.2.1.dev1470+gb78d0e342` reproduces $\ge 7/10$ documented PyPhi 4.0 upstream defects directly on this study's signed networks (negative raw `sia.phi`, C2 node-relabeling asymmetry, `infer_cm()` false/missing edges, `cm=None` slowdown/drift, `1e-9` ghost edge, `maximal_complex()` singletons/flips/`NullPhiStructure`, `StateUnreachableError` pickle doubling, `conditionally_independent()` defect, `_cut_matrices(4, symmetric=True)` asymmetry, and `jsonify.dumps(sia)` warnings/tie drops) while keeping all 77 `site-packages/pyphi/**/*.py` files untouched on disk.

---

## 4. Pre-Registered Controls (C1–C3)

- **C1 (Analytical TPM/CM & maximum-noise null)**: Every generated state-by-node TPM has shape `(16, 4)`, entries in `[0, 1]`, matches the closed-form equations within $10^{-12}$, has the analytical CM above (checked against functional dependence for $\text{inh} \neq 0.5$ and $\varepsilon < 0.5$), and yields clamped $\Phi = 0.0$ across all 11 subsets $\times$ 16 states at $\varepsilon = 0.50$. Additionally, at $\text{inh} = 0.0$ all five $k$ produce identical TPMs.
- **C2 (Node-relabeling invariance + `XOR` sign-gauge invariance)**: (a) Node reversal `(H1, H2, A, O) -> (O, A, H2, H1)` and human transposition `(H1, H2, A, O) -> (H2, H1, A, O)` on $(k, \text{inh}) \in \{(0, 1.0), (1, 1.0), (2, 1.0)\} \times$ `{AND, XOR, MAJ}` at $\varepsilon = 0.05$; report clamped and raw `sia.phi` discrepancies (any clamped discrepancy $> 10^{-9}$ is flagged as a PyPhi 4.0 upstream defect). (b) `XOR` sign-gauge test: compare every subset $\times$ state clamped $\Phi$ (as a sorted multiset and state-by-state) for `XOR` at $\text{inh} = 1.0$ across $k = 0..4$.
- **C3 (PyPhi disk integrity & quick-mode determinism)**: Combined SHA-256 across all 77 `site-packages/pyphi/**/*.py` files remains `54e4f3f404e52b9604cb7c08afd6eacc8c8d975a79bbe2c038d7089e5716d471` before and after execution, and `--quick --jobs 2` completes deterministically in `< 30 s`.
