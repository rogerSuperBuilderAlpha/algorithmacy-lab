# Every state of the four-listener system

*Both predictions held. It closes a gap we had to admit last time.*

## The question

When we added a fourth listener, we only measured the state where everything is on. For one to three listeners that state had the highest score, but we did not know if it did for four. Is it
still the best, and are any other states positive at all?

## What we ran

For each rule ("needs both", "needs either") we scored the whole eight-part system in every state it can actually reach (19 of them), 38 scorings in all. The score is integrated information Φ
(IIT 4.0, computed exactly with PyPhi). It is not a claim that anything is alive or aware. We wrote both predictions down first, and nothing was looked at before the run.

## What we found

- Everything-on is the highest-scoring state for both rules: exactly 4 for "needs both" and 1.660150 for "needs either".
- It is the only state that scores above zero. The other 18 states of each rule score exactly 0.

So the numbers we reported last time are the whole-system maximum, not just the score in one state. We did not check whether the whole system is also the strongest part of itself at eight nodes, and we did not sweep the variants with a reader.

## What it means

At four listeners the system is integrated in one state only. That matches what we saw at two and three listeners.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/listeners_matching_sweep/`](../../org_frontier/studies/listeners_matching_sweep/), with the predictions in `hypotheses.md` and the numbers in `results/`.
