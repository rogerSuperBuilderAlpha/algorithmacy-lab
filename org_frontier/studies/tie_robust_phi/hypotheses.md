# tie_robust_phi — hypotheses (fixed before computing)

**Question.** In symmetric OR/AND hubs, PyPhi's tie-break (largest raw φ among normalized-φ ties)
reports n times the cheapest cut (#1371, #1375). Breaking the symmetry by any amount drops the
reported Φ by a factor of about n (#1370). A reporting rule that does not depend on the tie-break
should not jump. We test one rule.

**Rule R (fixed).** Score every partition (`evaluate_partition`, configured `SYSTEM_PARTITION_TYPE`).
Let m be the smallest normalized φ. Φ_R is the smallest raw φ among partitions whose normalized φ
is within 1e-9 of m. (The near-ties all share the normalized value; R reports the cheapest of them,
not the largest.)

**Cases (fixed).**

- Three-party OR hub with P1/P2 shared errors (`pair_tpm` from #1364/#1370), state 0000,
  η ∈ {0.1, 0.2}, ρ ∈ {0, 1e-6, 1e-4, 1e-3, 1e-2}. 10 cases.
- Four-party OR hub, independent input noise (`input_tpm`), η = 0.1, state 00000 (#1375:
  2.225483).

**Readings.** PyPhi's reported Φ (`sia`), Φ_R, the near-tie count within 1e-9, and the
normalized-φ gap between the reported partition and the cheapest single cut.

**Control.** C1: PyPhi reproduces 1.854569 (η 0.1, ρ 0), 1.041518 (η 0.2, ρ 0), 0.618258
(η 0.1, ρ 1e-3) and 2.225483 (OR4), ±5e-7.

## H1 — the jump is already there at ρ = 1e-6

For both η, PyPhi's Φ at ρ = 0 is at least 2.9 times its Φ at ρ = 1e-6.

## H2 — R removes the jump

For both η, Φ_R at ρ = 0 is within 0.1 % of Φ_R at ρ = 1e-6.

## H3 — R agrees with PyPhi once symmetry breaks

For every case with ρ > 0, Φ_R equals PyPhi's Φ (±1e-9).

## H4 — R is the per-party share in OR4

For OR4, Φ_R equals PyPhi's Φ / 4 (±1e-6).

## Prediction

H1–H4 hold.
