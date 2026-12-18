# Six beats five when the inputs are clean enough, and needing two votes ruins it

*Lab experiment, December 13, 2026. Study: [`org_frontier/studies/or_best_group_size_n6/`](../../org_frontier/studies/or_best_group_size_n6/).*

Earlier today we found a simple rule for one kind of team. A coordinator watches a group of people
and acts as soon as any one of them signals. Each signal is misread with some chance, which we call
the noise level. We measured how tightly the whole setup hangs together (its integration score, Φ)
and found that the best team size is the whole number part of 1 divided by the noise level. At 18%
noise that is 5 people; at 23% it is 4; at 29% it is 3; at 40% it is 2.

That test had a gap: at 18% noise the rule picked 5, and 5 was the largest team we had tried. So the
rule could not lose. This time we added teams of 6, and we asked a second question: does the rule
still hold if the coordinator waits for **two** signals instead of one?

We wrote down what we expected before running anything.

## Teams of six

| team size | 18% noise | 15% noise |
|---|---|---|
| 2 | 0.959778 | 1.106198 |
| 3 | 1.180527 | 1.410402 |
| 4 | 1.290710 | 1.598456 |
| 5 | **1.322977** | 1.698359 |
| 6 | 1.301810 | **1.732326** |

At 18% noise the rule says 5, and 5 beats 6 (by 0.021168). At 15% noise the rule says 6, and 6
beats 5 (by 0.033967), with the score rising at every step from 2 to 6. All three predictions held.
The rule now works on both sides of the five-or-six line.

## Waiting for two signals

| team size | 18% | 23% | 29% | 40% |
|---|---|---|---|---|
| 2 | **0.959778** | **0.738671** | **0.510039** | **0.189385** |
| 3 | 0.035962 | 0.036551 | 0.033017 | 0.017987 |
| 4 | 0.036053 | 0.034397 | 0.028590 | 0.013068 |
| 5 | 0.033350 | 0.029852 | 0.022829 | 0.008768 |

We expected a coordinator who needs two signals to handle bigger teams, since one misread alone
cannot set it off. That was wrong. The best size is 2 at every noise level, and once the team has 3
or more people the score drops to between 0.0088 and 0.037. At 18% to 29% noise that is 16 to 40
times lower than a one-signal team of the same size. (At 40% noise, one-signal teams of 3 or more
have already fallen apart too.)

The two-person case is not really new. Needing both of two people is the mirror image of needing
either of two, and the scores match the one-signal team of two exactly. As soon as "two signals" no
longer means "everyone", the team barely hangs together at all.

## What we take from it

The best-size rule is real, and it extends to six people. It is a rule about coordinators that act on
any one signal, not a general rule about team size. Two of our six predictions failed, and the
failures are the more surprising result: asking for a second confirmation did not make larger teams
work better; it made every team larger than two fall apart.

*Method note: exact scores from the IIT 4.0 PyPhi library (pinned version `b78d0e342`), maximized
over every state the system can reach. Full numbers, controls and an environment note are in the
study's `FINDINGS.md`.*
