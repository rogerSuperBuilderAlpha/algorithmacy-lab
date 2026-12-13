# five_party_high_noise_swap (FS-38) — hypotheses

Committed before any script for this study exists and before any new computation for it. (One timing check reproduced a
published #1452 value, (2,1,1,1,1) q2, η = 0.1, state 000000, Φ = 0.026631750, 32 s per full partition census.)

## Question

Backlog item 1 of `five_party_weight_tie` (#1452): *Run (2,1,1,1,1) q2–q5 at η = 0.3 and 0.4: does it swap state like
(2,1,1), and does the other state carry a joint cut of all four light parties?*

Not covered by #1455 / #1457: those derived Φ(all-off) and completed the five-voter census at η = 0.10 and 0.20, all-off
state only. This study is about higher noise and all reachable states.

## Design (fixed here)

- Model: #1452 / `census.py` unchanged: input-noise hub (`input_tpm`), weights (2,1,1,1,1) (heavy party P1, light P2–P5),
  quota q, every party copies S. Reachable states are those with all parties equal: 000000, 100000, 011111, 111111 (S first).
- Cases: q2 and q3 at η ∈ {0.25, 0.30, 0.35, 0.40}, every reachable state held fixed, each with a full census of all 7896
  system partitions (`census_at(..., fixed_state=...)`): Φ, near-tie set (normalized φ within 1e-12 of the minimum), cut type.
  32 censuses. q4 and q5 are the mirror rules of q3 and q2 (q ↔ 7 − q) and are used only for control C2.
- Max state per (q, η): the reachable state with the largest Φ (ties: first in index order, as in #1452).
- "Joint four-light cut": a near-tie cut in which S and P1 share a part and that part contains none of P2–P5
  (the five-party analogue of #1452's {S,P1} / {P2} / {P3}).
- PyPhi `1.2.1.dev1470+gb78d0e342` (pinned venv, stub graphillion), `SYSTEM_PARTITION_TYPE` as in #1452, at most 2 workers.

## Controls

- **C1** Every reported partition recomputes to the reported Φ (as #1452 C1), in all censuses.
- **C2** Mirror duality at η = 0.30: Φ_q5(flip(st)) = Φ_q2(st) and Φ_q4(flip(st)) = Φ_q3(st) for st ∈ {000000, 100000}
  (within 1e-9; flip = complement every bit).
- **C3** Reproduce #1452: q2, η = 0.1, state 000000: Φ = 0.026631750, 4 near-ties, all single light-party cuts.

## Hypotheses and predicted verdicts

- **H1 (swap).** For both q2 and q3 the max state at η = 0.30 and at η = 0.40 is not 000000 (the #1452 max state at
  η = 0.1 and 0.2), i.e. the five-party rule swaps state at high noise like (2,1,1). *Predicted: SUPPORTED* (low confidence).
- **H2 (joint cut).** In every (q, η) where the max state is not 000000, that state's near-tie set contains a joint
  four-light cut. *Predicted: SUPPORTED.* (Scored REFUTED if H1 fails everywhere, since there is then no such state.)
- **H3 (fixed cut type).** Held fixed, each reachable state's cut type (single vs joint) is the same at all four η, for q2 and q3.
  *Predicted: SUPPORTED.*
- **H4.** State 000000 keeps single light-party cuts (exactly the 4 one-light-party cuts as its near-tie set) at all four η,
  for q2 and q3. *Predicted: SUPPORTED.*
- **H5.** No reachable state has negative Φ (Φ ≥ −1e-9) at any of the 32 (q, η, state) cells. *Predicted: SUPPORTED.*
