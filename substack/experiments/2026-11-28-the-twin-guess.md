# A fifth guess that didn't hold: the switch that stopped being a twin

*One surprising result keeps resisting explanation. This is the fifth reason we wrote down in advance, and the fifth that failed.*

## The question

In our platform setup, the group binds more tightly when a switch copies the person who repeats the platform's
message (call that person R1) instead of copying the platform itself
([post](2026-11-23-who-works-the-switch.md)). The whole group's score went from 0.5 to 2.0 in twelve setups, and from 0.415 to 0.830 in four.
Four explanations have already failed: delay, loop membership, copying an echo, and which situations the group
can reach ([post](2026-11-28-same-states-more-binding.md)).

The fifth guess had a concrete picture behind it. When the switch copies the platform, the switch and R1 are exact
twins: both just hold what the platform said last turn, so they are always identical. Two members that always agree
are redundant, and redundant members make the group easier to split. When the switch copies R1 instead, it lags by
a step and the twins come apart. So we predicted that the gain isn't about R1 at all. Any other source for the
switch, the second repeater (R2) or the go-between (C1), should break the twin the same way and give the same gain.

We wrote six predictions down before running the full census.

## What we ran

The same 48 setups as before (platform rule AND, OR or XOR, with all 16 go-between rules), once with the switch
copying R2 and once copying C1, scoring the whole group of five with exact IIT 4.0 (computed with PyPhi).
Φ is how far a group fails to split into independent parts. It is not a claim that anything is alive or aware.
Before the full run we ran a quick check of two setups, so those two results were seen first.

## What we found

The mechanical part held. With the switch copying the platform, R1 and the switch agree at every reachable
moment in all 48 setups. With the switch copying R1, they differ at some moment in all 48.

The twin guess did not. Under both new sources:

- 0 of 12 XOR setups reached 2.0, where we predicted at least 10.
- 0 of 4 of the odd-one-out AND and OR setups reached 0.830. They all fell to 0.
- 38 of 48 setups kept the same zero or non-zero pattern, short of our predicted 40.

| setups | switch copies platform | copies R1 | copies R2 | copies C1 | count |
|---|---:|---:|---:|---:|---:|
| odd-one-out AND/OR | 0.415 | 0.830 | 0 | 0 | 4 |
| XOR (two special rules) | 0.5 | 2.0 | 0 | 0 | 2 |
| XOR (the rest that bind) | 0.5 | 2.0 | 1.0 | 0.5 | 10 |
| AND/OR already at 2.0, fragile | 2.0 | 2.0 | 0 | 0 | 4 |
| AND/OR already at 2.0, halved | 2.0 | 2.0 | 1.0 | 1.0 | 4 |
| AND/OR already at 2.0, robust | 2.0 | 2.0 | 2.0 | 2.0 | 4 |
| never binds | 0 | 0 | 0 | 0 | 20 |

## What it means

Five explanations written down in advance have now failed. Added after the fact, and not a prediction we made:
for the ten XOR setups that bind under every source, the scores line up in a ladder. The switch copying the
platform or C1 gives 0.5, copying R2 gives 1.0, and copying R1 gives 2.0. Also, no setup anywhere in this family
scores above 2.0. We don't know why, and we are not offering a sixth story until we can test it ahead of time.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/switch_drivers/`](../../org_frontier/studies/switch_drivers/), with the predictions in
`hypotheses.md` and every number in `results/results.json`.
