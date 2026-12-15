# ternary_planted_coupling — does the coupling condition hold for three-state parties? (O04)

Plants deaf, unread and ignored parties into random three-state forms (exact multivalued IIT-4.0 Φ,
`third_party/pyphi_iit4_mv`). Verdict **COUPLING_NECESSARY_TERNARY**: non-bidirectional nodes in core
0/437; zero-influence parties in core 0/400. Companion to `ternary_two_condition` (PR #1433).

| file | what |
|---|---|
| `hypotheses.md` | locked before any script (commit `5df1e08d`) |
| `run.py` | builds Panel P and Panel Q |
| `analyze.py` | scores H1–H4 (CI check `ternary-planted-coupling`) |
| `results/` | per-node CSVs and the scored output |
| `FINDINGS.md` | results and limits |
| `BACKLOG.md` | next runs |

Post: `substack/experiments/2026-12-13-a-party-cut-off-is-never-in-the-core.md`.
