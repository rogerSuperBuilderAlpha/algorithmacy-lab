# The early stop also changes the score on nearby rules

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/f1_g222_census/`.*

An earlier census of all 32 starting states of the four-voter rule (3,1,1,1) found that in 28 of them, PyPhi's walk stops at the first slightly negative cut and never reaches a later, cheaper one, so the reported score is not the true cheapest cut. This study asks whether that picture holds on two nearby rules: the four-voter rule F1, which is (2,2,1,1) with a quota of 4, and the five-voter rule (2,2,2,1,1) with a quota of 4. The five-voter rule has six parties and a much longer list of cuts (7,896 instead of 1,061), so this first pass looks at eight representative starting states rather than all 64. Φ is computed exactly with IIT 4.0 in PyPhi. This lab is an open scientific harness around that theory: anyone can fork it and run the same checks.

## What we found

All five predictions held. At misreading 0.20 and noise 0.475, 28 of the 32 starting states of F1 stop at a slightly negative cut, and in every one of those 28 a later cut is cheaper than the one PyPhi reports. The early stop changes the reported score on F1 too.

The two F1 states with one light voter off are among those 28. In both, the walk stops at cut 23 with score −0.003092499956, and a later isolate of the missing voter is cheaper and is never reached. The F1 all-on state and the F1 all-off state do not stop slightly negative. In both, the walk goes through the whole list of 1,061 cuts and the reported score stays above zero.

The same split shows up in the eight representative states of (2,2,2,1,1). In both states with one light voter off, the walk stops at cut 151 with score −0.000494805200, and a later cut is cheaper. In the all-on state and the all-off state, the walk goes through the whole list of 7,896 cuts and the reported score stays above zero.

- In F1 state 11110, the walk stops at cut 23 with score −0.003092499956. The unique cheapest cut is position 151, at −0.001995415669.
- In F1 state 11101, the walk stops at cut 23 with the same score. The unique cheapest cut is position 302, at −0.001995415669.
- In the F1 all-on state, the walk goes through all 1,061 cuts and the reported score is 0.018069990678.
- In the F1 all-off state, the walk goes through all 1,061 cuts and the reported score is 0.001675612223.
- In (2,2,2,1,1) state 111110, the walk stops at cut 151 with score −0.000494805200. The unique cheapest cut is position 1063, at −0.000428465582.
- In (2,2,2,1,1) state 111101, the walk stops at cut 151 with the same score. The unique cheapest cut is position 2123, at −0.000428465582.
- In the (2,2,2,1,1) all-on state, the walk goes through all 7,896 cuts and the reported score is 0.001805382587.
- In the (2,2,2,1,1) all-off state, the walk goes through all 7,896 cuts and the reported score is 0.001343376139.

## What we predicted, and what happened

- **In every F1 state that stops at a slightly negative cut, a later cut is cheaper: held.** This happened in 28 of 32 states.
- **In both F1 one-light-off states, the walk stops slightly negative and a later cut is cheaper: held.**
- **In the F1 all-on state and the F1 all-off state, the reported score is not below zero: held.**
- **In both (2,2,2,1,1) one-light-off states, the walk stops slightly negative and a later cut is cheaper: held.**
- **In the (2,2,2,1,1) all-on state and the all-off state, the reported score is not below zero: held.**

Five of five predictions held.

## What it means

The early-stop effect is not special to (3,1,1,1). At the same misreading rate and noise rate as the earlier census, F1 has the same 28-of-32 split, and the five-voter rule (2,2,2,1,1) shows the same split on the eight representative states that were tested, including on a list of 7,896 cuts. The four F1 exceptions are again all-on, all-off, only the background node off, and only the background node on. A full census of all 64 states of (2,2,2,1,1) is still open.

*Reproduce:* `python org_frontier/studies/f1_g222_census/derivation.py`, then `run.py --quick`, then `run.py --write`.
