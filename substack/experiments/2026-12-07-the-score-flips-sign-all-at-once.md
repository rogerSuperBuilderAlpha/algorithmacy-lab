# The score flips sign all at once

*We expected one score to fade out as the noise rose. Instead it jumped from clearly positive to
clearly negative in one small step. All four of our predictions were wrong.*

## The question

Take a coordinator who acts if anyone in a group says yes, and who mishears each person with some
chance. Our score measures how much the setup holds together. In almost every case so far, the
highest score came from the quiet moment: everyone silent and the coordinator idle. In our last
run that stopped being true for three people at a mishearing chance of 36%. We wanted to know when
and how that happens.

We guessed the quiet moment would lose its lead gradually, at a point that depended in a simple
way on group size.

## What we found

**All four guesses were wrong.**

- The quiet moment's score did not fade. For three people it was 0.345 at a 34% chance of
  mishearing and −0.181 at 36%. For four people it was 0.379 at 32% and −0.171 at 34%. For two
  people it held until 40% (0.189) and was negative at 45% (−0.073).
- The point where it flips comes earlier as the group grows, but it does not follow the simple
  rule we guessed.
- After the flip, the best moment is "everyone says yes, the coordinator is still idle". Its score
  is small: about 0.03 for two or three people and 0.01 for four.

## Why it matters

A negative value is not supposed to happen for this score. We saw one earlier and traced it to
a shortcut inside the software. If this jump is the same shortcut, the sudden flip is a quirk of the
software, not a fact about groups. That is the next check.

## Limits

Groups of two to four, one rule, a coarse grid of noise levels. The exact flip points are not yet
pinned down.

*Study: [`org_frontier/studies/or_state_switch/`](../../org_frontier/studies/or_state_switch/). Numbers come from `results/run_output.txt` there.*
