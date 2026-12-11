# two_of_n_flip — hypotheses (fixed before computing)

**Background.** In #1392 the all-off state of a 2-of-4 hub (independent input noise η) kept the
k-of-n ratio law up to η = 0.45, but at η = 0.49 its specified effect state switched to hub-on and Φ
turned negative (−0.0216). 2-of-3, 3-of-4 and 3-of-5 did not switch by 0.49. This study locates the
2-of-4 switch point and asks whether the other low-quota hubs, 2-of-5 and 2-of-6, also switch.

**Method.** For each hub, scan η = 0.30, 0.31, …, 0.49 and record the specified effect state of the
all-off state (PyPhi `system_intrinsic_information`). Where it changes, bisect to a width of 1e-6.
Then compute full exact Φ (`sia`) at 1e-4 below and 1e-4 above the located point.

**Control.** C1: 2-of-4 at η = 0.45 has effect state all-off and Φ = 0.006051024 (#1392).

## H1 — one clean switch for 2-of-4

2-of-4 switches exactly once in the scan, at a point η_s in (0.45, 0.49]. Just above η_s, Φ < 0.

## H2 — 2-of-5 switches

2-of-5 switches its effect state to hub-on somewhere in [0.30, 0.49].

## H3 — 2-of-6 switches earlier

2-of-6 also switches, at a lower η than 2-of-5. (Guess: a lower quota share k/n makes the hub-on
state likelier, as in OR hubs, where η* falls with n.)

## H4 — law holds up to the switch

Just below each located switch point, Φ equals the ratio law A0·log2(2A0/(A0+A1))/Σ_{j<k}C(n,j)
within 1e-9.
