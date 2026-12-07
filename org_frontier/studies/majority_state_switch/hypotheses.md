# majority_state_switch — hypotheses (fixed before computing)

**Question.** `specified_state_flip` (#1384) found that the negative whole Φ of all-off OR hubs comes
with a switch of the system's specified effect state away from all-off. The five-party majority hub
with a shared mistake block (N = 5, quota 3, k = 3; #1366–#1368, #1372) also goes negative, and #1368
placed that on the effect side. Is it the same switch?

**Setup.** The eight cases of `negative_phi_early_stop` (#1372): η ∈ {0.1, 0.2} × ρ ∈ {0, 0.5, 0.75, 1.0}.
`p_obs` and `block_tpm` are copied verbatim from that run.py (themselves copied from #1367). State
000000. Record `system_intrinsic_information` cause and effect states with II_c and II_e, and `sia` Φ.

**Control.** C1: `sia` Φ reproduces the REF table in #1372 (from #1368) to 5e-7 in all eight cases.
In REF, Φ is positive at ρ = 0 and negative in the other six cases.

## H1 — negative cases switch the effect state

In every case with Φ < 0, the specified effect state is not 000000.

## H2 — positive cases keep all-off

In both cases with Φ > 0 (ρ = 0), the specified cause and effect states are both 000000.

## H3 — only the effect side switches

In every case with Φ < 0, the specified cause state is 000000.

## Prediction

H1–H3 hold, giving one mechanism for both families of negative Φ. Moderate confidence.
