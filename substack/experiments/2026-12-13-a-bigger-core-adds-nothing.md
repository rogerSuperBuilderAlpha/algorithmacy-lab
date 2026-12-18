# A bigger core adds nothing

*2026-12-13 · study: `org_frontier/studies/ergodic_complex_size/`*

This morning we found that small three-person setups with a "core" — a group whose behaviour can't
be split into independent parts — have more repeating patterns they can fall into than setups with
no core. The next question was obvious: does a bigger core mean even more patterns?

We wrote our guess down first: no. Having a core matters; its size doesn't.

## What we did

We ran 1,500 new setups of the same sparse kind (each person listens to one or two parties,
possibly including themselves) and sorted them by how many people their core contains.

## What we found

- No core (426 setups): 1.05 patterns on average.
- A core of two people (307 setups): 1.91 patterns.
- A core of all three (54 setups): 1.83 patterns.

Going from no core to a two-person core adds about 0.86 patterns. Going from two to three people
adds nothing; it is slightly lower, by 0.08, and that difference is just noise. Our guess was right.

We also repeated this morning's main test on these new setups: having any core adds 0.71 patterns
(this morning: 0.72).

## What it means

Across four studies, the same picture: whether a setup has a core goes with how many ways it can
settle down. Who is in the core, how big it is, and how strong its integration score is, add little
or nothing.

## Limits

Three-person computer models. Only 54 setups had a three-person core. Some setups repeat (1,232
distinct of 1,500).
