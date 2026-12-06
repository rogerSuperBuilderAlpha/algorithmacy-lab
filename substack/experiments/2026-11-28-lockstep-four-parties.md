# With four voters, we checked all 65,536 final rules. Two of our ten predictions were wrong.

*Last time, with three voters, we could check all 256 final rules. With four there are 65,536. Relabelling the
voters shrinks that to 3,984 cases, so we ran every one. Predictions first: eight held, two were refuted.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no cut
separates the parts without losing something. It measures structure, not life or awareness.

In [the three-voter study](2026-11-28-lockstep-three-parties.md) we found that a setup with a mediator and three
voters who copy it hangs together only if the final yes/no rule treats the voters with some symmetry. We left four
voters open because 65,536 rules looked like too many to check.

## What we ran

A mediator, four voters who each copy it, and a final decision that is any yes/no rule of the four answers. Swapping
the names of the voters cannot change whether a setup hangs together, so we computed one rule from each group of
renamings (3,984 groups) and gave every rule in the group the same result. We checked this shortcut on 40 random
rules: all 40 matched. Before running anything we wrote ten predictions. The software's tie choice was tracked:
"some" is the luckiest tie, "every" the unluckiest.

## What we found

- **Ignoring a voter never works.** None of the 942 rules that ignore at least one voter hangs together.
- **Our "no symmetry means no" prediction was wrong.** We predicted that none of the 44,016 rules that treat no two
  voters alike would hang together, as at three voters. 3,600 do under the luckiest tie. Only 72 do under every tie.
- **Counting-only rules mostly work.** We predicted 8 to 20 of the 30 rules that only look at how many voters said yes
  would hang together. 24 do (20 under every tie).
- **The extremes held.** All-four-agree, any-one-yes, all-four-no and any-one-no all reach Φ = 4.0 under every tie.
  The AND value was seen in a timing run before we wrote the predictions. At-least-two, at-least-three and their
  opposites do not hang together (0 of 4).
- **Overall.** 7,936 of 65,536 rules hang together under the luckiest tie (12.1%). Under every tie it is 640 (1.0%).
  No Φ is above 4.0.
- **Ties dominate.** 7,296 of the 7,936 (92%) depend on the luckiest tie choice.

## After the fact

Counting how many renamings of the voters leave a rule unchanged: the 43,008 rules with no such symmetry at all have
3,072 that hang together under the luckiest tie and none under every tie. All 640 rules that hang together under every
tie have some symmetry, and the 72 that treat no two voters alike are all unchanged by swapping two pairs at once. These
are descriptions of one run, not tests.

## What it means

With three voters, a rule with no symmetry never hung together. With four, it can, but only when the software's tie
choice happens to favour it. Under every tie choice some symmetry is still necessary. We have not yet stated which
symmetric rules hang together.

## Source

- Study: [org_frontier/studies/lockstep_four_parties/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/lockstep_four_parties)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/lockstep_four_parties/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/lockstep_four_parties/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/lockstep_four_parties/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers are
PyPhi's.
