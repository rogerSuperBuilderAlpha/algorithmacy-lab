# Four parties: most no-symmetry binders are tie artefacts, but 24 of 128 classes are not

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), every reachable state, every (cause state, effect state) tie choice scored
with `new_big_phi.sia`, threshold 1e-9. Hypotheses (`hypotheses.md`, first pushed as commit `3f427b95` on
`study/lockstep-tie-choices`) were fixed before scoring. Disclosure: before writing them I had seen only the totals in
`lockstep_four_parties/FINDINGS.md`; the run was done once.

## Setup

Four parties copy S, S' = h(P1..P4). The 3,072 commits with no renaming symmetry that bind under some tie choice form
128 renaming classes (24 commits each); one commit per class was scored. Control: 60 classes drawn with seed 2811
from the 298 classes of commits with exactly one nontrivial renaming symmetry that bind under some but not every tie
choice. Definitions fixed in advance: the best state is the reachable state with the largest Φ over its tie choices;
the binding share is the fraction of that state's tie choices with Φ > 1e-9; a commit is a tie artefact if that share
is below one half.

## Results

| | no-symmetry (128 classes) | control (60 classes) |
|---|---:|---:|
| tie artefacts (best-state share < 0.5) | 104 (81.3%) | 50 (83.3%) |
| not artefacts (share >= 0.5) | 24 | 10 |
| median binding share at the best state | 0.268 | 0.250 |
| median binding share over all (state, choice) pairs | 0.0625 | 0.0625 |
| PyPhi's default choice binds | 72 (56.3%) | 38 (63.3%) |
| median Φ under the luckiest choice | 0.1704 | 0.1704 |
| best state has several tied cause states | 128 | 60 |
| best state has several tied effect states | 0 | 0 |
| bind under every tie choice | 0 | 0 |

| hypothesis | verdict |
|---|---|
| H1: 128 and 298 classes | SUPPORTED |
| H2: >= 75% of the 128 are tie artefacts | SUPPORTED (104 of 128 = 81.3%) |
| H3: median share over all pairs < 0.10 | SUPPORTED (0.0625) |
| H4: default choice binds in 40% to 80% of classes | SUPPORTED (72 of 128 = 56.3%) |
| H5: median luckiest-choice Φ < 0.5 | SUPPORTED (0.1704) |
| H6: >= 90% have several tied cause states at the best state | SUPPORTED (128 of 128) |
| H7: >= 50% of the 60 control classes are artefacts | SUPPORTED (50 of 60) |
| H8: median best-state share lower for no-symmetry than control | **REFUTED** (0.268 vs 0.250) |

## Post hoc (found after H1-H8 were scored; descriptions, not tests)

From `posthoc.py` and `results/posthoc.json`:

- All four reachable states are tied in every one of the 188 scored commits; the ties are all on the cause side, none on the effect side.
- At the best state the number of tied choices is 4 to 8 (no-symmetry classes: 8 with 4, 24 with 5, 32 with 6, 40 with 7, 24 with 8) and 1, 2 or 3 of them bind (56, 48 and 24 classes).
- 88 of the 128 classes bind in one reachable state only, 40 in two.
- Whether the default choice binds is not tied to being an artefact: of the 104 artefacts, 57 bind by default and 47 do not; of the 24 non-artefacts, 15 bind by default and 9 do not.
- The largest luckiest-choice Φ among the 128 is 0.3538 and the smallest 0.0848 (the control reaches 0.5). The count-only commits in `lockstep_four_parties` reach up to 4.0.
- Counting commits (24 per class): 2,496 of the 3,072 no-symmetry binders are tie artefacts and 1,728 bind under PyPhi's default choice.

## What it means

Mostly yes: for 81% of the no-symmetry binders, a majority of the tie choices at their best state give Φ = 0, and
across all states and choices only about one in sixteen binds (median). But they are not all artefacts: 24 of 128
classes have half or more of their best-state choices binding, and in no class does Φ stay above zero under every
choice. "Binds under some tie choice" should be read as "possibly binds"; for these forms a tie-aware verdict of
"unstable" is the honest one. Whether a no-symmetry commit is more artefact-like than a one-symmetry commit is not
shown (H8 refuted; the two medians are 0.268 and 0.250 on 128 and 60 classes).
