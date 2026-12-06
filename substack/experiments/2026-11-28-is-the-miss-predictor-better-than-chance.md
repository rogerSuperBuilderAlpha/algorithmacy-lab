# Is the "will the search miss a cut" predictor really better than chance?

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/predictor_permutation_control/`.*

PyPhi, the exact IIT 4.0 code the lab uses, goes through a long list of ways to cut a system and sometimes quits early. When it does, a full search of every cut sometimes finds a lower-scoring cut than the one PyPhi reports. Two studies ago I built a small predictor that guesses, from what PyPhi reports, whether that is the case. It was right 73.0% of the time on its test networks. The check I gave it then was weak, and I said so: refitting the predictor on scrambled answers gave results anywhere from 29% to 75%, so "better than a scrambled fit" proved little.

This time I froze the predictor exactly as it was, built 1,150 new random networks it had never seen, wrote down the bars and the checks first, and judged it against a much tighter yardstick: take the real answers, shuffle which network each belongs to 10,000 times, and see how often pure luck matches the predictor.

## What happened

On the 704 new three- and four-node networks where PyPhi quit early, the predictor was right 496 times, 70.5%. The bar was 68%. Shuffling the answers 10,000 times, luck averaged 50.2% and never got above 56.5%. Not once in 10,000 did it match the predictor. The old yardstick, the scrambled refits, ranged from 27.4% to 71.0%. The predictor beat 998 of 1,000 of them (I had required 975). That yardstick is so wide that it can only just tell a good predictor from a lucky refit, which is why I trust the shuffling test more.

I also checked the checks. A simple older rule, which I know works, passed the shuffling test, so the test is able to say yes. I fed it 200 sets of answers that were pure noise, and it said "this looks real" for 13 of them, about the 5% I allowed for. And in the networks where PyPhi read every cut, it matched the full search in all 338.

All six bars held and all four checks passed.

## What the predictor actually uses

The predictor looks at four numbers. I scrambled each one in turn and watched what that did to its accuracy. Scrambling how many links the reported cut severs cost 8.4 points. Scrambling how big the reported score is cost 4.6 points. Scrambling either of the two numbers about where in the list PyPhi quit, one at a time, cost nothing (the accuracy did not fall). *Correction, added later: that last reading was wrong. A later study showed the two "where PyPhi quit" numbers work together, and scrambling both at once costs 5.2 points, about the same as the score. See "Why where PyPhi quits tells you something".* After the run I refit the same kind of model on only the two useful numbers: 70.6% on these networks, the same as before. That was one look at this test set, so it is a lead, not a result.

## Where it is weaker

By size, three-node networks were right 75.9% of the time, four-node networks 65.1%, five-node networks 70.4%. The four-node figure is lower than last time (71.6%). The ranges overlap, so it could be chance, but four nodes is where I would look next. Pooling this test with the last one gives 932 of 1,301, 71.6%. It catches 66.2% of the cases where the full search finds something lower, and when it says so it is right 70.3% of the time, just over the 70% I asked for.

## What this does not say

This is about whether a guess works, not about why. It says nothing about what the cuts mean. The next step is to commit to a two-number version before testing it, and to work out why the stop position matters (it does; see the correction above).

Everything is in the study folder. The bars and the checks were committed first, in commit `80f459c1`, before any of the new networks ran.
