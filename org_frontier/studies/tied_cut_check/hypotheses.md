# Is "person 1's links" a real cheapest cut, or the first of many tied cuts?

Fixed before any computation for this study. Nothing in this study has been run or probed.

## Gap

`spare_voter_rule` and `spare_cause_law` report that for a k-of-m threshold hub (all-ones present state, 2 <= k < m) the minimum cut is "person 1's outgoing links", and that the cause φ at that cut follows a formula. Whole φ is exactly 0 in every one of those cells. Backlog item 3 of `spare_cause_law` asked whether person 1 is a tie-break artefact.

## What I read, and what I infer (disclosed)

Before writing this file I read the PyPhi source at the pin (`pyphi/new_big_phi.py`, function `sia`). It keeps, over all system partitions, the one with the smallest key `(normalized_phi, -phi)`, where phi is the smaller of the cause and effect values at that partition; the first partition seen with the smallest key is returned and the others with an identical key are stored as `ties`. So when whole φ is 0 every zero partition has the identical key `(0, -0)`, and the partition that gets reported is just the first of them in the enumeration order. The cause value we have been calling "cause φ" would then be the cause value at that first partition, not a minimum over cuts. This is an inference from reading code; no cell has been run.

## Setup

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`, hub model as in `threshold_hub_laws`: node 0 is the hub, m people copy it in the threshold rule, all-ones present state, commit noise p on the hub, people noise q on each person. For every cell I enumerate every system partition PyPhi would consider (`system_partitions`, the pin's default scheme) and evaluate each with `evaluate_partition`, then also call `new_big_phi.sia` to get its reported partition. Zero means at most 1e-9; "tied" means the same key `(normalized_phi, -phi)` as the minimum, within 1e-12.

Cells (44, none of these p and q values has been used in earlier studies; p in {0.07, 0.20}, q in {0.10, 0.25}):

- S (24 cells, spare voters): (m, k) in (3,2), (4,2), (4,3), (5,2), (5,3), (5,4).
- C (12 cells, controls with no spare voter): (m, k) in (3,3), (4,4), (5,5).
- A (8 cells, "any yes"): (m, k) in (3,1), (5,1).

## Predictions

- **H1 (ties exist).** In every S cell at least two partitions are tied at the minimum key (24 of 24), and the number of tied partitions is the same at all four (p, q) combinations of a rule (6 of 6 rules).
- **H2 (ties are not equivalent).** In at least 20 of the 24 S cells the tied partitions do not all have the same cause value (more than one distinct cause value among them, differing by more than 1e-9).
- **H3 (the reported cause is not a minimum).** In all 24 S cells the smallest cause value over all partitions is at most 1e-9, while the reported cause value is above 1e-9 (24 of 24).
- **H4 (controls are unique).** In all 12 C cells exactly one partition has the minimum key (12 of 12), and system φ is above 1e-9.
- **H5 ("any yes").** In all 8 A cells at least two partitions are tied and every tied partition has cause value at most 1e-9 (8 of 8).
- **H6 (which people are interchangeable).** In all 24 S cells the cut of person 2's outgoing links is among the tied partitions and has the same cause value as person 1's cut (within 1e-9); and the cut of person m's outgoing links (the last person, who is off in the cause state because k < m) is tied but has a cause value different from person 1's by more than 1e-9 (24 of 24 for each part).

## What would count as refutation

Any miss refutes that hypothesis for the cells where it misses; I report the count per rule. If H1 failed, "person 1" would be a genuine unique cheapest cut. If H3 failed, the earlier cause formula would be a real minimum over cuts. Anything noticed afterwards is post-hoc and labelled so.

## Exploration disclosed

Before this file: read the PyPhi source described above, and I remember from earlier studies that whole φ is exactly 0 in all spare cells and that the effect cut returned was person 1's links. No cell of this study has been run.
