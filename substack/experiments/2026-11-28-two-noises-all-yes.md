# The same two-cut rule holds for an "all yes" coordinator, predicted before running

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/two_noises_conjunctive/`.*

The last two studies found that for a parity coordinator, errors at two places (the coordinator's own report and each person's copy of it) combine as the smaller of two cut values. That raised an obvious question: is this a quirk of parity, or does it hold for a different rule? I tried the "all yes" coordinator, which says yes only when every person said yes. This time I did not fit anything. I read the formula off the two single-error results we already had, wrote it down, and ran it only afterwards. Integrated information (Φ, computed exactly with IIT 4.0 in PyPhi) is the measure.

## The prediction

Cutting the people's outgoing links is worth (1 − p) · a · log2((1 − p) / h0), where p is the coordinator's error rate, a = (1 − q)^m is the chance every person copies correctly with person error q and m people, and h0 is the chance the coordinator says yes by luck or error. Cutting the coordinator's outgoing links is worth (1 − p) · a · log2(a · 2^m). The group's value is the smaller of the two, and they cross at a person-error rate of 1 − ((1 − p)/h0)^(1/m) / 2.

## What happened

All five predictions held.

- The formula matched PyPhi's value in 45 of 45 grid cases (three to five nodes, coordinator error 0.05 to 0.20, people error 0.02 to 0.30), to within 4e-15. The first cut was the cheaper one in 30 cases and the second in 15.
- I predicted six crossing rates. In all 12 cases tested a hundredth on either side, the analysis picked the cut I named. For four nodes and coordinator error 0.20 the crossing is 0.286234. At 0.276234 the values are 0.467267 and 0.485532 and PyPhi's answer is 0.467267. At 0.296234 they are 0.429592 and 0.412563 and the answer is 0.412563.
- Each cut's own value matched its own expression in 24 of 24 evaluations.
- The likely outcome PyPhi picked was all-yes in all 57 cases.

## Limits

I predicted only the effect side. The other side (cause) was not predicted, and in some cases it is the smaller, so the group's overall Φ is below this number there. For five nodes with coordinator error 0.05 and people error 0.02 the effect is 2.769356 but the overall value is 1.766142. This is also a match to PyPhi's output, not a derivation from its definitions. Conjunctive coordinator only, up to five nodes.
