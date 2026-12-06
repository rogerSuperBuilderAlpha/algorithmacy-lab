# Four parties: PyPhi's default is the lowest-index tied state, and renumbering changes the default verdict in 12 of 48 classes

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), tie-aware (`org_frontier.tie_aware`), threshold 1e-9. Hypotheses
(`hypotheses.md`, first pushed as commit `51dd5e1e` on `study/default-tie-rule`) were fixed before the full run.
Disclosures: before the predictions I saw the `lockstep_tie_choices` results, one debug run on four-party AND (timing and
state count only), and, in an exploratory call on another commit, that the default cause state was the first entry of an
ascending tie list. The first full run ended without output (cause unknown, no error); `run.py` was then edited only to
checkpoint finished items and rerun from scratch, with no change to what is computed.

## Setup

Four parties copy S, S' = h(P1..P4). Part A: all 676 classes that bind under some tie choice, every reachable state (2,704).
Part B: 48 of the 128 no-symmetry classes (seed 2814), all 24 renamings of each (1,152 distinct tables).

## Results

| Part A (2,704 reachable states) | count |
|---|---:|
| default cause state is the first entry of its tie list | 2,704 |
| default cause state is the lowest-index tied state | 2,704 |
| tie list is in ascending index order | 2,704 |
| states with several tied effect states | 0 |
| states with several tied cause states | 2,696 |

| Part B (48 classes, 24 renamings each) | classes |
|---|---:|
| Φ under the luckiest tie identical across the 24 | 48 |
| Φ under every tie identical across the 24 | 48 |
| default verdict differs between renamings | 12 |
| default binds for all 24 | 26 |
| default binds for none of the 24 | 10 |

Of the 1,152 tables, 736 (0.6389) bind by default and all 1,152 bind under some tie choice.

| hypothesis | verdict |
|---|---|
| H1: counts 676 and 128 | SUPPORTED |
| H2: default is the first tied state in >= 99% of states | SUPPORTED (2,704 of 2,704 for the cause; the effect is never tied, so 2,704 of 2,704 is vacuous) |
| H3: tie lists ascending in 100% | SUPPORTED (2,704 of 2,704) |
| H4: Φ under some tie identical across 24 renamings in 48 of 48 | SUPPORTED |
| H5: Φ under every tie identical across 24 renamings in 48 of 48 | SUPPORTED |
| H6: default verdict differs between renamings in >= 60% of classes | **REFUTED** (12 of 48 = 25%) |
| H7: default-binding share in [0.40, 0.70] | SUPPORTED (0.6389) |

## Post hoc (found after H1-H7 were scored; descriptions, not tests)

From `posthoc.py` and `results/posthoc.json`:

- Number of the 24 renamings that bind by default, per class: 0 in 10 classes, 4 in 2, 8 in 3, 10 in 3, 12 in 3, 14 in 1, 24 in 26.
- The default Φ is never above the luckiest-tie Φ (0 of 1,152); default Φ values include 0 and 0.0848 to 0.3538.

## What it means

PyPhi's default is deterministic: the lowest-index tied state. So the default verdict is a property of how the parties
are numbered, not only of the system. In 12 of 48 no-symmetry classes, renumbering the parties flips the default verdict
(4 to 14 of the 24 numberings bind); in the other 36 the default is the same for every numbering. The tie-aware
numbers ("some" and "every") never change with the numbering. The prediction that the numbering matters in most classes
was wrong.
