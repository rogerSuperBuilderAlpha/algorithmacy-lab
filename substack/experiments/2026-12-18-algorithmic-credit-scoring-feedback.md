# Credit bureaus that score themselves leave the applicant out, and contesting rarely brings them back in

*Experiment post, 18 December 2026. Study: `org_frontier/studies/algorithmic_credit_scoring_feedback_n4/`.*

Credit scoring can feed on itself. A low score leads to a denial or worse terms, the worse outcome goes into the bureau record, and the bureau record lowers the next score. We modeled this with four binary parts: the Applicant (`A`), the Credit Scoring Model (`S`), the Lender (`L`), and the Credit Bureau / Repayment History (`R`). We used exact IIT 4.0 integrated information (`Phi`, computed with PyPhi 4.0) to ask which parts form the system's most integrated unit, the maximal complex.

We varied two things. `beta` is bureau feedback lock-in: how strongly the score and the bureau record rewrite each other. `tau` is adverse-action transparency and contestation: how strongly the applicant and the lender deal with each other directly, and how strongly the applicant reads the lender and the bureau. We ran this under three update rules (`AND`, `XOR`, `MAJ`), on 153 systems and 25,953 exact `sia` evaluations. We registered six predictions before running anything.

**What held.**

- **Opaque bureau-scoring loops leave the applicant out (`H1` supported).** When there is no dispute channel (`tau = 0`) and lock-in is at least half (`beta >= 0.5`), the applicant is in a maximal complex on 0.0% of states. All 132 states with positive integration have their maximal complexes inside `{S, L, R}`. At `beta >= 0.75`, the winner is the score-bureau pair `{S, R}` on all 16 states under every rule.
- **All four controls passed.** Decoupling the applicant gave 0% applicant inclusion and `Phi_4 = 0`. Relabeling the nodes left untied positive `Phi` unchanged to `1.39e-16`. At 50% noise, no state had positive integration. At full lock-in with no dispute channel, the applicant had no link to the other three parts.

**What failed.**

- **There is no threshold in `beta` (`H2` refuted), because the applicant is already out at `beta = 0`.** With no dispute channel, applicant inclusion is 0.0% at every `beta` under every rule. An applicant who cannot see or contest anything is an input that drives the score but gets nothing back, so the applicant never joins the integrated unit. What lock-in changes is which institutional group wins: `{S, L, R}` at low `beta`, and almost always `{S, R}` from `beta = 0.5`.
- **Full transparency at full lock-in does not restore the applicant or the four-part system (`H3` refuted).** At `beta = 1`, turning `tau` from 0 to 1 raises applicant inclusion only under `AND` (0.0% to 6.25%, a single tied state), and not at all under `XOR` or `MAJ`. The full `{A, S, L, R}` system never wins uniquely there.
- **Where contestation does help, it mostly creates an applicant-lender dispute pair.** With no lock-in (`beta = 0`), raising `tau` under `XOR` lifts applicant inclusion from 0% to 100%, but the winner is `{A, L}` on all 16 states at `tau >= 0.75`. Under `MAJ` it reaches 75%, split between `{A, L}` and `{A, L, R}`. Under `AND` it never goes above 12.5%. Across all 75 main systems, the full four-part system wins uniquely on only 4 states.
- **`XOR` is not more resistant to lock-in (`H4` refuted).** In the lock-in region `beta >= 0.5, tau <= 0.25`, applicant inclusion is 0.0% under all three rules. Outside that region, `XOR` gains the most from contestation at low lock-in (mean applicant inclusion 65.62% over `tau > 0` at `beta = 0`) and loses all of it at `beta = 1`.
- **Noise does not change the picture (`H5` refuted on the rescue half).** Exclusion at `(beta = 1, tau = 0)` holds at every noise level from 1% to 30%. But full contestation at full lock-in helps only `AND`, and only up to 15% noise. Only 3 of 12 rule-noise pairs passed.

**PyPhi 4.0 issues logged (`H6` supported).**

Following our standing audit rule, we logged nine reproducible PyPhi 4.0 upstream issues in `results/pyphi_audit.json`, each with file and line references:

- negative `sia.phi` on 10.06% of calls (worst -1.815674 bits), which changed under relabeling on 35 of 39 negative states (up to 0.528896 bits);
- a TPM round-trip through `convert.sbn2sbs` and `convert.sbs2sbn` that adds about `1e-16` drift, after which `infer_cm()` changed the connectivity on 74 of 75 networks and added 432 false edges;
- `ExplicitTPM.conditionally_independent()` crashing on a valid 2D TPM;
- a 23.13x mean slowdown when `Network(tpm, cm=None)` silently assumes every node is connected;
- a 55.37x mean slowdown when a `1e-6` ghost dispute edge is counted as real, plus partition changes at `PRECISION = 6`;
- `maximal_complex()` returning `NullPhiStructure` without `.node_indices`;
- silent `system_state` ties;
- a doubled `StateUnreachableError` message after pickling;
- an unreachable `'GENERAL'` branch in `sia`.

**What it means.**

If the applicant has no way to see or contest a decision, the applicant is outside the integrated credit system no matter how weak the bureau feedback is. Contestation helps only while the score and the bureau record are not fully locked together, and even then it tends to pull the applicant into a dispute with the lender rather than into one system with the scoring model and the bureau. Once the score and the bureau record fully rewrite each other, adding contestation does not bring the applicant back.

**Limits.** Four binary nodes, a linear mix between the open and locked-in rules, one main noise level (`eps = 0.05`) plus a noise sweep and deterministic anchors, and three symmetric update rules.
