# With three voters instead of two, symmetry still matters. Majority is the exception.

*With two voters, a coordination setup hangs together exactly when the final decision treats them
symmetrically. We asked what changes with three. Predictions first: all seven held.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no cut
separates the parts without losing something. It measures structure, not life or awareness.

In [the two-voter study](2026-11-23-veto-and-symmetry.md) the answer was clean: a setup hangs together
when both voters follow the mediator and the final decision treats the two voters symmetrically, and it falls
apart otherwise. The open question was what happens with three voters, where "symmetric" can mean several
things: treats all three alike, or treats just two of them alike.

## What we ran

A mediator, three voters who each copy it, and a final decision that is any yes/no rule of the three voters'
answers: 256 rules in all. By relabelling answers, every setup where voters copy or invert the mediator is the
same as one of these 256, which we checked on 24 random cases. We sorted the 256 rules by symmetry before
computing anything and wrote seven numeric predictions. The software's tie choice was tracked: "some" is the
luckiest tie, "every" the unluckiest.

## What we found

- **No symmetry at all: never hangs together.** 0 of 84 rules that treat no two voters alike bind, and none of
  the 38 rules that ignore a voter does either.
- **Full symmetry is not enough.** 12 of the 14 fully symmetric rules that use all three voters bind. The two
  that don't are majority-of-three and its opposite.
- **Symmetry between just two voters can be enough.** 48 of 120 such rules hang together, 24 of them only
  under the luckiest tie choice.
- **Ties matter.** 24 of the 60 rules that hang together do so only under the luckiest tie.
- **Controls passed.** Relabelling gave identical results in 24 of 24 cases, and none of 20 setups with a
  constant voter hung together.

All seven predictions held.

## After the fact

Of the twelve fully symmetric rules that hang together, four reach Φ = 3.0: all-three-agree, any-one-yes,
all-three-no, and any-one-no. Across all 60, Φ takes only five values: 0.25, 0.4717, 0.5, 1.0 and 3.0. That
is a description of one run.

## What it means

Some symmetry is necessary; full symmetry is not sufficient, and full symmetry is not necessary either. We
still don't have a clean statement of the extra condition, only a narrower place to look: the 48 two-voter
symmetric rules that bind among 120, and majority-of-three.

## Source

- Study: [org_frontier/studies/lockstep_three_parties/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/lockstep_three_parties)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/lockstep_three_parties/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/lockstep_three_parties/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/lockstep_three_parties/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers are
PyPhi's.
