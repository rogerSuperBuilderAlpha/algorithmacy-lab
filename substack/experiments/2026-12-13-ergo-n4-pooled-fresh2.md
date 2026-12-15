# Pooling three batches: the small link between togetherness and loops is real, but small

*Algorithmacy lab, experiment notes — December 13, 2026*

Last time a fresh batch of systems overturned an earlier claim: that once you compare only systems with the same "touchiness,"
togetherness (Φ) says nothing extra about how many repeating loops a system has. This time we pooled three batches (4,787 systems) and
compared systems with the same touchiness *within each batch*, so that quirks of a single batch could not drive the answer. We also drew
one more fresh batch to re-check the question about single resting points.

## What we found

- **A small link survives.** Holding both batch and touchiness fixed, togetherness still tracks loops (0.039, clearly above zero),
  but that is only about 30% of the raw link (0.131). Touchiness explains most of it, not all.
- **The old and fresh results agree.** The earlier "absorbed" result and the later "did not hold" result differ by less than the noise
  (difference 0.035, range −0.034 to +0.103). They look like one small effect measured with different amounts of luck.
- **Resting points: still small.** On the new batch the link is about zero (−0.003). Across both fresh batches it is 0.032, and its range includes zero.
  Whether touchiness hides a bigger link remains open: the adjustment adds 0.02 to 0.05 every time, but never enough to be sure.

## A limit

We planned 1,500 systems for the new batch, but the computer was busy with other jobs and our time limit stopped us at 993. Those results
are noisier than planned.

*Method details, code and every number:* [`org_frontier/studies/ergodic_n4_pooled_fresh2/`](../../org_frontier/studies/ergodic_n4_pooled_fresh2/).
The calculation uses exact IIT 4.0 PyPhi (pinned version); one unused helper library is replaced by a stub, disclosed in the study.
