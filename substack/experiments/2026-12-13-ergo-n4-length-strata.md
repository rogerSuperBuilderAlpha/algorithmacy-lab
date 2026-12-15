# Most of the “longest loop” effect is the same thing counted twice; the number of different loop lengths is not

*Algorithmacy lab, experiment notes — December 13, 2026*

Last round, features such as the longest repeating loop took away most of a small link between togetherness (Φ) and long repeating loops. We flagged a problem: those features and the thing being explained are counted from the same loops, so some of the effect had to be built in.
This round measures how much. For each feature we made a fake version: the number of long loops plus random noise, tuned to match the real feature's tie to the number of long loops. The fake version knows nothing about Φ except through the long loops. Same four batches (5,780 systems), no new calculations.

## What we found

- **The longest loop is mostly counted twice.** Holding the longest loop fixed removed 0.036 of the 0.046 link. Its fake version alone removed 0.025. The real feature is not clearly better than the fake one (the difference, 0.011, has a range of −0.033 to +0.054). The average loop length looks the same.
- **The number of different loop lengths is more than that.** It removed 0.019, and its fake version only 0.002. The difference, 0.018, just clears zero (0.0002 to 0.035).
- **Some features say something about Φ that long loops do not.** After holding the number of long loops fixed, the number of different loop lengths still tracks Φ (0.048, range 0.010 to 0.085), and so does the number of different lengths among repeating loops (0.039). The longest loop and the average loop length do not (0.019 and 0.013, both including zero). No fake version does.
- **Sorting systems by their longest loop does not remove the link.** Within groups with the same longest loop, 0.042 of the link is left (range 0.002 to 0.082), a lot more than when the longest loop is treated as a smooth number.
- **Three of our eleven predictions were wrong.** We expected the number of different loop lengths among repeating loops to beat its fake version (it did not), and we expected sorting by longest loop to remove the link (it did not).

## A caution

We drew one fake version per feature. Two fake versions with nearly the same strength removed 0.025 and −0.007, so a single draw is itself noisy by about 0.02, and the "beats its fake" result for the number of different loop lengths is marginal.
The top group (longest loop of 7 or more) lumps several lengths together. We did not test an outcome that ignores loops altogether; that needs measures other studies are covering.

*Method details, code and every number:* [`org_frontier/studies/ergodic_n4_length_strata/`](../../org_frontier/studies/ergodic_n4_length_strata/).
The calculation uses exact IIT 4.0 PyPhi (pinned version); one unused helper library is replaced by a stub, disclosed in the study.
