# Splitting the platform into two coupled algorithms lets the algorithms capture the core

*2026-12-17 · study: `org_frontier/studies/o03_n4_nondirective_boundary/`*

In our earlier three-party study (`o03_construct_boundary`), we tested whether **algorithmacy** — a coordination
setup that holds together as an irreducible whole under exact IIT-4.0 `Φ` — is just another name for **directive
algorithmic management**, where a central platform issues orders that everyone copies. At three nodes, the two
came apart cleanly: many non-directive setups held together as a single core, while most directive command hubs
collapsed to `Φ = 0`.

Here we scaled that test up to **276 four-node systems** across two organizational shapes:
1. **Three parties and one platform** `(P1, P2, P3, S)` — 152 systems.
2. **Two parties and two coupled mediators** `(W, S1, S2, C)` — 124 systems, modelling a platform split into two
   mutually connected algorithms.

## What we found

- **The boundary holds at four nodes.** In the 3-party + 1-platform architecture, **7 of 12** all-sided directive
  hubs (`A-D3`) collapsed to `Φ = 0`, including majority vote (`MAJ3`), asymmetric veto, and weighted quorum
  (`WEIGHTED_211_Q2`). Only extreme-quorum rules (`AND3`, `OR3`, `NAND3`, `Φ = 3.0`) and parity rules
  (`XOR3`, `XNOR3`, `Φ = 0.25`) survived. Meanwhile, **39** non-directive four-node setups achieved full
  four-node core integration without anyone blindly obeying `S`, including **15 of 48** autonomous strict-mediation
  setups (`A-ND-Auto`) with zero direct links between parties.
- **Partial directive binding is narrower than we predicted (H2 refuted).** When only one or two parties obey `S`
  (`A-D1`, `A-D2`), **7 of 16** setups in each family had positive whole-system `Φ`, but only **3 of 16 (18.75%)**
  kept the full four-node group as their strongest core (below our 25% pre-registered threshold). Under partial
  binding, parity rules lose the top core to smaller subsets.
- **Peer rings boost whole-system `Φ` while fragmenting the core.** Adding a direct peer ring among the three
  parties (`A-ND-Peer`) gave **46 of 48** setups positive whole-system `Φ` (reaching `Φ = 5.0`), yet only
  **13 of those 46 (28.3%)** kept the full four-node group as their unique top core.
- **Two coupled algorithms capture the core.** Splitting the platform into two mutually coupled mediators
  `{S1, S2}` created a striking new failure mode: across all **70** dual-mediator setups with positive whole-system
  `Φ`, the algorithmic pair `{S1, S2}` **strictly outscored** the full four-node organization in **37 of 70 (52.9%)**
  cases (and tied for top core in **51 of 70**). When each party simply obeyed its facing algorithm
  (`B-Dir-Facing`), **20 of 22** integrated systems were captured by `{S1, S2}`, and **0 of 36** had the full
  four-node group as a unique core. Yet even in this dual-mediator shape, **19 of 72** non-directive systems held
  together as a full four-node core while **19 of 52** directive stacks collapsed to `Φ = 0`.
- **A subtle PyPhi tie-breaking quirk (H7 refuted).** We expected PyPhi's `maximal_complex()` to silently drop the
  four-node core in at least 10 systems when smaller subsets tied it. Instead it dropped **0 of 276** in-state —
  even though **192 of 276 (69.6%)** systems had multi-way ties! Checking PyPhi's code showed why:
  `reachable_subsystems` yields subsets from largest to smallest, so `max()` quietly favors larger subsets in a
  tie (while still breaking equal-size ties by node order).

## Why it matters

Algorithmic management by command and irreducibly triadic coordination remain distinct constructs at four nodes.
More practically, when an organization splits a platform into two tightly coupled algorithms, the tighter loop can
become the real center of causal integration — leaving the human parties on the periphery of an `{S1, S2}` core.

*Reproduce: `python -m org_frontier.studies.o03_n4_nondirective_boundary.study --jobs 2 --write` (276 exact IIT-4.0
systems, ~4.8 min; fast CI slice with `--quick`, ~23 s).*
