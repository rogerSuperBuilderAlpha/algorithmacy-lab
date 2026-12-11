# heavy_light_switch_bisect

Locates the two switch points that #1378 (heavy_light_limit) bracketed only to within 0.05, and
checks whether the 3-part window survives at η = 0.1.

    python -m org_frontier.studies.heavy_light_switch_bisect.run          # about 1 min
    python -m org_frontier.studies.heavy_light_switch_bisect.run --write  # also results/results.json

See `hypotheses.md` (pre-registered), `FINDINGS.md`, `BACKLOG.md`.
