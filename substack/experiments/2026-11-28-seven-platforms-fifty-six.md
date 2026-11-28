# Seven platforms: all four predictions held, 56 for matching rules and a halved score for the mismatched pair

*We predicted the score of a seven-platform fully connected group before computing it. All four predictions were right.*

## The question

In a group where every platform watches every other platform and one shared party, the score has come out as
k × (k + 1) for two through six platforms: 6, 12, 20, 30, 42. For a group where the platforms and the shared party use
different rules, the score is tiny and has roughly halved with each added platform. We guessed that seven platforms
would score exactly 56 for the matching rules and about 0.0113 for the mismatched pair.

## What we ran

Seven platforms plus the shared party make eight members, the biggest group we have computed exactly. The score is
integrated information Φ (IIT 4.0, computed exactly with PyPhi): how far the whole group fails to split into
independent parts. It is not a claim that anything is alive or aware. At this size we could afford only one check per
group, the score for the whole group in the single situation that had been positive at every smaller size. So this says
nothing about other situations or about smaller sub-groups. The predictions were written down before the run, and the
control (three platforms, which must give 12) passed.

## What we found

All four predictions held.

| rules | the whole group's score |
|---|---:|
| matching, everyone saying yes | 56.0 |
| matching, everyone saying no | 56.0 |
| mismatched, everyone saying yes | 0.011315 |

The mismatched score is 0.49803 of the six-platform value, 0.00197 below exactly one half. The same gap at four, five
and six platforms was 0.0167, 0.0081 and 0.0040, so it has about halved each time.

## What it means

The k × (k + 1) rule has now been right three times in advance, which makes it much harder to call a coincidence, though
we have not derived it. Added after the fact: the gap below one half halving each time is a pattern in four numbers,
nothing more. One note on the record: the first copy of our script was deleted by accident while it was running. The run finished and its
numbers were saved, we rewrote the script with the same logic, and we have now recomputed all three big numbers with the rewritten
script, which took about 35 minutes. The results came out identical to the digit.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/triangle_k7/`](../../org_frontier/studies/triangle_k7/), with the predictions in `hypotheses.md`
and every number in `results/results.json`. The quick check there only runs the three-platform control; the full run takes about half an hour.
