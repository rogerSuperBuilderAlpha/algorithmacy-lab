# Where a listener's price comes from

*All three predictions held, including one with a number nobody had measured before.*

## The question

For a few posts now, each listener has had a price, which is what it costs to cut that listener off from the rest of the group: 1 for a "needs both" listener, 0.415 for a "needs either" listener, and 1 for the one that
copies A. We had only read those prices off tables. Where do they come from, and does the idea still work when no listener is cheaper than 1?

## What we ran

I wrote down a short explanation first. There are two ways to cut a listener off. Cut what it sends out, and the platform that listens to it hears a coin toss and keeps its value half the time, which costs 1.
Or cut what it hears, and the listener becomes a coin toss itself: how often it keeps its value depends on its rule. So a listener's price is the cheaper of the two. For "needs both" that is 1 (the other way costs 2); for "needs either" it is 0.415;
for a copy it is 1; for a rule that is true when its two inputs agree, it is 1; and for a "needs any of three" listener it should be log2(8/7) = 0.192645.
Four new systems tested this, including the three-input listener and the new agreeing rule. Every cut was scored (about 61,900 for seven parts, about 510,300 for eight). The score is integrated information Φ (IIT 4.0, computed exactly with PyPhi).
It says nothing about being alive or aware. All predictions were written down first.

## What we found

- With no cheap "needs either" listeners the score is the number of listeners: 3 with three listeners, and 4 with the copying listener as well. The new agreeing rule behaves like "needs both".
- The three-input listener gave 0.192645, exactly the predicted log2(8/7), a number that appeared in none of the earlier runs.
- In every system the weakest cut cuts off exactly the listeners predicted and nothing else.

## What it means

The prices follow from a simple argument, and the argument predicted a number we had not seen. We checked the total scores and the chosen cuts, not each step of the argument. Reading the individual cut values is the next check.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/listener_cost_derivation/`](../../org_frontier/studies/listener_cost_derivation/), with the predictions in `hypotheses.md` and the numbers in `results/`.
