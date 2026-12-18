# Weighted-quorum core membership across the full input-noise spectrum (n = 3, 4)

**Thread:** OPEN_QUESTIONS O01 ("Does the extremes-only quorum law survive weighted or noisy quorums?")
**Pre-registration:** Committed before any PyPhi calculation for this study.

## Question

Earlier O01 studies tested two separate slices:
1. `quorum_noise_sweep` tested **counting quorums only** across the full input-noise spectrum
   `η ∈ [0, 0.5]`, finding that interior-zero whole-system Φ breaks at every `η ∈ (0, 0.5)` while
   the membership half (no full-group major complex for interior quorums) holds everywhere, and that
   extreme four-party quorums become fragile near `η = 0.4` (where one reachable state also reports
   negative whole-system Φ).
2. `weighted_ratio_law` and `weighted_equivalence` tested a subset of four-party weighted rules
   only at low-to-moderate noise `η ∈ {0.05, 0.1, 0.2}`.

Here we run a **complete census of all 12 complement-distinct non-dummy monotone weighted-quorum
classes at n = 3 and n = 4** across the full input-noise spectrum
`η ∈ {0, 0.05, 0.1, 0.2, 0.3, 0.35, 0.4, 0.45, 0.5}`, measuring exact IIT 4.0 whole-system Φ and
all-subset core membership (`new_big_phi.sia`) across every reachable state.

## Complete panel (12 classes × 9 noise rates = 108 cases)

Exact Boolean enumeration (without PyPhi) shows there are exactly 3 non-dummy monotone linear
threshold complement-classes at `n = 3` and 9 at `n = 4`:

| id | n | weights | quota / W | dual q | type | self-dual | Boolean rule |
|---|---:|---|---|---:|---|---|---|
| `111q1` | 3 | (1,1,1) | 1 / 3 | 3 | counting extreme | no | OR3 |
| `111q2` | 3 | (1,1,1) | 2 / 3 | 2 | counting interior | yes | MAJ3 |
| `211q2` | 3 | (2,1,1) | 2 / 4 | 3 | asymmetric | no | `P1 ∨ (P2 ∧ P3)` |
| `1111q1` | 4 | (1,1,1,1) | 1 / 4 | 4 | counting extreme | no | ANY4 |
| `1111q2` | 4 | (1,1,1,1) | 2 / 4 | 3 | counting interior | no | 2of4 |
| `2111q2` | 4 | (2,1,1,1) | 2 / 5 | 4 | asymmetric | no | `P1 ∨ 2of(P2,P3,P4)` |
| `2111q3` | 4 | (2,1,1,1) | 3 / 5 | 3 | asymmetric | yes | `(P1 ∧ ANY(P2,P3,P4)) ∨ (P2∧P3∧P4)` |
| `2211q2` | 4 | (2,2,1,1) | 2 / 6 | 5 | asymmetric | no | `P1 ∨ P2 ∨ (P3∧P4)` |
| `2211q3` | 4 | (2,2,1,1) | 3 / 6 | 4 | asymmetric | no | `(P1∧P2) ∨ ((P1∨P2)∧(P3∨P4))` |
| `3111q3` | 4 | (3,1,1,1) | 3 / 6 | 4 | asymmetric | no | `P1 ∨ (P2∧P3∧P4)` |
| `3211q3` | 4 | (3,2,1,1) | 3 / 7 | 5 | asymmetric | no | `P1 ∨ (P2 ∧ (P3∨P4))` |
| `3221q4` | 4 | (3,2,2,1) | 4 / 8 | 5 | asymmetric | no | `(P1 ∧ (P2∨P3∨P4)) ∨ (P2∧P3)` |

Model: mediator `S` applies the weighted quorum rule to its independent noisy readings (bit-flip
rate `η`) of the `n` parties (`input_tpm`); each party `P1..Pn` copies `S` deterministically.
Every reachable state (4 states per case) and every reachable subsystem (`new_big_phi.reachable_subsystems`)
is evaluated with exact IIT 4.0 `new_big_phi.sia(s).phi` (PyPhi pinned at `b78d0e342`; stub
`graphillion` disclosed, unused by system Φ). Ties are within `PHI_EPS = 1e-9`.

## Controls

- **C1 (baseline & noise-ceiling gate):** `gate_c1()` passes, and at `η = 0.5` all 12 classes have
  `whole_phi <= 1e-9` and `top_phi <= 1e-9`.
- **C2 (prior-study anchors at η = 0.2):**
  - `111q1` (OR3): `whole_phi = 1.041518` (±1e-5), full group in `top_ties`.
  - `1111q2` (2of4): `whole_phi = 0.035822`, `top_phi = 0.179110`, `ratio = 5.0` (±1e-5).
  - `2111q3`: `whole_phi = 0.008897`, `top_phi = 0.226478` (±1e-5).

## Pre-committed hypotheses and falsification criteria

- **H1 (Membership half of the extremes-only law survives all asymmetric weights at every η):**
  Across all 8 asymmetric classes and all 9 noise rates (72 cases), the full group `{S, P1, ..., Pn}`
  never appears in `top_ties` (`full_in_top == False` in 72/72 cases).
  *Falsified if:* any asymmetric class at any `η` has `full_in_top == True`.

- **H2 (Interior-zero whole-system Φ breaks at every strictly interior η for all asymmetric classes):**
  At `η = 0`, all 10 interior classes (8 asymmetric + `111q2` + `1111q2`) have `whole_phi <= 1e-9`.
  At every `η ∈ {0.05, 0.1, 0.2, 0.3, 0.35, 0.4, 0.45}`, all 8 asymmetric classes have
  `whole_phi > 1e-9` (56/56 cases).
  *Falsified if:* any interior class has `whole_phi > 1e-9` at `η = 0`, or any asymmetric class has
  `whole_phi <= 1e-9` at any `η ∈ (0, 0.5)`.

- **H3 (Unique-leader dyad capture across the entire noise spectrum):**
  In all 6 asymmetric classes with a unique maximal-weight voter (`211q2`, `2111q2`, `2111q3`,
  `3111q3`, `3211q3`, `3221q4`), at every `η ∈ {0.05, 0.1, 0.2, 0.3, 0.35, 0.4, 0.45}` (42 cases),
  the unique top-φ subsystem is the heavy-leader dyad `{S, P1}` alone (`top_ties == ["SP1"]`).
  *Falsified if:* any other subsystem enters `top_ties` in any of the 42 cases.

- **H4 (Two-heavy-voter split under noise — `2211q2` vs. `2211q3`):**
  1. `2211q2` starts at `η = 0` with `top_ties == ["SP1P2"]` (`top_phi = 2.0`), retains
     `top_ties == ["SP1P2"]` across `η ∈ {0.05, 0.1, 0.2}`, and loses unique `["SP1P2"]` dominance
     at high noise (at `η = 0.4` or `0.45`, `top_ties != ["SP1P2"]`).
  2. `2211q3` has `top_phi <= 1e-9` at `η = 0`, and has `top_ties == ["SP1", "SP2"]` at every
     `η ∈ {0.05, 0.1, 0.2, 0.3, 0.35, 0.4, 0.45}`.
  *Falsified if:* either part fails at any stated `η`.

- **H5 (Top-to-whole ratio exceeds the counting bound n + 1 everywhere and falls with noise for non-self-dual classes):**
  Across `η ∈ {0.05, 0.1, 0.2, 0.3, 0.35, 0.4, 0.45}`:
  1. Every asymmetric class has `ratio > n + 1` (4 for `n = 3`, 5 for `n = 4`) at all 7 interior
     rates (56/56 cases).
  2. All 7 non-self-dual asymmetric classes have `ratio(0.05) > ratio(0.45)`.
  *Falsified if:* any asymmetric class has `ratio <= n + 1` at any interior `η`, or any
  non-self-dual asymmetric class has `ratio(0.45) >= ratio(0.05)`.

- **H6 (High-noise negative per-state whole-system Φ generalizes to skewed asymmetric rules, never to self-dual rules):**
  Across `η ∈ {0.3, 0.35, 0.4, 0.45}`, at least 4 of the 8 asymmetric classes exhibit a strictly
  negative whole-system Φ (`< -1e-9`) in at least one reachable state, while neither self-dual
  class (`111q2`, `2111q3`) exhibits negative whole-system Φ in any reachable state at any `η`.
  *Falsified if:* fewer than 4 asymmetric classes show negative per-state whole Φ in `[0.3, 0.45]`,
  or either self-dual class shows negative per-state whole Φ at any `η`.
