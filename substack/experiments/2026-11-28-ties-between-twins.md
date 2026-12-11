# A tie between look-alike states never changed the answer, but almost no ties are between look-alikes

*When PyPhi has several equally good states to pick from, it picks one arbitrarily. We asked whether the pick can matter
when the tied states are just renamings of each other. It never did. But we had also predicted that this explains most
setups that hold together under every tie, and that was wrong. Three of five predictions held, two were refuted.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no cut
separates the parts without losing something. It measures structure, not life or awareness.

In [the four-voter study](2026-11-28-lockstep-four-parties.md) a mediator and four voters who copy it were joined by a
final yes/no rule, and whether a setup hangs together often depended on which tied state the software picked. Every
setup that hangs together under every tie had some symmetry. A natural guess: ties between states that are
just the voters swapped around cannot matter, so symmetric setups are safe.

## What we ran

We took the 676 groups of final rules that hang together under at least one tie choice (114 under every choice, 562 under
some but not all). For one rule per group, in each of its reachable states, we scored every tie choice, 21,632 in all, and
sorted them into groups of choices that a renaming of the voters turns into one another. We wrote five predictions first.

## What we found

- **Look-alike ties never mattered.** In all 21,632 scored choices, choices that a renaming links gave the same Φ
  (0 exceptions). We had predicted none.
- **Ties that matter are between different states.** All 562 groups that hang together under some but not every tie have
  tied states no renaming links (562 of 562, as predicted).
- **Our guess about the sturdy setups was wrong.** We predicted at least 60% of the 114 groups that hang together under
  every tie would have only look-alike ties. None does (0 of 114).
- **Savings were smaller than hoped.** Scoring one choice per group of look-alikes cuts the work by 29.66% (21,632 down
  to 15,216), just under the 30% we predicted.

## After the fact

In 86 of the 114 sturdy groups, every tied choice at the strongest state gives exactly the same Φ even though no renaming
links them. In 28 the tied choices give two different values, both above zero. In the 562 other groups, the strongest state
always has at least two different values. These are descriptions of one run, not tests.

## What it means

Skipping look-alike ties is safe and saves about 30% of the work. But being sturdy is not about symmetric ties: most sturdy
setups have ties between states no renaming links and still give one answer. We do not yet know why.

## Source

- Study: [org_frontier/studies/tie_symmetry_orbits/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/tie_symmetry_orbits)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/tie_symmetry_orbits/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/tie_symmetry_orbits/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/tie_symmetry_orbits/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers are
PyPhi's.
