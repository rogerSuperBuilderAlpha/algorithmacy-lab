# output_noise_onset_equation — pre-registered hypotheses

Written and committed before any output-noise PyPhi run. One timing call was made first (1of4, hub output noise p = 0.2, state 0…0;
its Φ value was not printed or looked at), plus two control calls on the input-noise model (1of2 at #1476's bracket ends).

## Question

#1476 (`onset_closed_form`) showed that under INPUT noise η the first η where Φ(0…0) goes negative solves
p1·[log2(p1/f) + 1] = (1 − p1)·[log2((1 − p1)/(1 − f)) + 1]: the specified effect state switches from 0…0 to 10…0 (S flips), and
then Φ = p1·log2(p1/f) < 0 on the S-alone cut, effect side. Is there an analogous onset under OUTPUT noise?

## Search of the repo (contrib, 85d73c17)

- No study bisects a negative-Φ onset under output noise. The bisected onsets (#1460, #1472, #1476) are all input noise.
- Output noise exists in two forms in the repo's code:
  - **Hub output (commit) noise p**: S's next value is flipped with probability p.
    `parity_vs_conjunctive_noise/analyze_families.py::noisy_hub_tpm`: tpm[:, 0] = (1 − p)·clean + p·(1 − clean).
  - **Voter-copy (people) noise q**: each voter copies S but flips it with probability q.
    `dummy_party_noise/run.py::noisy_tpm(w, q, eta, eps)`: tpm[:, 1:] = copy·(1 − eps) + (1 − copy)·eps.
- Related results: `threshold_below_m` (commit noise p and people noise q both > 0, uniform states) found Φ(0…0) **positive** for
  k = 1 hubs and **exactly 0** for 1 < k < m (m = 2…5), never negative; `system_phi_any_state` found negative Φ only in non-uniform
  states. Neither ran one noise alone, and neither ran weighted tables.

## Models (fixed here; exactly the repo's code)

Hub with n voters, truth table t (weights w, quota q as `table_of`), state 0…0, whole system (`new_big_phi.sia`).
- **Model H (hub output noise p):** `input_tpm(t, n, 0)` then tpm[:, 0] = (1 − p)·tpm[:, 0] + p·(1 − tpm[:, 0]).
- **Model V (voter-copy noise q):** `dummy_party_noise.run.noisy_tpm(w, quota, 0, q)`.

## Derivation (pre-registered)

Carry #1476's argument over. From 0…0 the two candidate effect states are 10…0 and 0…0, with intrinsic information
ii(1) = P1·[log2(P1/F) + 1] and ii(0) = (1 − P1)·[log2((1 − P1)/(1 − F)) + 1], where P1 = probability S' = 1 from 0…0 and F = probability
S' = 1 under uniform inputs.
- **Model H:** S reads the voters exactly, t(0…0) = 0, so P1 = p and F = f(1 − p) + (1 − f)p = p + f(1 − 2p). For p < 1/2 and f > 0,
  F > p, so log2(P1/F) < 0 and ii(1) < P1 = p; and 1 − F < 1 − p, so ii(0) > 1 − p. Hence **ii(1) < p < 1 − p < ii(0) for every
  p in (0, 1/2)**: the switch never happens; the analogue of the onset equation has **no root** in (0, 1/2).
  (Under input noise the same bound shows the switch needs p1 > 1/2, which input noise reaches and output noise cannot.)
- **Model V:** S reads the voters exactly and its output is not noisy, so P1 = 0: ii(1) = 0, again no switch.
- So the input-noise mechanism (effect side, S-alone cut) cannot produce a negative Φ at 0…0 under either kind of output noise.
  The code checks the analogue numerically too: the function g(p) = ii(1) − ii(0) has no sign change on a 1e-3 grid in (0, 0.5)
  (formula only; done before this file: no root for any of the 8 rules below).

## Rules (≤ 4 voters)

1of2, 1of3, 1of4, 2of4, (2,1,1) q2, (2,1,1,1) q2, (3,2,1,1) q2, (3,2,1,1) q3 — the eight ≤ 4-voter tables with bisected input-noise onsets
(#1460/#1472/#1476).

**Predicted output-noise η\* for every rule and both models: none (no onset in (0, 0.5)).**

## PyPhi plan

Grid p (and q) = 0.01, 0.03, …, 0.49 (25 values) for each rule and model: 400 exact sia calls at state 0…0, cached, at most 2 workers.
If any grid point has Φ < −1e-9, bisect between it and the previous grid point to width 1e-5 and record the side and cut.
Controls: #1476's 1of2 input-noise bracket (Φ ≥ 0 at 0.4090527343749999, Φ < 0 at 0.40906249999999994); Model H at p = 0 and Model V at
q = 0 equal the noiseless input_tpm.

## Hypotheses

- **H1.** Model H: PyPhi's specified effect state of the whole system is 0…0 at all 200 grid points (no switch to 10…0).
- **H2.** Model H: Φ(0…0) ≥ −1e-9 at all 200 grid points (no negative onset).
- **H3.** Model V: Φ(0…0) ≥ −1e-9 at all 200 grid points (no negative onset).
- **H4.** Model H, k = 1 tables (1of2, 1of3, 1of4): Φ(0…0) > 1e-9 at all 75 grid points.
- **H5 (side and cut, conditional).** If a negative Φ does occur anywhere (predicted not to), it is on the cause side (cause φ < 0 equals
  Φ), not the effect side, since the derivation excludes the effect-side mechanism. Scored only if H2 or H3 fails.

Prediction: H1–H4 supported; H5 not scored.
