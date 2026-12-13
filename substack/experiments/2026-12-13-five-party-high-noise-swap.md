# With five voters, the tipping point we saw before never shows up

*Study: [`org_frontier/studies/five_party_high_noise_swap`](../../org_frontier/studies/five_party_high_noise_swap/) (FS-38). Every number below comes from `study.py` in that folder.*

Earlier we studied a small voting group: one coordinator, one voter whose vote counts double, and two ordinary voters. As the
coordinator misread more votes, something flipped at a misreading rate of about 22.8%. Below it, the best-scoring situation had
everyone voting no. Above it, the best one had the coordinator saying yes while everyone else said no, and the weakest
link changed from "one ordinary voter breaks away" to "both ordinary voters break away together."

**What we tested.** The same idea with four ordinary voters instead of two: a double-weight voter plus four single voters. We
used two vote thresholds, and four misreading rates from 25% to 40%. For each, we scored all four situations the setup can
actually be in, and checked every possible way of splitting the group: 7,896 splits each time.

**The tipping point does not come back.** In 30 of 32 cases the weakest link is the same: any single ordinary voter breaking
away. Not once did the four ordinary voters break away together. The situation where only the coordinator disagrees, which
won in the small group, stays far behind here: about 0.0005 to 0.002, against about 0.003 to 0.025 for the best one.

**The only change comes from a below-zero score.** At a 40% misreading rate with the lower threshold, the all-no situation drops to
−0.171. That is the below-zero effect we mapped in the last study, where the coordinator's misreading pushes the score
negative. With five voters it arrives earlier than with four. The best situation then becomes "everyone but the coordinator says yes."

**All five predictions failed.** We expected the small group's tipping point to repeat. It did not, and writing that prediction
down first is what makes the "no" meaningful.

**What we take from it.** A pattern found in a three-voter group did not carry over to a five-voter group. Before we treat any
tipping point as a general rule, we test it on a bigger group.
