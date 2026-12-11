# Renumbering the voters: the winning numberings always come in pairs, because of a hidden swap

*Last time the number of ways to number four voters that make a setup hang together under PyPhi's default was always
even, and we did not know why. This time we looked inside those sets of numberings. In every one of the 26 groups where
the answer depends on numbering, the winning numberings come in pairs linked by a swap of two voters or of two pairs
of voters. Five of six predictions held, one was refuted.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no cut
separates the parts without losing something. It measures structure, not life or awareness.

In [the last study](2026-11-28-one-numbering-is-enough.md), among 128 groups of rules with no symmetry, the number of
the 24 ways of numbering the four voters under which the group hangs together by default was always 0, 4, 8, 10, 12, 14
or 24. Every one of those is even. Why?

## What we did

No new PyPhi runs. We reused the stored exact results and the model that predicted all 24 numberings correctly. For
each of the 26 groups where the answer depends on numbering, we took the set of winning numberings and asked whether
swapping two voters (before numbering) leaves the set unchanged. If it does, the set splits into pairs and its size is even.
Six predictions were written first.

## What we found

- **Every group has such a swap.** All 26 groups where the answer depends on numbering have at least one swap that
  leaves the set of winning numberings unchanged. A second kind of swap (applied after numbering) works for 22 of the 26.
- **The explanation is exact for the odd-looking sizes.** The 8 groups with 10 or 14 winning numberings have no more
  than one swap each, since the group of swaps must divide the size.
- **Larger symmetry was rarer than we thought.** We predicted that at least 9 of the 18 groups with 4, 8 or 12 winning
  numberings would have four or more symmetries. Only 6 do (all 6 groups with 4 winning numberings). That prediction
  was refuted.

## After the fact

The swaps involved are always of two voters or of two pairs of voters. Eight different swaps occur across the groups
(for example swapping voters 2 and 4 in 11 groups and voters 1 and 3 in 11 groups) and no single one works for all 26.
We do not know why such a swap should leave the outcome unchanged. That is described, not explained.

## What it means

The evenness is not an accident: the set of numberings that work always has a built-in pairing. It shows the default
result has more structure than its name suggests, but the reason the pairing exists is still open.

## Source

- Study: [org_frontier/studies/even_renamings/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/even_renamings)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/even_renamings/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/even_renamings/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/even_renamings/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers are
PyPhi's.
