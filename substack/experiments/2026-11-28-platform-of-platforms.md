# A platform of platforms turned out to be the same model as last post's shared-party market

*We tested a root platform that talks to the leaf parties only through two middle platforms. All five
predictions held, and then we noticed that three of them could not have failed.*

## The question

The [last post](2026-11-28-one-shared-party.md) put two platforms around one shared party. It found that the
whole group binds only when the shared party plays by the platforms' rule (everyone "needs all" or everyone
"needs any"). Here we ask the same question about a hierarchy: a root platform R that never talks to leaf
parties L1 and L2 directly. It talks to two middle platforms M1 and M2, and each of those talks to its own
leaf.

We measure how far a setup fails to split into independent parts with integrated information Φ (IIT 4.0,
computed exactly with PyPhi). It is not a claim that anything is alive or aware.

## What we ran

Eight setups: root and middle platforms each follow "all yes" or "any yes", and the leaves either copy their
middle platform or ignore it and keep their own answer. We also compared against a flat setup, one platform
and four parties. Five predictions were written down first.

## What we found

Φ of the whole five-member tree:

| root rule, middle rule | leaves copy their platform | leaves keep their own answer |
|---|---:|---:|
| all, all | **2.0** | 0 |
| any, any | **2.0** | 0 |
| all, any | 0 | 0 |
| any, all | 0 | 0 |

- The tree holds together as a whole only when the root and the middle platforms use the same rule.
- When the leaves ignore their platform, nothing binds as a whole, and no leaf belongs to any strongest unit.
  The strongest unit is the root with its two middle platforms (2.0).
- The same four parties on a flat platform hold together at 4.0. On this tree the whole is 2.0.

## The catch

When we looked at why the answers matched last post's so neatly, we found that this tree, with leaves that
copy, is the same wiring diagram as last post's market with the labels changed: the root is the shared party,
the middle platforms are the two platforms, and the leaves are the two exclusive parties. We checked all four
rule pairs and every number is identical, down to the count of states and tied units. So the three
predictions about matching rules were never independent tests. They repeat last post's result under new names.
We found this after scoring the predictions, so it is labeled that way in the repo. What is new is the
"leaves keep" half and the flat comparison, one tree against one flat setup.

## What it means

Whether you call it a shared-party market or a platform of platforms, the structure and the result are the
same. A matching rule lets the whole group bind. A mismatch, or a leaf that doesn't listen back, doesn't. A
graph with a different shape, which we have not tested yet, is the next check.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/platform_tree/`](../../org_frontier/studies/platform_tree/), with the predictions in
`hypotheses.md` and every number in `results/results.json`.
