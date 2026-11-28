# Two platforms that read each other: two of our four predictions were wrong

*We let two platforms watch each other as well as their parties. The whole group's score barely moved. A
smaller piece, the two platforms plus their shared party, jumped to the highest score we have measured in this
series.*

## The question

Earlier this week we put [two platforms around one shared party](2026-11-28-one-shared-party.md). The whole
group bound together only when the shared party played by the platforms' rule. The follow-up
[platform of platforms](2026-11-28-platform-of-platforms.md) turned out to be the same wiring diagram under new
names, so it taught us nothing new about shape. Here we change the shape: each platform now also reads the
other platform.

We measure how far a setup fails to split into independent parts with integrated information Φ (IIT 4.0,
computed exactly with PyPhi). It is not a claim that anything is alive or aware.

## What we ran

Five members: two platforms, a shared party, and one exclusive party per platform. Platforms follow "needs
all" (AND) or "needs any" (OR). The shared party follows AND, OR or XOR (a "do they differ" rule). That is six
setups. For each, we compared the same setup with and without the platform-to-platform reads. We wrote four
predictions down first.

## What we found

| platform rule, shared-party rule | whole Φ without reads | whole Φ with reads | strongest piece, with reads |
|---|---:|---:|---|
| all, all | 2.0 | 2.0 | **6.0** (both platforms + shared party) |
| any, any | 2.0 | 2.0 | **6.0** (same piece) |
| all, any | 0 | 0.415037 | 2.0 |
| any, all | 0 | 0.415037 | 2.0 |
| all, xor | 0 | 0 | 2.0 |
| any, xor | 1.0 | **3.0** | 3.0 (the whole group) |

- Prediction 2 held: "all, all" and "any, any" gave identical results.
- Prediction 4 held: XOR still behaves differently for the two platform rules (3.0 versus 0).
- **Prediction 1 was refuted.** We expected reads between platforms to lift the matching setups above 2.0 and
  to make the whole group the strongest unit. The whole stayed at exactly 2.0, and the strongest unit was the
  three-member core at 6.0, not the whole group.
- **Prediction 3 was refuted.** We expected mismatched rules to still give zero. Both give 0.415037, so
  mutual reads do bind a mismatched pair a little.

## After the fact

We noticed, after scoring, that the two platforms plus the shared party form a core of 6.0 in the matching
setups, while the exclusive parties belong to no strongest unit. In the mismatched setups the shared party
belongs to no strongest unit at all. These are observations, not predictions, and are labeled that way in the
repo.

## What it means

Letting platforms watch each other does not make the whole group more bound. It concentrates the binding into
a tighter core. The whole stays at 2.0 while a three-member piece reaches 6.0. A whole-group number alone
would have hidden this, which is a reason to keep reporting the strongest piece too. We do not yet know why
that core scores 6.0 rather than some other number. That is the next question.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/platforms_read_each_other/`](../../org_frontier/studies/platforms_read_each_other/),
with the predictions in `hypotheses.md` and every number in `results/results.json`.
