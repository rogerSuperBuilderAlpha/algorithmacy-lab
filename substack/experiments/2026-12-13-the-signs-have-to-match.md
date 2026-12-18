# The signs have to match

*We tried every simple rule a go-between can use to combine two people's inputs, with each person
taking the go-between's answer at face value or reading it backwards. Whether the three hang
together as one unit comes down to a single check: do the signs match?*

## The question

Picture two people who reach each other only through a go-between, like a worker and a customer
through an app. The app takes a yes or no from each and puts out one answer. Each person then
either follows that answer or does the opposite.

An earlier batch of tests tried nine such setups. Two of them did not hang together as a unit,
and nobody had a reason why. One was an app that says yes when the worker says yes and the
customer says no.

We ran all 16 possible yes/no rules for the app, against all 4 ways the two people can read it:
64 setups. We ran each one with no errors and again with every signal wrong 10% of the time.

## What we found

**A sign check decides it.** Take the 8 rules of the "both of you" kind (for example "yes only if
both say yes", or "yes unless both say no"), each with the 4 ways of reading: 32 setups. Follow
each person's loop: does the app flip that person's input, does the app flip its own answer, does
the person read the answer backwards? Count the flips. If both people's counts are even, or both
odd, the three hang together, with a score of 2.0 (16 setups). If one is even and the other odd,
they do not: score 0 (16 setups). The two old puzzles are both "one even, one odd" cases.

**Errors do not fix a mismatch.** With 10% errors, every matched setup scores 1.155 and every
mismatched one still scores 0.

**Rules that ignore one person never hang together**, with or without errors (24 setups, all 0).

**"Exactly one of you said yes" rules all behave the same.** All 8 score 0.5.

**One prediction failed.** We expected to know which person falls out of a mismatched setup. We
don't: in all 16, "app plus worker" and "app plus customer" hold together equally well (2.0 each),
at different moments. It is a tie. (We also miscounted the "exactly one" setups as 16 in our
predictions; there are 8.)

## Why it matters

Whether a three-way setup asks for a shared skill does not depend on whether the app uses "and",
"or" or "unless". It depends on whether each person's reading of the app lines up with how the app
reads them. A design that flips one side's meaning splits the group into pairs.

## Limits

Three people, one error level, and people who only copy the app.

*Study: [`org_frontier/studies/triad_gate_census/`](../../org_frontier/studies/triad_gate_census/). Numbers come from `results/run_output.txt` and `results/results.json` there.*
