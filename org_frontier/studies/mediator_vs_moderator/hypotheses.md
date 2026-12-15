# mediator_vs_moderator — hypotheses (fixed before computing)

**Gap.** Every triad in the catalog puts the algorithm *between* the parties (a mediator: the
parties reach each other only through S). Social science separates that from a *moderator*: the
parties act on each other directly, and S only changes how strongly they do. No study has run the
moderator form or set it beside the mediator form.

**Forms (fixed).** Three nodes, W = 0, S = 1, C = 2.

| key | W' | S' | C' | reading |
|---|---|---|---|---|
| F1 mediator | S | W∧C | S | canonical triad (anchor) |
| F2 direct dyad | C | S | W | parties swap directly; S idle |
| F3 static moderator | C∧S | S | W∧S | S a fixed switch that gates the direct link |
| F4 responsive moderator | C∧S | W∧C | W∧S | the switch also reads both parties |
| F5 one-reader moderator | C∧S | W | W∧S | the switch reads only W |
| F6 override moderator | C∨S | S | W∨S | the switch can force yes |
| F7 one-sided moderator | C∧S | S | W | S gates only C → W |
| F8 mediator plus bypass | S∧C | W∧C | S∧W | mediator and a direct link together |

Two noise settings: deterministic, and flip noise η = 0.1 on every node's output.

**Readings.** Exact IIT-4.0. Whole Φ = largest `sia` Φ over reachable states; core = maximal
complex with the largest Φ over reachable states.

**Control.** C1: F1 deterministic gives whole Φ 2.0 and core W+S+C (atlas A22, ±1e-6).

## H1 — a switch that reads no party is never part of the whole
F3, F6 and F7 (S' = S) give whole Φ = 0 (< 1e-9) in both noise settings, and S is not in their core.

## H2 — a switch that reads both parties joins them
F4 gives whole Φ > 0 and core W+S+C in both settings.

## H3 — the moderator binds more than the mediator
Deterministic whole Φ of F4 ≥ F1.

## H4 — bypass keeps the triad
F8 gives whole Φ > 0 and core W+S+C in both settings.

## H5 — a one-reader switch is not enough
F5 gives whole Φ > 0 (W feeds S, S feeds both, and W and C couple directly, so no one-way cut
is free) and core W+S+C, deterministic.

## H6 — noise does not change who is in the core
For every form, the core's members at η = 0.1 equal its deterministic members.

## Prediction
H1–H6 hold.
