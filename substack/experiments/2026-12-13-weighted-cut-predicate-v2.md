# Why the simple formula for weighted votes breaks, and a test that sees it coming

*Experiment note, 13 December 2026. Study: `org_frontier/studies/weighted_cut_predicate_v2` (FS-34).*

We have a short formula that predicts how integrated a weighted voting group is when everyone is quiet:
find the voter whose loss would hurt least, and that voter sets the number. Earlier this week (#1445) we
checked it on 48 five-party voting rules. It broke in 12. A rule we wrote down in advance caught 8 of
those 12 and missed 4.

## What was going on

The integration measure works by imagining cuts that separate parts of the group and asking how much
is lost. The software ranks each cut by its loss *per link cut*, then reports the cut's whole loss.
Cutting off one voter cuts one link. Cutting off three light voters cuts three links, so their combined
loss is divided by three when the cuts are compared.

So the simple formula fails whenever a group of light voters is cheaper to cut, per voter, than any one
voter alone. That happens when the light voters are redundant: switching all of them on brings the
outcome no closer to changing than switching on one. Once that group wins the comparison, the number
reported is its whole loss, which is why the true value lands 1.5 to 3 times above the formula.

That gives two things. First, an exact formula: score every group of voters, pick the cheapest per
voter, report its full loss. It matches all 96 earlier results and all 48 new ones. Second, a test you
can do on paper from the weights and the quota alone, by counting how many extra voters each group needs
before the outcome flips. That test picks out all 12 failures from the earlier 48 and none of the rest.

## The new test

We wrote the paper test down first, then ran it on every five-party rule with a voter of weight 4 that
we had not already tested. There are only 24. The test said 5 would break. Exactly those 5 broke, at
both noise levels, and in each one the cut matched the prediction. The other 19 matched the simple
formula, including 4 borderline cases where the paper test is a tie and we had committed in advance to
"no failure."

Nothing new appeared. The largest case, weights (4,1,1,1,1) needing 5 votes, cuts off all four light
voters at once, but it is the same kind of failure.

## What this does not settle

On these 24 rules the old rule from #1445 makes the same calls as the new one, so they do not tell the
two apart; the difference shows only in the earlier 48. Telling them apart on new data needs six-party
rules. Everything here is the quiet state with five parties.
