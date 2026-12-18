# When Automated Conflict Resolution Takes Over the Airspace—and What Controller Veto Actually Restores

*Exact IIT-4.0 study of a 4-node Air Traffic Flow Management triad (`n = 4`, 118 cells, 19,597 exact `sia` calls).*

Air traffic control is one of the highest-stakes triadic coordination problems in modern infrastructure. On paper, introducing an automated 4D conflict-resolution advisor (`A`) alongside airline dispatch and flow management (`D`) is supposed to assist the flight crew (`P`) and the human air traffic controller (`C`). In practice, the structural question is sharper: **when automation weight `a` rises, does the human loop stay inside the system's integrated core, or do `A` and `D` close into a self-contained dyad that pushes pilots and controllers to the outside?**

To test this cleanly, we modeled the four-node network `(P, C, A, D)` across a `5 x 5` sweep of automation weight `a in {0.0, 0.25, 0.5, 0.75, 1.0}` and controller tactical veto `v in {0.0, 0.25, 0.5, 0.75, 1.0}` under three integration rules (`AND`, `XOR`, `MAJ`) at noise `eps = 0.05` (`75` main-grid cells), plus a 5-level noise sweep (`eps in {0.01, 0.05, 0.15, 0.30, 0.50}`), deterministic `eps = 0.0` corners, and three controls (`C1` decoupled null, `C2` node-relabeling invariance, `C3` `eps = 0.50` collapse). Every cell was evaluated with exact `pyphi.new_big_phi.sia()` across all `11` multi-node subsystems and all reachable states (`19,597` exact `sia` calls; `3/3` controls passed).

## 1. Without Controller Veto, Automation Expels Both Pilot and Controller—Cleanly

At full automation with zero controller veto (`a = 1.0, v = 0.0, eps = 0.05`), flight crew `P` and controller `C` drop to **`0.0%` inclusion** across every rule (`AND`, `XOR`, `MAJ`), and whole-system integration `mean Phi_4` is identically **`0.0` bits**. In every single state that has positive `Phi`, the automated-dispatch dyad `{A, D}` uniquely wins (`100.0%` of positive states).

One honest surprise refuted our pre-registered **H1** (and the baseline clause of **H4**): we predicted `{A, D}` would win `16/16` of *all* states, whereas in fact only `4/16` (`AND`), `8/16` (`XOR`), and `12/16` (`MAJ`) states have positive `Phi` for a 2-node dyad under these rules. The expulsion of `P` and `C` is total (`0.0%`), and along `v = 0.0` human inclusion decays monotonically to zero as `a` increases (`XOR: 100% -> 67% -> 33% -> 20% -> 0%`; `MAJ: 100% -> 80% -> 20% -> 14% -> 0%`).

## 2. Controller Tactical Veto Restores Humans—But the Integration Rule Decides Whether the Whole System Binds

Turning full controller tactical veto back on (`a = 1.0, v = 1.0, eps = 0.05`) supports **H2** across all three rules, recovering both `P` and `C` well above `50%`—but the structure of that recovery splits sharply by rule:

- **`XOR` (parity / non-redundant integration):** `P = 100.0%`, `C = 100.0%`, and the full 4-node complex `{P, C, A, D}` uniquely wins **`16/16` (`100.0%`)** states with `mean Phi_4 = 2.262697` bits (`3.000000` bits at `eps = 0.0`).
- **`AND` (unanimous conjunction):** `P = 100.0%`, `C = 100.0%`, `mean Phi_4 = 0.188558` bits. Here we hit our second honest refutation (**H3**): we expected `AND` to stay below `100%` unique 4-node wins, yet `{P, C, A, D}` won `1/1` (`100.0%`) of positive-`Phi` states—because under 3-input `AND`, only a single state `(1, 1, 1, 1)` out of `16` (`6.25%`) generates positive `Phi` at all.
- **`MAJ` (majority voting):** `P = 66.67%`, `C = 66.67%`, `mean Phi_4 = 0.158807` bits, and unique 4-node wins reach only **`33.33%`** (`2/6` positive states), with `{P, C}` and `{A, D}` still fracturing the airspace into competing dyads.

Across the full 75-cell main grid, mean clamped `Phi_4` strictly orders **`XOR (0.145445) > AND (0.020690) > MAJ (0.009680)`** bits, and all `6/6` noise curves decay monotonically to `0.0` at `eps = 0.50` (**H5** supported).

## 3. Standing PyPhi 4.0 Upstream Audit (`9/10` Probes Reproduced)

Following our standing rule to audit PyPhi itself during every experiment (**H6** supported), running this study reproduced **9 concrete upstream issues** in pinned PyPhi 4.0 (`b78d0e342`), logged with exact `file:line` references in `results/pyphi_audit.json`:

- `2,904` negative raw `sia.phi` calls across the main grid (min `-1.687811` bits) and `41/96` raw `sia.phi` relabeling asymmetries up to `1.230154` bits (`pyphi/new_big_phi/__init__.py:297`).
- `sbn2sbs -> sbs2sbn` round-trip drift (`2.22e-16`) injecting `201` false edges across `59/75` networks in `ExplicitTPM.infer_cm()` (`pyphi/convert.py:278`; `pyphi/tpm.py:478`).
- `cm=None` causing a `16.56x` slowdown and `0.414094`-bit raw drift (`pyphi/network.py:58`), and a single `1e-9` ghost perturbation causing a `21.74x` slowdown (`pyphi/tpm.py:478`).
- `maximal_complex()` returning `NullPhiStructure` without `.node_indices` on `16/16` zero-`Phi` states (`pyphi/new_big_phi/__init__.py:519`), returning `50/96` 1-node singletons, and flipping `8/96` winners under relabeling (`pyphi/new_big_phi/__init__.py:578`).
- `ExplicitTPM.conditionally_independent()` raising `ValueError` on 2D state-by-node TPMs (`pyphi/tpm.py:329`), and `StateUnreachableError` doubling its message on pickle round-trips (`pyphi/exceptions.py:13`)—observed live in `ProcessPoolExecutor` during `eps = 0.0` runs.

**Code, data, and pre-registered hypotheses:** [`org_frontier/studies/algorithmic_air_traffic_flow_management_n4/`](../../org_frontier/studies/algorithmic_air_traffic_flow_management_n4/)
