# In a vote, the weak link is one voter

*Our one-line formula for "anyone says yes" groups does not work for majority votes. We predicted
that, and we found out why: in a vote, the weakest link is a single voter.*

## The question

For a coordinator who acts if anyone says yes, our score reduces to a short formula. Part of that
formula describes what the group is most strongly set up to do next. The rest describes what is
lost when the coordinator stops listening to everyone at once.

We tried both parts on coordinators who act only when at least two of three, two of four, or three
of four people say yes.

## What we found

**All three predictions held.**

- The "set up to do next" part matched the formula exactly, to nine decimal places, in all six
  cases.
- The score itself was far below the formula: between 0.3% and 4.9% of it.
- The weakest link was never "the coordinator stops listening to everyone". It was always "the
  coordinator stops listening to one person".

That makes sense. When anyone's yes is enough, every person matters as much as the whole group, so
all ways of cutting the group cost the same. In a vote, one person rarely decides the outcome.
Cutting off one voter costs little, and the score uses the cheapest cut.

## Why it matters

Majority votes score much lower than "anyone says yes" groups. Our reading is that this is because
no single voter is essential, and the score is set by the cheapest cut.

## Limits

Three kinds of vote, two noise levels, the quiet moment only. We have no formula for the vote score
itself yet.

*Study: [`org_frontier/studies/majority_closed_form/`](../../org_frontier/studies/majority_closed_form/). Numbers come from `results/run_output.txt` there.*
