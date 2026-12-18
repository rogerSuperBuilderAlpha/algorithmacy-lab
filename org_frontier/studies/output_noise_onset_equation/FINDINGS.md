# output_noise_onset_equation — findings

Exact IIT 4.0 whole-system Φ (`new_big_phi.sia`, state 0…0), PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), 2 workers, every PyPhi
value cached on disk. **Disclosure:** the runs used `/workspace/obgs-venv`, where `graphillion` is a one-file stub; system Φ does not use it.
Hypotheses committed first (`aaa8ddfd`), before any output-noise PyPhi run (one timing call was made first; its value was not looked at).
Full run: 400 grid cells in 61.0 s (`results/run_output.txt`, `results/results.json`); quick run: `results/quick_output.txt`.

**Scores: H1 SUPPORTED, H2 SUPPORTED, H3 SUPPORTED, H4 SUPPORTED (4 of 4); H5 not scored (no negative Φ anywhere).**

## The answer

**There is no output-noise onset.** Under either kind of output noise, Φ(0…0) never goes negative for any of the eight ≤ 4-voter rules
whose input-noise onsets are known, and the derivation says it cannot through #1476's mechanism.

From 0…0 the two candidate effect states are 10…0 and 0…0 with

- ii(1) = P1 · [log2(P1 / F) + 1],  ii(0) = (1 − P1) · [log2((1 − P1) / (1 − F)) + 1],

where P1 is the chance that S' = 1 from 0…0 and F the chance under uniform inputs (the "+1" is the voters copying S, as in #1476).

- **Hub output noise p (Model H):** S reads the voters exactly and t(0…0) = 0, so **P1 = p** and **F = p + f(1 − 2p)**, with f the share of 1s in
  the table. For 0 < p < 1/2, F > p, so log2(P1 / F) < 0 and ii(1) < p; and 1 − F < 1 − p, so ii(0) > 1 − p. Hence
  **ii(1) < p < 1 − p < ii(0)**: the specified effect state stays 0…0 for every p, and the analogue of the onset equation,
  p·[log2(p / F) + 1] = (1 − p)·[log2((1 − p) / (1 − F)) + 1], has **no root** in (0, 1/2).
- **Voter-copy noise q (Model V):** S's output is exact, so **P1 = 0**, ii(1) = 0, and again no switch.
- The same bound explains the input-noise case: the switch needs P1 > 1/2, which input noise can reach (P1 = p1(η) is the chance S misreads
  the all-zero vote as "yes") and output noise cannot (P1 = p < 1/2).

What the code checks: g(p) = ii(1) − ii(0) for Model H is below 0 at all 499 points p = 0.001…0.499 for all 8 rules (largest value −0.005607,
(2,1,1) q2), and the chain ii(1) < p < 1 − p < ii(0) holds at all 3,992 points.

## Models (the repo's own code)

- Model H: `input_tpm(t, n, 0)`, then tpm[:, 0] = (1 − p)·tpm[:, 0] + p·(1 − tpm[:, 0]) — the update in
  `parity_vs_conjunctive_noise/analyze_families.py::noisy_hub_tpm`.
- Model V: `dummy_party_noise/run.py::noisy_tpm(w, quota, 0, q)` — each voter copies S and flips it with probability q.
- Repo search (contrib `85d73c17`): no study bisects a negative-Φ onset under output noise; `threshold_below_m` (both noises on together)
  found Φ(0…0) positive for k = 1 and exactly 0 for 1 < k < m, never negative.

## Predicted vs bracket

Grid p (or q) = 0.01, 0.03, …, 0.49, 25 values per rule and model. No grid point was negative, so there was nothing to bisect.

| rule | f | input-noise η* (#1476) | predicted output-noise η* | Model H: Φ(0…0) range on the grid | Model V: Φ(0…0) range on the grid | bracket |
|---|---:|---:|---|---|---|---|
| 1of2 | 0.750000 | 0.409062235 | none | +0.011093 to +1.899374 | +0.014862 to +1.931778 | none (never negative) |
| 1of3 | 0.875000 | 0.357989281 | none | +0.006520 to +2.709832 | +0.011369 to +2.868690 | none |
| 1of4 | 0.937500 | 0.320830270 | none | +0.003506 to +3.296932 | +0.007731 to +3.786671 | none |
| 2of4 | 0.687500 | 0.451808471 | none | 0 at all 25 | 0 at all 25 | none |
| (2,1,1) q2 | 0.625000 | 0.459929629 | none | 0 at all 25 | 0 at all 25 | none |
| (2,1,1,1) q2 | 0.750000 | 0.426717458 | none | 0 at all 25 | 0 at all 25 | none |
| (3,2,1,1) q2 | 0.812500 | 0.395245001 | none | 0 at all 25 | 0 at all 25 | none |
| (3,2,1,1) q3 | 0.687500 | 0.442093477 | none | 0 at all 25 | 0 at all 25 | none |

The smallest Φ is at the noisiest point (0.49) for each one-voter-suffices table and the largest at 0.01. The "0" entries are exactly 0.0 in all
250 cells (largest |Φ| 0.0).

## Hypotheses

| | statement | result |
|---|---|---|
| H1 | Model H: specified effect state 0…0 at all 200 grid points | 200/200 — SUPPORTED |
| H2 | Model H: Φ(0…0) ≥ −1e-9 at all 200 points | min 0.0 — SUPPORTED |
| H3 | Model V: Φ(0…0) ≥ −1e-9 at all 200 points | min 0.0 — SUPPORTED |
| H4 | Model H, 1of2/1of3/1of4: Φ > 1e-9 at all 75 points | min +0.003506 (1of4, p = 0.49) — SUPPORTED |
| H5 | if a negative appears, it is on the cause side | not scored: no negative |

Not pre-registered, seen in the results: with hub output noise the one-voter-suffices tables' Φ equals the **cause** side at every grid point; with
voter-copy noise it equals the **effect** side. The five tables that need more than one light voter have Φ exactly 0 at every point under
both kinds of output noise, while under input noise they are positive and then go negative (#1476). Under voter-copy noise 1of3 and 1of4 have the
same Φ at q = 0.25 (0.740343).

## Controls (PASS)

- #1476's 1of2 input-noise bracket: Φ +0.168394151 at η = 0.4090527343749999, −0.133212191 at 0.40906249999999994.
- Model H at p = 0 and Model V at q = 0 equal the noiseless `input_tpm` for all 8 rules.

## Limits

State 0…0 only, ≤ 4 voters, one noise at a time; the grid step is 0.02, so a negative dip narrower than that between grid points would be
missed (the derivation rules one out only for the effect-side, S-alone mechanism). Cause-side negatives in other states are not tested.

Reproduce: `python -m org_frontier.studies.output_noise_onset_equation.study --quick` (formula checks, controls, 4 PyPhi cells, seconds);
`--compute --jobs 2` for all 400 cells (about a minute; cached).
