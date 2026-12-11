# Mediator in the major complex vs number of attractors (B4)

Does the mediator's membership in the major complex predict how many
attractors (ergodic components) a form has, at fixed party count and
controlling for the mediator's indegree?

Track home: [`../../ergodicity/`](../../ergodicity/). Related cells:
[`../ergodic_components_vs_phi/`](../ergodic_components_vs_phi/) (B1),
[`../ergodic_ensemble_richness/`](../ergodic_ensemble_richness/) (B5).

## Status

**RUN.** Verdict `NO_CORE_COMPONENT_LINK`; H1–H5 refuted. See
[`FINDINGS.md`](FINDINGS.md). Hypotheses: [`hypotheses.md`](hypotheses.md),
committed in `3e60ccbf` before any code.

## Files

- `hypotheses.md` — fixed before computing.
- `forms.py` — the two families and per-form measurement.
- `run.py` — computes every row, writes `results/forms_n3.csv`, `results/forms_n4.csv`.
- `analyze.py` — instrument gate, scoring; `--ci` also recomputes 35 rows.
- `results/analyze_output.txt` — output of the scoring run.

Plain-language post: [`substack/experiments/2026-12-07-being-in-the-core-does-not-mean-more-ways-to-settle.md`](../../../substack/experiments/2026-12-07-being-in-the-core-does-not-mean-more-ways-to-settle.md).
