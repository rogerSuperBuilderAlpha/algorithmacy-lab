# Macro-Timescale Φ Stability (`macro_timescale_phi_stability`)

Tests how exact IIT 4.0 whole-system $\Phi_{\text{MIP}}$ and `maximal_complex` membership behave when a discrete-time organizational Markov system ($P_1$) is observed at coarser reporting cadences $k \in \{1, 2, 3, 4\}$ ($P_k = P_1^k$), across both deterministic ($\varepsilon = 0$) and noisy ($\varepsilon = 0.05$) micro-TPMs on 100 $n = 3$ and 32 $n = 4$ forms, and audits PyPhi's conditional-independence validation and TPM conversion pipeline.

## Files
- `hypotheses.md` — Pre-registered controls (`C1, C2`) and hypotheses (`H1`–`H7`), locked in Commit 1.
- `study.py` — Self-contained study script (`--quick` for ~25s CI check; default full run ~200s with `--jobs 2`).
- `FINDINGS.md` — Full results, hypothesis verdicts (`H1 S, H2 R, H3 R, H4 R, H5 S, H6 S, H7 S`), and 7 PyPhi 4.0 upstream issue candidates.
- `BACKLOG.md` — Follow-up questions opened by this study.
- `results/macro_timescale_results.csv` — 1,056 per-(form, $\varepsilon$, $k$) rows.
- `results/summary.json` — Machine-readable controls, verdicts, and emergence list.
- `results/pyphi_audit.json` — Machine-readable audit of 7 PyPhi 4.0 `tpm.py`/`convert.py` issues.
- `results/analyze_output.txt` — Full run stdout.
