# Reachable is needed, but not enough

*Experiment post, 13 December 2026. Study: `org_frontier/studies/reachability_holdout/`.*

In our last study we noticed, after the run, that a three-party system with a go-between never acted as one system at a
state that no other state leads to. Because we found that after looking at the results, we wrote the rule down in advance
and tested it on systems the first study never ran.

We tested two new groups. The first: 1,024 three-party systems where the two parties react to the go-between in different
ways. The second: 512 four-party systems, with one go-between and three parties. For every system we measured integration
(Φ, from integrated information theory) at every possible state: 16,384 exact calculations in all.

**The rule held.** Of the 9,551 calculations at states nothing leads to, not one showed integration. And in all 289 cases
that did show integration (169 in the first group, 120 in the second), the calculation pointed back to a real past state.

**Being reachable is not enough, though.** Among states with exactly one past, only 132 of 382 hung together in the
three-party group, and 11 of 22 in the four-party group.

**Two further guesses failed, one in each group.** We predicted that no state reached from four or more different pasts
would hang together. That was true for three parties, but with four parties 39 integrated states had four or five pasts.
We also predicted that states with two pasts would hang together more often than states with one past, and more often
than states with three or more. That held for four parties, but not for three: there, states with one past hung together
more often (35% against 26%).

**What it means.** Where a system comes from sets a hard limit: if nothing leads to a state, the system does not act as
one there. But what decides which reachable states do hang together is still open. And "too many pasts" is not a fixed
limit; it depends on how many parties there are.

**Limits.** On/off parties, one noise level, random samples rather than every possible system. In the four-party systems
the parties only copy or flip the go-between.
