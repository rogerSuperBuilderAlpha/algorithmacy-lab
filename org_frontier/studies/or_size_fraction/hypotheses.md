# or_size_fraction — hypotheses (fixed before computing)

**Conjecture (from `or_size_crossing`, #1379).** Symmetric OR hubs with n and n + 1 parties have
equal whole Φ at η = 1/(n + 1). Larger groups score higher below that η and lower above it. The
evidence so far is two points: OR4 = OR5 at η = 1/5 and OR3 = OR4 at η = 1/4. This study tests it
at points not yet computed.

**Setup.** Symmetric OR hubs (quota 1), independent input noise (Probe 464 `input_tpm`). Whole Φ
is the max over reachable states of `new_big_phi.sia`.

**Cases (fixed).**

- n = 2 against 3 at η = 1/3, 0.30 and 0.36;
- n = 3 against 4 at η = 0.22 and 0.28;
- control: n = 3 and 4 at η = 0.25.

None of the new points has been computed.

**Control.** C1: OR3 and OR4 at η = 0.25 both give 0.740343 (±5e-7) and agree to 1e-9, as in
#1379.

## H1 — equality at 1/3

|Φ(OR2, 1/3) − Φ(OR3, 1/3)| ≤ 1e-9.

## H2 — crossing direction for 2 against 3

Φ(OR3, 0.30) > Φ(OR2, 0.30) + 1e-6, and Φ(OR3, 0.36) < Φ(OR2, 0.36) − 1e-6.

## H3 — crossing direction for 3 against 4

Φ(OR4, 0.22) > Φ(OR3, 0.22) + 1e-6, and Φ(OR4, 0.28) < Φ(OR3, 0.28) − 1e-6.

## Prediction

H1–H3 hold.
