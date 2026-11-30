# Why one-light-off of F1 does not jump

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/why_f1_one_light_no_jump/`.*

An earlier study found that when one light voter is off under the five-party F1 rule, the group does not jump where a table formula predicted, and the cheapest reported cut stays slightly negative. This study asks why: whether PyPhi's walk stops early at a slightly negative cut and never reaches a later, cheaper isolate of the missing voter, the same early-stop pattern already seen under a nearby four-voter rule. Φ is computed exactly with IIT 4.0 in PyPhi. This lab is an open scientific harness around that theory: anyone can fork it and run the same checks.

A look at already-measured points had shown the walk stopping at the 23rd cut, a joint cut of both lights, and a cheaper isolate of the missing voter sitting further down the list at position 151. This study tests that picture at four new points.

## What we found

Four of five predictions held. In every case the walk stops at the 23rd cut with a slightly negative score, that cut is the same two-part joint cut of both lights at both ends of each misreading pair — so the walk does not jump — and a later isolate of the missing voter, at position 151, is cheaper than the reported cut and is never reached.

One prediction failed. We said position 151 would be the unique cheapest cut in the whole list of 1,061. That was true at three of the four points, but at misreading 0.10 and noise 0.470 the unique cheapest cut was position 152, the isolate of the missing voter in the other direction, at −0.001990075. Position 151 was still cheaper than the reported cut, which is why that weaker claim held.

- At misreading 0.10 and noise 0.470, the walk stops at cut 23 with score −0.003222618. Position 151 scores −0.001775389. The unique cheapest cut is position 152, at −0.001990075.
- At misreading 0.10 and noise 0.490, the walk stops at cut 23 with score −0.002763033. The unique cheapest cut is position 151, at −0.001522197.
- At misreading 0.30 and noise 0.470, the walk stops at cut 23 with score −0.001885181. The unique cheapest cut is position 151, at −0.001593657.
- At misreading 0.30 and noise 0.490, the walk stops at cut 23 with score −0.001616331. The unique cheapest cut is position 151, at −0.001366382.

## What we predicted, and what happened

- **In all four cases, the walk stops at cut 23, a joint cut of both lights: held.**
- **In all four cases, the stop score is below zero: held.**
- **In all four cases, the later isolate at position 151 is cheaper than the reported cut: held.**
- **In all four cases, the unique cheapest cut among the 1,061 is position 151: failed.** It was 151 at three points and 152 at misreading 0.10 and noise 0.470.
- **In all four cases the reported cut is the same type, so the walk does not jump: held.**

Four of five predictions held.

## What it means

One-light-off of F1 does not jump for the same reason the nearby four-voter missing-voter states did not: the walk stops at the first slightly negative cut and never reaches a later, cheaper isolate of the missing voter. Which isolate is the true cheapest cut can change with the noise rate; we do not yet have a formula for that switch. Next: a closer look at when position 152 overtakes 151, and a formula for the 23rd cut's backward-looking ratio, which is not 4ε(1 − ε).

*Reproduce:* `python org_frontier/studies/why_f1_one_light_no_jump/derivation.py`, then `run.py --quick`, then `run.py --write`.
