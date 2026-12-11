# Yes and no swap cleanly

*Everything we found for "act if anyone says yes" also holds for "act only if everyone says yes",
with yes and no swapped. We predicted this and checked it.*

## The question

"Act if anyone says yes" and "act only if everyone says yes" are mirror images. Swap every yes for a
no and one rule becomes the other. If our score treats yes and no evenly, the quiet moment of the
first rule should score exactly like the all-yes moment of the second. That should hold even for
the sudden flip to a negative score we have been studying.

## What we found

**All three predictions held.**

- In twelve cases, two to four people at four noise levels, the two rules gave the same score to
  six decimal places. That includes the negative ones: −0.181 for three people at 36% in both.
- The "all yes" rule's choice of next moment flips at exactly the noise levels our formula gave
  for the "anyone" rule.
- For three people, the best score over all moments matched at all seven noise levels.

## Why it matters

The score treats yes and no evenly here. So the tie rule, the flip and the flip formula from our
last few posts apply to both kinds of rule. That halves the work.

## Limits

Two rules, groups of two to four, a few noise levels. We checked the symmetry; we did not prove it.

*Study: [`org_frontier/studies/and_mirror_flip/`](../../org_frontier/studies/and_mirror_flip/). Numbers come from `results/run_output.txt` there.*
