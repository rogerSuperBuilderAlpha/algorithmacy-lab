# Having a core matters. Who is in it does not.

*2026-12-13 · study: `org_frontier/studies/ergodic_sparse_presence/`*

We study tiny three-person setups: a worker, a go-between and a client, each following a simple
on/off rule. Run a setup long enough and it falls into a pattern it repeats forever. Some setups
have only one such pattern. Others have several, and where they end up depends on where they start.

Some setups also have a "core": a group of parties whose behaviour can't be split into
independent pieces. Last week we suspected that having a core at all, not who is in it, is what
goes with having more patterns to fall into. We couldn't test it, because in the setups we used
almost every one had a core (all but 13 of 3,000).

## What we did

This time each person listens to only one or two parties (possibly including themselves). That
gives many setups with no core. We wrote down our guesses first, then ran 1,500 of these setups,
plus 1,500 of last week's kind as a repeat check.

## What we found

449 of the 1,500 new setups had no core. Those averaged 1.03 patterns. Setups with a core averaged
1.75, a gap of 0.72. Our bar was 0.5, so this held, and by a wide margin.

Among setups with a core, it barely mattered whether the go-between was part of it: 1.79 patterns
with the go-between in, 1.71 without. That gap of 0.07 was under our 0.25 bar, as we predicted.

The integration score (Φ) lined up with the number of patterns only weakly: 0.15 in the new
setups and 0.18 in the repeat of last week's kind, both under our bar of 0.20. We expected the
first to clear the bar. It didn't.

## What it means

Whether a setup has a core goes with how many ways it can settle. Who belongs to the core, and how
big its score is, add little. This is the third study pointing the same way.

## Limits

Three-person computer models only. Some setups repeat (1,240 distinct out of 1,500). A link
inside one family of models is not proof that one thing causes the other.
