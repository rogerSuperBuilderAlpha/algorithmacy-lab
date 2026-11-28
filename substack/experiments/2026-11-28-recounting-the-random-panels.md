# Does the software's coin-flip change our counts for random setups? Barely: by 3 to 9 forms

*In hub setups with four or five identical parties, PyPhi's arbitrary tie-break decided almost every
borderline verdict. We went back to the lab's two big random panels, 1,000 four-party and 500 five-party
setups, to see whether our published counts shifted the same way. They moved by a handful.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no
cut separates the parts without losing something. It measures structure, not life or awareness.

When several states tie for most informative, PyPhi picks one arbitrarily; its own code says ties are
"arbitrarily broken (for now)". In [Four in step](2026-11-23-four-in-step.md) and
[Five in step](2026-11-23-five-in-step.md) we saw that with four or five identical parties copying one
coordinator, that pick decides most borderline rules. Both posts ended with a to-do: recheck every
published four- and five-party count. This is the first part of that recheck, for the two random panels.

## What we ran

Each random setup has four or five parties, and each party reads two others through a random yes/no rule.
The lab published how many of them hang together: 297 of 1,000 with four parties, 85 of 500 with five.
We added an option to the lab's classifier that reports two answers instead of one: does the setup hang
together under *some* way of settling the ties, and under *every* way. Then we re-scored all 1,500 setups.
Six predictions were pushed before the full run. (Two of our starting numbers were taken from the wrong
lines of the older studies; we corrected them in a recorded erratum before the full run.)

## What we found

- **Every published Φ was reproduced.** The default answers for all 1,500 setups match what we published.
- **With four parties: 297 became a range of 291 to 300.** Nine of the 1,000 setups depend on the tie
  choice: six that we counted as hanging together do not under some choice, and three that we counted as
  splitting apart do under another.
- **With five parties: 85 became a range of 84 to 87.** Three of 500 depend on the tie choice.
- **Ties are everywhere, and almost never matter here.** 995 of the 1,000 four-party setups and all 500
  five-party setups have at least one tied state. In 97% of the setups that hang together under some choice,
  the verdict is the same either way.
- **The size of Φ rarely moves.** Among setups that hang together under every choice, 3 of 291 (four
  parties) and 1 of 84 (five parties) have a Φ that changes with the choice.
- **A control matched.** The 30 counting rules for four identical parties reproduce the earlier study
  exactly.

All six predictions held. One of them, that the share of tie-dependent setups would be larger with five
parties than with four, held only barely (3.4% against 3.0%, one setup in a hundred), so it is not a
trend.

## What it means

The tie-break problem is real but specific. It is severe when parties are identical and all copy one
coordinator. In random setups where each party reads two others, it moves a published count by at most nine
setups in a thousand. We have updated the findings notes of the two original studies with the ranges. We
did not rerun their downstream analyses, which used the default labels; only 9 and 3 labels would change.
Still to do: the same recheck for which parties belong to the strongest group, not just whether the whole
setup binds.

## Source

- Study: [org_frontier/studies/tie_aware_panels/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/tie_aware_panels)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/tie_aware_panels/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/tie_aware_panels/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/tie_aware_panels/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers are
PyPhi's.
