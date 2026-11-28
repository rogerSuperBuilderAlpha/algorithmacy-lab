# The parity group's formula is really two cuts, and the analysis takes the cheaper one

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/which_cut_wins/`.*

Last time a formula for a parity group with noisy people had to be repaired after it failed. The repair said the answer is the smaller of two expressions: (1 − q)^m, and a second one, F, that carries an extra factor. It matched every new case, but nobody knew why. This study asked what the two expressions actually are.

The group has a coordinator and m people. The people copy the coordinator, and each copy can flip with probability q. The coordinator reports whether an odd number of people said yes. Integrated information (Φ, computed exactly with IIT 4.0 in PyPhi) is found by cutting the group's connections in the cheapest way and measuring how much is lost.

## What I looked at, and what I predicted

Before writing predictions I looked at four cases and read off the cheapest cut PyPhi chose. Below the crossing noise level it cuts the people's outgoing links and leaves the coordinator's alone. Above it, it cuts the coordinator's outgoing links and leaves the people's links to the coordinator alone. I called these Cut P and Cut H. I wrote down that this pattern would hold everywhere, and that each cut, valued by itself, would be worth exactly one of the two expressions. I committed this before running anything else.

## What held

All six predictions held.

- The cheapest cut was Cut P below the crossing and Cut H above it in 16 of 16 cases (groups of 3 to 6 nodes, just below and well below, just above and well above the crossing).
- Valued separately, Cut P is worth (1 − q)^m and Cut H is worth F in all 32 values, to within 1e-15. For a group of four nodes at noise 0.360039 the two cuts are worth 0.262096 and 0.279963, and PyPhi takes 0.262096. At noise 0.380039 they are worth 0.238283 and 0.221781, and it takes 0.221781.
- On seven nodes, which I had never run, the noise levels 0.428769 and 0.448769 gave Cut P with 0.034743 and Cut H with 0.023688, as predicted.
- The cause side and the whole-system answer use the same cut as the effect side in 18 of 18 cases.
- At the crossing for three nodes, noise 0.292893, both expressions are 0.5 and PyPhi's Φ is 0.5.

So the "repair" was not a patch. The analysis compares two cuts and keeps the cheaper one, and the formula is that comparison written out.

## What this does not show

I identified the cuts and checked their values. I did not derive the two expressions from PyPhi's definitions, so the numbers are still matched to the output and not proved. The scoring code had a slip: the crossing case was tested with a tolerance that was too tight for a rounded input, so one hypothesis was not scored in the first pass. I fixed the tolerance and re-scored the stored results; no computed number changed.

## Limits

Parity coordinator, people-side noise, state all-ones, up to seven nodes.
