# The weakest seam switches when a different state takes over, and we predicted the rate for six and seven people

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/switch_law/`.*

The last post found a formula for the numbers in a group where one coordinator reports "yes" if anyone says yes, with the coordinator misreading people at some noise rate. It also left one thing open. As the noise rises, the weakest seam of the group (the cut PyPhi finds when it measures integrated information, Φ, with IIT 4.0) changes from "every node alone" to "the coordinator versus everyone else". A scan had bracketed the rate at which that happens for two to five people, and it falls as people are added. This study asked for a formula, wrote down predictions, and ran new cases.

## The idea

When PyPhi looks forward from the all-"no" state, it picks one outcome to measure the group against. At low noise the outcome is "everyone still says no". At higher noise a different outcome overtakes it: "the coordinator says yes, everyone else says no". The weakest seam follows whichever outcome is picked. I got the idea from looking at one object: the forward analysis for three people at noise 0.35 and 0.36. It showed the picked outcome changing between those two rates. I turned that into a formula for the rate at which the two outcomes are tied, for any group size.

## What happened

All nine written-down predictions held.

- The formula gave the switch rate as 0.409062 for two people, 0.357989 for three, 0.320830 for four, 0.291648 for five, 0.267997 for six and 0.248445 for seven.
- In 108 cases with two to five people (noise 0.20 to 0.46), the picked outcome and the weakest seam switched on the predicted side every time. This part is a check on behaviour an earlier scan had already seen, so it is not new evidence on its own.
- The new tests were six and seven people, which had never been run. At six people, noise 0.26 kept "everyone says no" and the complete cut (seven parts), and noise 0.27 switched to "the coordinator says yes" and a two-part cut. At seven people, 0.24 stayed and 0.25 switched. Both pairs fall on either side of the predicted rate.
- After the switch, the forward value (−0.181624 at six people and noise 0.27; −0.169305 at seven people and noise 0.25) matched the earlier formula for it in all 50 cases. That negative forward value is why the pairing found in the last post ends there.
- When the error is in the people instead of the coordinator, nothing switches. At noise 0.49 the picked outcome stayed "everyone says no" for two to five people.

## Limits

This covers the "any yes" rule only, and the all-"no" state only. The formula matches PyPhi's output; I did not derive its unconstrained values from the definitions. The predicted rate for eight people, 0.232016, was not run.

*Reproduce:* `python org_frontier/studies/switch_law/run.py --write`
