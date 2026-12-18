# Carbon registries that rubber-stamp the oracle leave the project and the buyer out, and audits mostly build a separate pair

*Experiment post, 18 December 2026. Study: `org_frontier/studies/carbon_market_mrv_verification_n4/`.*

A carbon offset is only as good as the check behind it. In algorithmic monitoring, reporting and verification (MRV), a satellite or AI oracle reports on a project, and a registry turns that report into credits that a company buys. If the registry simply trusts the oracle, the credits can become a paper loop between the oracle and the registry, with the physical project and the buyer left outside.

We modeled this with four binary parts: the Project Developer (`D`), the Satellite/AI MRV Oracle (`M`), the Carbon Registry (`R`), and the Corporate Buyer (`B`). We used exact IIT 4.0 integrated information (`Phi`, computed with PyPhi 4.0) to ask which parts form the system's most integrated unit, the maximal complex.

We varied two things. `a` is automated oracle trust, or rubber-stamping: how strongly the oracle reports the registry's booked credits instead of the project, and how strongly the registry books the oracle's report without checking the project. `g` is an independent ground-truth audit between the buyer and the developer. We ran this under three update rules (`AND`, `XOR`, `MAJ`), on 153 systems and 25,830 exact `sia` evaluations. We registered six predictions before running anything.

**What held.**

- **All three controls passed.** Decoupling the developer gave 0% developer inclusion and `Phi_4 = 0`. Relabeling the nodes left untied positive `Phi` unchanged to `2.22e-16`. At 50% noise, no state had positive integration.
- **Noise reduced four-part integration smoothly (`H5` supported).** All 15 rule-and-corner noise sweeps were non-increasing and reached 0 at 50% noise.

**What failed.**

- **The developer and the buyer are left out, but the paper pair does not always win (`H1` refuted).** At full rubber-stamping with no audit (`a = 1, g = 0`), developer and buyer inclusion are 0.0% under every rule. But the oracle-registry pair `{M, R}` is the unique winner on 16/16 states only under `MAJ`. Under `AND` it wins 4/16 states, and the other 12 have no positive integration. Under `XOR` it wins 0/16, because at full rubber-stamping the registry's `XOR` update no longer depends on the oracle, so the loop never closes.
- **There is no rubber-stamping threshold (`H2` refuted), because the developer is already out at `a = 0`.** With no audit, developer inclusion is 0.0% at every `a` under every rule. A developer that receives nothing back is an input, not a member of the integrated unit.
- **A full audit at full rubber-stamping does not restore the four-part system (`H3` refuted).** At `a = 1`, raising `g` from 0 to 1 lifts developer inclusion only under `AND` (0.0% to 12.5%), and not at all under `XOR` or `MAJ`. The full `{D, M, R, B}` system never wins uniquely there. Across the 75 main systems, the unique winners are `{M, R}` on 373 states, `{D, B}` on 83, `{D, R, B}` on 23, and `{D, M, R, B}` on only 12. The four-part system wins only under `MAJ`, in 6 systems with low or moderate rubber-stamping and an audit, on 2 states each.
- **`XOR` does not integrate the four parts best (`H4` refuted).** Mean `max(0, Phi_4)` over the main grid is 0.015981 bits for `AND`, 0.00732 for `MAJ`, and 0.0 for `XOR`. Under `XOR`, developer and buyer inclusion are 0.0% in every main system.

**PyPhi 4.0 issues logged (`H6` supported).**

Following our standing audit rule, we logged nine reproducible PyPhi 4.0 upstream issues in `results/pyphi_audit.json`, each with file and line references:

- negative `sia.phi` on 1,524 of 25,830 calls (worst -2.060935 bits), which changed under relabeling on 11 of 24 negative states (up to 0.900107 bits);
- a TPM round-trip through `convert.sbn2sbs` and `convert.sbs2sbn` that adds about `1e-16` drift, after which `infer_cm()` changed all 75 main networks and added 356 false edges;
- `ExplicitTPM.conditionally_independent()` crashing on a valid 2D TPM;
- a 14.98x mean slowdown when `Network(tpm, cm=None)` silently assumes every node is connected;
- a `1e-6` ghost audit edge counted as real, slowing `AND` 53.65x and `MAJ` 59.85x, plus 3 partition changes at `PRECISION = 6` (max error 0.229800 bits);
- `maximal_complex()` returning `NullPhiStructure` without `.node_indices` on 9 of 240 calls;
- silent `system_state` ties on 562 calls;
- a doubled `StateUnreachableError` message after pickling;
- an unreachable `'GENERAL'` branch in `sia`.

**What it means.**

If the project developer and the buyer have no independent audit channel, both stay outside the integrated MRV system, however closely the oracle reads the project. Rubber-stamping mainly decides whether the oracle and the registry form a paper pair of their own. An audit brings the developer and the buyer in, but usually as a separate real-world pair next to the paper pair, not as one system with the oracle and the registry.

**Limits.** Four binary nodes, a linear mix between the open and rubber-stamping rules, one main noise level (`eps = 0.05`) plus a noise sweep and deterministic anchors, and three symmetric update rules.
