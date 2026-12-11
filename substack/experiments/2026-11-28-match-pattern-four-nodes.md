# We tried to stretch a three-party pattern to four parties. One half broke.

*On three parties, any setup with one "mismatched" member always hung together. We predicted the same at four
parties. It didn't hold. A weaker version did.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no cut
separates the parts without losing something. It measures structure, not life or awareness.

Our [three-party study](2026-11-28-same-structure-same-verdict.md) looked at setups where every member follows
an "all or nothing" rule: it answers one way for one exact combination of what it hears and the other way
otherwise. For each pair of members we asked whether one member's special answer is the very thing the other
is waiting for. That gave 64 patterns. Reading the table afterwards, we saw that every pattern with a member
whose answer nobody was waiting for hung together, and that when every member's answer was wanted by someone,
the setup fell apart more often than not. We tested both statements on four parties.

## What we ran

We drew 800 random four-party setups of this type with a fixed random seed; 666 had a fully connected web of
dependence and were scored. Predictions were pushed first. The two statements came from a table we had read
before predicting, and the study says so. We also ran a 40-setup check on structure only before the full run.

## What we found

- **"Nobody wants its answer, so it hangs together" broke.** We predicted this would hold for every such
  setup. It held for 310 of 505. 195 fell apart.
- **"Everyone's answer is wanted, so it usually falls apart" held.** Only 35 of 161 such setups hung together
  (22%); we had predicted between 20% and 60%.
- **Overall, 345 of 666 hung together (52%).** We had predicted at least 55%, so that prediction failed too.
- **The software's tie choice rarely mattered:** 9 setups out of 666.
- **A relabelling control passed:** swapping the two answer values of some members left the result unchanged in
  30 of 30 setups.

## After the fact

We counted how many members have an unwanted answer. With none, 35 of 161 hung together (22%); with one, 153
of 277 (55%); with two, 131 of 196 (67%); with three, 25 of 31 (81%). So the three-party idea is still a
tendency here: the more unwanted answers, the more likely the whole hangs together. This is a description of
one sample, not a tested rule.

## What it means

A clean pattern on three parties became a leaning on four. The sharp rule did not survive; the "everyone is
wanted" end did. We have not tested whether the exact wiring plus the matches fully decide the outcome.

## Source

- Study: [org_frontier/studies/match_pattern_four_nodes/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/match_pattern_four_nodes)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/match_pattern_four_nodes/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/match_pattern_four_nodes/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/match_pattern_four_nodes/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers are
PyPhi's.
