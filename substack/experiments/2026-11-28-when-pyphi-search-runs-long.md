# When PyPhi's search runs long, or never ends early

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/late_stop_classes/`.*

PyPhi, the exact IIT 4.0 code the lab uses, goes through a fixed list of ways to cut a system and quits at the first cut that does not count. Earlier I found where it quits: usually within the first nine cuts, a handful of times around the 22nd to 173rd cut, and in some cases never, so it checks every cut. I could say where, but not which cases do which. This time I wrote down a rule for the "never" cases (with an argument), a description of the "late" cases (a fit, and labelled as one), and then tested both on new cases.

## The rule for "never"

In the coordinator model (a hub that says yes when enough people said yes, people who copy the hub, a little noise on each), call a case *tight uniform* if the hub and all the people are off and one yes is enough, or the hub and all the people are on and it takes all of them. Then PyPhi never quits early. Every person agrees with the hub, so cutting any link between the hub and a person costs something real. And because one yes (or all of them) settles the hub's answer, taking away any group of people changes it, so cutting any group of people's links to the hub costs something too. Every cut does one or the other, so none scores zero.

If the hub ignored its people (noise of exactly one half) that cost would vanish. I made that the control: the tight cases at one half must quit at once, and if they did not I would stop and say the argument was wrong.

## The description of "late"

Before testing, I looked at where the late quits happened in the computed rule (not PyPhi) on other noise levels. They all sat in two kinds of case: the hub is on, exactly one person is on and two are needed, or the hub is on with all but one person on and all but one are needed. This is a fit to what I saw, not a derivation. Within those cases it also depends on which people are on.

## What happened

All four predictions held and the control passed. I tested 768 new cases (new noise levels, two to five people, every present state).

- **Never:** PyPhi checked every cut in exactly the 18 tight-uniform cases and quit early in the other 750 (768 of 768 sorted correctly).
- **Late:** 14 cases quit after the ninth cut, at the 22nd (4 cases), 23rd (5), 26th (2), 152nd (2) and 173rd (1). All 14 were in the described kinds of case (14 of 14), and they were exactly the 14 the computed rule predicted, at the predicted places. Those kinds hold 56 cases, so 42 of them still quit early: the description is necessary for a late quit, not sufficient, and which people are on decides.
- **The quit position:** PyPhi's position matched the rule from the last study in 768 of 768.
- **Control:** at noise of exactly one half, the six tight cases quit at the second cut in 6 of 6.

PyPhi looked at 25,668 of the 2,820,992 cuts on its lists, under 1%.

After the run (not predicted), I looked at the cut where each late walk quits. Each one cuts the links of only two or three people, for example people 3 and 4 in both directions with four people, or people 4 and 5's links from the hub with five people. A late quit is a small-group cut that the list reaches only after the earlier cuts have all passed.

## Limits

Coordinator model with two to five people and noise between 0 and one half (plus the control). The "late" description is a fit from cases up to five people; I did not run six people (its list has over 140,000 cuts). That the "never" rule is also necessary is tested on 750 cases, not proved.
