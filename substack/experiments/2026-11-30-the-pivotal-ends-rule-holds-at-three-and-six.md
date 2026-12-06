# The rule about the two ends of a count rule still holds at three and six parties

*At five parties, the count rules that never hang together are exactly the ones where flipping one voter at "everyone off" does not change the next answer, and flipping one voter at "everyone on" does not change it either. We wrote that rule down and tested it on new runs at three parties and at six parties. Six of seven predictions held. The one that failed was the time limit.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no cut
separates the parts without losing something. It measures structure, not life or awareness.

Here the voters all copy a mediator, and the mediator's next value depends only on how many voters said yes. Earlier work at five parties found that 14 of 62 such rules never hang together, four more than a simpler pattern had predicted. After the fact, those 14 were exactly the rules where changing one voter, from a start where every voter is off, cannot change the mediator's next value, and the same is true from a start where every voter is on. We called that the two-ends rule, wrote it down, and tested it on new tables: every non-constant rule with three voters, and a 48-rule sample with six voters, including all-yes, any-yes, none-yes and not-all-yes, and closed under swapping yes and no and reversing the count.

## What we found

- **At six parties, every sampled rule the two-ends rule says should fail does fail: 24 of 24.**
- **At six parties, every sampled rule the two-ends rule says should hang together does hang together: 24 of 24.**
- **At three parties the rule matches all 14 non-constant rules.** The only two that never hang together are the ones written 0011 and 1100.
- **A rule and its mirror image have the same best-case score in all 24 sampled pairs.**
- **All yes, any yes, none yes and not-all-yes at six parties all have a best-case score of 6.0.**
- **None of the 62 rules had a tie on the forward-looking side.**
- **The 62 tables did not finish in under 40 minutes.** The sum of the per-table times is 272043.47 seconds, about 75.6 hours. The tables were filled in chunks, not in one 6-worker run; even split across 6 workers, that sum would still be far above 40 minutes.

After the fact, the 24 six-party rules that hang together take ten distinct best-case scores. The 14 three-party tables were quick. The slowest six-party table took about 14 hours on its own.

The script that ran the tables was edited after the predictions were written down, but only to cache finished tables, to choose an order, and to write the results once every table was present. The numbers computed for each table were not changed.

## What it means

The two-ends rule, noticed after the fact at five parties, also holds at three parties and in this six-party sample. It still only predicts which count rules never hang together. It does not yet explain why. And six-party tables can take many hours, not minutes.

## Source

- Study: [org_frontier/studies/rule_r_beyond_five/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/rule_r_beyond_five)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/rule_r_beyond_five/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/rule_r_beyond_five/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/rule_r_beyond_five/run.py --write`.
