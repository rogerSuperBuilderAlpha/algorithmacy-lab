# Organizational Resilience Under Node Knockouts & Clamping Interventions (4 Flagship $n = 5$ Architectures, `IIT_4_0_2026`)

This foundations study measures exact stationary macro-emergence (`TRUE_MACRO` count & $\pi$-mass, $\mathbb{E}_\pi[\varphi_s^{\text{macro}}]$) and full CES $\mathbb{E}_\pi[\Phi]$ under both **clamp-to-0** ($x_k \equiv 0$) and **clamp-to-1** ($x_k \equiv 1$) node knockouts across every non-isomorphic node role in 4 canonical $n = 5$ organizations:
1. `hierarchy_and_n5` ($\epsilon = 0.05$)
2. `shared_mediator_hub_xor` ($\epsilon = 0.05$)
3. `XOR_d1_majority_ring_n5` ($\epsilon \in \{0.05, 0.10\}$)
4. `AND_d1_majority_ring_n5` ($\epsilon \in \{0.05, 0.10\}$)

## Key Takeaways
- **Algorithmic / Hub Single-Point Fragility (`LVR_TM = 1.51x–5.52x`):** Knocking out the algorithmic mediator/dopant or executive hub inflicts **1.5x–5.5x** greater macro-emergence loss than knocking out a human/MAJ node across all 4 architectures. In `shared_mediator_hub_xor`, clamping algorithmic hub `M` collapses `TRUE_MACRO` from `36.7%` to **`0.0%`** (`LVR_TM = 4.38x`), whereas clamping a human dyad node retains `20.8%–35.8%`.
- **Huge Clamp-Polarity Asymmetry in Monotone `AND` Systems:** In `hierarchy_and_n5`, Executive `clamp=0` kills the system (`Phi=0.0`, `TM=0%`), while `clamp=1` doubles `Phi` (`3.27 -> 7.04`); Manager/Leaf `clamp=1` boosts `TRUE_MACRO` **2.2x–2.4x above intact** (`7.5% -> 16.4% / 18.1%`). In `AND_d1_majority_ring_n5`, clamping an adjacent MAJ to `0` kills the `AND` dopant (`TM=3.2%, Phi=12.3`), while `clamp=1` converts it to a `COPY` relay (`TM=15.0%, Phi=61.1`).
- **Interventional Clamping vs Observational Background Conditioning:** Verified 16/16 `pyphi.analyze(..., subset=...)` background-conditioned probes (0 errors), confirming that interventional clamping ($x_k \equiv v$ at all times) differs systematically from observational IIT 4.0 background conditioning (where $x_k(t) = v$ still constrains $s(t-1)$ through $k$'s mechanism).

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`.
