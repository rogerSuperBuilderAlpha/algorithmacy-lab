# One kind of reader decides everything: any "only if the memory is on" person zeroes the group

*We gave the three people different ways of reading the coordinator's memory and tried every mix. Across 40 cases there were only five different whole-group scores, and which one you got depended on one thing: whether anyone read the memory with an "and".*

## The question

The last two posts tried one kind of reading at a time ([one reader is enough](2026-11-28-one-reader-is-enough.md), [a gate on the memory](2026-11-28-a-gate-on-the-memory.md)). A person can ignore the memory and just copy the coordinator. They can say yes if the coordinator said yes *or* the memory is on. Or they can say yes only if the coordinator said yes *and* the memory is on. The open question was what happens when the three people do different things.

We measured integrated information Φ (IIT 4.0, computed exactly with PyPhi), which says how far a setup fails to split into independent parts. It is not a claim that anything is alive or aware.

## What we ran

A coordinator, three people and the memory. Each person is one of the three types, and we tried all ten mixes. Two rule pairs for the coordinator, with and without 10% misreading: forty cases. Predictions with numbers were written down first.

## What we found

| the people | no misreading | 10% misreading, rule pair (3,1) | 10% misreading, rule pair (2,1) |
|---|---:|---:|---:|
| all copy | 0 | 0.000826 | 0.022626 |
| copies and "or" readers, no "and" reader | 0 | 0.005782 | 0.022785 |
| at least one "and" reader | 0 | 0 | 0 |

Numbers are the whole group's Φ. Four of five predictions held and one was refuted.

**What held.** Every mix with an "and" reader has a whole-group Φ of exactly 0, in all 24 cases. Every mix with only copies and "or" readers matches the all-"or" values to six decimals. There are exactly five distinct values in all forty cases.

**Refuted.** We predicted the memory would stand alone as the strongest group in at most four of the 24 cases with an "and" reader. It does in 13.

**Seen afterward.** Twelve of those 13 are the three mixes that contain both an "and" reader and an "or" reader; the thirteenth is the all-"and" mix with the first rule pair and 10% misreading. So one "and" and one "or" together seem to leave the memory as the strongest group by itself. That is ten mixes in one family of models, not a tested rule. Many single states give negative values in PyPhi; we take the highest across states and have not looked into why they appear.

## What it means

In these small models the whole group's score did not depend on how many people read the memory or on how the readings were mixed, only on whether any reading was of the "and" kind. This is about these models, not about real organisations.

## Limits

One kind of memory, two rule pairs, two misreading levels, three people, and we assumed the people are interchangeable, so each mix was run in one order.

## The code

- Study: [org_frontier/studies/reader_mixes/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/reader_mixes)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/reader_mixes/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/reader_mixes/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/reader_mixes/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
