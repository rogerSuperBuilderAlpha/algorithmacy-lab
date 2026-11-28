# Where PyPhi stops looking, and how to predict it

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/early_stop_rule/`.*

PyPhi, the exact IIT 4.0 code the lab uses, measures a system by trying ways of cutting it in two and keeping the cut that hurts the least. Two studies back I found that it does not try them all. It tries them in a fixed order and quits at the first cut that does not count (one whose score is zero or negative), then reports the best of the cuts it has seen so far. I could predict the answer, but not where the quitting happens. This study gives a short rule for that and then reads the quitting point out of PyPhi to see if the rule is right.

## The rule

For the coordinator model (one hub that counts yeses, some people who copy the hub), each cut severs some of the links between the hub and the people. For a given cut, its effect has the sign of a short sum with one term per severed hub-to-person link, plus one term for the people-to-hub links. A person whose state agrees with the state PyPhi is working from adds a positive term, a person who disagrees adds a negative one, and the hub term comes from a count of how many ways the people's bits could tip the hub. The walk stops at the first cut where either the "past" or the "future" side is not positive. No tables are needed, only counts. I wrote the rule down and the predictions for 640 new cases (new noise levels, two to five people, every present state) before running anything.

To see where PyPhi quits I handed it the list of cuts as something that counts how many cuts it asks for. A walk that asks for six cuts quit at the sixth.

## What happened

All four predictions held.

- **The rule found the quitting point in every case.** 640 out of 640. Twenty cases never quit (every cut counted); the rest quit at the first cut (96 cases), the third (148), the fourth (56), the fifth (126), the sixth (46), the seventh (34), the eighth (12), the ninth (88), and, rarely, much later (the 23rd, 24th and 27th cut, and twice the 153rd and once the 174th).
- **It never quits at the second cut.** 640 out of 640. This one I only expected from looking at the earlier grid, and I have no explanation for it yet.
- **Quitting is the only way PyPhi reports a score that is not positive.** PyPhi reported a positive score in exactly the 20 cases where the rule said it never quits (640 of 640).
- **It looks at very few cuts.** In 606 of 640 cases (94.7%; I had said at least 90%) it quit within the first nine cuts. Over all cases PyPhi asked for 9,162 of 1,312,512 cuts, 0.70%.

## Why it matters

The cut PyPhi reports is the best of a short, fixed prefix of the list, so its answer depends on the order of the list. A full search can disagree, and the next study measures how often.

## Limits

Only the coordinator model, two to five people, five noise settings. The rule uses my pick of which tied state PyPhi works from; it matched PyPhi's pick in 83% of tie cases earlier, yet the quitting point was right in every case here. The "never the second cut" result has no derivation behind it. Counting requests assumes PyPhi evaluates cuts one at a time, as in all runs here. I ran a two-case quick check once before the full run.
