# We tried to explain the hidden swap and every one of our six predictions failed

*In the last study the numberings that make a setup hang together always came in pairs linked by a swap of two voters. We
tested two tidy explanations. Both were wrong in every single case: 0 of 6 predictions held. After the fact we found the
pairing works for each state separately, but we still do not know why.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no cut
separates the parts without losing something. It measures structure, not life or awareness.

[Last time](2026-11-28-why-the-count-is-even.md) we found that, in each of 26 groups of rules, some swap of two voters leaves
the set of winning numberings unchanged. We wanted to know what makes that swap invisible.

## What we tried

No new PyPhi runs. We tested two explanations on the stored exact results. First: the swap leaves every tied state exactly
where it was. Second, weaker: the swap turns the whole collection of tied states and winning choices into itself. If
either held, the pairing would follow automatically. Six predictions were written first.

## What we found

- **Neither explanation holds anywhere.** Not in any of the 38 (group, swap) pairs, not in any of the 26 groups, not in the 4
  groups that only have a swap on one side, and not in any of 102 other groups. All six predictions were refuted.

## After the fact

We then looked more closely, which makes these descriptions rather than tests:

- For every one of the 38 pairs, each state taken on its own gives the same verdict whether or not the swap is applied
  first. So the pairing works state by state.
- Yet the swap never leaves a state's tied set unchanged (0 of 58 binding states, counted once per pair).
- The swap fixes every winning choice in 34 of those 58 states and keeps the set of winning choices in place in 40.

## What it means

The hidden pairing is real and works state by state, but it is not a simple symmetry of the tied states. We know where it is
not coming from, and we do not know where it is coming from.

## Source

- Study: [org_frontier/studies/swap_mechanism/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/swap_mechanism)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/swap_mechanism/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/swap_mechanism/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/swap_mechanism/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers are
PyPhi's.
