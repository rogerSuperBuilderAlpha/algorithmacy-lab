# pair_error_jump — findings

**Verdict: three hypotheses held and one was refuted. A post hoc check found that the jump is a
tie-break.** At ρ = 0, PyPhi reports the 4-part partition {S}{P1}{P2}{P3} as the minimum-information
partition (MIP), and its φ_s is three times the value of cutting off a single party. As soon as
ρ > 0, the cut {S,P1,P2} | {P3} is reported instead, and φ_s drops to about a third. The post hoc
check shows the two partitions have practically the same *normalized* φ at ρ = 0. So the drop in
whole Φ from 1.854569 to 0.618 (at η = 0.1) follows from how a tie in normalized φ is broken, not
from a large change in the system.

Hypotheses committed alone in `71fbd9b0`, then `run.py` in `2ae5f906`, before any Φ. C1 passed:
the max φ_s reproduces #1364's values. Full output: `results/run_output.txt`. Post hoc:
`posthoc.py` and `results/posthoc_output.txt`.

## Results (OR hub; max-φ_s state, which is 0000 in every case)

| η | ρ | φ_s | side | reported cut |
|---|---|---:|---|---|
| 0.1 | 0 | 1.854569 | cause = effect | 4 parts {S,P1,P2,P3} |
| 0.1 | 0.001 | 0.618258 | cause = effect | {S,P1,P2} \| {P3} |
| 0.1 | 0.25 | 0.635362 | cause = effect | {S,P1,P2} \| {P3} |
| 0.2 | 0 | 1.041518 | cause = effect | 4 parts {S,P1,P2,P3} |
| 0.2 | 0.001 | 0.347260 | cause = effect | {S,P1,P2} \| {P3} |
| 0.2 | 0.25 | 0.368871 | cause = effect | {S,P1,P2} \| {P3} |

In the other three reachable states, the cut is {P1} | rest in every case and φ_s is small
(0.000361 to 0.017418).

| hypothesis | result |
|---|---|
| H1 the reported cut changes at the jump | SUPPORTED |
| H2 the new cut isolates P3 | SUPPORTED |
| H3 tied MIPs at ρ = 0, fewer at ρ = 0.001 | **REFUTED** (`ties` is 1 in the max state at every ρ) |
| H4 same side sets the value | SUPPORTED (cause and effect are equal in every max state) |

My prediction (H1, H2) held. H3 was a guess, and it failed: `sia.ties` reports no extra tied MIPs at
ρ = 0.

## Post hoc: the tie is in normalized φ (not pre-registered)

| η | ρ | φ_s | normalized φ_s |
|---|---|---:|---:|
| 0.1 | 0 | 1.854569 | 0.206063 |
| 0.1 | 0.001 | 0.618258 | 0.206086 |
| 0.2 | 0 | 1.041518 | 0.115724 |
| 0.2 | 0.001 | 0.347260 | 0.115753 |

φ_s at ρ = 0 is 2.999667 times (η = 0.1) and 2.999250 times (η = 0.2) its value at ρ = 0.001. The
normalized values differ only in the fifth decimal. PyPhi picks the MIP by *normalized* φ and then
reports the *unnormalized* φ of that partition.

At ρ = 0, the 4-part partition and the single-party cuts appear to tie in normalized φ. The
4-part partition has φ_s 1.854569 = 3 × 0.618190, and 0.618190 is the single-party cut value that
appears on the other side of the other states at ρ = 0. PyPhi reports the 4-part partition, which
carries three times the unnormalized value. Any asymmetry makes the single cut {P3} strictly
cheaper, and then that is reported.

`sia.ties` did not flag the tie. This may be because the two values differ by float round-off, or
because the tie is only near-exact. Either way, the reported whole Φ of a perfectly symmetric hub
depends on a tie-break.

**Prior work on main (found after this study ran).** `cut_ties` on main had already shown
that PyPhi breaks ties in normalized φ by reporting the largest raw φ among the tied partitions.
For complete OR/OR systems, every partition ties there. That study was not checked before this one
was pre-registered, because contrib is far behind main. What is new here is only the link: the
#1364 jump is that known tie-break, switched off by the smallest asymmetry.

## Why it matters for earlier results

Symmetric OR/AND hubs with independent noise are the baseline in several studies:
- `quorum_noise_sweep`
- #1361
- #1364
- #1366, where OR/AND at k = 0 report a full-group core

Their reported whole Φ may be the 4-part tie pick: three times what the cheapest single cut would
give. This study does not re-check those studies. It shows the mechanism for one hub at two noise
levels.

## Limits

One hub (OR, three parties), two noise levels. The tie in normalized φ is inferred from values
printed to six decimals, not from PyPhi's internal comparison.

## Reproduce

```
python -m org_frontier.studies.pair_error_jump.run --write   # ~6 s
python -m org_frontier.studies.pair_error_jump.posthoc       # ~2 s
```
