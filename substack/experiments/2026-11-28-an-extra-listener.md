# An outside listener cuts three platforms down to two

*Two platforms that listen to each other lost two thirds of their score when one of them got a listener of its own. Does the same happen with three?*

## The question

Earlier we found that two platforms watching each other and one shared member score 6.0 as a whole. If one
platform also gets a private listener, a member that only that platform talks to, the whole group drops to 2.0,
even though the original core is still scoring 6.0 inside it
([post](2026-11-28-the-core-by-itself.md)). With three platforms the group scores 12.0
([post](2026-11-28-three-platforms-all-listening.md)). We guessed that a private listener would pull that down
to 2.0 as well, and that adding a second one would change nothing.

## What we ran

The three-platform group plus one private listener (five members) and plus two (six members), each platform
also watching its own listener. Three rule pairs: "everyone must say yes", "anyone can say yes", and a
mixed "anyone can say yes with a parity rule at the shared member". Nine setups with the bare group as the
baseline. The score is integrated information Φ (IIT 4.0, computed exactly with PyPhi): how far a group fails to
split into independent parts. It is not a claim that anything is alive or aware. The predictions were written
down before the run, and the baseline matched the earlier three-platform numbers exactly.

## What we found

All five predictions held.

- With one private listener, the whole group scores exactly **2.0**, down from 12.0. The three platforms and the
  shared member, taken alone, still score 12.0, and they are now the strongest part, not the whole.
- With two private listeners, still **2.0**.
- "Anyone can say yes" behaves exactly like "everyone must say yes".
- With the parity rule, the whole group scores 1.0, 2.0 and 3.0 with none, one and two private listeners.

| private listeners | 0 | 1 | 2 |
|---|---:|---:|---:|
| matching rules | 12.0 | 2.0 | 2.0 |
| parity rule at the shared member | 1.0 | 2.0 | 3.0 |

## What it means

The two-platform result carried over to three platforms with the same numbers: 2.0 after the first private
listener, and the same 1.0, 2.0, 3.0 climb for the parity rule. Added after the fact: the 2.0 doesn't seem to
depend on how many platforms are in the core. We tested only three rule pairs and one core size, so we won't call
it a law. We didn't test a private listener on every platform, or listeners with rules of their own.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/triangle_exclusive/`](../../org_frontier/studies/triangle_exclusive/), with the predictions
in `hypotheses.md` and every number in `results/results.json`.
