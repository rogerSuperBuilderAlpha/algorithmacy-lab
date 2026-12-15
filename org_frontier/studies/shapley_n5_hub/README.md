# shapley_n5_hub — does Shapley pivotality still predict membership at five nodes? (O02)

150 five-node hub forms, exact IIT-4.0 Φ, the Shapley thread's harness unchanged. Verdict
**SHAPLEY_HOLDS_N5**: Shapley AUC 0.968 vs single-node influence 0.814; 8 nodes with small negative
Shapley are still in the core.

| file | what |
|---|---|
| `hypotheses.md` | locked before any script (commit `ceadb6f3`) |
| `run.py` | draws the forms and computes per-node predictors (2 workers) |
| `analyze.py` | scores H1–H3 (CI check `shapley-n5-hub`) |
| `results/` | per-node CSVs and the scored output |
| `FINDINGS.md` | results, reading, limits |
| `BACKLOG.md` | next runs |

Post: `substack/experiments/2026-12-13-fair-share-of-credit-still-predicts-who-is-in.md`.
