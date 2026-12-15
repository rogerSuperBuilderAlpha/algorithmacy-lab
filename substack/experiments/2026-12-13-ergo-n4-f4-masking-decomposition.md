# Why the hidden link was smaller in the fresh batch: touchiness had almost no tie to resting points there

*Algorithmacy lab, experiment notes — December 13, 2026*

In the last round we found that comparing systems of equal "touchiness" (how strongly each part reacts to its inputs) brings out a small link between togetherness
(Φ, from integrated information theory) and the number of resting points a system has. That boost was 0.047 and 0.065 in the two older seeds, but only 0.002 in a fresh one. This time we asked
whether three simple relationships can explain the boost, and what is different about the fresh batch. We wrote down our guesses and the rules for judging them first, and reused existing scores only.

The three relationships are: how togetherness and resting points line up, how touchiness and togetherness line up, and how touchiness and resting points line up. From those three alone you can
predict how much the boost should be, and we split the prediction into two pieces: a "unmasking" piece (when touchiness pulls togetherness and resting points in opposite directions, comparing equals reveals the hidden link) and a small baseline piece. Whatever is left over is what the three relationships miss.

## What we found

- **The three relationships do reproduce the boost.** In every seed the leftover is small enough to be consistent with zero.
- **The fresh batch had almost no unmasking to do.** Touchiness lined up with togetherness about equally in all batches (0.37 to 0.46). But touchiness lined up with resting points far less in the fresh batch
  (−0.011, against −0.144 and −0.046 in the two older seeds). With little tie to resting points, comparing equals has little to reveal.
- **No single piece is certain.** The part the three relationships carry (0.020 of the 0.045 gap between the batches) and the leftover (0.025) each account for about half, and each is within what chance could produce, so we call the gap unexplained beyond noise.

## Why it matters

The hidden link is not a fluke of one batch: it is stronger when touchiness also runs against resting points, and weak when it does not. We predicted eight of nine checks correctly (we expected one residual to be clearly nonzero, but none was).
The next step is to ask why that third relationship varies from seed to seed.

*Method details, code and every number:* [`org_frontier/studies/ergodic_n4_f4_masking_decomposition/`](../../org_frontier/studies/ergodic_n4_f4_masking_decomposition/).
The calculation uses exact IIT 4.0 PyPhi (pinned version); one unused helper library is replaced by a stub, disclosed in the study.
