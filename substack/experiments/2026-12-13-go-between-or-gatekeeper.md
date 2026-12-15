# Go-between or gatekeeper?

*Most of our tests put the app between two people: they reach each other only through it. Often
the app sits to one side instead. The two people deal with each other directly, and the app
decides whether that link is on. We tested both. An app that watches both people and switches
their direct link holds the group together three times as tightly as a go-between.*

## The question

A go-between passes messages: the worker and the customer only hear each other through the app.
A gatekeeper is different: the two deal directly, and the app turns the link on or off. We built
eight small three-party setups, ran each with no errors and with every signal wrong 10% of the
time, and scored how much each holds together as one unit.

We predicted that:

- a gatekeeper that never looks at the two people would never be part of the unit;
- a gatekeeper that looks at both would be;
- that gatekeeper would hold the group together at least as tightly as a go-between;
- a gatekeeper that looks at only one person would still be part of the tightest unit;
- errors would not change who is in the tightest unit.

## What we found

**The gatekeeper that watches both people scores 6.0. The go-between scores 2.0.** With errors,
3.47 against 1.16. That gatekeeper turned out to be the same setup as "a go-between plus a direct
line between the two people". We had written it down twice under two names.

**A gatekeeper that never looks at the people is never part of the whole.** Whether it switches the
link on, forces it on, or controls only one direction, the whole group scores 0. The two people's
direct link is the tight part.

**Three predictions failed.** A gatekeeper that watches only one person does make the whole group
hang together (score 1.0), but the two people on their own hang together more tightly (2.0), so
the app is left out of the tightest part. And with errors, one blind gatekeeper became its own
tightest part, holding on to its own setting. That breaks two predictions: that a blind gatekeeper
is never in the tightest part, and that errors change nothing about who is in it.

## Why it matters

Whether an app adds to how tightly a group is bound depends on whether it reads the people, not on
where it sits. An app that only sets the rules for a direct relationship asks nothing of the two
people beyond dealing with each other. An app that reads both and switches the link asks the most.

## Limits

Three people, yes/no signals, one error level.

*Study: [`org_frontier/studies/mediator_vs_moderator/`](../../org_frontier/studies/mediator_vs_moderator/). Numbers come from `results/run_output.txt` and `results/results.json` there.*
