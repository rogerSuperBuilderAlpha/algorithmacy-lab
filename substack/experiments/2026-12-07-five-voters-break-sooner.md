# With five voters, two shared mistakes are already too many

*With three voters, a majority vote stopped hanging together once two of the three readings were misheard together. We guessed that five voters would need four shared mistakes before the same thing happened. Two were enough.*

## The question

Earlier today we found that a coordinator taking a majority of three stops hanging together with
the group if two of the three readings always go wrong together. We worked out why. In that case
the coordinator's mistakes no longer depend on what anyone said. It acts like a coordinator who
counts perfectly and then sometimes slips.

With five voters, the same check says that only happens when four or five readings share their
mistakes. So we predicted the five-person majority would keep hanging together while only two or
three readings shared mistakes. We also tested the other voting rules: "at least one", "at least
two", "at least four" and "all five". We wrote all predictions down before running.

## What we found

**When four or five readings shared mistakes, the majority stopped hanging together, as predicted.**

**But the main prediction failed.** With just two readings sharing mistakes, the five-person
majority already reads zero. With three, the software returned a value below zero (−0.067), which
should not happen and which we cannot yet explain. Only when every reading goes wrong on its own
does the five-person majority read above zero (0.004).

**The rules next to majority went the same way.** "At least two of five" and "at least four of
five" read zero once four or five readings shared mistakes.

**"At least one" and "all five" never dropped to zero.** When all five shared their mistakes,
their score jumped to 3.74, more than three times its value with independent mistakes.

## Why it matters

What held for three voters did not hold for five. A larger majority is not protected by having
more independent voices. With five voters, two people whose readings fail together are already
enough to stop the group from acting as one.

## Limits

Small computer models with one noise level. Mistakes within a block are always fully shared. The
below-zero value was looked at only after the fact.

*Study: [`org_frontier/studies/quorum_shared_block/`](../../org_frontier/studies/quorum_shared_block/). Numbers come from `results/run_output.txt` and `results/posthoc_output.txt` there.*
