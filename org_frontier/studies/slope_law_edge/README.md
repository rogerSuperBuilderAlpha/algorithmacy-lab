# slope_law_edge

Does the slope law (½ − η*)/(½ − q) → K = n(2f − 1)/p1′(½) hold in exact PyPhi close to q = ½ (q = 0.499 and 0.4999, with p = 0.10 and p = 0.4999)? And which cut gives φ = 0 at the edges p = ½ and q = ½ once PyPhi's strong-connectivity short circuit is bypassed?
Six rules (1of2, 1of3, 1of4, 2of4, (2,1,1) q2, (2,1,1,1) q2), 54 bracketed cells and 12 edge systems, state 0…0 only. Predictions (60-digit decimal) and a precision-aware tolerance committed first. Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`.

**Result:** the law holds in all 24 slope cells (measured R within 3.5e-4 of the prediction; |R/K − 1| at most 3.49% at q = 0.499 and 0.36% at q = 0.4999), and p does not move it beyond the measurement resolution. All 54 predicted onsets are inside their brackets, including the corner p = q = 0.4999 where Φ is about 3e-9.
At the edges the zero-φ cut is the S | all-voters cut that severs only connections that do not exist (voters → S at p = ½, S → voters at q = ½): Φ = 0 in all 36 bypassed evaluations, and a census of 7010 cuts finds φ > 0 for every cut that severs an existing connection. HA1–HA9 and HB1–HB4 supported (13 of 13). One wording correction in hypotheses.md before any code (see FINDINGS).

```
python -m org_frontier.studies.slope_law_edge.study --quick              # seconds
python -m org_frontier.studies.slope_law_edge.study --compute --jobs 2   # 54 cells + 12 edge systems, about 15 minutes
```

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [study.py](study.py), [BACKLOG.md](BACKLOG.md), `results/`.
Plain-language post: [`substack/experiments/2026-12-13-slope-law-edge.md`](../../../substack/experiments/2026-12-13-slope-law-edge.md).

PyPhi pinned at b78d0e342; `graphillion` is an import stub in the run environment (disclosed).
