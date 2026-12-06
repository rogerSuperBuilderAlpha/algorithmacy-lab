# An exploratory census of the 19 published overlap cases

No new PyPhi. This census rereads the published results of `exclusive_set_one_sided` (the eight seed-0 five-party overlaps also scored in `revised_exclusive_set`), `three_group_fresh_overlaps` (ten seed-1 five-party overlaps), and `three_group_four_party` (one seed-0 four-party overlap). Hypotheses (`hypotheses.md`, commit `c59888df` on `study/nineteen-overlap-census`) were fixed before any run of `score.py`. `score.py` was added after that commit. This is an exploratory census, not a test of a new rule; C2–C4 and C6–C9 are descriptive tallies, not held-or-refuted predictions.

## Checks against already-published numbers (`results/census.json`)

| Check | Result |
|---|---|
| C1 checksum: 19 cases, 5 matches, 13 strict-superset misses, 1 other miss | **held** |
| C5 the other miss is seed-1 rule 1753521664, state 63, and is a proper overlap | **held** |

## Descriptive tallies (pre-registered; not scored as held or refuted)

| Tally | Result |
|---|---|
| C2 containment vs proper overlap | 6 containment, 13 proper overlap (sum 19) |
| C3 of the 5 matches | 2 containment, 3 proper overlap |
| C4 of the 13 strict-superset misses | 4 containment, 9 proper overlap |
| C6 intersection size \|U+ ∩ U-\| | 1 in 5 cases; 2 in 14 cases |
| C7 leftover-size shapes (sorted (\|U+ minus U-\|, \|U- minus U+\|)) | (0, 2): 1; (0, 3): 5; (1, 1): 2; (1, 2): 7; (1, 3): 4 |
| C8 mediator on | 11 of 19; among matches 1 of 5; among strict-superset misses 9 of 13; the other miss has the mediator on (1 of 1) |
| C9 one leftover shape for all matches? for all strict-superset misses? | No and no. Matches occupy four shapes: (0, 2), (0, 3), (1, 1), (1, 2). Strict-superset misses occupy four shapes: (0, 3), (1, 1), (1, 2), (1, 3). |

The 6 containment cases are: seed-0 five-party 2091239837/31 (strict-superset miss) and 2505670391/31 (match); seed-1 five-party 1855881964/63, 2030031488/63, and 2234255064/63 (all strict-superset misses) and 2254909335/31 (match). The four-party overlap is a proper-overlap strict-superset miss. The full 19-row table is in `results/census.json`.

## What it means

Sitting one list inside the other is neither required for a three-group match nor a guarantee of one: 2 of 6 containment cases match, and 3 of 13 proper-overlap cases match. The 5 matches do not share one leftover-size shape, and neither do the 13 strict-superset misses. The only near-common fact in the pre-registered tallies is that the two lists always share one or two people.

## After the fact (post hoc)

- Leftover shape (1, 3) appears in 4 cases, all strict-superset misses, and in no match. Leftover shape (0, 2) appears in 1 case, the seed-0 containment match 2505670391/31. These are table observations, not a new rule.
- A later pairing rule must not be fitted to these 19 cases. It should be pre-registered on a sample they are not in.

## Limits

The census covers only the 19 already-published in-scope overlapping states from those three samples. No new measurements. Other families and seeds are not in the table.
