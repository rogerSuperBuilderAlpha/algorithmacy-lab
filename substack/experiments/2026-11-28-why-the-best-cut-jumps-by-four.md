# Why the best one-link cut jumps by four

*Last time one number broke a pattern: 3, 6, 9, 12, and then 16 instead of 15. It was never a pattern. Here is the rule behind it.*

## The setup

A mediator S passes its answer through a chain of relays, B1 to Bk, which feed three parties that feed S again. The "or" rule, one vote needed, no reading error. PyPhi scores a way of cutting this chain into parts by how many real links the cut severs, and compares that to the size of the cut (how many links the cut matrix marks, real or not). The best cut that severs just one real link covered 3, 6, 9, 12 entries for zero to three relays, and I predicted 15 for four. It was 16. We measure integrated information Φ (IIT 4.0, computed exactly with PyPhi). It is not a claim that anything is alive or aware.

Our idea, written down first (commit `83772615`): the best one-link cut is a plain two-way split of the nodes into a group A and a group B with exactly one real link from A to B. Its size is the number of nodes in A times the number in B. With n = k + 4 nodes, the biggest such product is n squared divided by four, rounded down.

## What we found

All four predictions held, and the sanity check (the stored scores for 0, 1 and 2 relays and the stored one-link sizes) passed.

- **The rule reproduces the known sizes:** 3, 6, 9, 12, 16 for zero to four relays. (We had seen this before writing the predictions, so that part was not blind.)
- **It predicts the rest:** 20, 25, 30, 36, 42 and 49 for five to ten relays, as written down in advance.
- **A full check at five relays agrees.** We went through all 4,419,572 ways PyPhi can cut nine nodes and the best one-link cut covers 20 entries, as predicted.
- **So the jump of 4 is the rule working.** The best size goes up by 3, 3, 4, 4, 5, 5 and so on. The "3 per relay" pattern was a coincidence of small chains.

After seeing the numbers (not predicted): for cuts of two links, the same five-relay search gives a best size of 46, and a doubling still holds (46 against 40). We don't have a rule for that one.

Limits: only one-link cuts, only the all-off state. For six to ten relays the check searches two-way splits only, not every kind of cut, and we have not proved the rule works for every chain length.

## The code

- Study: [org_frontier/studies/relay_one_edge_cuts/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/relay_one_edge_cuts)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/relay_one_edge_cuts/hypotheses.md)
- Numbers: [results/results.json](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/relay_one_edge_cuts/results/results.json)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/relay_one_edge_cuts/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
