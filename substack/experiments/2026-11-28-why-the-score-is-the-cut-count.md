# Why the score is the number of cut connections

*Our predictions held, apart from one that failed only because of a mistake in our own script. The effect half now has a derivation; the cause half does not.*

## The question

In a group where every platform needs every other one, cutting the group in any way gives a score equal to the number of connections the cut
severs. Why exactly that number?

## The reasoning, written down before the run

Take the group where everyone needs everyone to say yes, with everything on. Left whole, the next moment is all on with certainty. Cut a
connection and that input turns into a coin flip. A platform that lost c inputs still switches on with probability one half to the power c, so
the chance of the whole group staying on is one half to the power of the number of cut connections. The score is the logarithm of how
much less likely that is than certainty, and that is exactly the number of cut connections. The mirror group (needs either, everything off) works the same way.

## What we ran

We scored every way of cutting the group (22, 150, 1,061 and 7,896 ways for 2 to 5 platforms) and read the "effect" half and the "cause"
half of the score separately, along with the two probabilities in the reasoning. The score is integrated information Φ (IIT 4.0,
computed exactly with PyPhi). It is not a claim that anything is alive or aware.

## What we found

- The effect half equals the number of cut connections in every one of the 9,129 cuts we tried, in each of the two groups.
- The cause half equals it too, in every cut. We checked this; we cannot yet say why.
- The probabilities were as reasoned: certainty when whole, one half to the power of the cut count when cut.
- Test of the limits: the same group with everything off. There the reasoning predicts a different effect score, and it matched in every cut (22, 150 and 1,061), and the score never equals the cut count.

One of our checks first printed "wrong". Our script expected a table of probabilities where the software gives one number, so it read nothing. We
fixed the script and reran; the other three results did not change. Before rerunning, we looked at three cuts by hand, and they matched. Both runs are kept in the repo.

## What it means

The effect half is now explained, not just observed. The cause half is still only a pattern. We did not test groups with mixed rules, rings, or 6 platforms.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/cut_count_derivation/`](../../org_frontier/studies/cut_count_derivation/), with the predictions in `hypotheses.md` and the numbers in `results/results.json`.
