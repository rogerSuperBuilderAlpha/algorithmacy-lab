# A private listener on every platform: we guessed 2.0 and got 3.0

*Adding one or two private listeners cut the group's score to 2.0. We guessed a third would change nothing. It didn't cut it any further, but it didn't leave it alone either.*

## The question

Three platforms that all watch each other and one shared member score 12.0 as a whole. When one platform gets a
private listener, a member that only that platform talks to, the whole group drops to 2.0. A second private
listener left it at 2.0 ([post](2026-11-28-an-extra-listener.md)). The obvious next step is to give every
platform one, three listeners in all. We guessed 2.0 again.

## What we ran

The three-platform group, the shared member and three private listeners, seven members in all. Three rule pairs:
"everyone must say yes", "anyone can say yes", and "anyone can say yes" with a parity rule at the shared member.
The score is integrated information Φ (IIT 4.0, computed exactly with PyPhi): how far a group fails to split into
independent parts. It is not a claim that anything is alive or aware. The predictions were written down before
the run, and the control (no listeners, reproducing the earlier 12.0, 12.0 and 1.0) passed.

## What we found

Five of six predictions held. The one that failed was the main one.

- With a private listener on every platform, the whole group scores **3.0**, not the 2.0 we predicted. That is
  true for both "everyone must say yes" and "anyone can say yes".
- The three platforms and the shared member, taken alone, still score 12.0 and are still the strongest part.
- With the parity rule, the whole group scores 4.0, as predicted. The strongest part is the three platforms, at 6.0.
- In none of the three setups is the full group among the strongest parts.

| private listeners | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| matching rules | 12.0 | 2.0 | 2.0 | **3.0** |
| parity rule at the shared member | 1.0 | 2.0 | 3.0 | 4.0 |

## What it means

The parity rule climbs by 1.0 for every listener, as we guessed. The matching rules don't follow any such
simple climb: 12.0, 2.0, 2.0, 3.0. We noticed afterward that the "stays at 2.0 whatever happens" idea from the
last post is simply wrong at three listeners. With only one value per listener count and one group size, we
don't have a formula and won't pretend to. We also haven't tested listeners with rules of their own, or the
mixed-rule pairs.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/triangle_m3/`](../../org_frontier/studies/triangle_m3/), with the predictions in
`hypotheses.md` and every number in `results/results.json`.
