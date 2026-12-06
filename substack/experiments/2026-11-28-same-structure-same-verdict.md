# Relabel the people, rename yes and no: all 4,096 three-party setups keep their verdict

*Four thousand and ninety-six small coordination setups collapse into 112 distinct structures. The software
gave one answer per structure, every time. What it didn't give was a reason why 288 well-connected setups
still fall apart.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no
cut separates the parts without losing something. It measures structure, not life or awareness.

Take three parties, each of which updates by a yes/no rule of the other two. There are 16 such rules per
party, so 4,096 setups. Two changes should not matter to a structural measure: swapping the names of the
parties, and swapping what "yes" and "no" mean for one party. Together those make 48 relabelings. Earlier
this month we saw that the software's tie-break can make a relabeled twin score differently
([Reading it backwards](2026-11-23-reading-it-backwards.md)). Here we asked whether, with the tie-break
counted properly, the whole three-party family behaves the way a structural measure should.

## What we ran

We scored all 4,096 setups with a new option in the lab's classifier that reports two answers instead of
one: does the setup hang together under *some* choice of tied states, and under *every* choice. Five
predictions were pushed before the run, including the number of distinct structures (112).

## What we found

- **112 structures, one verdict each.** The 4,096 setups fall into exactly 112 groups under the 48
  relabelings. In no group do the setups disagree on the verdict or on the value of Φ.
- **The tie-break did not matter in this family.** 0 of 4,096 setups changed with the tie choice. 2,288
  hang together under the default, under some choice and under every choice.
- **A connected web of dependence is necessary.** No setup hangs together unless every party depends,
  directly or through the others, on every other party. 2,576 setups pass that test, and 2,288 of them
  hang together.
- **288 connected setups still split apart.** They make up 7 of the 112 structures. Using the rule types
  (always-on or off, copy/negate one other party, AND-like, parity), all 992 connected setups with a
  parity rule hang together, and none of the 288 failures has one. This part is a description found after
  the run, not something we predicted.
- **Seven Φ values only:** 0.415037, 0.5, 0.830075, 1.0, 1.5, 2.0 and 6.0.

All five predictions held.

## What it means

For three parties, the verdict is a property of the structure, not of how we label it. That is what the
measure should do, and it did. The open question is why 288 connected setups still fall apart. For the 512
setups where all three parties use AND-like rules, six yes/no facts per setup (whether one party's
distinguished output is the one another party is waiting for) fix the verdict completely: 64 patterns, 46
that hang together, 18 that never do. We have not yet tested whether that holds on four parties.

## Source

- Study: [org_frontier/studies/three_node_orbits/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/three_node_orbits)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/three_node_orbits/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/three_node_orbits/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/three_node_orbits/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers are
PyPhi's.
