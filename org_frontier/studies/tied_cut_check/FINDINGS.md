# Findings: tied_cut_check

Hypotheses were committed first (commit `bfc2b40f`, `hypotheses.md`). All 44 cells were then run (every one of the 150 / 1,061 / 7,896 system partitions evaluated per cell, for 3-, 4- and 5-person groups) with PyPhi pin `b78d0e342`, all-ones present state. Numbers are in `results/results.json`.

**Result: four of six hypotheses supported (H1, H2, H3, H6, with their sub-parts), two refuted (H4, H5).**

| | Hypothesis | Held |
|---|---|---|
| H1a | at least two tied minimum partitions in spare cells | 24/24 |
| H1b | tie count depends only on the rule, not on p, q | 6/6 rules |
| H2 | tied partitions have more than one distinct cause value | 24/24 (predicted at least 20) |
| H3 | smallest cause over all partitions is 0 while the reported cause is above 0 | 24/24 |
| H4 | controls (k = m): exactly one minimum partition | **9/12 (refuted)** |
| H5 | "any yes": at least two ties, all with cause 0 | **0/8 (refuted)**: ties yes (8/8), all-zero cause no (0/8) |
| H6a | person 2's cut is tied with the same cause as person 1's | 24/24 |
| H6b | last person's cut is tied with a different cause | 24/24 |

## Numbers

- Spare cells: tied partitions per rule (same at every p, q): 3-of-2: 3; 4-of-2: 16; 4-of-3: 4; 5-of-2: 75; 5-of-3: 25; 5-of-4: 5. Examples: 3-of-2 at p=0.07, q=0.10: 150 partitions, 3 tied, cause values 0 and 0.207873 (two of the three tied partitions are above 0); 5-of-2 at the same noise: 7,896 partitions, 75 tied, 61 with cause above 0, cause values 0, 0.006699, 0.014339, 0.033846, 0.064504.
- The reported cause value (for example 0.207873 for 3-of-2) is the cause value at one of these tied partitions, not a minimum (the minimum is 0 in 24/24) and not the largest (4-of-2 at that noise: reported 0.078687, largest tied value 0.149961).
- H4 misses: the three control cells at p=0.07, q=0.25 (3, 4, 5 people) had 3, 4 and 10 partitions with the same key within 1e-12.

## Post-hoc (labelled, found after the run)

- In all 32 spare and any-yes cells, the cut PyPhi reported is the first tied partition in enumeration order (32/32). In the 24 spare cells the reported cut is a member of the tied set (24/24). So "person 1's links" is the first of several tied cuts, not a unique cheapest cut.
- The three control misses are not accidents of my tolerance. At p=0.07, q=0.25 there are 2^m − 1 partitions (7, 15, 31) whose normalized φ agrees to within 1.4e-17, and whose raw φ values are whole multiples of the smallest: for 3 people 0.229506, 0.459013, 0.688519; for 4 people 0.172130, 0.344260, 0.516389, 0.688519; for 5 people 0.129097, 0.258195, 0.387292, 0.516389, 0.645487. The reported system φ is the largest of them in all three cells (0.688519, 0.688519, 0.645487), which matches PyPhi's stated tie rule (smallest normalized φ, then largest φ). A strict lexicographic comparison on the floating-point values I computed ranks a smaller-φ partition first by one unit in the last place; PyPhi's own call returned the larger. I did not trace why. The raw reported φ in such cells therefore depends on the tie rule.
- The k = 1 ("any yes") reported cause of 0 is also just the first tied partition; positive cause values exist among the ties (for 5 people at p=0.07, q=0.10, 150 tied partitions, values 0 to at least 0.02881).

## Limits and defects

- results.json keeps, per cell, only the tied, near-tied (normalized φ within 1e-12 of the minimum), person-cut and smallest-cause partitions (the full list was 45 MB); the scores are identical to the first, full-list run (same eight scores).
- 44 cells, groups up to 5 people, all-ones state, four noise combinations.
- My tie definition is within 1e-12 on normalized φ and on φ; the H4 refutation depends on that definition. Under exact floating-point equality it would hold, but PyPhi's own returned partition does not follow exact comparison in those cells.
- The quick check ran two cells before the full run (no hypothesis was changed after seeing them).
- Not tested: whether the earlier formulas for the spare-voter cause value describe "the first tied partition" or a general rule; the enumeration order is a property of PyPhi's `system_partitions`.
