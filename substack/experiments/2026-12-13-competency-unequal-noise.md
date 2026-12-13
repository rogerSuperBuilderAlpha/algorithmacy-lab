# One coin-flip party is enough to break the whole group

*Study: [`org_frontier/studies/competency_unequal_noise`](../../org_frontier/studies/competency_unequal_noise/) (FS-37). Every number below comes from `study.py` in that folder.*

Last time we made all three members of our platform setup noisier at the same rate: an arbiter (who decides by
combining the worker and the client), a worker, and a client. Their shared structure never broke down until every one
of them was acting completely at random. That left an obvious question. What if only *one* of them is acting at random
and the other two are fine?

**What we tested.** We made one member a pure coin flip (it ignores everything and acts at random) and kept the other two
at seven noise levels, from almost perfect (wrong 1% of the time) to almost random (wrong 49% of the time). We did this for
each member in turn, in three versions of the setup. Then we moved one member gradually toward a coin flip while the
other two stayed at 10% noise.

**The whole group breaks at once.** As soon as one member is a pure coin flip, the score for the group as a whole (Φ) is
exactly zero, in every state, every version, and at every noise level of the other two, even when they are wrong only 1%
of the time. The piece that needs all three members together disappears every time. Up to the last step this is smooth: with one
member 49.99% random the group still scores above zero, and the score shrinks in step with how close that member is to
random. It hits zero only when the member is fully random.

**Who flips the coin matters a lot.** If the client is the coin flip, the arbiter and the worker still form a working pair,
with three pieces of structure and seven links between them. If the worker is the coin flip, the arbiter and the client
still form a working pair. But if the **arbiter** is the coin flip, no pair of members holds together at all. All that is
left is the worker's habit of repeating itself. In the simpler versions of the setup, nothing at all is left.

**All seven predictions held.** We wrote down beforehand that the group score would drop to zero, that the all-three piece
would vanish, that some structure would survive, which pair would survive in each case, and that losing the arbiter would
do the most damage. Every one came out as predicted.

**What we take from it.** Last time the group seemed very hard to break. That was because everyone got worse together.
Make one member useless and the group as a whole is gone at once. And the member the group cannot do without is the one in
the middle, the arbiter who combines the others' input.
