# Same states, more binding: the switch gain is not about which states the group can reach

*We pre-registered a fourth explanation for a puzzling gain. It failed all four of its tests, and we also
found that our first design could not be run.*

## The question

Earlier we found a puzzling gain. In a platform setup, the group held together more tightly when a switch
copied one of the people who repeats the platform, instead of copying the platform itself
([post](2026-11-23-who-works-the-switch.md)). Three explanations failed: the delay, being in the loop, and
copying a repeater the platform listens to ([post](2026-11-23-third-guess-wrong.md)).

Here is the fourth: maybe nothing changes in how the group works, and the new switch just lets the group
reach different states. Our score only counts states the group can actually reach, so a different set of
reachable states could produce a different maximum.

We measure how far a setup fails to split into independent parts with integrated information Φ (IIT 4.0,
computed exactly with PyPhi). It is not a claim that anything is alive or aware.

## A design that couldn't run

Our first plan was to score the old setup at every possible state, including ones it can never reach. The
software refused. For a state with no possible predecessor there is no way to work out what caused it, so Φ
is undefined there. We fixed the plan before computing anything: compare the two setups only on the states
both can reach.

## What we ran

All 48 platform-and-switch-rule combinations from the earlier study, each with the switch copying the platform
or copying the repeater. For each, we scored the whole group in every reachable state. Four predictions were
written down first.

## What we found

All four predictions failed.

- On the 16 combinations where the whole group's Φ goes up, we predicted that the old value (0.415 or 0.5)
  would come back on the states both setups share. It came back in none of the 16. In 12 of them, the shared
  states already give the new, higher value: 0.83 in four, 2.0 in eight.
- In eight of the combinations, every state the old setup reaches is also reachable in the new one. At those
  same states, Φ is 0.5 with the old switch and 2.0 with the new one.
- At the shared states, 160 of 480 (combination, state) pairs have different Φ, across 28 of the 48
  combinations, including 12 where the whole-group maximum doesn't change.
- Our expectation that the old setup's states are a subset of the new one's also failed. In all 32 "AND" and
  "OR" combinations, the old setup can reach 2 or 4 states the new one can't.

## What it means

The gain isn't about which states the group visits. The same states carry different Φ because who drives the
switch changes the wiring. That is the fourth explanation we wrote down in advance and the fourth that failed.
We still don't know what causes the gain.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/switch_reachability/`](../../org_frontier/studies/switch_reachability/), with the
predictions in `hypotheses.md` and every number in `results/results.json`.
