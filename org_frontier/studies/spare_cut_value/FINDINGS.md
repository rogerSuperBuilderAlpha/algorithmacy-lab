# Findings: how much a one-person cut costs, when it is not free

Pinned PyPhi b78d0e342d37175cbd55cf35a6d52ae035b4c50f (`results.json`: 1.2.1.dev1470+gb78d0e342). Pre-registration commit acc2d0f8911970115ab49c41d536b06a016cd34c. All numbers from `results/results.json`. Fresh official grid: p in {0.09, 0.18, 0.28, 0.38} × q in {0.11, 0.16, 0.24, 0.33}, sixteen pairings, none used in the exploratory probes, in `spare_person_cut`, or in `cause_effect_link_cuts`; for each, m = 2, 3, 4, 5, the k = m all-on network and the k = 1 all-off twin (128 networks). Named cuts: every outgoing cell of the first s people, including people-to-people cells, for s = 1 and (when m ≥ 3) s = 2; and the same cuts with only the people→hub cells.

| | Bar (pre-registered) | Result |
|---|---|---|
| C1 system phi equals `system_phi_closed_form` (≤ 1e-6), 128 networks | 128/128 | 128/128; largest difference 1.9e-15 |
| C2 the new formula equals `cause_effect_link_cuts.value` for all-on k = m, Eh = (), S = the first s people, side = effect (≤ 1e-6), 112 algebraic checks | 112/112 | 112/112; largest difference 2.2e-16 |
| H1 one-person full named cut equals the formula (≤ 1e-6), 128 networks | 128/128 | 128/128; largest difference 9.4e-16 |
| H2 two-person full named cut equals the formula (≤ 1e-6), 96 networks | 96/96 | 96/96; largest difference 1.7e-15 |
| H3 people→hub-only cut equals the full named cut (≤ 1e-6): s = 1 (128) and s = 2 (96) | 128/128 and 96/96 | 128/128 and 96/96; every difference was exactly 0.0 |
| H4 all-on and all-off twins have the same one-person effect (64 pairs) and, when m ≥ 3, the same two-person effect (48 pairs) (≤ 1e-6) | 64/64 and 48/48 | 64/64 and 48/48; largest differences 1.1e-15 and 1.6e-15 |

Both controls and all four hypotheses held in every cell. No bar was missed. None is refuted.

## What the derivation says (confirmed)

In the all-on state with a hub that needs everyone, a cut of s people's outgoing links is the people→hub link set of size s. The people-to-people cells in the named cut do not change the score, because people do not listen to each other. The effect-side rule of `cause_effect_link_cuts` then gives:

- a = (1-q)^m, P = (1-p) a, rho = 2^{-s}, lam = rho(1-2p)+p,
- effect = P log2((1-p)/lam).

For s = 1 this is P log2(2(1-p)). The 0/1 swap sends the k = 1 all-off network to the same formula at the same (p, q).

Smallest one-person effect on the grid: 0.025978 (m = 5, p = 0.38, q = 0.33, both twins). Largest: 0.622736 (m = 2, p = 0.09, q = 0.11). Smallest two-person effect: 0.041416 (same noisiest five-person cell). Largest: 1.042570 (m = 3, p = 0.09, q = 0.11).

Worked examples, mid-range setting p = 0.18, q = 0.16:

- Four people, needs all four, all-on (and the all-off twin, same numbers): system phi 0.441594, one-person effect 0.291370, two-person effect 0.518520. The two-person cut is more expensive than the system's phi, which is the cheaper family cut, a different cut.
- Three people, needs all three, all-on: system 0.648801, one-person 0.346868, two-person 0.617285.
- At the noisiest official cell, five people: system 0.032949, one-person 0.025978, two-person 0.041416 (again the two-person cut is above the system's phi).

## Disclosure

- The formula matches the already-published `spare_person_cut` results on that study's official grid, to float precision (128 one-person twin cuts, max difference 6.7e-16; 96 two-person, max 1.4e-15). That is a post-hoc reading of a published file, not a new run, and those (p, q) cells are not on this grid.
- Exploratory PyPhi probes at four (p, q) that are *not* on this grid — (0.12, 0.21) for m = 2, 3, 4; (0.31, 0.09) for m = 3; (0.22, 0.27) for m = 4; and (0.40, 0.30) for m = 3 and m = 5 — both twins, s = 1 and (where m ≥ 3) s = 2, both the full named cut and the people→hub-only cut, were run before pre-registration and are described in hypotheses.md. They matched to float precision, and the two cuts agreed exactly. No cell of this official grid had been run.
- `run.py` and `__init__.py` were written after the pre-registration commit and before the official grid; they are not part of the pre-registered files. `run.py` was not changed after the official run.
- This uses the effect-side rule of `cause_effect_link_cuts` (all-on, hub↔people links) and applies it to the named people-outgoing cuts of `spare_person_cut`, including the all-off twin and the people-to-people cells. It is not a repeat of either study's official grid.

## Limits

- Uniform states only, and only the two twin cases where the one-person cut is not free. Free cuts were already shown to have effect 0 in `spare_person_cut`.
- One family of systems: a threshold hub and its people, with the same noise in both directions. Uneven rates and mixed states are not tested here.
- I do not register a cause-side formula for this named cut, only the effect value.

## Reproduce

```sh
python org_frontier/studies/spare_cut_value/run.py --quick           # CI: three named networks at p=0.18 q=0.16, about 4 seconds
python org_frontier/studies/spare_cut_value/run.py --write --jobs 4  # full grid (128 networks), about 2 minutes
python org_frontier/studies/spare_cut_value/gen_predictions.py       # regenerate predictions.json from laws.py (no PyPhi)
```
