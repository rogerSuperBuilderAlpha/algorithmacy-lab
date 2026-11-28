# If one voter changing their mind from a unanimous start changes nothing, the setup has never hung together

*Last time with four voters, exactly six of the 30 "only the number of yes votes matters" rules failed to hang
together. We noticed what those six share, wrote it down as a rule, and tested it on five voters, which we had not
computed before. Five of our six predictions held; one was refuted.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no cut
separates the parts without losing something. It measures structure, not life or awareness.

In [the four-voter study](2026-11-28-lockstep-four-parties.md) a mediator and four voters who copy it were joined by
a final yes/no rule. Six of the 30 rules that only count yes votes did not hang together. Looking at them, the final
answer does not change when one voter flips from a unanimous start: with everyone saying no, one yes changes nothing,
and with everyone saying yes, one no changes nothing. We call that "unanimity-insensitive".

## What we ran

At three and four voters the rule fits what we had already computed: 0 of 4 such rules at three voters and 0 of 256
at four voters hang together. We found it by looking at those results, so that is not a test. The test is five
voters, a case we had not computed. Counting rules by how many voters say yes, 62 of the 64 rules are not constant:
14 are unanimity-insensitive and 48 are not. We scored all 14, 10 of the 48 chosen at random, and 6 random
insensitive rules that are not count-only. That is 30 setups, each checked under every tie choice. We wrote six
predictions first.

## What we found

- **The rule held.** None of the 14 insensitive count-only rules hangs together, and none of the 6 random
  insensitive rules does either (0 of 20).
- **Everything else hung together.** All 10 sampled count-only rules that are not insensitive hang together under
  the luckiest tie choice. We had predicted at least 9 of 10.
- **Insensitive on one side is not enough.** Of those 10, 9 are insensitive on exactly one side, and they all hang
  together.
- **Our one miss.** We predicted that every rule that hangs together would also do so under PyPhi's default tie
  choice. 8 of the 10 do. The other two only work under a different tie choice, so that prediction was refuted.
- **The values are small.** The biggest Φ among the five-voter rules we scored is 0.2451.

## After the fact

Four of the ten five-voter rules that hang together depend on the tie choice (6 hold under every tie choice). At four
voters, 7,424 of 57,600 rules that are insensitive on neither side hang together, so the rule rules some setups out;
it does not say which others work. These are descriptions, not tests.

## What it means

So far, no setup where one voter's change of mind from a unanimous start is ignored has hung together: 0 of 4 at
three voters, 0 of 256 at four, and 0 of 20 sampled at five. Only the five-voter result is a real test, and it is a
sample (24 of the 62 counting rules, 6 of about four million others). We have not explained why.

## Source

- Study: [org_frontier/studies/unanimity_insensitive/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/unanimity_insensitive)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/unanimity_insensitive/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/unanimity_insensitive/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/unanimity_insensitive/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers are
PyPhi's.
