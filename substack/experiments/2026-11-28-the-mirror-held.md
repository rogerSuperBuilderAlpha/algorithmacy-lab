# Swapping "yes" and "no" in a veto vote changes nothing, even at five parties

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/veto_mirror/`.*

A veto vote says: one person must agree, and a quorum of the others must too. Its mirror image swaps the labels. Instead
of "P1 and at least one of the others must say yes", the mirror reads "P1 or all four others can say yes". Same people,
same links, same noise, only "yes" and "no" exchanged. At four parties we had already shown that a vote and its mirror
give identical numbers. Five parties (six nodes) had never been checked, and we had published veto results that
would carry over to the mirror votes only if the identity held. We wrote the prediction down first. Φ is computed
exactly with IIT 4.0 in PyPhi.

## What we found

- **Identical in all 12 cases.** We ran the mirrors of six votes at two noise levels (0.05 and 0.2). The whole group's
  Φ matched the original to within one part in ten trillion each time. So did the Φ of the strongest part, and so did
  the set of nodes that tie for strongest.
- **The numbers.** For example, the mirror of "P1 and at least one of four" has whole Φ = 0.003253 and a strongest part
  at 0.879694 at noise 0.05, the same as the original. The "all five must agree" vote has a mirror "any one of five":
  both give 3.582603 at noise 0.05 and 1.110953 at noise 0.2, with the whole group as its own strongest part.
- **The counting number matched too.** The counting number R, how many groups are too small to settle the vote alone,
  is the same for each vote and its mirror: 15, 11, 5, 1, 7 and 4.
- **No extra cost.** The longest case took 191 seconds, well under the 15-minute limit we set.

All six predictions were supported.

## What we saw only after the run (post-hoc)

In every case the mirror's best state is the exact opposite of the original's. The original's best state has all six
nodes saying "yes", and the mirror's has all six saying "no". That is what swapping labels should do, but we did not
write it down as a prediction.

## What it means

The veto results we published apply equally to their "one loud voice, or a quorum" mirrors, so we do not need to run
those separately. This is a check that a symmetry holds, not a new finding about voting. It does not cover noise that
treats "yes" and "no" differently, like abstention, where the numbers do depend on the state.

*Reproduce:* `python org_frontier/studies/veto_mirror/run.py --write`
