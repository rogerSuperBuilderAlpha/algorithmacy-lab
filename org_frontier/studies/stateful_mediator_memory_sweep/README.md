# stateful_mediator_memory_sweep

Wave 3 exact IIT-4.0 study comparing three explicit 1-bit memory register placements (`n = 4`) on a 2-party + 1-platform coordination arrangement against the exact memoryless `n = 3` strict-star census (`B0`, `N = 64`):

1. **Platform-side memory (`{W, S, M, C}`)**: `P_plat_SM` (internal history `M' = g(S, M)`) and `P_plat_WCM` (user-profile memory `M' = g(W, C, M)`).
2. **Party-side memory (`{W, M_W, S, C}`)**: `P_party_WM` (party diary `M_W' = g(W, M_W)`) and `P_party_WSM` (outcome/signal log `M_W' = g(W, S, M_W)`).
3. **Shared ledger / institutional memory (`{W, S, L, C}`)**: `P_ledger` (`L' = g(W, S, C, L)` read by all parties and the platform).

## Quick Start

```bash
PYPHI_WELCOME_OFF=true python -m org_frontier.studies.stateful_mediator_memory_sweep.study --quick --jobs 2
PYPHI_WELCOME_OFF=true python -m org_frontier.studies.stateful_mediator_memory_sweep.study --jobs 2 --write
```

`--jobs` is capped at 2. Runs on exact IIT-4.0 PyPhi pinned at `b78d0e342` (disclosing the one-file `graphillion` stub on Python 3.13).

## Files

- `hypotheses.md` — pre-registered hypotheses (`H1`–`H6`) and controls (`C1`, `C2`), pushed as Commit 1 before running experiments.
- `study.py` — exact IIT-4.0 runner (`492` systems, `3,636` reachable states) + live PyPhi upstream audit probes.
- `FINDINGS.md` — full quantitative results, hypothesis verdicts, and PyPhi 4.0 upstream audit.
- `BACKLOG.md` — follow-up questions opened by the refutations.
- `results/results.json`, `results/systems.csv`, `results/pyphi_audit.json` — full reproducible outputs.
- Research post: `substack/experiments/2026-12-17-stateful-mediator-memory-sweep.md`.
