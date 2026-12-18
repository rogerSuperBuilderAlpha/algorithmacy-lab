# Competing Platforms and Multi-Homing at n = 5

Exact IIT-4.0 study of 2 competing platforms (`S1, S2`) over 3 parties (`P1, P2, P3`) across 3 homing regimes (single-homing, partial bridge multi-homing, full multi-homing), 2 cross-platform coupling regimes (independent vs `S1 <-> S2` coupled via `AND/OR/XOR`), and monotone (`AND/OR/MAJ`) vs parity (`XOR`) platform rules (**180 main systems + C1/C2 controls**).

## Files

- `hypotheses.md` — Pre-registered controls (`C1, C2`) and hypotheses (`H1–H7`), committed before running the sweep.
- `study.py` — Exact IIT-4.0 runner (`--jobs 2`, `--quick` for CI).
- `FINDINGS.md` — Full results, hypothesis verdicts (`H1 S, H2 S, H3 R, H4 R, H5 S, H6 S, H7 S`), and PyPhi 4.0 upstream issue audit.
- `BACKLOG.md` — Follow-up experiments motivated by the findings and refutations.
- `results/systems.csv` — Per-system exact IIT-4.0 metrics across all 180 systems.
- `results/summary.json` — Controls, regime summaries, and hypothesis verdicts.
- `results/pyphi_audit.json` — Empirical PyPhi 4.0 upstream issue audit from this `n = 5` run.

## Reproduce

```bash
# Quick CI verification (~50s)
PYPHI_WELCOME_OFF=true python -m org_frontier.studies.competing_platforms_multihoming_n5.study --quick --jobs 2

# Full 180-system sweep (~10.2 min)
PYPHI_WELCOME_OFF=true python -m org_frontier.studies.competing_platforms_multihoming_n5.study --jobs 2
```
