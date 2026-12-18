# An app that checks for disagreement shrugs off one careless user

*Last week we found that a three-way setup holds together best when both people make mistakes at the
same rate. That was for an app that says yes only when both people say yes. We ran the same test on
three other apps. Two of them behave the same way. The third, an app that flags when the two people
disagree, does not.*

## The question

Two people work through an app and both follow what the app says. Each person gets it wrong some share
of the time: 0%, 5%, 10%, 15%, 20%, 30%, 40% or 50%. That is 64 pairings per app. We tried four apps:

- **both**: yes only if both people say yes (last week's setup);
- **either**: yes if either person says yes;
- **disagree**: yes if the two people say different things;
- **majority**: yes if most of the two people and the app's own last answer say yes.

We predicted that "either" would score exactly like "both", that a person who is wrong half the time
would break every app, that "disagree" and "majority" would both peak where the two people are
equally error-prone, and that "disagree" would score zero with no mistakes at all.

## What we found

**Four predictions held and two failed.**

"Both", "either" and "majority" gave the same score in every one of the 64 pairings. With no
mistakes they score 2.0. With one person wrong 5% of the time they score 0.88, and with both people
wrong 5% of the time they score 1.67. The best score in every row is where the two people are
equally error-prone.

"Disagree" works differently. With no mistakes it already scores 0.5, so our "zero" prediction was
wrong. With one careful person, the other person can be wrong up to 20% of the time and the score
stays at 0.5. Matching mistakes does not help: both wrong 5% of the time gives 0.499, slightly below
0.5. The pull toward matching only shows up once both are wrong 30% or 40% of the time.

"Disagree" also holds the three together more often than the others. Wherever its score is above
zero (49 of 64 pairings), the tightest unit is all three. For "both" that is true in only 6
pairings.

A person who is wrong half the time breaks all four apps.

## Why it matters

Whether it pays to match people by reliability depends on what the app does with their input. If
the app combines what people say ("both", "either", "majority"), mismatched reliability splits the
group. If the app only checks whether they disagree, one careless person costs almost nothing,
though the group never holds together as strongly as it can under "both".

## Limits

Three-way setups only, one kind of mistake, and only the people make mistakes (the app does not).

*Study: [`org_frontier/studies/asymmetric_noise_gates/`](../../org_frontier/studies/asymmetric_noise_gates/). Numbers come from `results/run_output.txt` and `results/results.json` there.*
