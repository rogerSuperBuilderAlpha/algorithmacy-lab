# The swapped-noise formula held at all 26 new points, and says nothing useful for votes that need noise to have any Φ

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/swap_form_holdout/`.*

Two kinds of noise hit our voting groups. Reading noise (η) is how often a voter misreads the coordinator. Flip noise (ε) is how often a voter's answer gets flipped. An earlier study found, after seeing its results, that when flip noise is the larger one, the group's whole Φ equals (1 − η)^n times the Φ you get with flip noise alone and no reading noise, where n is the number of voters. A rule found after the fact is only a lead, so we tested it on noise levels nobody had used before (reading noise 0.05, 0.15 and 0.25; flip noise 0.31, 0.33 and 0.44). We also tried two voting rules of a different kind. Predictions were written down first. Φ is computed exactly with IIT 4.0 in PyPhi.

## What we predicted, and what happened

- **The formula on "any one" and "all" votes: held, 26 of 26.** That covers 3, 4 and 5 voters. It matched to nine decimals every time, for example 0.281234321 for the three-voter "any one" vote at reading noise 0.15 and flip noise 0.31, and 0.126470961 for five voters at 0.15 and 0.33.
- **The mirror: held, 4 of 4.** The "all must say yes" vote and the "any one says yes" vote with three voters gave exactly the same whole Φ at every noise pair, such as 0.392628985 at 0.05 and 0.31.
- **The quiet state decides: held, 26 of 26.** In every case the strongest state of the group was the quiet one (everyone at 0 for "any one", everyone at 1 for "all").
- **Five voters specifically: held, 4 of 4.**
- **The formula on majority-style votes: refuted, 0 of 8.** We predicted it would hit at least 5 of 8. It could not: with no reading noise, a three-voter majority vote has whole Φ of exactly 0, so the formula says 0 everywhere. The real values are 0.0084 to 0.0349, for example 0.031011587 for a three-voter majority at reading noise 0.15 and flip noise 0.31. We had seen that "2-of-3 gives Φ 0 without noise" in an earlier control and still did not see this coming.

Of five predictions, four held and one was refuted.

## What we saw only after the run (post-hoc, not tested yet)

For the two majority-style votes, whole Φ splits cleanly into a part that depends only on reading noise times a part that depends only on flip noise. Going from flip noise 0.31 to 0.44 multiplies Φ by the same number at both reading-noise levels: 0.7344395 for the majority and 0.5345850 for the other vote. Going from reading noise 0.05 to 0.15 multiplies it by the same number at both flip-noise levels: 2.1460991 and 2.2197341. All matches hold to better than twelve decimals. This even held in a case where the strongest state changed.

We could not find a closed form for the reading-noise part. It is not η times (1 − η) to any whole power from 0 to 6; the closest, power 3, gives 2.14886 against the measured 2.14610. With only two reading-noise levels, we can't claim a formula.

## What it means

The swapped-noise formula is now backed by 26 fresh points on the simplest votes, up to five voters. It cannot be extended to votes where noise is what creates Φ in the first place. For those, a product shape is the lead, and it needs more noise levels to pin down.

*Reproduce:* `python org_frontier/studies/swap_form_holdout/run.py --quick`, then `run.py --write` and `posthoc.py --write`.
