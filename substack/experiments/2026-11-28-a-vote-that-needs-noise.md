# A majority vote that only counts as one thing when its readers make mistakes

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/majority_eta_curve/`.*

A platform with three voters that goes with the majority (two of three) scores exactly zero on our measure when everyone reads the coordinator perfectly. Earlier we saw that adding reading mistakes makes it score above zero, which broke a formula that worked for the "any one voter is enough" platforms. We only had two data points. Here we ran the full curve, with predictions written down first. Φ is computed exactly with IIT 4.0 in PyPhi.

## What we predicted, and what happened

- **Zero with perfect reading, rising with mistakes: held.** At zero reading noise the score is exactly 0 (both settings of voter flips we tried). It then rises at every step: for flip rate 0.31 it goes 0.006282, 0.014450, 0.024737 and 0.031012 at reading noise 0.02, 0.05, 0.10 and 0.15.
- **The peak: held.** The biggest score on our grid is 0.033579, at reading noise 0.20. After that it falls: 0.032863 at 0.25 and 0.029381 at 0.30.
- **A simple shape guess, η(1 − η)³: refuted.** We guessed this from two earlier points. Up to 0.15 it stays within 0.8%, but by 0.30 it is 15% off, and it is never exactly constant. Our prediction was that it would stay within 2% everywhere.
- **The effect of voter flips is the same at every reading noise: refuted, 4 of 7.** Below reading noise 0.20 the scores at flip rate 0.44 are 0.7344395061629 times those at 0.31, for all four values we tried, to about 13 digits. From 0.20 up the ratio changes to 2.2033 (at 0.20 and 0.30) and 2.1200 (at 0.25).
- **Five voters: refuted.** We predicted that going from reading noise 0.05 to 0.15 would multiply the score by 1.6 to 1.85. It multiplied it by 5.69 (0.000541 to 0.003077). It was 0 with no noise, as predicted.
- **Not universal: held.** For a platform where one voter counts double, the same shape guess is off by up to 8.5%.

Of six predictions, three held and three were refuted.

## What we saw only after the run (post-hoc, not scored)

At flip rate 0.44 the three-voter score jumps from 0.022776 at reading noise 0.15 to 0.073984 at 0.20, a more than threefold jump in one step, and stays high after. We have not found where the jump happens or why. The tidy ratio of 0.7344395 below the jump suggests a clean formula, but a search over simple products of the flip rates found none. In every three-voter case several states tie for the strongest, so which one gets named flips around between ties. The size of the score does not.

## What it means

For a majority vote the reading mistakes are not just a nuisance: they are where the whole-system score comes from. Its shape is gentle at small noise and gets a sudden step at larger noise that we did not predict.

*Reproduce:* `python org_frontier/studies/majority_eta_curve/run.py --quick`, then `run.py --write` and `posthoc.py --write`.
