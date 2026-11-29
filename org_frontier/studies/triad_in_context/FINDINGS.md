# Findings: the in-context law for a group of people plus the hub

Pinned PyPhi b78d0e342d37175cbd55cf35a6d52ae035b4c50f (`results.json`: 1.2.1.dev1470+gb78d0e342). Pre-registration commit 6e0329ffa904dd20a956eb782b2656963517b486. All numbers from `results/results.json`. Fresh grid: 35 cells, commit noise p in {0.05, 0.11, 0.20, 0.30, 0.40} x people noise q in {0.03, 0.08, 0.12, 0.18, 0.25, 0.35, 0.45}, all-on state.

| | Bar (pre-registered) | Result |
|---|---|---|
| C1 people-only subsystem {1, 2, 3} of the four-party hub has phi 0 | 35/35, 1e-9 | 35/35 |
| C2 stand-alone closed form matches PyPhi, whole hubs of m = 2, 3, 4 | 35/35 each, 1e-6 | 35/35 each |
| H1 triad {hub, 1, 2} in the four-party hub (r = 2, b = 1): phi, family, cause, effect | 35/35 each, 1e-9 | 35/35 each; largest differences 3.3e-16 (phi), 4.4e-16 (cause), 4.4e-16 (effect) |
| H2 triad in the five-party hub (r = 2, b = 2) | same | 35/35 each; largest 3.3e-16, 4.4e-16, 4.4e-16 |
| H3 tetrad {hub, 1, 2, 3} in the five-party hub (r = 3, b = 1) | same | 35/35 each; largest 6.7e-16, 8.9e-16, 6.7e-16 |
| H4 pair {hub, 1} in the five-party hub (r = 1, b = 3) | same | 35/35 each; largest 3.3e-16, 3.3e-16, 2.2e-16 |
| H5 the stand-alone law (b = 0) fails in >= 30 cells for each of the four systems | >= 30 each | **Refuted as written:** 22, 26, 24 and 35 cells for (2,1), (2,2), (3,1), (1,3) |

Reported families: hub->people in 13, 10, 11 and 11 cells, people->hub in the rest, as predicted. The effect side binds in 13, 9, 11 and 0 cells.

## Why H5 missed (post-hoc)
In every system, the set of cells where the stand-alone law still matches PyPhi equals the set of cells where the law says the effect side binds (checked as set equality, all four systems). The background people change only the cause table, so wherever the effect value is the smaller one the old law is still right. I set the H5 bar of 30 cells without having counted the effect-binding cells (13, 9, 11 cells for the first three systems) and it was too high. The law itself was not affected.

## What the derivation says (confirmed)
- The weight of "all background people were on" is A/(A + (2^b - 1) 2^r p), independent of q, so the in-context hub's cause-side chance of firing is c = p + (1-2p)w rather than 1 - p; c falls as b grows.
- With c in place of 1 - p, the closed-form hub laws describe a group inside a bigger hub, for r = 1, 2 and 3 and b = 1, 2 and 3.
- This is the law the tetrad-versus-best-triad comparison needs.

## Disclosure
- Before pre-registration I checked the law for (r = 2, b = 1) on the 35 old cells of `triad_vs_dyad`: all 35 phi values agreed to 1e-9. Exploration. The other three systems were never run.
- A 2-cell `--quick` run (the same code as the full run) was made after the pre-registration commit and before the full grid (both cells matched).
- `run.py` was committed after the run; it was not part of the pre-registered files.
- No cell has the two families within 1e-6 of each other, so the tie rule of `pair_in_context` is not exercised here.
