# When the computer picked one partner, either would have done

*Two experiments today each named one person as part of the "core" of a group. We checked whether
that person really stood out. They didn't. A twin did exactly as well, and the computer had just
picked one.*

## The question

In two earlier experiments today, a coordinator's readings of the group went wrong together. The
software then reported that the most tightly bound part of the group was the coordinator plus one
particular person: "person 4" in one case, "person 2" in the other. But in both cases another person
was set up identically: same weight, same role. Why would one twin count and not the other?

Our guess: they tie, and the software, asked for the single best group, returns whichever it
finds first.

## What we ran

For eight setups we scored every possible sub-group, not just the winner. We wrote down three
predictions first.

## What we found

**All three predictions held.**

- In every setup, the coordinator with person 3 scores the same as the coordinator with person 4
  (1.8 or 1.6, depending on the noise). In the other study, the coordinator with person 1 scores
  the same as with person 2 (1.62 or 1.28).
- Nothing else reaches the top.
- Putting both heavy partners in together scores a little lower: 1.75 against 1.8, and 1.46
  against 1.6.

## Why it matters

When a tool reports a single "most connected" group, check whether a twin would do just as well.
Here, "person 4 is in the core" really meant "one of the two heavy members is, either one."

## Limits

Small computer models. Eight setups, each with fully shared mistakes.

*Study: [`org_frontier/studies/shared_error_core_ties/`](../../org_frontier/studies/shared_error_core_ties/). Every number above comes from `results/run_output.txt` there.*
