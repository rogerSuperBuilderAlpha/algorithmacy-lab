# When an Algorithm Allocates a River Basin, Giving the Environmental Trust a Veto Still Leaves Farmers and Cities Outside the Core

*Plain-language report from [`org_frontier/studies/algorithmic_water_basin_allocation_n5/`](../../org_frontier/studies/algorithmic_water_basin_allocation_n5/)*

Suppose five actors share a river basin: **Upstream Farmers (`U`)**, **Downstream Cities (`D`)**, an **Automated Hydrologic Allocation Model (`A`)**, a **Basin Compact Authority (`B`)**, and an **Environmental Trust / Steward (`E`)**.

We wanted to know what happens to the causal center of gravity of the basin when you turn up two dials:
1. **Algorithmic allocation weight (`g`)** — how much the automated hydrologic model `A` mediates water releases.
2. **Compact and steward veto (`f`)** — how strongly the legal compact authority `B` and environmental trust `E` can override `A` using user and ecological feedback.

We ran exact five-node Integrated Information Theory (IIT 4.0) calculations in PyPhi across **63 unique `n = 5` networks** (**52,416 exact `sia()` calls** across all 32 basin states and all 26 multi-actor subsets) under three coordination rules: **`XOR`** (synergistic parity), **`AND`** (conjunctive unanimity), and **`MAJ`** (majority/linear averaging).

## 1. Algorithmic lock-in expels every stakeholder in 100% of states

When the allocation model runs at full weight without compact/steward veto (`g = 1.0, f = 0.0`), the model and the compact authority (`{A, B}`) form a closed two-actor core that **uniquely wins 100.0% of positive-`Phi` states across all three rules** (`16/16` under `XOR`, `8/8` under `AND`, `24/24` under `MAJ`). Upstream farmers, downstream cities, and the environmental trust all drop to **0.0% inclusion**, and whole-basin integration `Phi_5` collapses to **0.000000 bits**.

That confirmed our first pre-registered hypothesis (**H1 supported**).

## 2. The surprise: a full veto brings back the steward, not always the water users

We expected that turning compact/steward veto all the way up (`g = 1.0, f = 1.0`) would restore farmers, cities, and the environmental trust above 50% inclusion across all three rules (**H2**). **The data refuted that.**

- **The environmental trust (`E`) always came back:** `100.0%` under `XOR`, `78.57%` under `MAJ`, and `66.67%` under `AND`.
- **Farmers (`U`) and cities (`D`) split sharply by coordination rule:**
  - Under **`XOR`**, all five actors fused into a single unified basin complex (`100.0%` unique `UDABE` wins, `mean Phi_5 = 0.172119` bits).
  - Under **`AND`**, farmers and cities reached only **`46.67%`** inclusion (`6.67%` unique 5-node wins, `mean Phi_5 = 0.149988` bits).
  - Under **`MAJ`**, farmers and cities reached only **`39.29%`** inclusion, with **`0.0%`** unique 5-node wins and `mean Phi_5 = 0.000000` bits—the compact-steward pair `{B, E}` and triad `{A, B, E}` dominated instead.

The institutional lesson is concrete: bolting a legal or ecological veto onto an algorithmic allocation engine reliably brings the *veto holder* back into the causal core, but under conjunctive or majority rules it can still leave the actual water users on the outside looking in.

## 3. Halfway hybrid governance dilutes whole-basin integration

We also tested a 50/50 hybrid regime (`g = 0.5, f = 1.0`), mixing direct user-compact negotiation with algorithmic-veto mediation, expecting `XOR` to still dominate (**H3**). **That was also refuted.** At `(0.5, 1.0)`, unique 5-node complex wins dropped to **`0.0%` across all three rules**, and `AND` (`0.020854` bits) actually out-integrated `XOR` (`0.006041` bits; `MAJ = 0.002734` bits) as competing sub-cores (`{U, D}` and `{B, E}`) split the basin.

Across the full 13-point main grid at `eps = 0.05`, overall mean whole-basin integration still ordered **`XOR (0.025146) > AND (0.022574) > MAJ (0.000511)` bits** (**H4 supported**), and all six noise-sweep curves decayed monotonically to `0.000000` bits at `eps = 0.50` (**H5 supported**).

## 4. Eight upstream PyPhi 4.0 bugs reproduced on `n = 5`

Following our standing PyPhi audit rule (**H6 supported**), we logged **8/8** concrete upstream defects in pinned PyPhi `b78d0e342` (with all 77 package files untouched on disk):
1. Leaving `cm=None` on sparse `n = 5` networks caused up to an **`88.63x` slowdown** and `0.393389`-bit raw drift.
2. **`7,415 / 52,416` (`14.15%`)** exact `sia()` calls returned negative raw `phi` values (down to **`-4.160217` bits**).
3. `sbn2sbs -> sbs2sbn` floating-point drift (`3.33e-16`) mutated **`39/39`** networks in `infer_cm()`, adding **`349` false edges**.
4. `_cut_matrices(5, symmetric=True)` produced **`992 / 1,023` (`96.97%`)** asymmetric cut matrices.
5. `NullPhiStructure` lacked `.node_indices` on **`32/32`** zero-`Phi` states.
6. Even though `U` and `D` are 100% mirror-symmetric in the TPM (`max_diff = 0.0`), `maximal_complex()` flipped winning complexes on **`6/96`** states under `U <-> D` swap and raw `sia.phi` had `54/192` `U <-> D` mismatches.
7. `ExplicitTPM.conditionally_independent()` raised `ValueError` on valid 2D state-by-node TPMs.
8. `StateUnreachableError` doubled its error string after pickle round-trip.

Full data, code, controls, and audit reproducers live in [`org_frontier/studies/algorithmic_water_basin_allocation_n5/`](../../org_frontier/studies/algorithmic_water_basin_allocation_n5/).
