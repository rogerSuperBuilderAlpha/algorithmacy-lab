# The tie points follow a simple rule

*Last time, "anyone says yes" groups of different sizes tied at noise levels of 1 in 4 and 1 in 5.
We guessed a rule: groups of n and n + 1 people tie when each person is misheard 1 time in n + 1.
We tested it on numbers we had not computed. It held.*

## The question

A coordinator acts if anyone says yes, and mishears each person with some chance. Our score
measures how much the group holds together. We had seen that four and five people tie when the
chance of mishearing is 1 in 5, and three and four tie at 1 in 4. If the rule is real:

- two and three people should tie at 1 in 3;
- three people should beat two just below 1 in 3, and lose just above it;
- four should beat three just below 1 in 4, and lose just above it.

## What we found

**All three predictions held.**

At a 1-in-3 chance of mishearing, two people and three people both scored 0.368922. They matched to
the last digit the computer keeps. At 30%, three people scored higher (0.500 against 0.476). At 36%,
they scored much lower (0.026 against 0.292).

Four people beat three at 22% (0.950 against 0.913) and lost at 28% (0.566 against 0.589).

## Why it matters

A score this complicated rarely gives exact, simple answers. This one does: whether adding a
person helps depends on whether the chance of mishearing is above or below 1 in (group size + 1).
That points to a formula we have not yet written down.

## Limits

Groups of two to five, one kind of rule, one state each. We could not test five against six.

*Study: [`org_frontier/studies/or_size_fraction/`](../../org_frontier/studies/or_size_fraction/). Numbers come from `results/run_output.txt` there.*
