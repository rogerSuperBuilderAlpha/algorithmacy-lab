# Proxy & Cascade Failure Modes (O06)

Exact IIT-4.0 study characterizing false-positive and false-negative failure modes of cheap Probe-131 proxies and the $B=10\%$ margin cascade across unconstrained $n=4$ and $n=5$ panels plus three fresh held-out / out-of-family exact IIT-4.0 panels (700 new forms), and testing whether 8 zero-PyPhi directional-cut structural features rescue those failures.

## Run

```bash
# Fast deterministic verification + full analysis on saved panels
python org_frontier/studies/proxy_cascade_failure_modes/study.py

# Rebuild all 3 fresh held-out panels with live PyPhi (--jobs 2)
python org_frontier/studies/proxy_cascade_failure_modes/study.py --rebuild --jobs 2
```

## Files

- `hypotheses.md` — pre-committed hypotheses H1–H6 and falsification bars.
- `study.py` — feature extractor, panel builder (exact IIT-4.0 via PyPhi `b78d0e342` with stub `graphillion`), failure-mode anatomy, and cascade evaluation.
- `FINDINGS.md` — empirical results, hypothesis tally, and PyPhi upstream audit.
- `results/` — benchmark enriched CSVs, fresh held-out exact-Φ CSVs, `results.json`, and `run_output.txt`.
