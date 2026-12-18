# Does adversarial evasion lock creators, classifiers and audiences into an arms race?

*Automated content moderation and adversarial evasion, exact IIT 4.0, n = 4. Study: [`org_frontier/studies/content_moderation_appeals_triad_n4/`](../../org_frontier/studies/content_moderation_appeals_triad_n4/FINDINGS.md).*

When a creator learns to evade an automated moderator, does the creator, the classifier and the audience lock into a self-reinforcing arms race that shuts out the human appeals board? We tested this with exact Integrated Information Theory (IIT 4.0) on a 4-part system: Creator `C`, Classifier `M`, Audience `A`, and Policy/Escalation Board `R`.

We swept classifier asymmetry from strict over-blocking (`asym = +0.4`) to permissive under-blocking (`asym = -0.4`), creator evasion from `e = 0` to `e = 1`, and three escalation rules (`AND`, `XOR`, `MAJ`): 75 systems, 13,200 exact `sia` evaluations.

## 1. Evasion ends in a dyad, not an arms-race triad

At full evasion (`e = 1`), the triad `{C, M, A}` was never the unique main complex (0.0% of positive states in all 15 rule × asymmetry cells). Instead the system mostly collapsed to the creator–classifier pair `{C, M}`: 7 of 8 positive states under `AND`, 6 of 11 under `XOR`, 7 of 10 under `MAJ` at `asym = 0`. The pre-registered arms-race hypothesis (H2) is refuted.

## 2. The appeals board stays in the loop

The board keeps a veto over the creator's next post at every evasion level. At full evasion and `asym = 0`, the board is still in the main complex on 12.5% (`AND`), 45.5% (`XOR`) and 30.0% (`MAJ`) of positive states, not 0% (H1 refuted). Board inclusion actually peaks at intermediate evasion: averaged over all rules and asymmetries, 49.1% at `e = 0`, **64.3%** at `e = 0.5`, and 31.6% at `e = 1`.

## 3. Over-blocking and under-blocking are not mirror images

At `e = 0.5`, mean 4-part integration differs by more than 20% between `asym = +0.4` and `asym = -0.4` under every rule, but the direction depends on the escalation rule. Over-blocking gives *higher* integration under `AND` (0.012925 vs 0.006489 bits) and `XOR` (0.066680 vs 0.052669), and *lower* under `MAJ` (0.047229 vs 0.071214). H3 predicted over-blocking would be lower, so it is refuted. H4 (disagreement escalation keeps the board in) and H5 (intermediate evasion maximizes 4-part integration) are also refuted: at `(0, 0.5)` board inclusion is 57.1% under `XOR` vs 58.3% under `AND`, and only `MAJ` peaks at `e = 0.5`.

## 4. A failed control that is really a PyPhi bug

Two of three controls passed. The node-relabeling control failed: for `XOR` at `(0, 0.5)`, state `(0,0,0,1)` scores `Φ_4 = 0.0`, but the same state after renaming the parts scores `0.148108`. The cause is that PyPhi breaks ties among 3 equally specified cause states arbitrarily, and the choice depends on part ordering.

## 5. Five PyPhi 4.0 issues logged

- `Network(tpm, cm=None)` assumes every part is connected: **24×** slower and 4 spurious negative `Φ` values on decoupled-board networks.
- `PRECISION = 6` near `e = 1` changes `Φ` by up to **0.354 bits** with 6 sign changes.
- Negative `sia.phi` values (9.24% of evaluations) are not invariant under renaming parts.
- Tied cause states make even `Φ = 0` vs `Φ > 0` depend on part ordering.
- `maximal_complex()` silently returns one of two tied complexes (`{C, M, R}` vs `{C, A, R}` at 1.336834 bits).

Details: [`results/pyphi_audit.json`](../../org_frontier/studies/content_moderation_appeals_triad_n4/results/pyphi_audit.json).
