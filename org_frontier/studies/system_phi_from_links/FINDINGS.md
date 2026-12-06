# Findings: system phi and the reported cut from the link values

Pinned PyPhi b78d0e342. 24 cells: rules 3-of-1, 3-of-2, 3-of-3, 4-of-2, 4-of-3, 4-of-4 x p in {0.07, 0.20} x q in {0.10, 0.35}, all-ones state. PyPhi's own `sia` was run on each; predictions (`predictions.json`, commit 49b2f4ca) came from the link values of `cause_effect_link_cuts` and PyPhi's cut list, no PyPhi call.

## Pre-registered result (laws.py as committed): 4 of 7 held fully, 3 refuted in 2 cells
| | Held |
|---|---|
| H1 system phi within 1e-6 | **22/24** (refuted in 3-of-3 at q = 0.35, both p) |
| H2 normalized phi (the score) within 1e-9 | 24/24 |
| H3 reported cut in the predicted tie set | **22/24** (same two cells) |
| H4 cause/effect values of the winner; binding side | **6/8** (same two cells) |
| H5 which links the winner cuts | **6/8** (same two cells) |
| H6 PyPhi's cut list = mine (150 for n = 4, 1061 for n = 5) | 2/2 |
| H7 tie goes to the first tied cut in PyPhi's order | **16/18** (same two cells) |

What went wrong (my prediction code, not a PyPhi surprise): in 3-of-3 at q = 0.35, seven cuts have the same score 0.0322241139... (three single links with 3 cells each, three pairs with 6, the triple with 9; values add across links and the cell count grows in step). `laws.py` sorted by the score with an exact float comparison first, and a rounding difference of 1e-17 put a single-link cut ahead; only then did it look for ties. PyPhi reports the triple (phi 0.290017 at p = 0.07, 0.249477 at p = 0.20). The score H2 matched anyway, because all seven share it.

## Post-hoc correction (labelled post-hoc; fix written after seeing the run)
`posthoc.py`: ties in the score taken within 1e-9, then the larger phi wins. With it, the same PyPhi results are matched in every cell: H1 24/24, H2 24/24, H3 24/24, H4 8/8, H5 8/8, H6 2/2, H7 16/16. The correction was fitted to two cells I had already seen; it is the rule the hypotheses already said in words ("ties go to the larger phi"), but the code did not do it.

## The result in numbers
- The 16 cells with k < m (a spare voter): system phi is exactly 0 in 16/16, as the link values say (some cut costs nothing).
- The 8 all-yes cells: system phi = 1.562753, 0.290017, 0.559439, 0.249477 for 3-of-3 and 1.366517, 0.251348, 0.368801, 0.216213 for 4-of-4 (order (p,q) = (.07,.10), (.07,.35), (.20,.10), (.20,.35)).
- At q = 0.10 the reported cut removes every person->hub link (N = 9 or 16 cells) and system phi is its cause value (cause is the smaller side). At q = 0.35 it removes every hub->person link and system phi is its effect value (effect smaller).
- The reported cut is not the cheapest cut by raw value; it is the one with the most cells cut per unit of value, because PyPhi divides by the number of cut cells, including person-to-person cells that carry no link.

## Disclosure
`--quick` was run once on 2 cells (3-of-3 and 3-of-2 at (.07,.10)) before the full run, both matched. No other peek. Full run: 4 seconds.
