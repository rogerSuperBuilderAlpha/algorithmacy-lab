# Two platforms, one shared party: the group binds only when the shared party plays by the platforms' rule

*We put two competing platforms in one model, with one person using both. The whole group held together in
3 of 10 setups, and two of our six predictions were wrong.*

## The question

Earlier posts looked at one platform and the people around it. Real people often use two platforms at once.
So here are two platforms, P1 and P2. A1 uses only P1, A3 uses only P2, and A2 uses both: both platforms
read A2 and both answer A2. A2 has to decide what to do when the two platforms say different things.

We measure how far a setup fails to split into independent parts with integrated information Φ (IIT 4.0,
computed exactly with PyPhi). It is not a claim that anything is alive or aware.

## What we ran

Ten setups. Each platform acts when both of its people say yes ("AND") or when either does ("OR"). The shared
person follows one of five rules: yes only if both platforms say yes, yes if either does, yes if exactly one
does, copy only P1, or ignore both and keep their own last answer. We wrote six predictions down before
running anything.

## What we found

Φ of the whole five-member group:

| platforms act on | shared person: both | either | exactly one | P1 only | keep own |
|---|---:|---:|---:|---:|---:|
| both say yes (AND) | **2.0** | 0 | 0 | 0 | 0 |
| either says yes (OR) | 0 | **2.0** | **1.0** | 0 | 0 |

- The whole group binds when the shared person uses the same rule as the platforms. Both predictions about
  that held.
- If the shared person ignores a platform, or keeps their own answer, the whole group never binds. The
  strongest units are then a platform with its own people, at 2.0. In the "keep own" setups, the shared
  person is in none of the strongest units.
- When the rules don't match, the shared person binds with each platform separately, never with both.
- Two predictions failed. For "copy P1 only", the set of strongest units has four members, not the two we
  listed. And "exactly one" does not act the same way for both platform types: 1.0 under OR, 0 under AND.

## What it means

In this small model, using two platforms does not tie them into one unit by itself. It does so when the
shared person's rule matches theirs. That fits what we saw earlier with go-betweens, where the rule had to
match, but here it is ten setups and we have not shown why. The OR versus AND difference for "exactly one"
is something we found after the fact and cannot yet explain.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/multihoming_platforms/`](../../org_frontier/studies/multihoming_platforms/), with the
predictions in `hypotheses.md` and every number in `results/results.json`.
