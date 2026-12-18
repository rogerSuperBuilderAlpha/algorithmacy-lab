# When Automated Wildfire Routing Locks Out the Field — and When Majority Override Beats Parity

**Study:** [`org_frontier/studies/algorithmic_wildfire_evacuation_routing_n4/`](../../org_frontier/studies/algorithmic_wildfire_evacuation_routing_n4/)  
**Date:** 2026-12-18

Wildfire evacuation is one of the highest-stakes coordination problems in municipal governance. Four actors have to act together under time pressure: the **Resident (`R`)** deciding whether to evacuate or reroute, the **Incident Commander (`I`)** reading fire-line conditions on the ground, a **Predictive Spread/Routing AI (`A`)** forecasting fire movement and road congestion, and **Municipal Dispatch (`D`)** broadcasting orders.

Using exact Integrated Information Theory (IIT 4.0) via PyPhi, we swept **135** four-node networks (**22,704** exact `sia` evaluations, plus **4,400** control evaluations) across two governance levers:
- **Automated routing weight (`a ∈ [0, 1]`):** how much Dispatch relies on the AI instead of direct Resident–Commander field coordination.
- **Commander local override (`v ∈ [0, 1]`):** how much binding feedback the Incident Commander keeps over automated routing and dispatch.

We tested three decision rules (`AND`, `XOR`, `MAJ`), noise levels from `eps = 0.0` to `eps = 0.50`, and six pre-registered hypotheses. Three held, and three were honestly refuted—revealing two sharp lessons about algorithmic emergency coordination and one major bug in PyPhi 4.0 itself.

---

## 1. Full automation expels the field, even when the AI loop is fragile

At full automation without commander override (`a = 1.0, v = 0.0, eps = 0.05`), both the Resident and the Incident Commander dropped to **0.0% inclusion** across every rule (`AND`, `XOR`, `MAJ`), and whole-system 4-node integration `Φ_4` collapsed to **0.0 bits**. The human field actors were completely outside the causal core.

Yet our pre-registered **H1** was **refuted**: we predicted that the `{A, D}` AI–Dispatch dyad would uniquely win all `16/16` states across all three rules. Instead, `{A, D}` uniquely won only **8/16** states under `XOR`, **4/16** under `AND`, and **0/16** under `MAJ` (because a two-input majority rule with self-tie-breaking reduces to independent self-copy, eliminating cross-node causal power altogether). The same effect refuted **H3** at the `a = 0.0` field baseline: `A` and `D` stayed at **0.0%** everywhere, but `{R, I}` won only `8/16` (`XOR`), `4/16` (`AND`), and `0/16` (`MAJ`) states.

## 2. Commander override restores both the Resident and Commander — and flips the usual rule ordering

Restoring full commander local override (`a = 1.0, v = 1.0, eps = 0.05`) supported **H2** across all three rules:
- **`XOR`:** `R` and `I` recovered to **100.0% / 100.0%**, with unique 4-node `{R, I, A, D}` wins in **100.0%** (`4/4`) of positive states (`mean Φ_4 = 0.115111` bits).
- **`MAJ`:** `R` and `I` recovered to **66.67% / 66.67%**, with unique 4-node wins in **33.33%** (`2/6`) and the highest whole-system integration in the entire study: **`mean Φ_4 = 0.364185` bits** (`1.0` bit at `eps = 0.0`).
- **`AND`:** `R` and `I` recovered to **55.56% / 55.56%**, with unique 4-node wins in **11.11%** (`1/9`, `mean Φ_4 = 0.182093` bits).

That surge under `MAJ` refuted **H4**: across the 75-cell main grid, mean clamped `Φ_4` ordered **`MAJ (0.028764) > XOR (0.022849) > AND (0.019589)` bits**, reversing the standard `XOR > AND > MAJ` hierarchy. Why? Once commander override is active, each actor's majority vote combines **three distinct inputs** (itself plus two neighbors) rather than repeating its own state. Majority voting transitions from a dead self-loop at `v = 0` to the strongest four-way integrator at `v = 1`.

Noise decay (**H5**) held cleanly on **12/12** trajectories: increasing channel noise monotonically reduced integration to identically **0.0** at `eps = 0.50`.

## 3. A 0.88-bit PyPhi 4.0 relabeling bug caught by our invariance control

Our node-relabeling control (**C2**) reversed node indices `(0, 1, 2, 3) -> (3, 2, 1, 0)` with **0.0** TPM isomorphism error. Winning complexes matched on **96/96** states, but on `MAJ (a = 1.0, v = 1.0, eps = 0.05)`, PyPhi's deterministic index-order tie-breaker over tied cause/effect intrinsic information flipped **8** individual 2-node subsystem evaluations from clamped **`0.0`** (`raw = -0.012264`) to **`+0.876872` bits** purely from relabeling the nodes.

In total, our standing PyPhi 4.0 audit (**H6**) reproduced **8 of 10** upstream defects—including **3,804** negative `sia.phi` calls (min `-0.778237`), `sbn2sbs -> sbs2sbn` float drift mutating **60/75** networks (**221** false edges), a **19.52×** `cm=None` slowdown, `NullPhiStructure` missing `.node_indices`, `ExplicitTPM.conditionally_independent()` crashing with `ValueError`, `StateUnreachableError` doubling its message on pickle, and `_cut_matrices(4, symmetric=True)` yielding **32/63** asymmetric matrices—all with PyPhi untouched on disk (SHA-256 verified across all 77 files).
