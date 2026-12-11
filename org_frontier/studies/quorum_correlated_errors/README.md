# Correlated reading errors on quorum hubs (O01)

Probe 464 found that independent errors in how the mediator reads each party give the 2-of-3
majority hub a positive Φ. This study sweeps how much of that error is shared across parties
(ρ from 0 to 1) at fixed per-input error rates 0.1 and 0.2, on the five Probe 464 forms.

**Status: RUN.** H1–H6 supported, H7 refuted. See [`FINDINGS.md`](FINDINGS.md); hypotheses in
[`hypotheses.md`](hypotheses.md) (commit `81a1844a`, before code). Overlaps
`studies/quorum_correlated_noise/` on `main`; FINDINGS says what is new.

Plain-language post: [`substack/experiments/2026-12-07-shared-mistakes-cancel-out.md`](../../../substack/experiments/2026-12-07-shared-mistakes-cancel-out.md).
