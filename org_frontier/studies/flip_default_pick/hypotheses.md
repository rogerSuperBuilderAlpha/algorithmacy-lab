# Hypotheses: flip_default_pick (written before any run of run.py)

Background. In `five_count_profiles` a count-only profile p (the mediator S' = h(count of ones among five parties P1..P5), six nodes
P1..P5, S) and its "flip" p' (h'(c) = 1 - h(5 - c)) have the same best-tie Φ in 62 of 62 cases but the same default Φ in only 46 of 62.
Reading to test: p' is p with every node's 0 and 1 swapped, which maps state index i to 63 - i, so the order of tied states reverses. PyPhi's
default takes the lowest-index tied cause state (default_tie_rule), so the default of p' should be what you get from p's tie table by taking,
in every state, the HIGHEST-index tied cause state instead of the lowest.

Method. Per profile, one tie-aware run (`org_frontier/tie_aware/numbering.py: tie_table`; 6 nodes, 64 states, no effect-side ties expected).
"Lowest pick Φ" = max over reachable states of the Φ of the lowest-index tied cause state (this is the model of PyPhi's default);
"highest pick Φ" = same with the highest index. Compare with the stored default Φ (`phi`) in `five_party_ties/results/results.json` (group
"symmetric"), tolerance 1e-6. Profiles tested: the 16 profiles whose stored default Φ differs from their flip's (the post hoc list in
`five_count_profiles/results/posthoc.json`), plus 8 control profiles drawn with seed 4001 from the 46 whose stored default equals their flip's.
Pinned PyPhi b78d0e342.

Disclosure of earlier peeks: I have seen the stored values and the list of 16 differing profiles (five_count_profiles). I have not run any tie table
for these profiles in this study.

H1. For each of the 16 differing profiles, highest-pick Φ of its own table equals the stored default Φ of its flip: 16 of 16.
H2. For each of the 8 control profiles, highest-pick Φ of its own table equals the stored default Φ of its flip: 8 of 8.
H3. For all 24 profiles, lowest-pick Φ of its own table equals its own stored default Φ: 24 of 24.
H4. No profile of the 24 has an effect-side tie.
H5. For the 16 differing profiles, lowest-pick Φ and highest-pick Φ differ in 16 of 16; for the 8 controls they differ in at most 2 of 8.
H6. The 24 tie tables take under 20 minutes on 5 cores (the machine is shared and busy).

Scoring rule: a prediction either holds or is reported refuted; ranges are inclusive. Anything beyond these six is post hoc.
