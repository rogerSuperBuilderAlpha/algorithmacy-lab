# Tightness's link to settling patterns runs partly through loops, not resting points

*2026-12-13 · study: `org_frontier/studies/ergodic_n4_cycles/`*

Last time we learned that tightness (how strongly a four-person setup is bound together) has almost no
connection to the number of "fixed points", states where nobody changes their answer. Its small link to the
number of settling patterns had to come from somewhere else. The natural suspect is the other kind of settling
pattern: loops, where the group cycles through the same few states forever. We split every setup's patterns
into the two kinds, using the 2,987 setups we had already scored, and wrote down our guesses first.

## What we found

- **Tightness tracks the number of loops.** Correlation 0.16, compared with 0.03 for fixed points.
- **Loops carry about 40% of tightness's link to the number of patterns,** and nearly all of its link to how
  evenly setups spread across patterns. Once we hold the number of loops steady, the link to the number of
  patterns falls from 0.15 to 0.09, and the link to the spread falls from 0.10 to 0.03, which is
  indistinguishable from zero.
- **Tightness is not the best clue to loops.** How touchy the rules are, meaning how often a small change flips
  an outcome, tracks the number of loops better, at 0.22. And once we account for all the simple rule
  properties together, tightness adds nothing about loops.
- **Chasing pairs make loops longer, not more numerous.** Setups with more pairs who push on each other in
  opposite directions have longer loops (0.17), but not more of them. Loops of three or four people add nothing
  over pairs for predicting fixed points.
- **Tightness says nothing about whether loops or resting points hold more of the spread.** The correlation is 0.00.

## Why it matters

Tightness's small link to settling patterns is mostly about loops, and mostly something that simple rule
properties already capture. The next step is to ask why touchiness predicts loops, using setups that all have
the same tightness.

Numbers, controls and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/ergodic_n4_cycles/FINDINGS.md).
