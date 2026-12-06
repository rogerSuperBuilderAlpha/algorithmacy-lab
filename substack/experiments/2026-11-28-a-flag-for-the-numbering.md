# A one-run flag now tells you whether renumbering the voters could change PyPhi's default verdict

*We turned the last three studies into a small tool. From one PyPhi run it predicts what PyPhi's default would say under every
way of numbering the four voters. On setups it was not built on it matched PyPhi in all 288 of 288 checks. Six of six predictions
held.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no cut
separates the parts without losing something. It measures structure, not life or awareness.

We found that PyPhi's default breaks ties by taking the lowest-numbered state, so renumbering the voters can change the answer
([the default pick](2026-11-28-the-default-pick.md), [one numbering is enough](2026-11-28-one-numbering-is-enough.md)). That should be
a warning light in the code, not a footnote in a post.

## What we built and tested

A small module, `org_frontier/tie_aware/numbering.py`. It runs PyPhi once, records the tied states and the Φ of each choice, and
then works out the default result under any renumbering without running PyPhi again. We tested it on 12 setups chosen at random
from the 548 that have a symmetry (the earlier work had used ones without), scoring all 24 numberings directly with PyPhi
(288 results), and then used it on all 676 setups of this kind. Six predictions were written first.

## What we found

- **It matched PyPhi every time.** All 288 verdicts and all 288 Φ values (to six decimals) agreed, and so did the label of
  which setups are numbering-sensitive (12 of 12).
- **Numbering matters in about one setup in six.** 104 of the 676 setups (15.4%) change their default verdict with the
  numbering. None of the 114 setups that hang together under every way of breaking ties do, as expected.
- **It is quick.** The 676 PyPhi runs took 854 seconds (14.2 minutes) on 5 processor cores.

## After the fact

Across the 676 setups: 168 never hang together by default under any numbering, 404 always do, and 104 depend on it. The number
of numberings that work was even in every case, as it was before. This is a description, not a test.

## What it means

Anyone using the default can now check whether their result would survive renumbering, for the cost of one run. The tool relies
on two things we checked only in this family: no ties on the effect side, and the renumbered setup being the original with its
voters relabelled.

## Source

- Study: [org_frontier/studies/default_flag/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/default_flag)
- Code: [org_frontier/tie_aware/numbering.py](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/tie_aware/numbering.py)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/default_flag/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/default_flag/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/default_flag/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers are
PyPhi's.
