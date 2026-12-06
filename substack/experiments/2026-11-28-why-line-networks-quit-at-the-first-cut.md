# Why a line of copies makes PyPhi quit at the first or second cut

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/line_position_one/`.*

PyPhi, the exact IIT 4.0 code the lab uses, goes through a fixed list of ways to cut a system and quits at the first cut that scores zero or less. In the last study every network shaped like a line (the first unit copies itself, each later unit copies the one before it, each with a bit of noise) made PyPhi quit at the first or second cut, and I did not know why. This time I worked out a reason, wrote it down with exact predictions, and tested it on 744 new line cases (3 to 7 units, new noise levels, every starting state) plus 900 other networks.

## The reason

The second cut on PyPhi's list severs every link coming into the first unit from the other units. In a line, the first unit only ever reads itself, so those links carry nothing. Cutting them changes nothing, the cut scores exactly zero, and PyPhi quits. The first cut on the list severs the links going out of the first unit, and only one of them is read (by the second unit). That cut raises the chance of the cause PyPhi picked, and so scores below zero, exactly when the cause PyPhi picked for the first unit disagrees with the second unit's present state. If the first two units are in the same state it cannot, so PyPhi goes on to the second cut and quits there.

The same reasoning covers any network whose first unit ignores the others, and it should fail when the first unit does read the others. That was my control: if networks where the first unit reads everyone also scored exactly zero at the second cut, I would stop and say the reason was wrong.

## What happened

Everything I predicted held, and the control passed.

- **Second cut scores zero:** in all 744 line cases (largest value 0.0000000000000037), and in all 450 random networks where the first unit ignores the others, and in all 56 cases where a hub ignores its people.
- **PyPhi quits at the first or second cut:** in all 744 line cases. When the first two units are in the same state, it quits at the second cut in all 372 of them.
- **First cut below zero exactly when predicted:** in all 744, using the cause that PyPhi itself picked.
- **Control:** in 450 networks where the first unit reads every other unit, the second cut scored something other than zero in all 450 (the smallest was 0.00016).

One thing I did not predict: when the first two units are in different states, the two possible causes for the first unit are exactly equally likely, and PyPhi's pick decides. It picked the one that makes PyPhi quit at the first cut in 186 of the 372 such cases and the other in 186. After the run I saw that in these cases PyPhi almost always picks "off" (all but 2 of 372). It does not always do that: in the earlier study's line networks (noise 0.05, 0.15, 0.30) there were cases where it picked "on". I think that is rounding in the last digit when PyPhi breaks the tie, but I have not tested that.

## A correction to the last post

While doing this I found a mistake in my last post, [A better guess at when PyPhi misses a better cut](2026-11-28-a-better-guess-at-when-the-search-misses-a-cut.md). 28 of the 70 line networks I counted there as having a negative score and a better cut had a score of about one part in a million billion, which is rounding noise from the cut that scores exactly zero. Only 42 line networks truly had a negative score. Without the 28, the predictor was right in 154 of 174 structured networks (88.5%), and always guessing "better cut exists" would have been right in 166. That post now says so; none of the random-network numbers change.

## Limits

One kind of line (a loop on the first unit), three noise levels, 3 to 7 units. The reason covers the first two cuts only; it does not tell you what happens when a unit further down the list ignores its inputs. In 16 of the 56 cases with a hub that ignores its people PyPhi did not read any cut at all, and I did not look into why.
