# The numbering flag matched PyPhi in all 2,910 checks on networks it was never built for

*We put the numbering warning into the lab's command-line tool and tested it on three-, four- and five-node networks of other shapes. It agreed with
PyPhi every time. Eight of twelve predictions held, three were wrong and one could not be tested.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no cut
separates the parts without losing something. It measures structure, not life or awareness.

PyPhi's default breaks ties by taking the lowest-numbered state, so renumbering the voters can change the answer. Last time we built a flag that
warns you, from one run, whether that can happen ([a flag for the numbering](2026-11-28-a-flag-for-the-numbering.md)). It was only tested on one family of
four-voter setups. Does it hold up elsewhere?

## What we did

The flag is now behind a switch in the tool: `python -m org_frontier.tie_aware.cli --form ats_triad_mediator --numbering`, with a small test file. We then
scored every possible numbering two ways, with the flag and with PyPhi directly, on the five built-in three-node forms, 200 random three-node networks,
40 random four-node networks, and two five-node networks with a relay in the middle.

## What we found

- **The flag was never wrong.** 2,910 of 2,910 checks agreed, on whether the setup hangs together and on the value of Φ.
- **Numbering matters more often than we guessed in random three-node networks.** We predicted at most 4 of 200; it was 9. That prediction was wrong.
  The other prediction in the same line, that the flag would match PyPhi on all 1,200 checks, held.
- **Our first relay setup never hung together, so it told us nothing.** We predicted 3 to 20 of 80 would depend on numbering; the answer was 0 of 80, and
  no direct checks could be run. The relay only listened, so it could always be split off.
- **Closing the loop fixed that.** In the second relay setup 28 of 80 hang together under some tie choice, and 2 depend on numbering. All 720 direct
  checks agreed with the flag. This follow-up was written after we saw the first one fail, and the post says so.
- **No ties on the effect side anywhere.** 0 of 325 networks, as predicted.
- **One timing guess missed.** The slowest part took 31.7 minutes against a guess of under 30, on a busy machine.

## After the fact

In the four-voter family the number of numberings that work was always even. In random three-node networks it is not: 6 of the 9 sensitive networks have an odd
count (for example 3 of 6). We did not predict this and cannot explain it yet.

## What it means

You can now ask the lab's tool whether a result would survive renumbering. It works on every network we have tried, but we only tried networks with
no effect-side ties.

## Source

- Study: [org_frontier/studies/flag_beyond_family/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/flag_beyond_family)
- Code: [org_frontier/tie_aware/numbering.py](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/tie_aware/numbering.py) and [cli.py](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/tie_aware/cli.py)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/flag_beyond_family/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/flag_beyond_family/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/flag_beyond_family/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers are
PyPhi's.
