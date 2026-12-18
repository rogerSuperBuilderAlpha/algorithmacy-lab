# tie_robust_threshold — hypotheses (fixed before computing)

**Question.** `tie_robust_phi` (#1401) proposed rule R: among partitions whose normalized φ is
within 1e-9 of the minimum, report the smallest raw φ. In OR/AND hubs R removes the n-fold tie
inflation. `threshold_hub_near_ties` (#1373) found that intermediate-threshold hubs are not
inflated: their near-ties are the n single-party cuts with one raw value. If R is safe to report
everywhere, it should agree with PyPhi on those hubs. This is backlog item 3 of `tie_robust_phi`.

**Cases (fixed).** Independent input noise (`input_tpm`), unit weights, the max-φ states #1373
reported: 2-of-3 at η = 0.1 (state 0000, Φ 0.026981); 2-of-5 at η = 0.2 (000000, 0.032322);
3-of-5 at η = 0.2 (000000, 0.004260); 4-of-5 at η = 0.2 (111111, 0.032322).

**Control.** C1: PyPhi's `sia` reproduces those four values (±5e-7).

## H1 — R agrees with PyPhi

In all four cases Φ_R equals PyPhi's Φ (±1e-9).

## H2 — the near-ties are the single-party cuts

In all four cases the 1e-9 near-tie set has exactly n members (3 or 5), each a 2-part partition
that puts one party alone.

## Prediction

H1 and H2 hold.
