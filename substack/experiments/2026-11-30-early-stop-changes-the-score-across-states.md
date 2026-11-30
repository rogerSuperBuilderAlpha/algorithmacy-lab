# The early stop changes the reported score in most states

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/early_stop_census/`.*

Recent studies found that when one light voter is off under the four-voter rule (3,1,1,1), PyPhi's walk stops at the first slightly negative cut and never reaches a later, cheaper isolate of the missing voter, so the reported score is not the true cheapest cut. This study asks how widely that happens: it is a census of all 32 starting states of the same rule, at one new misreading rate and one new noise rate. Φ is computed exactly with IIT 4.0 in PyPhi. This lab is an open scientific harness around that theory: anyone can fork it and run the same checks.

## What we found

All five predictions held. At misreading 0.20 and noise 0.475, 28 of the 32 states stop at a slightly negative cut, and in every one of those 28 a later cut is cheaper than the one PyPhi reports. The early stop changes the reported score.

The three one-light-off states are among those 28. In each, the walk stops at a slightly negative cut whose backward-looking ratio is exactly 4ε(1 − ε) = 0.9975, and a later isolate of the missing voter is cheaper and is never reached.

The all-on state and the all-off state do not stop slightly negative. In both, the walk goes through the whole list of 1,061 cuts and the reported score stays above zero.

- In 11110, the walk stops at cut 24 with score −0.000225126087. The unique cheapest cut is position 152, at −0.001153301830.
- In 11101, the walk stops at cut 24 with the same score. The unique cheapest cut is position 301, at −0.001153301830.
- In 11011, the walk stops at cut 26 with the same score. The unique cheapest cut is position 45, at −0.001153301830.
- In the all-on state, the walk goes through all 1,061 cuts and the reported score is 0.001058578584.
- In the all-off state, the walk goes through all 1,061 cuts and the reported score is 0.007767093569.

## What we predicted, and what happened

- **In every state that stops at a slightly negative cut, a later cut is cheaper: held.** This happened in 28 of 32 states.
- **In all three one-light-off states, the walk stops slightly negative and a later cut is cheaper: held.**
- **In those three, the stop cut's backward-looking ratio equals 4ε(1 − ε): held.**
- **In the all-on state, the reported score is not below zero: held.**
- **In the all-off state, the reported score is not below zero: held.**

Five of five predictions held.

## What it means

The early-stop effect is not a quirk of the three missing-voter states already studied. At this misreading rate and this noise rate, it is the typical case: 28 of 32 starting states have a slightly negative first stop, and in every one of them the reported score is not the true cheapest cut. The four exceptions are the all-on state, the all-off state, the state with only the background node off, and the state with only the background node on. Next: the same census on nearby rules, and a closer look at the other 25 slightly-negative states.

*Reproduce:* `python org_frontier/studies/early_stop_census/derivation.py`, then `run.py --quick`, then `run.py --write`.
