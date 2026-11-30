# When the on-list stays the same after the cut

*We already knew that cutting the links into the learner leaves the previous-state list unchanged at two on-states in each "and" setup, and changes it everywhere else. Why those states, and not the others?*

## The setup

A mediator S needs a certain number of yes votes from three parties, and a learner L changes that number once it is on. We measure integrated information Φ (IIT 4.0, computed exactly with PyPhi). It is not a claim that anything is alive or aware.

We wrote down three predictions first (commit `db961a8e`). All three held.

## What we found

The sanity check (the stored score, the known cut, a zero at the original on-state, and the published off-score at 00000) passed.

- **Every on-row of the next-state table is unchanged by the cut.** That held for all 16 on-inputs in all six networks (difference 0). When the learner is already on, it stays on whether or not the others still have a link into it, and the others do not use those links.
- **The previous-state list stays the same exactly when, after the cut, all of its weight is still on previous on-states.** That happened at 01111 and 11111 in each "and" network — the same six states as before — and the lists matched (difference 0).
- **When some of that weight is not on previous on-states after the cut, the lists differ.** That held at the other 54 on-states. In the "or" setup, no on-state kept all of its weight on previous on-states after the cut, so every "or" list changed. The smallest change was 0.00645132743362832; the largest was 0.22186956521739165.

For the pair (2, 1) in the "and" setup, at 00001 the after-cut list puts only 0.6666666666666663 of its weight on previous on-states, and the lists differ by 0.22314396887159593. At 01111 both lists put weight 1.0 on previous on-states, and they match.

Limits: six networks, one error rate (0.1), three vote-count pairs, two setups. This does not yet explain why the cut can bring an off-state into the "or" lists but not into the two "and" lists that stay the same.

## The code

- Study: [org_frontier/studies/why_cut_on_lists_hold/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/why_cut_on_lists_hold)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/why_cut_on_lists_hold/hypotheses.md)
- Numbers: [results/results.json](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/why_cut_on_lists_hold/results/results.json)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/why_cut_on_lists_hold/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
