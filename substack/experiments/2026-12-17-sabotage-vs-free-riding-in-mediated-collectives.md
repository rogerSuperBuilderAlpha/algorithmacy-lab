# Free-riding breaks a group differently than sabotage does

*Take three people working through a platform. One stops paying attention and flips a coin instead
(a free-rider). Another actively does the opposite of what the platform says (a saboteur). We
expected the saboteur to stay tightly bound to the whole four-way group across every voting rule.
Instead, only one rule binds a saboteur into the whole group — and in a unanimous group, two
saboteurs can actually form a tight three-way bloc of their own.*

## The question

Imagine a platform `P` that combines signals from three peers — `A`, `B`, and `C` — and feeds the
result back to them. We tested three everyday ways a platform can combine three votes:

- **Majority (Quorum 2-of-3):** the platform says yes when at least two peers say yes.
- **Unanimous (AND):** the platform says yes only when all three peers say yes.
- **Division of labor (XOR):** the platform flips its answer whenever any single peer flips theirs.

Peers `A` and `B` cooperate with the platform (with a 1% error rate). We moved peer `C` along a
nine-point dial from `+1` (full cooperator) down to `0` (pure coin-flip free-rider) and all the
way to `-1` (active saboteur who always does the opposite of `P`). We also tested constant
free-riders (always 0 or always 1), two-of-three defectors, and platform quarantine (where `P`
stops listening to `C`).

In all, we ran **81 exact four-node setups** and scored every subset of two, three, or four nodes
across all 16 states using exact IIT 4.0 (`PyPhi b78d0e342`, stub `graphillion`).

We predicted that:

- a free-rider (`s = 0`) would cleanly drop out of every group;
- an active saboteur (`s = -1`) would stay bound inside the full four-way group across all three
  rules ("adversarial integration");
- a constant free-rider (always 0 or always 1) would behave differently from a coin-flip free-rider;
- platform quarantine would expel the saboteur and restore the remaining three-way group.

## What we found

**One of six preregistered predictions held; five failed — and the failures revealed a much sharper
map.**

### 1. Free-riding always expels the defector, but XOR collapses completely

When `C` flips a coin (`s = 0`), the four-way group scores **0.0000** in all three rules, and `C`
never appears in any top-scoring subset (0 of 16 states).

- In **Unanimous (AND)**, the remaining three-way group `{P, A, B}` stays intact at **1.8954**.
- In **Majority (2-of-3)**, `{P, A, B}` survives weakly at **0.0777**, beaten by the pairs `PA`
  and `PB` (**0.2718**).
- In **Division of labor (XOR)**, one coin-flip free-rider wipes out the entire system: every
  subset drops to **0.0000**.

### 2. Adversarial integration depends on the rule

We expected an active saboteur (`s = -1`) to stay bound inside the full four-way group in all
three rules. That happened in only **one** rule:

- **Division of labor (XOR):** an active saboteur scores **0.2439** for the full four-way group —
  identical to full cooperation to 12 decimal places. Even **two** active saboteurs keep the
  four-way group at **0.2439**. In a parity task, doing the exact opposite is still a clean signal.
- **Unanimous (AND):** full cooperation scores **2.7098** for the full four-way group. Any level of
  sabotage (`s < 0`) collapses the four-way group to **0.0000**. Yet unlike a free-rider, the
  saboteur is *not* expelled: `C` locks into a tight two-way pair `{P, C}` (**0.9645**, winning in
  3 of 16 states). Even stranger: when **two** peers sabotage (`B` and `C` both at `-1`), they
  align with *each other* against `P` and form a **saboteur triad `{P, B, C}` scoring 1.8954**,
  pushing the lone cooperator `A` out to a pair.
- **Majority (2-of-3):** the four-way group scores **0.0000** even when everyone cooperates,
  because one voter is always redundant when the other two agree. Still, sabotage separates from
  free-riding at the pair level: a free-rider drops out (0 of 16 states), while a full saboteur
  re-enters the top pairs in **8 of 16 states** (**0.2718**).

### 3. Quarantine works — and is the only thing that rescues XOR

When the platform stops listening to `C` and switches to a two-peer rule (`AND`, `OR`, or `XOR` on
`A` and `B`), the saboteur is completely expelled (0 of 16 states) and the cooperating triad
`{P, A, B}` bounces back to **1.8988** (for `AND`/`OR`) and **0.4878** (for `XOR`). Whether the
quarantined peer still watches the platform and opposes it (`s = -1`) or ignores it (`s = 0`) makes
literally **zero** difference (**0.0** across all 16 states).

## Why it matters

Treating "bad actors" as a single category misses a structural split. A **free-rider** severs
causal coupling and drops out of the group (unless the group runs on strict parity, where one
random member destroys everyone else's coordination). An **active saboteur** keeps causal coupling
alive: in complementary tasks they stay bound inside the whole collective, and in unanimous groups
they split off into adversarial pairs — or, with a partner, hijack the three-way core. To remove a
saboteur, the platform has to cut them out of the aggregation rule itself.

## Limits

Four binary nodes, three platform rules, one-step memoryless updates, and two noise levels (1% and
10%). Computed with exact IIT 4.0 via `PyPhi b78d0e342` (stub `graphillion`); PyPhi's negative-`Φ`
node-order sensitivity and silent tie-dropping are audited in `results/pyphi_audit.json`.

*Study: [`org_frontier/studies/coalition_sabotage_free_riding_n4/`](../../org_frontier/studies/coalition_sabotage_free_riding_n4/). Numbers come from `results/run_output.txt` and `results/results.json` there.*
