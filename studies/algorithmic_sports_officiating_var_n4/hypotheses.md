# Pre-Registered Hypotheses: Automated Sports Officiating & Video Review Triad (n = 4)

**Study directory:** `studies/algorithmic_sports_officiating_var_n4/`  
**Date pre-registered:** 2026-12-18 (committed before any PyPhi runs)  
**Instrument:** Exact IIT 4.0 (`pyphi` pinned at `b78d0e342`, `pyphi.new_big_phi.sia`, `pyphi.compute.network.maximal_complex`)  
**Environment note:** `/workspace/obgs-venv/bin/python` has an unused `graphillion.py` stub in `site-packages` (not called by whole-system `sia`). `site-packages/pyphi/**/*.py` is never modified; SHA-256 is verified before and after all runs.

---

## 1. System Definition (n = 4)

Four binary actors (`0/1`) coordinate on match-critical officiating calls:

- **`P` (node 0 — Athlete / Captain):** `0` = play on / no challenge; `1` = contentious play / captain's challenge raised.
- **`R` (node 1 — On-Field Referee):** `0` = no-call / stand with flow; `1` = whistle / on-field ruling.
- **`A` (node 2 — Automated Tracking / VAR System):** `0` = clear / within bounds; `1` = infraction / automated review flag.
- **`L` (node 3 — League Review Center):** `0` = uphold no-call / confirm; `1` = overturn / official sanction.

### Parameters

- **Automated call authority** `a ∈ {0.0, 0.25, 0.50, 0.75, 1.0}`: weight of the automated tracking/VAR system `A` versus the on-field referee `R` in driving League Review Center rulings and actor feedback.
- **On-field referee override / challenge** `c ∈ {0.0, 0.25, 0.50, 0.75, 1.0}`: strength of the on-field referee's ability to challenge/override automated calls and pull `P` and `R` into the review loop.
- **Adjudication rule** `rule ∈ {AND, XOR, MAJ}`: how the League Review Center `L` combines `(P, R, A)` when both automated authority and referee challenge are active:
  - `AND(P, R, A) = 1` iff `P + R + A == 3`
  - `XOR(P, R, A) = (P + R + A) mod 2`
  - `MAJ(P, R, A) = 1` iff `P + R + A >= 2`
- **Symmetric channel noise** `eps`: bit-flip probability applied independently to each node's next-state probability:
  `p_i^{noisy} = (1 - 2 * eps) * p_i + eps`.

### Clean Next-State Probabilities

```text
p_P(t+1) = a * L + (1 - a) * R
p_R(t+1) = (1 - a * (1 - c)) * P + a * (1 - c) * L
p_A(t+1) = (1 - c) * L + c * R
p_L(t+1) = (1 - a) * R + a * ((1 - c) * A + c * g_rule(P, R, A))
```

### Experimental Grid

1. **Main 5×5×3 grid (75 cells):** `a ∈ {0.0, 0.25, 0.50, 0.75, 1.0}`, `c ∈ {0.0, 0.25, 0.50, 0.75, 1.0}`, `rule ∈ {AND, XOR, MAJ}`, `eps = 0.05`.
2. **Noise sweep (45 cells):** `eps ∈ {0.01, 0.05, 0.15, 0.30, 0.50}` across 3 anchor regimes `(a=1.0, c=0.0)` (full VAR, no override), `(a=1.0, c=1.0)` (full VAR + full override), and `(a=0.50, c=0.50)` (hybrid officiating), for all 3 rules.
3. **Deterministic anchors (12 cells):** `eps = 0.0` at the 4 corners `(a, c) ∈ {(0,0), (0,1), (1,0), (1,1)}` for all 3 rules.
4. **Controls (`C1`, `C2`, `C3`):**
   - `C1`: TPM probability bounds, deterministic `{0,1}` and maximum-entropy `0.5` limits, and 100% match between analytical `CM` and `pyphi.utils.infer_cm(tpm)`.
   - `C2`: Node-permutation invariance of clamped whole-system `Φ_4 = max(0, sia.phi)` under permutation `(2, 3, 0, 1)` across all 16 states at anchor regimes (tolerance `1e-9`).
   - `C3`: Null/independent-noise baseline (`eps = 0.50` yields `Φ = 0.0` for all 11 multi-node subsystems across 16/16 states) and decoupled 2+2 baseline (`P <-> R` and `A <-> L` with no cross-edges yields `Φ_4 = 0.0` while `Φ_2({P,R}) = Φ_2({A,L}) > 0`).

For every cell, exact IIT-4.0 `sia()` is evaluated across all 16 network states and all 11 multi-node subsystems (`|S| >= 2`). A subsystem `S` is a *positive-Φ winner* in state `s` if `max(0, sia(S, s).phi) > 1e-9` and achieves the maximum within `1e-9` across all 11 multi-node subsystems; a *unique winner* if no other subsystem ties within `1e-9`.

---

## 2. Pre-Registered Falsifiable Hypotheses

- **H1 (Full VAR Authority without Override Locks Out Field Actors):**  
  At `(a = 1.0, c = 0.0, eps = 0.05)`, across all three rules (`AND`, `XOR`, `MAJ`), the automated VAR–League dyad `{A, L}` uniquely wins `100%` of positive-Φ states, and both `P` (Athlete/Captain) and `R` (On-Field Referee) have `0.0%` any-winner inclusion.

- **H2 (Referee Override Restores On-Field Inclusion and Enables 4-Node Integration Under XOR Only):**  
  At `(a = 1.0, c = 1.0, eps = 0.05)`, enabling full on-field referee override restores both `P` and `R` to `>= 50%` any-winner inclusion across all three rules (`AND`, `XOR`, `MAJ`), and yields unique 4-node `{P, R, A, L}` wins on `>= 50%` of positive-Φ states under `XOR` while `AND` and `MAJ` each remain `< 50%`.

- **H3 (Traditional On-Field Officiating Excludes VAR and League Center):**  
  At `a = 0.0, eps = 0.05`, for all `c ∈ {0.0, 0.25, 0.50, 0.75, 1.0}` and all three rules (`AND`, `XOR`, `MAJ`), the on-field dyad `{P, R}` uniquely wins `100%` of positive-Φ states, while `A` and `L` each have `0.0%` any-winner inclusion.

- **H4 (Rule Ordering and Monotonic Referee Displacement at Zero Override):**  
  Across the 75-cell main grid (`eps = 0.05`), mean clamped 4-node integration `Φ_4 = max(0, sia.phi)` strictly orders `XOR > AND > MAJ`; and along the zero-override slice (`c = 0.0, eps = 0.05`), on-field referee `R` any-winner inclusion decreases monotonically (non-increasing with strict drop from `a = 0.0` to `a = 1.0`) across `a ∈ {0.0, 0.25, 0.50, 0.75, 1.0}` for all three rules.

- **H5 (Monotonic Noise Decay to Zero):**  
  Across the noise sweep `eps ∈ {0.01, 0.05, 0.15, 0.30, 0.50}` at `(1.0, 0.0)`, `(1.0, 1.0)`, and `(0.50, 0.50)`, mean clamped `Φ_4` is monotonically non-increasing with `eps` on all 9 `(rule, regime)` curves and equals `0.0` at `eps = 0.50`.

- **H6 (PyPhi 4.0 Upstream Audit):**  
  Running exact IIT-4.0 `sia()` and `maximal_complex()` on the sports officiating networks reproduces at least 6 distinct upstream PyPhi 4.0 (`b78d0e342`) bugs, edge cases, or performance/ergonomics issues—logged in `results/pyphi_audit.json` with exact `file:line` references, quantitative measurements, and minimal standalone reproducers—while `site-packages/pyphi/**/*.py` remains byte-for-byte unmodified (SHA-256 unchanged).
