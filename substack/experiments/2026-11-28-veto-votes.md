# When one person can block the vote, the coordinator's tightest bond is with that person

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/veto_hybrids/`.*

Earlier studies found that when one heavy voter can settle a vote alone, the tightest-bound part of the system is
the coordinator together with that voter, not the whole group. A veto is the mirror image: one person must say "yes"
and a quorum of the others must also say "yes". We had never run a veto at five people (six nodes in the model), so
we wrote down seven predictions first and then computed exact integrated information (Φ, IIT 4.0, PyPhi) for twelve
cases: six votes at two noise levels, 0.05 and 0.2.

## What we found

All seven predictions held.

- **The tightest bond is the coordinator and the vetoer.** In all six single-veto cases the strongest part was exactly
  the coordinator and person 1, and never anything bigger. For the "veto plus at least 2 of 4" vote at noise 0.05, that
  part scored 0.879276 while the whole group scored 0.000400, a ratio of 2197.48.
- **The usual counting number fails.** For equal voters, the strongest part is a fixed multiple of the whole, counted
  by the groups too small to decide alone. Here that count is 15, 11 and 5 for the three single-veto votes. The
  measured ratios at noise 0.2 were 88.26, 172.03 and 15.51; at noise 0.05 they were 270.42, 2197.48 and 50.32.
- **More noise brings the ratio down.** All three single-veto ratios fell as noise rose from 0.05 to 0.2.
- **Two vetoers: the tightest bond is the coordinator with both of them.** For "persons 1 and 2 must say yes, plus at
  least 1 of 3" the ratios were 7982.02 (noise 0.05) and 540.65 (noise 0.2), against a counting number of 7. For the "plus at least 2
  of 3" vote they were 116.66 and 33.18, against 4.
- **If everyone must say yes, the whole group is the tightest bond.** The ratio was exactly 1 at both noise levels,
  as the earlier "extreme vote" result says.
- **No vote had zero for the whole.** The smallest whole was 0.000209, for the two-vetoer vote at noise 0.05.

## What we saw but did not predict

The two-vetoer ratios also fall with noise. And the whole group is thinnest for the middle single-veto vote (0.000400
at noise 0.05), not for the one that asks for the most agreement (0.017237), so "more agreement needed" does not make the
whole thinner in a straight line.

## What it means

In a vote where one person can block, the strongest bond runs through the person who can block. The whole group is a
much weaker thing. We have no formula for the size of that gap, and we did not check the claim that a veto vote and
its flipped-quota twin give identical numbers at five people.

*Reproduce:* `python org_frontier/studies/veto_hybrids/run.py --write`
