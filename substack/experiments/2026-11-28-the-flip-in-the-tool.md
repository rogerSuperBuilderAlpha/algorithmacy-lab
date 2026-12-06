# We put the "flip yes and no" check into the tool, and it matched PyPhi in all 2,190 test cases

*The open-source tool now answers "would PyPhi's default change if every yes and no were swapped?" from a single run. We checked it against 2,190 separate full runs. It matched every time.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no cut
separates the parts without losing something. It measures structure, not life or awareness.

Two earlier posts showed that when PyPhi has to choose between tied states it takes the first one in its numbering, and that swapping every yes and no reverses the numbering,
so the default answer can change ([flip the tie order](2026-11-28-flip-the-tie-order.md), [the other 38](2026-11-28-the-other-thirty-eight.md)). The question here was practical:
can the tool say this for any network, from one run, and be right?

## What we guessed

We wrote down seven predictions before running anything. The main one: for 245 networks (the 5 built-in three-node setups, 200 random three-node networks and 40 random four-node networks)
the tool's answer for every renumbering with yes and no swapped would equal what PyPhi gives when we really build and run that network: 2,190 checks. We also guessed that the
networks whose answer already depended on numbering would stay that way, and that between 1 and 12 more would become dependent once the swap was included.

## What we found

- **2,190 of 2,190 matched,** both the yes/no verdict and the number itself.
- **10 of 10** networks that already depended on numbering still do.
- **11 more** depend on the setup once you include the swap, inside the 1 to 12 we guessed. In 10 of the 11 that was after the fact, so treat it as a description, not a test:
  every numbering gave the same answer, but swapping yes and no reversed it.
- **No ties on the effect side** in any of the 245, so the tool applies to all.
- **Speed guesses held:** the single runs took 12 seconds in total, the 2,190 checks 8 minutes.

## What it means

The command-line tool can now take `--numbering --flips` and report whether the default answer depends on how you number the nodes or on which value you call 0. With the swap
included, 21 of the 245 networks have a default answer that depends on the description, up from 10 with numbering alone.

## Source

- Study: [org_frontier/studies/flip_helper/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/flip_helper)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/flip_helper/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/flip_helper/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/tie_aware/cli.py --form ats_triad_mediator --numbering --flips`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers are
PyPhi's.
