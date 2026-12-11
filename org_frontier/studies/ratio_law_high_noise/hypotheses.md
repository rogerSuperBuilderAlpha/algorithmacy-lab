# ratio_law_high_noise — hypotheses (fixed before computing)

**Background.** #1391 confirmed that for the all-off state of a k-of-n threshold hub (1 < k < n) with
independent input noise η,

Φ = A0 · log2(2·A0 / (A0 + A1)) / N,  with N = Σ_{j<k} C(n, j),

where A_m = P(fewer than k observed yeses | m parties actually on). Every check so far used η ≤ 0.30.
For OR hubs the all-off Φ jumps to a negative value above a noise level η* (0.41 for n = 2, 0.36 for
n = 3; #1381, #1384, #1386), because the specified effect state switches. This study asks whether the
k-of-n ratio law breaks the same way at high noise.

**Grid.** Hubs 2-of-3, 2-of-4, 3-of-4, 3-of-5; η ∈ {0.35, 0.40, 0.45, 0.49}. 16 exact runs.

**Control.** C1: 2-of-3 at η = 0.30 gives Φ = 0.032045752 (#1391).

## H1 — the law survives high noise

In all 16 runs the exact Φ matches the ratio law within 1e-9.

## H2 — no state switch

In all 16 runs the specified cause and effect states of the system stay all-off.

## H3 — Φ stays positive

In all 16 runs Φ > 0 (no negative jump of the OR kind).

## Prediction

H1–H3 hold. Reason: unlike OR, a k-of-n hub with 1 < k < n is off for most input patterns, so the
all-off effect state should stay the likeliest one. This is a guess, not a derivation; if any hub
switches, it is most likely 2-of-4 (lowest quota share).
