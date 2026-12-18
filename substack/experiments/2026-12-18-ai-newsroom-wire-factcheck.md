# AI newsrooms that rewrite the wire leave the witness out, and fact-checking brings it back only sometimes as the whole newsroom

*Experiment post, 18 December 2026. Study: `org_frontier/studies/ai_newsroom_wire_factcheck_n4/`.*

News can now be written from other news. An AI synthesis engine aggregates wire copy and reader reactions, and an editor who relies on that aggregate stops going back to the primary source. We modeled this with four binary parts: the Primary Source / Witness (`W`), the Journalist / Editor (`E`), the AI Synthesis / Wire Engine (`A`), and the Reader / Public (`R`). We used exact IIT 4.0 integrated information (`Phi`, computed with PyPhi 4.0) to ask which parts form the system's most integrated unit, the maximal complex.

We varied two things. `s` is AI-aggregation reliance: how strongly the editor writes from the AI aggregate instead of the witness, and how strongly the engine aggregates reader reactions instead of the witness. `v` is direct source-to-reader access and editorial verification: how strongly the reader can check the witness directly, how strongly the editor still consults the witness, and how strongly the witness is consulted in return. We ran this under three update rules (`AND`, `XOR`, `MAJ`), on 153 systems and 25,468 exact `sia` evaluations. We registered six predictions before running anything.

**What held.**

- **High AI aggregation leaves the witness out (`H1` supported).** When nobody consults the witness (`v = 0`) and AI reliance is at least half (`s >= 0.5`), the witness is in a maximal complex on 0.0% of states. All 75 states with positive integration have their maximal complexes inside `{E, A, R}`. The most common core is the editor-AI pair `{E, A}`; under `XOR` at full reliance the core is `{E, A, R}` on 8 of 16 states.
- **`XOR` keeps the witness in a little better when verification is partial (`H4` supported).** In the aggregation region `s >= 0.5, v <= 0.25`, mean witness inclusion is 8.33% under `XOR` and 0.0% under `AND` and `MAJ`. The gain comes from `XOR` at `v = 0.25`, where the witness joins `{W, E, R}` or `{W, E}` on some states.
- **The pattern holds under noise (`H5` supported).** From 1% to 30% noise, the witness stays out at full AI reliance with no verification, and full verification at full AI reliance raises witness inclusion in all three rules (12 of 12 rule-noise pairs). The four-part integration `Phi_4` falls steadily as noise rises in all 15 noise sweeps.
- **All controls passed.** Decoupling the witness gave 0% witness inclusion and `Phi_4 = 0`. Relabeling the nodes left untied positive `Phi` unchanged. At 50% noise, no state had positive integration. At full AI reliance with no verification, the witness had no link to the other three parts.

**What failed.**

- **There is no threshold in `s` (`H2` refuted), because the witness is already out at `s = 0`.** With no verification, witness inclusion is 0.0% at every `s` under every rule. A witness that nobody consults is an input that drives the editor and the engine but gets nothing back, so even a newsroom built on primary sources leaves the source outside its integrated core.
- **Full verification at full AI reliance brings the witness back, but only `XOR` rebuilds the whole newsroom (`H3` refuted).** At `s = 1`, turning `v` from 0 to 1 raises witness inclusion from 0.0% to 12.5% (`AND`), 50.0% (`XOR`) and 37.5% (`MAJ`). But the full `{W, E, A, R}` system wins uniquely on 50% of states only under `XOR`. Under `AND` the witness comes back as a `{W, R}` pair, and under `MAJ` as `{W, E}`, `{W, R}` or `{W, E, A}`. Across all 75 main systems, the full four-part system wins uniquely only under `XOR`: 47 states in 10 systems, all with `v >= 0.75`.

So verification does reconnect the witness to the public, but in most cases it does so through a verification pair that sits beside the editor-AI loop, not by making the witness, editor, engine and reader one integrated newsroom.

**PyPhi 4.0 issues logged (`H6` supported).**

Following our standing audit rule, we logged nine reproducible PyPhi 4.0 upstream issues in `results/pyphi_audit.json`, each with file and line references:

- negative `sia.phi` on 21.67% of calls (worst -4.158639 bits), which changed under relabeling on 30 of 36 states where at least one side was negative (up to 1.142796 bits);
- a TPM round-trip through `convert.sbn2sbs` and `convert.sbs2sbn` that adds about `1e-16` drift, after which `infer_cm()` changed the connectivity on 75 of 75 networks and added 202 false edges;
- `ExplicitTPM.conditionally_independent()` crashing on a valid 2D TPM;
- a 13.94x mean slowdown when `Network(tpm, cm=None)` silently assumes every node is connected;
- a 51.76x mean slowdown when a `1e-6` ghost verification edge is counted as real, plus partition changes at `PRECISION = 6`;
- `maximal_complex()` returning `NullPhiStructure` without `node_indices` on 40 of 240 calls, and one arbitrary winner on tied complexes;
- silent cause/effect state ties, a `StateUnreachableError` message that doubles after pickling, and a dead code branch in `sia`.
