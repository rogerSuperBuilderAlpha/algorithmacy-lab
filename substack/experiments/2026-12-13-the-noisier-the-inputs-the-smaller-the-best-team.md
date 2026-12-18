# The noisier the inputs, the smaller the best team

*We scored coordinators that act when anyone says yes, with two to five members, at four noise
levels. The team size with the most integration was always 1 divided by the noise, rounded down.*

## The question

A coordinator acts if any member says yes, and it misreads each member some fraction of the time.
Earlier runs found that teams of n and n + 1 tie exactly when the misreading rate is 1/(n + 1). If
that holds for every pair, the best team size at a given noise level should be 1 divided by the
noise, rounded down. We tested that directly.

## What we found

**All three predictions held.**

| misreading | 2 members | 3 | 4 | 5 | best |
|---:|---:|---:|---:|---:|---:|
| 18% | 0.959778 | 1.180527 | 1.290710 | **1.322977** | 5 |
| 23% | 0.738671 | 0.853165 | **0.875916** | 0.843069 | 4 |
| 29% | 0.510039 | **0.543192** | 0.514222 | 0.456372 | 3 |
| 40% | **0.189385** | 0.023283 | 0.009264 | 0.003698 | 2 |

- The best size was 5, 4, 3 and 2, exactly 1 ÷ noise rounded down each time.
- Each row has one peak. Integration rises with team size up to the best size and falls after it.
- The best score drops as noise rises, from 1.322977 at 18% to 0.189385 at 40%.
- At 40% misreading, teams of three or more fall apart. Their score drops below 0.03, while the pair
  keeps 0.189385.

## Why it matters

There is no single best team size for a coordinator. It depends on how reliably the coordinator reads
its members. Cleaner reading supports larger teams. Noisier reading favors smaller ones.

## Limits

Two to five members, four noise levels, "anyone says yes" rules only. At 18% the winner is the
largest team we scored; six members was too slow to run here.

*Study: [`org_frontier/studies/or_best_group_size/`](../../org_frontier/studies/or_best_group_size/). Numbers come from `results/run_output.txt` there.*
