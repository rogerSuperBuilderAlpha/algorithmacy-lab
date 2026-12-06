# Private listeners change nothing for four mismatched platforms either

*We guessed that adding private listeners to a four-platform group with mismatched rules would again leave its score untouched. All five predictions held.*

## The question

Earlier we found that giving each of three platforms a private listener cuts the score of a matching-rules group sharply, but leaves
a mismatched-rules group at exactly the same tiny score, 0.192645. That was one group size. Does it hold with four platforms,
whose own score is 0.093109?

## What we ran

Four platforms and a shared party, with the platforms following one rule and the shared party the other (two rule
combinations, each way round), plus one or two private listeners that each just watch one platform. Six and seven members in
all. The score is integrated information Φ (IIT 4.0, computed exactly with PyPhi): how far a group fails to split into
independent parts. It is not a claim that anything is alive or aware. The predictions were written down before the full run,
and the control (no listeners) matched our earlier number. One honest note: a quick check of one of the four systems was run
before the predictions were uploaded, and showed the same value.

## What we found

All five predictions held. Every one of the four systems scored exactly 0.09310940439148145, the same as the group with no
listeners, and in every one the four platforms together were the strongest part, scoring 12.0. Neither rule combination
differed from the other, and no listener ever became part of the strongest piece.

## What it means

At three and at four platforms, mismatched groups ignore listeners entirely, while matching groups are cut by them. Added after
the fact: that makes it a pattern across two sizes, not a law. We have no explanation for why the listeners make no difference.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/listeners_k4/`](../../org_frontier/studies/listeners_k4/), with the predictions in `hypotheses.md`
and every number in `results/results.json`.
