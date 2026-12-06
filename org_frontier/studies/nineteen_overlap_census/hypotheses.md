# Hypotheses: nineteen_overlap_census (exploratory; written before score.py)

This is an exploratory census, not a test of a new rule. We will not fit a new pairing rule to these cases, and we will not treat any pattern found here as confirmed. Any later rule should be pre-registered on a sample these 19 cases are not in.

Question. The three-group rule has now been scored on every in-scope overlapping state from three published samples: the eight seed-0 five-party overlaps of `exclusive_set_one_sided` / `revised_exclusive_set`, the ten seed-1 five-party overlaps of `three_group_fresh_overlaps`, and the one four-party overlap of `three_group_four_party`. That is 19 overlap cases in all. What do those 19 cases have in common, and where do they differ, when their union lists, true feature sets, and three-group scores are laid out in one table?

Sources (all already published; no new PyPhi). Exact IIT 4.0 Φ via PyPhi pin `b78d0e342`, already run in those three studies. This census only rereads the published `results/results.json` files on main:

- `org_frontier/studies/exclusive_set_one_sided/results/results.json` (seed-0 five-party; the eight overlaps also scored in `revised_exclusive_set`)
- `org_frontier/studies/three_group_fresh_overlaps/results/results.json` (seed-1 five-party)
- `org_frontier/studies/three_group_four_party/results/results.json` (seed-0 four-party)

Definitions are as in those studies. A case is one in-scope overlapping state: at least two distinct tied cause states, a non-empty binding set, and two union lists that are not disjoint. A containment case is one in which one union is a nonempty proper subset of the other. A proper-overlap case is one in which the intersection is nonempty and neither union contains the other. The three-group prediction is the complete three-group diagram on (U+ minus U-, U- minus U+, U+ ∩ U-). A match is equality with the unique minimal feature set. A strict-superset miss is a prediction that contains every true pair and adds at least one extra pair. An other miss is any miss that is not a strict superset (it drops at least one true pair, with or without extras).

Disclosure. I already know the published scores in full, including these already-reported summary counts, which the census script will recompute as a check and will not treat as new findings:

- 19 overlapping cases: 8 + 10 + 1
- 5 three-group matches: 4 seed-0 five-party, 1 seed-1 five-party, 0 four-party
- 13 strict-superset misses: 4 + 8 + 1
- 1 other miss: seed-1 five-party rule 1753521664, state 63, which dropped the true pair {1,3} and added extras
- the seed-1 sample has 4 containment cases, of which 1 is the sole seed-1 match
- the four-party sample has 0 containment cases
- I also know the individual union lists, true pair sets, and three-group diagrams already printed in those studies' findings, including that the one other miss is a proper overlap with unions {1,2,3,4} and {0,1,3}

What has not been totaled in one place is the joint distribution of those shapes across all 19 cases, including the seed-0 five-party containment count, leftover sizes, and intersection sizes. That is the work of this census.

The census script will, for each of the 19 cases, record: source study, rule id, state, whether the mediator is on, the two union lists, |U+|, |U-|, |U+ ∩ U-|, |U+ minus U-|, |U- minus U+|, whether the case is containment or proper overlap, the true feature set, the three-group prediction, the numbers of extra and dropped pairs, and the verdict (match, strict-superset miss, or other miss). It will then report the following descriptive tallies. These are not predictions of a new rule. They are the counts we are pre-registering as the census, so the write-up cannot quietly drop an awkward cell.

C1. The already-published checksums above recompute exactly: 19 cases, 5 matches, 13 strict-superset misses, 1 other miss.
C2. The number of containment cases among the 19, and the number of proper-overlap cases (these two numbers must add to 19).
C3. Of the 5 matches, how many are containment and how many are proper overlap.
C4. Of the 13 strict-superset misses, how many are containment and how many are proper overlap.
C5. The other miss is the already-published seed-1 case (rule 1753521664, state 63) and is a proper overlap.
C6. The distribution of intersection size |U+ ∩ U-| across the 19 cases.
C7. The distribution of leftover sizes (|U+ minus U-|, |U- minus U+|) across the 19 cases, with the two leftover sizes written in increasing order so that swapping the two lists does not split a shape.
C8. How many of the 19 cases have the mediator on, and how that splits by verdict.
C9. Whether every match shares one leftover-size shape, and whether every strict-superset miss shares one leftover-size shape. (Either "yes, all matches have shape X" or "no, the matches occupy these shapes" is a valid report; the point is to write the table, not to force a common shape.)

Scoring rule: C1 and C5 are checks against already-published numbers and must hold. C2–C4 and C6–C9 are descriptive tallies; they are reported in full, not scored as held or refuted. Anything noticed after seeing the joint table that is not on this list is post hoc.
