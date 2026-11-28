# The tight three-way core scores 6.0 on its own, and adding members lowers the whole

*Two platforms that watch each other, plus the party they share, score 6.0. We removed the other members to find out why. All five predictions held.*

## The question

[Last time](2026-11-28-platforms-reading-each-other.md) we let two platforms watch each other. The whole group
of five stayed at 2.0, but a three-member piece, the two platforms and their shared party, scored 6.0. We
could not say why. This time we took the other two members away, one at a time and then both.

We measure how far a setup fails to split into independent parts with integrated information Φ (IIT 4.0,
computed exactly with PyPhi). It is not a claim that anything is alive or aware.

## What we ran

Four versions of each of six rule setups: the full five, five minus one exclusive party (two ways), and the
bare three. Platforms follow "needs all" or "needs any"; the shared party follows all, any, or XOR (it says
yes when the two platforms disagree). We wrote five predictions down first.

## What we found

Φ of the whole group, with the strongest piece's score in brackets where it differs:

| platform rule, shared rule | bare three | one exclusive party added | all five |
|---|---:|---:|---:|
| all, all | **6.0** | 2.0 (piece: 6.0) | 2.0 (piece: 6.0) |
| any, any | **6.0** | 2.0 (piece: 6.0) | 2.0 (piece: 6.0) |
| all, any | 0.830075 | 0.415037 | 0.415037 |
| any, all | 0.830075 | 0.415037 | 0.415037 |
| all, xor | 0.830075 | 0 | 0 |
| any, xor | 1.0 | 2.0 | 3.0 |

- All five predictions held, including the one that removing either exclusive party gives the same numbers.
- The 6.0 belongs to the three-member core by itself. It is not produced by the exclusive parties.
- In the matching setups, each exclusive party you attach pulls the whole group's score down from 6.0 to 2.0,
  while the core underneath keeps scoring 6.0.

## After the fact

These are things we noticed in the table, not predictions. For "any, xor" the whole grows as members are
added: 1.0, then 2.0, then 3.0. For the mismatched setups the bare core scores 0.830075, exactly twice the
0.415037 of the five-member version. Both observations rest on a handful of numbers, so we treat them as
leads, not rules.

## What it means

Measuring only the whole group can hide where the binding sits. Here the strongest binding is a tight three-way
loop, and adding members around it makes the whole group look less bound even though the loop is unchanged.
The open question is why attaching a party that merely copies a platform lowers the whole from 6.0 to 2.0.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/mutual_core/`](../../org_frontier/studies/mutual_core/), with the predictions in
`hypotheses.md` and every number in `results/results.json`.
