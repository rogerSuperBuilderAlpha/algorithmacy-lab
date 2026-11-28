# Hypotheses: flip_default_rest (written before any run of run.py)

Follow-up to `flip_default_pick`. There, 24 of the 62 five-party count-only profiles (the 16 whose stored default Φ differs from their flip's, plus 8
controls) were run, and in every one: highest-pick Φ of the profile's own tie table = stored default Φ of its flip (24 of 24), and lowest-pick Φ = own
stored default Φ (24 of 24). This study runs the other 38 profiles (the 62 symmetric rows of `five_party_ties/results/results.json` minus the 24 in
`flip_default_pick/results/results.json`), one tie table each, six nodes, `tie_table` from `org_frontier/tie_aware/numbering.py`, pinned PyPhi b78d0e342,
tolerance 1e-6. "Lowest pick Φ" and "highest pick Φ" are defined as in flip_default_pick.

Disclosure of earlier peeks: I know the stored default Φ of all 62 profiles; I know all 38 remaining profiles have a stored default equal to their flip's
(that is how the 16 differing ones were separated out); I know the 24 results above. I have not run a tie table for any of the 38.

H1. For all 38, highest-pick Φ of the profile's own table = stored default Φ of its flip: 38 of 38.
H2. For all 38, lowest-pick Φ = own stored default Φ: 38 of 38.
H3. No effect-side tie in any of the 38.
H4. For the 38, lowest-pick Φ and highest-pick Φ differ in 0 of 38 (implied by H1 and H2 together with the stored equality; listed separately to be scored on its own).
H5. Over all 62 profiles (24 earlier + 38 new): lowest-pick Φ = own stored default Φ in 62 of 62 and highest-pick Φ = flip's stored default Φ in 62 of 62.
H6. The 38 tie tables take under 45 minutes with 4 worker processes (the machine is shared and busy).

Scoring rule: a prediction either holds or is reported refuted; ranges are inclusive. Anything beyond these six is post hoc.
