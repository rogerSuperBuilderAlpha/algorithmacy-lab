# When Prosumers Trade Around the Algorithm: A Five-Node Microgrid Experiment

*Study: `org_frontier/studies/algorithmic_decentralized_energy_microgrid_n5/` · Exact IIT 4.0 (PyPhi `b78d0e342`) · 39 five-node systems, 11,232 exact `sia` calls*

Community microgrids promise something cleaner than a top-down utility: two rooftop-solar prosumers (`P1`, `P2`), a shared community battery (`S`), a local market-clearing algorithm (`M`), and a distribution utility regulator (`U`) coordinating locally.

We tested what actually happens to causal integration (`Phi`) when two everyday engineering knobs turn:
1. **Market-clearing opacity (`m in {0.0, 0.5, 1.0}`)**: as `m` rises, the market-clearing algorithm and community storage couple tightly to each other while cutting feedback from the prosumers and the utility.
2. **Bilateral peer-to-peer trading (`b in {0.0, 0.5, 1.0}`)**: as `b` rises, `P1` and `P2` bypass the clearing signal and trade directly with one another.

We pre-registered six falsifiable hypotheses before running a single PyPhi calculation, checked three controls (all three passed), and swept all `27` main cells across three logic rules (`AND`, `XOR`, `MAJ`) plus `12` control systems (`39` systems, `11,232` exact `sia` calls).

## What Happened

1. **Opaque clearing expels everyone except the machine-battery pair (H1 supported).**  
   At full opacity with no peer trading `(m = 1.0, b = 0.0)`, the algorithmic-storage core `{M, S}` is the unique winning complex on `100%` (`32/32`) of states across all three rules. Both prosumers (`P1`, `P2`) and the utility regulator (`U`) drop to `0.0%` inclusion.

2. **Bilateral peer trading does not re-integrate the microgrid—it splits it (H2 supported).**  
   Turn on full peer-to-peer trading under opacity `(m = 1.0, b = 1.0)`, and the full five-node consortium still wins `0.0%` of states. Instead, `P1` and `P2` form a `{P1, P2}` bypass dyad that ties `{M, S}` on `32/32` (`100%`) of states across every rule, bringing prosumer inclusion back to `100%` while leaving the utility regulator stranded at `0.0%`. Even at intermediate opacity `(m = 0.5, b = 1.0)`, the `{P1, P2}` peer dyad captures `100%` of states uniquely and pushes `M`, `S`, and `U` to `0.0%`.

3. **Whole-system integration orders `XOR > AND > MAJ` (H4 supported; H3 informatively refuted).**  
   Across all 27 main cells, mean clamped `Phi_5` ordered `XOR` (`0.019131`) > `AND` (`0.007374`) > `MAJ` (`0.000000`) bits. That zero floor under `MAJ` is why H3 failed its strict-decrease test: raising `b` from `0.0` to `1.0` at `m = 0.5` drove `Phi_5` to `0.0` under `AND` (`0.004787 -> 0.0`) and `XOR` (`0.011383 -> 0.0`), but `MAJ` was already at `0.0`.

4. **The utility regulator only survives under transparency (H5 supported).**  
   At `(m = 0.0, b = 0.0)`, `U` enters the winning complex under `MAJ` (`19.05%`) and `AND` (`11.76%`) (though `0.0%` under `XOR`, where the four-node core `{P1, P2, M, S}` dominates). At `m = 1.0`, `U` inclusion is `0.0%` for every `b` and every rule.

## What We Found in PyPhi 4.0 Along the Way (H6 supported)

Auditing PyPhi 4.0 (`b78d0e342`) on these exact mirror-symmetric `n = 5` networks reproduced `6/7` upstream issues (logged in `results/pyphi_audit.json`):
- **Negative `sia.phi` mirror-symmetry breaks**: `0/1,653` breaks on positive `sia.phi`, but `340/1,263` mirror-symmetry breaks (up to `1.9138` bits) across `1,933` negative `sia.phi` calls.
- **`maximal_complex()` relabeling & tie-breaking bias**: `16/16` winner flips when permuting node order on `(AND, m = 1.0, b = 1.0)`, `1` `P1`-only vs `7` `P2`-only wins across `115` tied states, and `8` singleton wins.
- **`cm=None` & ghost-edge slowdowns**: `50.93x` slowdown + `0.7120`-bit drift from `cm=None`, `59.78x` slowdown from a `1e-12` ghost-edge perturbation, `27/27` networks mutated (`321` false edges) by `sbn2sbs -> sbs2sbn` round-trip drift in `infer_cm()`, and `ExplicitTPM.conditionally_independent()` crashing with `ValueError` on valid 2D SBN TPMs.

Full code, CSV, JSON, and audit reproducers live in [`org_frontier/studies/algorithmic_decentralized_energy_microgrid_n5/`](../../org_frontier/studies/algorithmic_decentralized_energy_microgrid_n5/).
