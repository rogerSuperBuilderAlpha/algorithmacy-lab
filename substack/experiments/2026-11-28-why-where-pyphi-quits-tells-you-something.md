# Why where PyPhi quits tells you something

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/stop_position_matters/`.*

PyPhi, the exact IIT 4.0 code the lab uses, goes through a long list of ways to cut a system and quits at the first cut that scores zero or less. Sometimes a full search of every cut finds a lower-scoring cut than the one PyPhi reports. I have a small predictor that guesses when that happens. In the last study but one I scrambled each of its inputs and thought I saw that the two inputs about *where in the list PyPhi quit* did nothing. I was asked to work out why. Before I could, I found the premise was wrong, and I say so first.

## The correction

I had scrambled those two numbers one at a time. They are two views of the same thing, and the predictor uses them together, so scrambling one at a time hid what they do. Scrambling both at once cost the predictor 5.2 points of accuracy on that study's networks, as much as scrambling the size of the score (4.8 points). On 3,800 new random networks I had not looked at, scrambling both cost 8.1 points. The earlier post and write-up are corrected.

## Why where PyPhi quits matters

Every cut PyPhi looks at before it quits scores above zero, so the cut it reports is the cut it quit at. Count the cuts in the whole list that score zero or less, and call that number K. If K is one, the cut PyPhi reported is the only candidate, and nothing can beat it. That never failed: in 658 new three-unit networks and 145 four-unit networks with K equal to one, the full search never found a lower cut.

PyPhi walks the list in order, so a late quit means it passed many cuts that scored above zero, and K is probably small. Among new three-unit networks where PyPhi quit at its very first cut, none had K equal to one, and the full search found a lower cut every time (304 of 304). Where it quit at its second or third cut, 22% had K equal to one; at the fourth or fifth cut 28%; at the sixth to ninth cut 61%. The share of networks where the full search disagreed fell the same way: 100%, 47%, 55%, 22%. Four-unit networks show the same pattern.

A simple rule that knows K is right 79% of the time on three-unit networks: "agree if K is one, otherwise disagree". The predictor with the quit position is right 76%, and the version without it 72%. The predictor cannot see K, but the quit position lets it guess K.

## What I got wrong, and what I did not test

I had guessed the order of the list was unrelated to the scores, so any cut that scored zero or less would be equally likely to come first. That is false: the cuts that score zero or less tend to be early in the list (when exactly one cut qualifies, the average quit position is 4.7, not the 10.5 a random order would give). I also guessed the two "where it quit" numbers were nearly copies of each other, with a correlation above 0.9. They are not (0.74), and each one alone costs about two points. So that explanation, as I stated it before the run, is refuted; the main finding stands.

Three things I did not test: why the cuts that score zero or less sit early in the list, why every network where PyPhi quits at its first cut disagrees with the full search, and why the two numbers cost so much more together than alone.

Everything is in the study folder. The bars, the models and the checks were committed first, in commits `d4545d7b` and `6c0e03f2`, before any of the new networks ran.
