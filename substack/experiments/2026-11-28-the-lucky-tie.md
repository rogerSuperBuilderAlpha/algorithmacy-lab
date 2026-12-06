# Most of the "lucky tie" setups really are luck, but 24 of 128 are not

*Last time we found 3,072 four-voter setups that hold together only when the software breaks a tie in their favour.
We asked whether that is just luck. We scored every possible tie choice for 128 representative cases. Seven of our
eight predictions held and one was refuted.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no cut
separates the parts without losing something. It measures structure, not life or awareness.

In [the four-voter study](2026-11-28-lockstep-four-parties.md) a mediator and four voters who copy it were joined by
a final yes/no rule. 3,072 rules treat the voters with no symmetry at all, and every one of them hangs together only
when the software resolves a tie the lucky way, never under every tie. PyPhi sometimes finds several equally good
"cause" states and just picks one. So how lucky is lucky?

## What we ran

Renaming the voters cannot change a result, so the 3,072 rules fall into 128 groups of 24. For one rule from each
group, and each of the four states the setup can actually be in, we scored every way of resolving the tie. As a
comparison we did the same for 60 groups of rules that have exactly one symmetry and also depend on a lucky tie.
Before running we wrote down what "luck" would mean: a rule is a tie artefact if fewer than half of the tie choices in
its best state give Φ above zero. We wrote eight predictions first.

## What we found

- **Mostly luck.** 104 of the 128 groups (81%) are tie artefacts. Across all states and tie choices the typical
  rule hangs together under only 1 in 16 of them (median 0.0625). Counted by rule rather than group, that is 2,496 of
  the 3,072.
- **But not all.** 24 of the 128 groups have half or more of their best-state tie choices giving Φ above zero. None
  hangs together under every choice.
- **PyPhi's own pick is a coin toss.** The default choice gives Φ above zero in 72 of the 128 groups (56%).
- **The tie is always on the cause side.** In all 128 groups, and all 60 comparison groups, the best state has
  several tied cause states and never several tied effect states.
- **Small values.** The typical Φ under the luckiest choice is 0.1704, and no group tops 0.3538 (the comparison
  groups reach 0.5).
- **Our one miss.** We predicted rules with no symmetry would be more luck-driven than rules with one symmetry. The
  median share of tie choices that work at the best state is 0.268 for no symmetry and 0.250 for one symmetry, so
  they are about the same. That prediction was refuted.

## After the fact

All four reachable states are tied in every case we scored. At the best state there are 4 to 8 tied choices and 1 to 3
of them give Φ above zero. Whether PyPhi's default choice works is unrelated to being a tie artefact: 57 of 104
artefact groups work by default and 15 of 24 non-artefact groups do. These are descriptions of one run, not tests.

## What it means

For most of these setups, "hangs together under the luckiest tie" should be read as "may hang together". A fair
verdict for them is "unstable". A minority are closer to half-and-half, and we do not yet know what sets them apart.

## Source

- Study: [org_frontier/studies/lockstep_tie_choices/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/lockstep_tie_choices)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/lockstep_tie_choices/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/lockstep_tie_choices/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/lockstep_tie_choices/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers are
PyPhi's.
