# The hub's next move can be read off the decision rule, and with it the sign of tightness

*2026-12-13 · study: `org_frontier/studies/predict_sigma/`*

A hub listens to a few voters and decides, and the voters copy the hub. We measure how tightly the setup holds together with one number, Φ (tightness). Last time we found that tightness is negative exactly when some voter pushes the hub towards the move the hub is about to make. One piece still needed the full software calculation: which move that is. This time we worked it out from the decision rule and the noise levels alone, and tested it on 18 decision rules and 360 settings that no earlier study had used.

## What we found

- **The hub's next move is a threshold.** Work out how likely the hub is to say yes when every voter says no, after the noise. If that chance is above a threshold, the hub's next move is yes; otherwise it is no. The threshold depends only on the rule's share of yes answers and on the noise levels. It matched the software at all 360 settings.
- **The threshold is not simply one half.** The rule "more likely yes than no" would have been right at 340 of 360. At 20 settings the hub moves towards yes even though yes is less likely than no, and the threshold got every one of them right. It also got right all 12 cases where the next move flips as the voters' noise changes.
- **With the next move known, the sign of tightness follows from the rule.** At all 360 settings the sign was correct: 192 negative, 168 positive. If every voter pushes towards yes, tightness is negative exactly when the hub's next move is yes. If every voter pushes towards no, it is negative exactly when the next move is no. If some voters push each way, it is always negative. In 9 of the 72 rule-and-noise combinations the sign changed as the voters' noise changed, and we predicted each change.
- **The weakest cut was also right** at all 192 negative settings, and the past-side measure was never negative.
- **The software's own answer did not always match the true weakest cut.** It did at all 168 positive settings and 57 of the 192 negative ones; at the other 135 it reported a higher value. We report this but did not study why.

## Why it matters

The sign of tightness for a hub with a few voters now comes from the decision rule and the noise levels, without running the software. We tested three and four voters, one starting state and equally reliable voters. Only three monotone rules were available in this size, so the next test needs five voters.

Numbers, controls and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/predict_sigma/FINDINGS.md).
