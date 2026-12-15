# competency_unequal_noise (FS-37) — findings

Exact IIT 4.0, PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), `--jobs 2`, 11 s for the full run.
**Disclosure:** the run used `/workspace/obgs-venv`, where `graphillion` is a one-file stub. As in #1454, `study.py` then
enumerates overlapping distinction sets in pure Python; control C1 checks that this reproduces #1454's 39 relations and
Σφ_r = 1.638687 exactly (with real graphillion, as in CI, PyPhi runs unmodified). Hypotheses committed first (`95950204`);
`study.py` pushed before the full run (`e3faf775`) and not changed afterwards. Before the full run, one `--quick` check ran
(after the hypotheses commit); it shows the three S+I+K AND cells at base η = 0.1. Output: `results/run_output.txt`
(PyPhi deprecation warnings filtered out); data: `results/results.json`.

Model and names as in #1447 / #1454: A = arbiter (A' = gate(P, C)), P = worker (P' = A AND P under S+I+K, P' = A under S+I),
C = client (C' = A). The only change: each node gets its own noise rate. "Coin" = a node at η = 0.5, whose output ignores its inputs.

**Scores: H1–H7 all SUPPORTED.** C1–C3 PASS.

## Answer: yes, one coin flip collapses the whole at once, but parts of the structure survive

With any single node at η = 0.5, whole-system Φ of {A, P, C} is 0 at all 8 states, in all 3 forms, at all 7 base levels
(63 cells, 504 states). This is a finite collapse: the other two nodes can be almost noise-free (η = 0.01) and the whole is still 0.
Every distinction that includes the coin node is gone, so {A, P, C} is gone in all 63 cells. What survives depends on which party is the coin.

S+I+K AND at the reference state 111 (equal-noise #1454 has 6 distinctions and 39 relations here):

| coin | distinctions left | relations left | surviving complex | Φ_structure at base η 0.01 / 0.1 / 0.4 / 0.49 | complex Φ at 0.01 / 0.49 |
|---|---|---:|---|---|---|
| C (client) | A, P, AP | 7 | {A, P} | 6.303301 / 4.676897 / 0.750747 / 0.065834 | 1.931778 / 0.003810 |
| P (worker) | A, C | 2 | {A, C} | 2.434899 / 1.881761 / 0.359522 / 0.031140 | 0.965418 / 0.003772 |
| A (arbiter) | P | 1 (P's self-relation) | none | 0.728573 / 0.552724 / 0.114002 / 0.010875 | — |

- **The arbiter is the part the structure cannot lose.** With A as the coin, only the worker's self-loop distinction P is left, no pair of
  nodes has Φ > 0 at any state, and Φ_structure is smallest at every base level (e.g. 0.552724 vs 1.881761 (P coin) and 4.676897 (C coin) at η = 0.1).
- **Losing the client leaves the arbiter–worker pair intact.** With C as the coin, the 3 distinctions A, P, AP and 7 relations among them survive,
  and {A, P} is a complex with Φ 1.931778 at base η = 0.01. AP keeps exactly its equal-noise φ (1.937362 at 0.01, 0.185370 at 0.4, as in #1454).
- **Losing the worker leaves the arbiter–client loop.** With P as the coin, A and C (2 relations) survive and {A, C} is a complex.
- The other forms: S+I AND keeps {A, P} (C coin) or {A, C} (P coin) with 2 distinctions and 2 relations, and has nothing at all with A as the coin.
  S+I+K XOR keeps only distinction A (C or P coin; the {A, P} complex survives with C as coin, Φ 0.932980 at 0.01) and nothing with A as the coin.

## Approaching the coin limit on one node: no earlier collapse

Part 2, S+I+K AND, the other two nodes at η = 0.1, one node X moved toward 0.5:

| X | Φ at η_X 0.4 / 0.49 / 0.499 / 0.4999 / 0.5 | Φ ÷ (1 − 2η_X) at 0.4999 | distinctions / relations below 0.5 | at 0.5 |
|---|---|---:|---|---|
| C | 0.127835 / 0.011802 / 0.001170 / 0.000117 / 0 | 0.584350 | 6 / 27 | 3 / 7 |
| P | 0.127835 / 0.011802 / 0.001170 / 0.000117 / 0 | 0.584350 | 6 / 47 | 2 / 2 |
| A | 0.201708 / 0.017792 / 0.001756 / 0.000175 / 0 | 0.876569 | 6 / 39 | 1 / 1 |

Whole Φ and {A, P, C} stay present at every η_X ≤ 0.4999 and vanish exactly at 0.5. Near the limit whole Φ is proportional to
δ_X = 1 − 2η_X (log-log slope between 0.499 and 0.4999: 1.0004 for C, 1.0004 for P, 1.0006 for A). The client and worker give identical
whole Φ at every η_X tested, though their relation counts differ (27 vs 47). Φ_structure, by contrast, does not go to 0: it falls to exactly
the coin-limit value of the surviving part (4.676897 for C, 1.881761 for P, 0.552724 for A at η_X = 0.5, matching Part 1 at base 0.1).

## Hypotheses

- **H1 SUPPORTED.** Whole Φ ≤ 1e-9 at all 504 states of the 63 one-coin cells.
- **H2 SUPPORTED.** 0 of 63 cells have a distinction containing the coin node; {A, P, C} is absent in all.
- **H3 SUPPORTED.** S+I+K AND keeps ≥ 1 distinction with φ > 0 for every coin and base level (3, 2 and 1 distinctions for C, P, A).
- **H4 SUPPORTED.** S+I+K AND: complex {A, P} with C as coin and {A, C} with P as coin at all 7 levels; no complex with A as coin.
- **H5 SUPPORTED.** Φ_structure is smallest with the arbiter as coin at all 7 base levels.
- **H6 SUPPORTED.** Part 2: whole Φ > 0 and {A, P, C} present at every η_X ≤ 0.4999 for all three X; both gone at 0.5.
- **H7 SUPPORTED.** Slopes 1.0004, 1.0004, 1.0006, all in [0.9, 1.1].

## What this means

#1454 found no collapse below η = 0.5 when everyone gets noisier together. That was because no single party ever became a coin flip
before the others. Make one party a coin flip and the whole triad loses all integration at once, at any noise level for the other two.
The full-triad distinction {A, P, C} needs all three parties to carry information. But a coin-flip client or worker leaves a working pair
behind, while a coin-flip arbiter leaves no integrated pair at all: the arbiter is the one party the structure cannot lose.

## Limits

Three binary nodes; the coin is exactly η = 0.5 on one node (approached only for S+I+K AND with the others at 0.1); three of #1454's eight
form-gate cells; structure read at #1454's reference state (111, or 011 for XOR). Exact Φ on small Boolean models says nothing directly about real
platforms, workers or clients.
