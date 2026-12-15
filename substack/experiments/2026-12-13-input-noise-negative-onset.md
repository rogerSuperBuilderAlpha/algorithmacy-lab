# Under a different kind of noise, the negative score flips to the other side

*Study: [`org_frontier/studies/input_noise_negative_onset`](../../org_frontier/studies/input_noise_negative_onset/) (FS-36). Every number below comes from `study.py` in that folder.*

Last time we found a clean rule for PyPhi's negative Φ values. When the noise is in what each person *does* (they
sometimes act wrongly), every negative came from the "where did this come from?" side of the calculation, and only in
states the rules could never produce without noise. This time we moved the noise: people act correctly, but the
coordinator sometimes *misreads* what they did. Earlier we had seen no negatives with this kind of noise up to a 30%
misreading rate, so we pushed the rate from 30% to 50%.

**What we tested.** The same hubs as before: one coordinator who listens to two, three or four people and decides by a
vote rule (anyone, everyone, a majority, or weighted votes), while everyone copies the coordinator. 18 distinct vote
rules, 21 noise levels, 1,512 states. Where a score turned negative, we narrowed down the exact noise level to within
0.001 of a percentage point.

**The rule flipped.** 280 states came out negative, and every one of them came from the *other* side, "where does this go
next?" Not one came from the "where did this come from?" side. And these are ordinary states: every one can be produced
by the rules without noise, and in every one all the people agree.

**It happens at a sharp point.** For the four-person "anyone" rule, the score goes negative at a misreading rate between
32.0830% and 32.0840%. Below that the computer's weakest split of the group is one thing; above it, the weakest split
becomes "coordinator versus everyone else," and on that split the score is below zero. Every rule that went negative did so
through that same coordinator-versus-everyone split.

**Two predictions failed.** We thought only the "anyone" and "everyone" rules would go negative. In fact 16 of the 18 rules
did. Only the two rules that treat yes and no symmetrically (simple majority of three, and its weighted twin) never did.
We also thought the score would always drop from a clearly positive value. Most of the time it dropped from almost zero
(as low as 0.000571) straight to clearly negative (−0.07 or lower).

**Does it matter for our results?** Not for the best score of any setup: every rule kept at least one positive state at
every noise level below 50%. But it does mean "a negative score means an impossible state" is only true for one kind of
noise. With misreading noise, a negative score shows up in perfectly normal states once the noise is high.

**What we take from it.** Where you put the noise decides where the negative comes from. Any claim about negative Φ has to
say which kind of noise it assumes.
