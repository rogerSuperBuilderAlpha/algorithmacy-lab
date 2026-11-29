# Catching more of the search's misses in three-node networks

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/three_node_recall/`.*

PyPhi, the exact IIT 4.0 code the lab uses, goes through a long list of ways to cut a system and sometimes quits early. When it does, a full search of every cut sometimes finds a lower-scoring cut than the one PyPhi reports. I have a small predictor that guesses, from what PyPhi reports, whether that happened. It is right most of the time, but on networks of three units it misses a lot of the cases: it caught only about 60% to 63% of the networks where the full search finds something lower. Can it catch more, and would that take more information or just a different level of caution?

## What I did

I made 4,000 random three-unit networks and refit the predictor's four numbers on them. I also tried a longer list of 20 numbers that PyPhi reports (including how much the whole system constrains its own past and future, which cuts were read, and the state). On those training networks I saw two things: the longer list did not help, and what changed how many misses I caught was how readily the predictor says "yes, the search missed something". At a lower cut-off (say "yes" at 40% confidence instead of 50%) it caught about 80% of the misses at some cost in how often "yes" was right.

That was exploration. I then froze both models and the 40% cut-off, wrote down the bars and the checks, and tested on 2,500 new three-unit networks I had never looked at. Of those, PyPhi quit early on 1,817, and in 904 of them the full search found a lower cut.

## What happened

The old predictor caught 568 of the 904 misses (62.8%) and was right 83.4% of the times it said "yes". The refitted predictor with the lower cut-off caught 745 (82.4%) and was right 74.3% of the times it said "yes". Its overall accuracy was 77.1% against 75.3%. The longer list of 20 numbers did no better than the four: 77.2%.

So the extra catches come from being less cautious, not from knowing more. A random guesser that says "yes" for the same number of networks catches only about 55% of the misses (never more than 59.6% in 10,000 tries). Shuffling the answers 10,000 times never got above 54.8% accuracy. All six bars held and all three checks passed (the old predictor also beat luck on the same test, and 683 networks PyPhi read to the end matched the full search every time).

Two cautions from looking afterwards. The accuracy gain over the old predictor, 1.8 points, could be luck: on 330 networks where the two disagreed, the new one was right on 181 and the old one on 149, which gives a p-value of 0.088. And most of the remaining uncertainty is in networks where PyPhi quit at its second or third cut: those 843 networks are only 62% right for the new predictor. Where PyPhi quit at its very first cut, the full search always found something lower and both predictors got all 252 right.

## What this does not say

This is about guessing when a search missed something, not about why the cuts score as they do. The cut-off of 40% was chosen on the training networks and could be set differently depending on whether catching misses or being right when saying "yes" matters more. The next step is to look at the second and third cut, where the guess is weakest.

Everything is in the study folder. The bars, the models and the checks were committed first, in commits `80570230` and `7f8b23f9`, before any of the new networks ran.
