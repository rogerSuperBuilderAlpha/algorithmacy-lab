# The more voters, the earlier the score goes negative

*Study: [`org_frontier/studies/input_noise_onset_five_party`](../../org_frontier/studies/input_noise_onset_five_party/) (FS-39). Every number below comes from `study.py` in that folder.*

In the last few studies we found a point where a coordinator, who misreads their voters' votes, suddenly gets a below-zero score from PyPhi. We
had pinned that point down for groups of two, three and four voters. Last time we only knew that for five voters it lay somewhere between 35% and 40% misreading.
This time we found it.

**What we tested.** The same coordinator-and-voters groups, now with five voters. We tried several voting rules: "anyone says yes", "two say yes", a double-weight
voter plus four ordinary voters at two different thresholds, and three rules that are mirror images of themselves (a plain majority and two weighted versions).
For each rule we scanned the misreading rate and then narrowed the exact tipping point to within 0.00001.

**The tipping point moves earlier with every added voter.** For the double-weight voter plus ordinary voters rule, it sits at a misreading rate of 46.0% with three voters,
42.7% with four, and 39.9% with five (between 39.863% and 39.864%). For the "anyone says yes" rule it is 40.9%, 35.8%, 32.1% and 29.2% for two to five voters. In both rules
each added voter moves the point by a smaller amount than the last: 5.1, 3.7 and 2.9 points for "anyone says yes"; 3.3 and 2.8 points for the weighted rule.

**Same cause every time.** Across all 14 tipping points we measured, the same thing happens. The "where does this go next?" side of the score turns negative, the "where did this
come from?" side stays positive, and the weakest split of the group is always "coordinator on one side, all the voters on the other." The "anyone says yes" rule always goes first.

**Mirror-image rules never go negative.** The three rules that treat yes and no symmetrically stayed above zero in every state we checked. The smallest score there was 0.000113, tiny but positive.

**All eight predictions held.** We wrote them down first, including a prediction that the five-voter tipping point would fall between 39.35% and 40%.

**One honest note.** Our first run was too slow, so we stopped it and shrank the plan before running again: fewer misreading rates away from the tipping point and two of the four
possible states for each five-voter rule. We wrote the change down before the rerun. Six voters take about two minutes per calculation, so they are for another day.

**What we take from it.** Adding voters does not make the group more robust against a misreading coordinator. It makes the below-zero score show up sooner, though each new voter
changes the tipping point a little less.
