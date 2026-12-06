# The counting rule still works with six voters

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/six_voter_law/`.*

Earlier we found a counting rule for noisy votes. A coordinator reads each person's yes/no with some error, applies
a voting rule, and everyone acts on the result. We measure integrated information (Φ, computed exactly with IIT 4.0
in PyPhi): how far the setup fails to split into independent parts. The rule says: count the groups of people too
small to settle the vote on their own, including nobody at all, and the coordinator's strongest small part is that many
times as tightly bound as the whole group. It had held for up to five people. Six people is a seven-part system and
the exact calculation takes about twenty minutes per case, so we had not tried it. We wrote down the numbers first.

## The predictions and what came out

| vote | groups too small to settle it | predicted ratio | measured ratio |
|---|---:|---:|---:|
| "2 of 6", 20% reading errors | 7 (nobody and six single people) | 7 | 7.0000 |
| "3 of 6", 20% reading errors | 22 (nobody, 6 singles, 15 pairs) | 22 | 22.0000 |
| "4 of 6", 20% reading errors | 22 | 22 | 22.0000 |
| "3 of 6", 5% reading errors | 22 | 22 | 22.0000 |

All four came out to fourteen digits. For "3 of 6" at 20% errors the whole group's Φ is 0.004173 and the strongest
part, the coordinator with a small group of voters, is 0.091806. "4 of 6" gave the same two numbers as "3 of 6", as
the mirror-image vote should, and the whole six-person group was never among the strongest parts in any case.

## What it means

The counting rule now covers votes from three to six people, with counting numbers from 1 to 22. It is still an
observed rule, not a derived one. One thing we saw but did not predict: the number of parts tied for strongest was 21
(the coordinator with any one or two voters) at 20% errors and 41 at 5% (adding every group of three). How many parts
tie depends on how close two numbers must be to count as equal, so we make no claim about it.

*Reproduce:* `python org_frontier/studies/six_voter_law/run.py --write` (about twenty minutes on eight cores).
