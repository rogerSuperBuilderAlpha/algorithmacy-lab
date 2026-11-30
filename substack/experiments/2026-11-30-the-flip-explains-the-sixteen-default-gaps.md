# The numbering tool's flip still explains the sixteen default-score gaps

*A five-voter count rule and its mirror image always share a best-case score, but PyPhi's default disagreed in 16 of 62 cases. Earlier work already showed that reading the same table and taking the last tied state, instead of the first, recovers the mirror's default. That check was later built into a flip in the numbering tool and tried on other networks, but not on these 62 rules. We wrote that prediction down, ran a fresh table for each rule, and all three parts held.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no cut
separates the parts without losing something. It measures structure, not life or awareness.

Here the five voters all copy a mediator, and the mediator's next value depends only on how many voters said yes. That gives 62 rules that are not constant. A rule and its mirror — swap every yes and no, and reverse the count — always share a best-case score, but the default scores differed in 16 of 62 cases, in eight pairs. The suspected reason was already familiar: swapping yes and no reverses the order of the states, and PyPhi's default breaks ties by taking the first one in that order. Two earlier studies checked that idea by reading each table twice, once with the first tied state and once with the last, and it held for all 62 rules. The same idea was then built into the numbering tool as a flip of every 0 and 1. That flip had been checked on other networks, not on these 62 count rules. We wrote down that the tool's ordinary reading of a fresh table should match the rule's own default, that its flipped reading should match the mirror's default, and that the two readings should agree exactly when the two stored defaults agree.

## What we found

- **The ordinary reading of the new table matches the rule's own stored default in all 62 cases.**
- **The flipped reading matches the mirror's stored default in all 62 cases.**
- **The two readings agree if and only if the two stored defaults agree, in all 62 cases.** They agree in the same 46 rules, and they differ in the same 16 rules, in the same eight pairs as before.

All 62 rules were run. None of them had a tie on the forward-looking side, so every rule was in scope. The run took about 76 minutes with 2 workers.

After the fact, the eight pairs and the split inside them are the same ones reported earlier: in six pairs one rule hangs together by default and its mirror does not; in the other two both hang together, at different scores. The eight rules that are their own mirror have the same score under both readings, as the third prediction requires.

## What it means

The numbering tool's flip, pointed at a fresh table for each of the original 62 count rules, recovers every default score and every gap. The sixteen differences are still the tie-order effect, now read through the tool rather than by taking the last tied state by hand.

## Source

- Study: [org_frontier/studies/reverse_complement_default/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/reverse_complement_default)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/reverse_complement_default/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/reverse_complement_default/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/reverse_complement_default/run.py --write`.
