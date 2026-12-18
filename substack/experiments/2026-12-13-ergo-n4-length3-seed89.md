# The link between togetherness and loops runs through the longer loops

*Algorithmacy lab, experiment notes — December 13, 2026*

Last round, one batch of systems (seed 89) showed a weaker link between togetherness (Φ) and the number of repeating loops, and most of that gap seemed
to sit in loops three steps or longer. This round asks two plain questions, using only the four batches we already have (5,780 systems, no new
calculations).

## Is that batch really different?

No. Comparing seed 89 with the other three batches, the longer-loop link is lower by 0.027, and a shuffle test that randomly relabels which batch each
system came from finds a gap that large in about 21% of shuffles. For two-step loops the gap is 0.029 (about 19% of shuffles). The two gaps are the same
size, so seed 89's dip is not about longer loops specifically. For all loops together the gap is 0.048, in 7.6% of shuffles, so it is still just above
the usual 5% line. The four batches do not differ from each other in any statistically detectable way.

## Does the split between short and long loops hold up?

Mostly yes. In every batch, togetherness is more tightly linked to longer loops than to two-step loops, and combined across batches the difference is
+0.084 (range +0.034 to +0.134). One batch, seed 131, shows essentially no difference, so the result leans on the other three. Combined, the link to
longer loops is +0.073 (range +0.043 to +0.103). The link to two-step loops is about zero (−0.012).

*Method details, code and every number:* [`org_frontier/studies/ergodic_n4_length3_seed89/`](../../org_frontier/studies/ergodic_n4_length3_seed89/).
The calculation uses exact IIT 4.0 PyPhi (pinned version); one unused helper library is replaced by a stub, disclosed in the study.
