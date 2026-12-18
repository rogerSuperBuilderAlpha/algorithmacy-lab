# Shared reading errors can collapse a weighted quorum — or, at one sweet spot, bind the whole group

When a mediator reads votes from three or four people and makes occasional mistakes, it matters whether those mistakes happen independently or all at once.

In our earlier census of all 12 weighted-quorum rules for three and four voters (`weighted_quorum_core_census`), we gave the mediator independent reading errors. Under independent errors, an interior rule—like majority or a weighted committee—never put the full group into the winning core. Only the two extreme rules (unanimous AND and single-veto OR) ever bound everyone together. We called that the membership half of the extremes-only quorum law.

In this follow-up study ([`org_frontier/studies/weighted_quorum_correlated_noise/`](../../org_frontier/studies/weighted_quorum_correlated_noise/)), we tested what happens when some share `ρ` of the mediator's reading errors hit all voters together as a single shared shock, while the remaining `1 - ρ` hit each voter independently, holding the per-voter error rate fixed at `η ∈ {0.10, 0.20, 0.40}`. We ran all 12 rules across five correlation levels (`ρ = 0, 0.25, 0.50, 0.75, 1.0`)—180 exact IIT 4.0 systems in all—after locking six hypotheses in advance.

## What held, and what broke

Two hypotheses held cleanly:

- **Full error sharing kills whole-group integration on every interior rule.** At `ρ = 1.0`, all 10 interior rules drop to exact whole-system `Φ = 0.000000` across all three error rates, while both extreme rules (`111q1` and `1111q1`) climb steadily with `ρ` (for example, at `η = 0.20`, `1111q1` rises from `1.110953` at `ρ = 0` to `2.942458` at `ρ = 1`).
- **A unique heavy voter keeps the core everywhere.** Across all 72 partial-correlation cells for the six unique-leader rules (`211q2`, `2111q2`, `2111q3`, `3111q3`, `3211q3`, `3221q4`), the winning core is always the mediator-plus-leader pair `SP1`. At `ρ = 1.0`, the four rules that already had a deterministic core keep `SP1`, and the other two (`2111q3`, `3221q4`) drop to zero.

Four hypotheses were refuted, and one of those refutations is a genuine first for the lab:

- **Partial correlation breaks the extremes-only membership law.** At `η = 0.40` and `ρ = 0.75`, the four-voter 2-of-4 rule (`1111q2`) puts the **entire 5-node group `SP1P2P3P4`** in as the **unique** maximal complex (`Φ = 0.035693`, `ratio = 1.0000`). On the same cell, the asymmetric weighted rule `2211q3` ties `SP1P2P3P4` for top core at `0.019262`. Both happen on the disagreement state `10000`, where the mediator has flipped to `1` while all four voters are still `0`. We verified across every tied cause state in PyPhi that the `1111q2` result is exact and not a tie-breaking artifact.
- **Whole-system `Φ` does not always slide smoothly down with `ρ`.** On the two self-dual rules (`111q2` and `2111q3`), whole-system `Φ` drops strictly at every step from `ρ = 0` to `ρ = 1`. On non-self-dual interior rules, however, 10 of 30 series jump upward at intermediate `ρ` before crashing to zero at `ρ = 1`—for example, `3221q4` at `η = 0.40` jumps nearly tenfold from `0.002246` at `ρ = 0.25` to `0.029431` at `ρ = 0.50`.
- **On `2211q2`, high noise changes the fully shared core.** At `η = 0.10` and `0.20`, full correlation (`ρ = 1.0`) ties the two heavy-voter pairs `SP1` and `SP2` at `2(1 - η)` (`1.800000` and `1.600000`), resolving an earlier single-complex tie-dropping artifact. At `η = 0.40`, the heavy-voter triad `SP1P2` wins outright at `0.809790`.
- **Shared errors multiply negative per-state `Φ` scores.** Instead of clearing out the negative per-state `whole_phi` values seen at `ρ = 0`, raising `ρ` expanded them from 3 of 36 cells to 81 of 180 cells (down to `-0.183055` on `1111q1` at `η = 0.20, ρ = 1.0`), strictly on non-self-dual rules. Neither self-dual rule ever went negative.

## Why this matters for the theory

Under independent noise, an interior quorum could gain a sliver of whole-system `Φ`, but its real core was always a smaller clique. Adding partial error correlation changes that: when errors are mostly—but not completely—shared, a disagreement between the mediator and a unanimous group carries enough joint information to make the full five-person group the single strongest core in the system. The extremes-only law is therefore a law of *independent* and *fully shared* errors, not of every noise regime in between.

---

**Source study**: [`org_frontier/studies/weighted_quorum_correlated_noise/FINDINGS.md`](../../org_frontier/studies/weighted_quorum_correlated_noise/FINDINGS.md) (exact IIT 4.0, PyPhi pin `b78d0e342`, 180 cases, controls C1–C3 all passed).
