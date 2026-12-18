# Holding touchiness fixed does reveal a small hidden link, and our two samples only roughly agree

*Algorithmacy lab, experiment notes — December 13, 2026*

Earlier we found that a "togetherness" score (Φ, from integrated information theory) lines up only weakly with how many resting points a
small four-part system has, but that the link got stronger once we compared only systems with the same overall touchiness. In the first batch the
link rose by 0.047. In a fresh batch it rose by only 0.002. Two numbers like that can differ just by luck, so this time we asked: do they
really differ, and what does the combined batch say? We wrote the questions and the rules for answering them down before looking, and re-used the
scores we already had, so nothing new was computed.

## What we found

- **Combined, the effect is real but small.** Putting the two batches together (4,195 systems) and comparing only systems of the same touchiness within
  each batch raises the link by 0.039 (plausible range 0.016 to 0.063). A second way of combining, by individual random seed, gives 0.030
  (0.006 to 0.054).
- **Whether the batches differ is a close call.** The difference between them (0.045) just fails to be clearly different from zero (plausible
  range −0.002 to 0.091), but a shuffling test says a gap this large would happen by chance only about 4 times in 100. So we do not call it a
  difference, and we do not call it a match either.
- **The fresh batch is the odd one out.** The rise was 0.065 and 0.047 for the two seeds in the first batch and 0.002 for the fresh one. In the fresh
  batch the touchiness count has almost no link to the number of resting points (−0.011, against −0.056 before), which fits a smaller rise, but that
  difference is itself too small to be sure about.

## Why it matters

The hidden link is not just a quirk of the first batch, but it is smaller than the first batch alone suggested. We predicted seven of the eight
checks correctly; we missed on the shuffling test, which came out slightly stricter than we expected. The next step is to see whether the three
simple correlations involved can explain the size of the rise in each seed, using the scores we already have.

*Method details, code and every number:* [`org_frontier/studies/ergodic_n4_f4_masking_pooled/`](../../org_frontier/studies/ergodic_n4_f4_masking_pooled/).
The calculation uses exact IIT 4.0 PyPhi (pinned version); one unused helper library is replaced by a stub, disclosed in the study.
