# A party that is cut off is never in the core, even with three settings

*13 December 2026 · study: `org_frontier/studies/ternary_planted_coupling/`*

The lab's rule for who belongs to the tightly bound core of a coordination setup has two parts. This post
is about the first: a party has to both respond to the setup and affect it. Earlier today we tested the
rule with parties that have three settings instead of two, but by chance none of our random setups had a
party that failed this first part, so we could not check it. This time we built such parties in on purpose.

## What we did

We made 400 random three-party setups and in each one cut a single party off. In half, the party ignores
everyone (it always does the same thing). In the other half, no one pays attention to it. We also made 400
setups where a worker and a counterpart reach each other only through a system in the middle, and the
system ignores one of the two. We computed the core exactly for every setup. We wrote down what we expected
before running anything.

## What we found

- A party that ignores everyone was never in the core: 0 of 200.
- A party that no one pays attention to was never in the core: 0 of 200.
- Another 37 parties ended up cut off by chance. None of them was in the core either.
- When the system in the middle ignored one person, that person was never in the core: 0 of 400. The other
  person was in the core in 339 of 400 setups (85%).

So the first part of the rule holds without exception when people have three settings. Combined with this
morning's result, the picture is: being connected both ways is still a hard requirement, but how much
influence you have is a weaker guide to membership than it was with two settings.

## What this does not show

These are small, made-up setups with three parties and fixed rules. Nothing here is about real workplaces yet.

*Every number above is in `org_frontier/studies/ternary_planted_coupling/results/analyze_output.txt`.*
