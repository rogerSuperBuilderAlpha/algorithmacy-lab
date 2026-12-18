# Quadratic Voting Stops the Whale, but It Doesn't Bring Everyone Back Together

*2026-12-18 · study: `org_frontier/studies/dao_token_vs_quadratic_governance_n4/`*

DAOs often worry that one large token holder, a "whale", can dominate on-chain votes. Proposed fixes include quadratic voting, delegation to a representative, and the right to rage-quit. We modeled a four-part DAO: a Whale Holder (`W`), a Small Holder (`S`), a Protocol Delegate/Treasury (`D`), and the On-Chain Voting Contract (`V`). We used exact Integrated Information Theory (IIT 4.0) to ask which parts form the system's irreducible core. We swept whale dominance (`w`) against quadratic/delegated counterbalance with exit (`q`), under three voting rules (`AND`, `XOR`, `MAJ`), plus a voter-apathy noise sweep. That is 135 exact cells and 23,760 `sia` evaluations.

## What we found

- **A dominant whale takes over the core completely.** At full whale dominance with no counterbalance (`w = 1, q = 0`), the whale and the voting contract `{W, V}` form the core on **100%** of states under all three rules. The small holder is in the core **0%** of the time.
- **The point where small holders drop out depends on the rule.** With no counterbalance, small-holder inclusion falls to 0% at `w = 0.5` under `AND` and `MAJ`. Under `XOR`, small holders are already out at balanced governance, and a small whale tilt brings them back in (37.5% at `w = 0.25`) before they drop out for good at `w = 0.75`.
- **Full counterbalance swaps one capture for another.** When `q = 1`, the whale no longer influences anyone, so the whale drops out of the core (0%). The small holder and delegate take over instead: under `XOR`, `{S, D}` is the core on **100%** of states. The full four-part DAO never becomes the core (0% in all rules).
- **Only partial counterbalance brings all four together, and only under `XOR`.** The full `{W, S, D, V}` core wins in only 5 of 75 main cells, all under `XOR` and all at low-to-moderate settings. The best is `w = 0, q = 0.25` at **37.5%**. `AND` and `MAJ` never make all four the unique core.
- **More voter noise usually weakens integration, with one exception.** Integration falls steadily as apathy noise rises and reaches zero at `eps = 0.50`. But under balanced `XOR`, noise of 0.30 turns the delegate–contract core into a full four-part core on 50% of states.

## Why it matters

Removing a dominant player is not the same as making governance whole. A counterbalance strong enough to shut the whale out also cuts the whale out of the causal loop, and the core shrinks to the small-holder bloc. In this model, keeping every party inside one integrated governance core takes a partial, balanced counterweight, not the maximum one.

All hypotheses were pre-registered before the runs. Controls passed. We also logged five PyPhi 4.0 issues found during the runs, including a 11.6x–27.3x slowdown when the connectivity matrix is left unspecified and negative `sia.phi` values that break relabeling invariance.
