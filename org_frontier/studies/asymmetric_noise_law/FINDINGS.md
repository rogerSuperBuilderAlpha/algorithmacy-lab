# Findings: when the two kinds of noise are uneven, the same formula still works

Pinned PyPhi b78d0e342d37175cbd55cf35a6d52ae035b4c50f (`results.json`: 1.2.1.dev1470+gb78d0e342). Pre-registration commit 299c157ef53c7bf45bfe0b0893d622d15d459a9d. All numbers from `results/results.json`. Fresh official grid: eight 4-tuples of (p10, p01, q10, q01), none used in the exploratory probes; for each, m = 2, 3, 4, 5, the k = m all-on network, the k = 1 all-off twin, and the k = m-1 all-on zero (96 networks).

The two symmetric controls are (0.11, 0.11, 0.13, 0.13) and (0.27, 0.27, 0.19, 0.19). The six uneven settings are commit-asymmetric (0.07, 0.24, 0.13, 0.13) and its flip, people-asymmetric (0.11, 0.11, 0.08, 0.25) and its flip, and both uneven (0.07, 0.24, 0.08, 0.25) and its flip.

| | Bar (pre-registered) | Result |
|---|---|---|
| C1 two symmetric settings, m = 2..5, all-on k = m: system phi equals the old `system_phi_closed_form` law (≤ 1e-6), 8 cells | 8/8 | 8/8; largest difference 4.4e-16 |
| C2 those same 8 cells: the new formula equals the old law and the observed phi (≤ 1e-6) | 8/8 | 8/8; new vs old at most 8.3e-17; new vs observed at most 4.4e-16 |
| H1 all-on closed form: system phi equals the new formula (≤ 1e-6) and the reported cut is the predicted family, 32 cells | 32/32 phi; 32/32 family | 32/32 and 32/32; largest phi difference 4.4e-16; 29 people→hub, 3 hub→people, as predicted |
| H2 all-off twin: system phi equals the new formula with the four rates flipped (≤ 1e-6) and the reported cut is the family that formula names, 32 cells | 32/32 phi; 32/32 family | 32/32 and 32/32; largest phi difference 1.9e-15 |
| H3 binding: in those 64 twin cells, the smaller of the reported cut's cause and effect values is cause iff D > 1, and the two values match P min(1, 1/D) times the winning family's length (≤ 1e-6) | 64/64 | 64/64; largest difference 7.1e-15; 44 bind on the cause side and 20 on the effect side (22 and 10 among the 32 all-on twins, and the same counts after the rate swap) |
| H4 free-cut zeros: k = m-1 all-on has system phi 0 (≤ 1e-9), 32 cells | 32/32 | 32/32; every cell was exactly 0.0 |

Both controls and all four hypotheses held in every cell. No bar was missed. None is refuted.

## What the derivation says (confirmed)

A cut of a link replaces that source with a fair coin, *then* the receiver's own channel still applies. So a cut hub→person link makes the chance the person is on equal to q_cut = ((1-q10) + q01) / 2, which is 1/2 only when the two people-rates are equal. For the all-on state and a hub that needs everyone (k = m):

- a = (1-q10)^m, P = (1-p10) a, r = 2^{-m}, h = r(1-p10) + (1-r)p01, D = 2^m h (a + q01^m),
- Lh = log2((1-q10) / q_cut), Ls = log2((1-p10) / h),
- system phi = P min(1, 1/D) min(m Lh, Ls). The reported family is hub→people iff m Lh < Ls. Cause binds iff D > 1.

When p01 = p10 and q01 = q10, q_cut is 1/2 and this is exactly `system_phi_closed_form`. The 0/1 swap sends the k = 1 all-off network to this same formula with the four rates flipped. The free-cut rule of `spare_person_cut` does not use the rates: system phi is 0 when the one-person cut is free (here, the k = m-1 all-on zeros).

Smallest twin phi on the grid: 0.109030 (m = 5, k = 5, all-on, and its all-off twin, at the noisier symmetric control 0.27, 0.27, 0.19, 0.19). Largest: 1.153316 (m = 4, all-on at 0.24, 0.07, 0.13, 0.13; the all-off twin of the flipped rates is the same number).

Worked examples, three people:

- Symmetric (0.11, 0.11, 0.13, 0.13), needs all three, all-on (and the all-off twin, same number because the two directions are equal): system phi 1.122531, family people→hub.
- Both uneven (0.07, 0.24, 0.08, 0.25), needs all three, all-on: 0.527900, people→hub. The all-off twin is 0.731712, which equals the all-on score of the flipped rates, not of this same 4-tuple — the two directions are not equal, so the twin is the flipped-rate copy, not a copy of the same-rate all-on number.
- People uneven (0.11, 0.11, 0.08, 0.25), needs all three, all-on: 1.029958, family hub→people (one of the three all-on cells where that family is cheaper; the other two are m = 2 at the same people rates, and m = 2 at commit-flipped 0.24, 0.07, 0.13, 0.13).
- The spare-on zero, needs two, all-on, at each of those settings: system phi 0.

For people rates (0.08, 0.25), q_cut = 0.585, not 1/2. That is why Lh is log2((1-0.08)/0.585) rather than log2(2(1-0.08)), and why the hub→people family can be the cheaper one.

## Disclosure

- Exploratory PyPhi probes at six 4-tuples that are *not* on this grid — (0.12, 0.12, 0.18, 0.18), (0.08, 0.25, 0.15, 0.15), (0.10, 0.10, 0.05, 0.30), (0.08, 0.22, 0.12, 0.28), (0.05, 0.40, 0.06, 0.35), and the one-way people channel (0.10, 0.10, 0.20, 0.00) — on m = 2, 3, 4 and (for one setting) m = 5, plus four zero cells at m = 3, were run before pre-registration and are described in hypotheses.md. The first formula I tried used the symmetric Lh = log2(2(1-q10)), which treats a cut hub→person link as a fair coin *after* the people channel. It missed whenever q10 ≠ q01 and the hub→people family was cheaper, or was mis-predicted. Once Lh used q_cut as above, those probes matched to float precision. No cell of this official grid had been run.
- `run.py` and `__init__.py` were written after the pre-registration commit and before the official grid; they are not part of the pre-registered files. `run.py` was not changed after the official run.
- This is not a repeat of `asymmetric_relay` or `asymmetric_sides`, which are about relays and two-sided platforms, not this threshold-hub closed form.

## Limits

- Uniform states only (all on, or all off). Mixed states are not tested.
- One family of systems: a threshold hub and its people. I only tested m = 2..5.
- The free-cut check here is the k = m-1 all-on zero at each official setting, not a re-run of the full named-cut grid of `spare_person_cut` under uneven rates. The rule itself does not use the rates, and all 32 of those zeros were exactly 0.
- I do not register a closed form for the *value* of a non-free one-person cut.

## Reproduce

```sh
python org_frontier/studies/asymmetric_noise_law/run.py --quick           # CI: three named networks, about 2 seconds
python org_frontier/studies/asymmetric_noise_law/run.py --write --jobs 4  # full grid (96 networks), about 1–2 minutes
python org_frontier/studies/asymmetric_noise_law/gen_predictions.py       # regenerate predictions.json from laws.py (no PyPhi)
```
