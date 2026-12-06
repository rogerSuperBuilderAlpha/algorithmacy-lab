# PyPhi's default tie-break is simply "lowest number first", so renumbering voters can change the verdict

*When PyPhi has several equally good states it picks one. We checked which one, and whether renumbering the voters
changes the outcome. The pick is always the lowest-numbered tied state. But renumbering changed the default verdict in
only 12 of 48 cases, far fewer than our prediction of 60%. Six of seven predictions held, one was refuted.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no cut
separates the parts without losing something. It measures structure, not life or awareness.

In [the last study](2026-11-28-the-lucky-tie.md) a setup often hung together under some tie choices but not others, and
whether it did under PyPhi's own pick looked like a coin toss (72 of 128). Is the pick really arbitrary?

## What we ran

For a mediator and four voters who copy it, we checked all 676 groups of final rules that hang together under some
tie choice, in every state the setup can be in (2,704). We compared the state PyPhi's default analysis uses with its list
of tied states. Then for 48 groups with no symmetry we scored all 24 ways of numbering the voters, 1,152 setups, and
compared the results. Seven predictions were written first.

## What we found

- **The default is the first one listed.** In all 2,704 states, PyPhi's default is the first tied state, which is also
  the lowest-numbered one. The lists are always in ascending order. (No tie ever occurred on the effect side in this
  family, so that half is untested.)
- **The unlucky and lucky verdicts do not depend on numbering.** Φ under the luckiest tie and under every tie came out
  identical across all 24 numberings in 48 of 48 groups.
- **The default verdict does depend on it, but less than we expected.** In 12 of the 48 groups, renumbering the voters
  changes whether the default hangs together (between 4 and 14 of the 24 numberings do). In 26 groups it hangs together
  for every numbering and in 10 for none. We had predicted at least 60% of groups to flip, so that prediction was
  refuted.
- **Overall.** 736 of the 1,152 setups (63.9%) hang together under the default pick. All 1,152 do under the luckiest tie.

## After the fact

The default Φ is never above the luckiest-tie Φ (0 of 1,152). These are descriptions, not tests.

## What it means

PyPhi's default is deterministic, not random: lowest-numbered tied state first. So a result that only holds "by default"
is partly an accident of how the voters are numbered, though less often than we guessed. Reporting the luckiest and
unluckiest outcomes avoids this. We have not yet found what separates the 12 numbering-sensitive groups from the 36 that
are not.

## Source

- Study: [org_frontier/studies/default_tie_rule/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/default_tie_rule)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/default_tie_rule/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/default_tie_rule/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/default_tie_rule/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers are
PyPhi's.
