# Per-state verdicts depend on at most four pair orders, and the swaps permute them: 190 of 190

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), threshold 1e-9; one tie table per class (`numbering.tie_table`), the 24 renamings scored without further PyPhi. Hypotheses (`hypotheses.md`, commit `edf91856` on
`study/state-pattern-shapes`, with `run.py` and `score.py`; unedited afterwards) were fixed before the run. Data: the 548 binder classes of `lockstep_four_parties` that have a party symmetry.

Disclosure. (1) On the stored `numbering_anatomy` results (128 no-symmetry classes) I had already computed per-state minimal determining sets: always unique, sizes 0 to 4, nine shapes, 168 states, and I knew 104 binder classes are
numbering-sensitive in total. That is the exploration set; the 548 classes were not run for this purpose before. (2) The run was chunked (two chunks of at most 900 s of dispatching (907 s and 479 s), 4 workers, cache `/workspace/gaps-notes/sps_cache`);
this changes nothing in the data. (3) `seconds` in the results are wall times on a machine shared with other jobs.

## Results (`results/score.json`)

| Prediction | Result |
|---|---|
| H1 every in-scope state has a unique minimal determining pair set | **held**: 864 of 864 |
| H2 every minimal set has at most 4 pairs | **held**: maximum 4 |
| H3 at least 95% of states have one of the nine shapes | **held**: 848 of 864 (98.15%) |
| H4 numbering-sensitive classes among the 548 equal 78 | **held**: 78 |
| H5 per-state invariance under every right-stabiliser swap | **held**: 190 of 190 (class, swap) pairs |
| H6 each swap maps each state's pair set onto itself | **held**: 190 of 190 |
| H7 no effect-side ties | **held**: 0 of 548 classes |
| H8 mean tie-table time under 20 s | **held**: 7.8 s |

## After the fact (post hoc, `posthoc.py`)

- The 16 states outside the nine shapes come in three new shapes, (12 true, 3 pairs) 8 states, (16, 2) 6 states and (20, 4) 2 states. Two of them are complements (verdict true where the earlier shape was false) of seen shapes, (16, 2) of (8, 2) and (20, 4) of (4, 4); (12, 3) is its own complement shape. Over the 12 shapes seen, 11 have their complement shape present; only (6, 3) does not.
- The pair sets of all 864 states are of five graph types and no others: empty (678 states, the always or never verdicts), a single pair (4), two pairs sharing a party (24), a star of three pairs at one party (102), a four-cycle (56). That is the whole catalogue.
- The 53 distinct verdict functions among the 864 states include 28 whose complement also occurs.

## Limits

Four parties copying one mediator, four-input rules, 24 renamings; the classes with symmetry are the held-out set, so a state in them may be easier (the always and never verdicts are 78% of states). This explains why swaps are invisible state by state (a swap permutes each state's pair set), not which classes are sensitive.
