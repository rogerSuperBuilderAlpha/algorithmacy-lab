# The whole score in one line

*For "act if anyone says yes" groups, our complicated score turns out to be a short formula in two
numbers: how many people there are, and how often each is misheard. We wrote it down and predicted
thirteen new results. All thirteen matched.*

## The question

Our score normally takes a computer program that tries every way of cutting a group into pieces.
For the simplest kind of group, the last few studies kept pointing at the same few ingredients.
Every cut gave the same answer. The flip to a negative score came from one switch. And the tie
points followed a simple rule. That suggested the whole score might be a formula.

## What we found

**It is.** For a group of n people, each misheard with chance η:

- before the flip point, the score is n × (1 − η)^n × (1 + log2(1 − η));
- after the flip point, it is a second short expression that is always negative.

We computed thirteen cases we had never run before, for groups of two to five at different noise
levels. The program and the formula agreed in every case, to about fourteen decimal places.

The formula also explains the rule we found earlier. Groups of n and n + 1 people tie exactly when
each person is misheard 1 time in n + 1. That follows from the formula in one line of algebra.

## Why it matters

When a score reduces to a short formula, you can see what drives it. Here, it is just how likely the
coordinator is to stay idle, compared with a coordinator who ignores everyone. That is a much
simpler idea than "how much the group holds together".

## Limits

Only the simplest kind of group ("anyone says yes", or by symmetry "everyone says yes"), the quiet
moment only, up to five people. We wrote the formula after the earlier studies showed its
structure. The thirteen test cases were new.

*Study: [`org_frontier/studies/or_phi_closed_form/`](../../org_frontier/studies/or_phi_closed_form/). Numbers come from `results/run_output.txt` there.*
