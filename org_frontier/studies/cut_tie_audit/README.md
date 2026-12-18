# cut_tie_audit

Audit of earlier studies whose scoring picked the minimum over cuts by plain float comparison instead of PyPhi's tie rule (normalized φ within 1e-13 = tie, larger φ preferred). Re-analysis of stored results only.

- `hypotheses.md`: pre-registered, committed before any code.
- `study.py`: the audit (`--quick` for the file and census check).
- `src/`: copies of the stored files of #1500, #1510, #1513 and #1516.
- `FINDINGS.md`: results. `results/`: output.

Run: `python -m org_frontier.studies.cut_tie_audit.study --quick`, then `python -m org_frontier.studies.cut_tie_audit.study`.


