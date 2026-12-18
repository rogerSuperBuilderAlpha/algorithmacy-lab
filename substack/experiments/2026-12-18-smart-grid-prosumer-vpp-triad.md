# Does automated dispatch push the household out of a virtual power plant?

*Smart grid virtual power plant, prosumer and automated dispatch coordination, exact IIT 4.0, n = 4. Study: [`org_frontier/studies/smart_grid_prosumer_vpp_triad_n4/`](../../org_frontier/studies/smart_grid_prosumer_vpp_triad_n4/FINDINGS.md).*

A virtual power plant (VPP) links household prosumers, home batteries, the utility, and an automated dispatch algorithm. When the algorithm takes over load shedding, does the household drop out of the coordinated whole? And if households get override and peer-sharing rights back, does the whole four-party system come back together?

We modeled four parts: Prosumer Household `H`, Distributed Battery/Aggregator `B`, Grid Utility `G`, and Automated Dispatch `A`. We swept dispatch authority `d` from 0 to 1 and prosumer override `o` from 0 to 1, under three balancing rules (`AND`, `XOR`, `MAJ`), plus a grid-noise sweep. That is 126 systems and 22,176 exact `sia` evaluations. All three controls passed.

## 1. Full automation does push the household out

At full dispatch authority with no override (`d = 1, o = 0`), the household is in the main complex on **0%** of states under every rule. Under `XOR`, the remaining complex is the battery–utility–dispatch triad `{B, G, A}` on all 16 states. Under `AND` and `MAJ`, it splits into dyads `{G, A}` and `{B, A}`. Because `MAJ` lands on `{G, A}`/`{B, G, A}` only 33% of the time, the pre-registered H1 is counted as refuted even though expulsion itself holds.

The household drops below 50% inclusion early: at `d = 0.25` under `AND`, and at `d = 0.5` under `MAJ` and `XOR` (H2 supported).

## 2. Override brings the household back, but as a battery island

At full override (`d = 1, o = 1`), the household is in the main complex on **100%** of states. But the four-part system `{H, B, G, A}` is never the unique main complex. Instead the household–battery pair `{H, B}` wins on **80%** of states under `AND` and `MAJ`, and **67%** under `XOR`. Across the whole grid, `{H, B}` is the most common winner, and all four parts win together on only **6 of 1,032** positive states, all under `XOR`. H3 is refuted: override leads to islanding, not re-integration.

## 3. Rules and noise

Mean four-part integration orders `XOR` (0.012711 bits) > `AND` (0.003027) > `MAJ` (0.000132), not the predicted `XOR > MAJ > AND` (H4 refuted). Under noise, `XOR` keeps 55.8% of its `ε = 0.01` integration at `ε = 0.15`, but `AND` and `MAJ` have zero four-part integration at this point, so H5 is refuted. The winning complexes stay the same up to `ε = 0.30` and vanish at `ε = 0.50`.

## 4. Seven PyPhi 4.0 issues logged

- `Network(tpm, cm=None)` assumes every part is connected: up to **19.8×** slower, with spurious negative `Φ` at full bypass.
- Ghost edges of size 1e-6 count as real edges: **57.9×** slower.
- `PRECISION = 6` changes `Φ` by up to **0.243** bits, with 12 sign flips.
- **18.71%** of `sia.phi` values are negative, and negative values change when parts are renamed (by up to 0.532 bits).
- `maximal_complex()` returns a single node (a monad) under `MAJ` on 22 of 58 positive states.
- `maximal_complex()` hides ties; `conditionally_independent()` fails on valid 2D TPMs.
