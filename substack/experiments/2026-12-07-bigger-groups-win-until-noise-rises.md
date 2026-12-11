# Bigger groups score higher, until the noise rises

*For "yes if anyone says yes" groups, adding a member raised the score at low noise. We checked
where that stops. Four and five people tie at a 1-in-5 chance of mishearing, and five fall behind
above it. Three and four tie at 1 in 4.*

## The question

A coordinator acts if anyone in the group says yes, and sometimes mishears each person. Earlier
today, at a 10% chance of mishearing, bigger groups scored higher: 1.85 for three, 2.23 for four,
2.50 for five. At 20%, four and five both scored 1.11. We wanted to know if that was a crossing
point.

We predicted that:

- at 15% noise, five people score higher than four;
- at 25%, five score lower than four;
- four always score higher than three.

## What we found

**The first two held. The third failed in substance.**

At 15% noise, the scores were 1.41, 1.60 and 1.70 for three, four and five people. At 25%, they
were 0.740, 0.740 and 0.694. Five people fell behind four, as predicted. But three and four tied
exactly. The difference was in the 16th decimal place, which is rounding noise. Our check counted
that as "four wins", but it is a tie, and we count the prediction as failed.

The two ties fall at neat numbers: four and five tie at 1 in 5, and three and four tie at 1 in 4.
That suggests a rule, which we test next.

## Why it matters

A bigger group is not always more tightly connected. Past a certain noise level, adding a member
lowers the score, and the switch points look regular.

## Limits

Three group sizes and three noise levels.

*Study: [`org_frontier/studies/or_size_crossing/`](../../org_frontier/studies/or_size_crossing/). Numbers come from `results/run_output.txt` and `results/results.json` there.*
