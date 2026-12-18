# Centralizing Three Human Peers Through One Algorithmic Hub Destroys Integration

**Study**: [`org_frontier/studies/ring_vs_hub_algorithmic_topology_n4/`](../../org_frontier/studies/ring_vs_hub_algorithmic_topology_n4/)  
**Date**: 2026-12-18  
**Method**: Exact IIT 4.0 (`pyphi.new_big_phi.sia()`), 105 unique 4-node networks, 18,480 `sia()` calls  

---

## The Question

Suppose three human peers (`H1`, `H2`, `H3`) coordinate directly in a peer-to-peer ring. Now introduce a central algorithmic platform hub (`A`) and gradually replace direct peer-to-peer links with hub-and-spoke connections ($w$ from `0.0` to `1.0`).

Does centralizing the group through an algorithmic hub **increase** whole-system integrated information ($\Phi_4$), or **destroy** it?

We tested this across three coordination rules (`AND`, `XOR`, `MAJ`), three levels of hub reciprocity ($r \in \{0.0, 0.50, 1.0\}$, from pure top-down broadcast to full bidirectional feedback), and six noise levels ($\varepsilon \in \{0.0, 0.01, 0.05, 0.15, 0.30, 0.50\}$).

---

## What Happened

Four of our six pre-registered hypotheses were **refuted**—and the refutations point to a clean structural law:

1. **Pure hub centralization slashes integration under every rule.**  
   Even when the algorithmic hub listens to all three peers with full bidirectional feedback ($r = 1.0, \varepsilon = 0.05$), replacing the peer-to-peer ring ($w = 0.0$) with a pure star ($w = 1.0$) collapses integration:
   - **`XOR`**: peer-ring $\Phi_3 = 0.688776$ bits $\to$ pure-star $\Phi_4 = 0.054973$ bits (**$-92.0\%$**, a 12.5× drop).
   - **`AND`**: peer-ring $\Phi_3 = 0.575029$ bits $\to$ pure-star $\Phi_4 = 0.116335$ bits (**$-79.8\%$**, a 4.9× drop).
   - **`MAJ`**: peer-ring $\Phi_3 = 0.103991$ bits $\to$ pure-star $\Phi_4 = 0.000000$ bits (**total collapse**).

2. **Top-down broadcast destroys everything (H2 supported).**  
   When the hub broadcasts to the peers without reading them back ($w = 1.0, r = 0.0$), every single multi-node subset drops to `0.000000` bits across all 16 states and all three rules.

3. **Hybrid ring + hub strictly beats pure star for every rule (H4 refuted).**  
   We predicted that at full reciprocity ($r = 1.0$), whole-system $\Phi_4$ would peak at full centralization ($w = 1.0$). It never did. Every rule peaked at an **intermediate hybrid** that keeps direct peer-to-peer links alive alongside the hub:
   - `AND`: peaks at $w = 0.75$ (`0.168199` bits vs. `0.116335` at $w = 1.0$).
   - `XOR`: peaks at $w = 0.75$ (`0.062988` bits vs. `0.054973` at $w = 1.0$).
   - `MAJ`: peaks at $w = 0.25$ (`0.022038` bits vs. `0.000000` at $w = 1.0$).
   And across the 45-cell main grid, `AND` (`0.030926` bits) beat `XOR` (`0.020573` bits) and `MAJ` (`0.005199` bits), reversing the usual `XOR > AND > MAJ` ordering because a single hub creates a 1-bit bottleneck that collapses parity on most states.

4. **Tiny noise unlocks deterministic dead zones (H5 refuted).**  
   On 7 of 12 noise curves, raising noise from $\varepsilon = 0.0$ to $\varepsilon = 0.01$ *increased* winning-complex $\Phi$ (for example, pure-star `MAJ` jumped from `0.000000` to `0.203860` bits) before decaying monotonically to `0.0` at $\varepsilon = 0.50$. Deterministic updates at $\varepsilon = 0.0$ leave 956 subsystem states unreachable; a 1% noise floor restores reachability.

---

## PyPhi 4.0 Upstream Audit (8/10 Defects Reproduced)

Running this study against pinned PyPhi `1.2.1.dev1470+gb78d0e342` (all 77 `site-packages/pyphi/**/*.py` files verified untouched on disk) reproduced **8/10** upstream defects directly on our ring-vs-hub networks, including:
- `1,970 / 18,480` negative raw `sia.phi` values (min `-4.307221` bits),
- `251 / 3,168` raw node-relabeling asymmetries up to `1.663327` bits (with `0/3,168` clamped asymmetries),
- `maximal_complex()` returning 48 singletons, 26 live `NullPhiStructure` `AttributeError`s on `.node_indices`, and 28 relabeling flips across 144 states,
- `StateUnreachableError` firing live 956 times and double-wrapping its message across `ProcessPoolExecutor`,
- `ExplicitTPM.conditionally_independent()` crashing with a broadcast `ValueError` on 2D state-by-node TPMs,
- `_cut_matrices(4, symmetric=True)` returning 32/63 asymmetric matrices, `1e-9` ghost edges in `infer_cm()`, and `jsonify.dumps(sia)` emitting 7 `PyPhiWarning`s while dropping `ties`.

Full numbers and reproduction commands live in [`FINDINGS.md`](../../org_frontier/studies/ring_vs_hub_algorithmic_topology_n4/FINDINGS.md).
