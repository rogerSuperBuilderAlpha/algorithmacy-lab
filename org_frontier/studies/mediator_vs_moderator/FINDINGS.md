# mediator_vs_moderator — findings

Hypotheses: [`hypotheses.md`](hypotheses.md), fixed on 7 Dec 2026 in commit efed023b before `run.py`
existed, and pushed unchanged as the first commit of this branch. Every number below is in
[`results/run_output.txt`](results/run_output.txt) and [`results/results.json`](results/results.json)
(`python -m org_frontier.studies.mediator_vs_moderator.run --write`, PyPhi b78d0e342).

**Control C1: PASS.** F1 mediator, deterministic: whole Φ 2.000000, core W+S+C.

| form | whole Φ, η = 0 | core, η = 0 | whole Φ, η = 0.1 | core, η = 0.1 |
|---|---|---|---|---|
| F1 mediator | 2.000000 | W+S+C 2.000000 | 1.155438 | W+S+C 1.155438 |
| F2 direct dyad | 0 | W+C 2.000000 | 0 | W+C 1.373755 |
| F3 static moderator | 0 | W+C 2.000000 | 0 | W+C 1.371749 |
| F4 responsive moderator | **6.000000** | W+S+C 6.000000 | **3.466313** | W+S+C 3.466313 |
| F5 one-reader moderator | 1.000000 | W+C 2.000000 | 0.618190 | W+C 1.362808 |
| F6 override moderator | 0 | W+C 2.000000 | 0 | W+C 1.371749 |
| F7 one-sided moderator | 0 | W+C 2.000000 | 0 | S alone 0.763197 |
| F8 mediator plus bypass | 6.000000 | W+S+C 6.000000 | 3.466313 | W+S+C 3.466313 |

| | verdict | what the run shows |
|---|---|---|
| H1 a switch that reads no party stays out | **REFUTED** | whole Φ is 0 for F3, F6, F7 in both settings, as predicted, but with noise F7's best part is S on its own (0.763197) |
| H2 a switch that reads both parties joins them | **SUPPORTED** | F4 whole Φ 6.000000 / 3.466313, core W+S+C |
| H3 the moderator binds more than the mediator | **SUPPORTED** | 6.000000 vs 2.000000, three times as much (3.466313 vs 1.155438 with noise) |
| H4 bypass keeps the triad | **SUPPORTED** | F8 = F4 (see below) |
| H5 a one-reader switch is not enough (F5 whole Φ > 0, core W+S+C) | **REFUTED** | F5 is whole-irreducible (1.000000) but its core is W+C (2.000000), not all three |
| H6 noise does not change the core | **REFUTED** | true for 7 of 8 forms; F7 moves from W+C to S alone |

## What it shows

1. **F8 and F4 are the same form.** The run checks it: `F4 and F8 have identical rules: True`
   (`W' = S∧C, S' = W∧C, C' = S∧W`). We wrote it twice in the hypotheses without noticing. So the
   responsive moderator *is* a mediator with a bypass, and it binds three times as tightly as the
   mediator alone.
2. **A moderator that only sets the terms, and never reads the parties (S' = S), is never part of
   the whole.** Whole Φ is 0 whether it gates with AND (F3), forces with OR (F6), or gates one
   direction only (F7). The parties' direct link is what holds together (W+C, Φ 2.0).
3. **Reading one party is not enough to bring the switch into the core.** F5 does make the whole
   irreducible, but the direct pair W+C holds together more tightly (2.0 vs 1.0).

## Limits

Three nodes, Boolean, one noise level. F7's noisy result is a one-node complex (S's self-loop),
which says more about the measure than about coordination.
