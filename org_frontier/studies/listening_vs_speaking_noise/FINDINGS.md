# listening_vs_speaking_noise — findings

Hypotheses: [`hypotheses.md`](hypotheses.md), pushed in commit d5a379b3 before `run.py` existed. Every
number below is in [`results/run_output.txt`](results/run_output.txt) and
[`results/results.json`](results/results.json)
(`python -m org_frontier.studies.listening_vs_speaking_noise.run --write`, PyPhi b78d0e342). The
"post hoc" lines in the output were added after the scored run and are not hypotheses; adding them
changed no other line of the output.

**Form.** Canonical AND triad, `S' = W̃ ∧ C̃`, `W' = S`, `C' = S`. u = the mediator misreads a party
(party → mediator link); d = the party mis-copies the mediator (mediator → party link). Grids A
(u_W, u_C), B (u_W, d_C), C (u_W, d_W), 64 cells each.

**Controls: PASS.** C1: no noise gives whole Φ 2.000000, core W+S+C. C2: d_C alone reproduces #1419
(0.05 → 0.879699, 0.1 → 0.763197).

| | verdict | what the run shows |
|---|---|---|
| H1 mirror (grid A) | **SUPPORTED** | largest gap 2.220e-16 |
| H2 a pure-noise link breaks the whole | **SUPPORTED** | whole Φ 0 in every cell with any noise at 0.5 |
| H3 mishearing is cheaper than mis-copying | **REFUTED** | they cost exactly the same: u_W alone and d_W alone give 0.879699, 0.763197, 0.650705, 0.542458, 0.339799, 0.157821 at 0.05–0.4, core S+C both ways |
| H4 ridge for mishearing (grid A) | **SUPPORTED** | every row peaks on u_C = u_W: 1.671429, 1.373755, 1.106198, 0.867932, 0.475718, 0.189385 |
| H5 ridge for mixed kinds (grid B), expected to fail | **REFUTED** (as predicted) | every row peaks at d_C = 0; row 0.05: diagonal 0.835714, max 0.879699 |
| H6 two noises on one party never help (grid C) | **REFUTED** | 12 rises, every one ending on u_W = d_W, e.g. (0.05, 0) 0.879699 → (0.05, 0.05) 1.671429 |

## What it shows

1. **Which way a link points does not matter; which links carry the noise does.** Mishearing a party
   costs exactly what that party's own mis-copying costs (H3). Grid A (the mediator mishears both
   parties) reproduces the #1419 output-noise numbers to six decimals: 0.879699 one-sided at 0.05,
   1.671429 matched at 0.05.
2. **The ridge comes back in two places and vanishes in one.**
   - Grid A, mishearing both parties: ridge (H4).
   - Grid C, both kinds of noise on the same party W (the mediator mishears W *and* W mis-copies the
     mediator): the same ridge with the same whole Φ as grid A (post hoc largest |A − C| 4.441e-16).
     But the core here is S+C in every noisy cell (W+S+C only at no noise): the triad's whole Φ
     rises while W is left out of the core.
   - Grid B, the mediator mishears W while C mis-copies: no ridge. Matched noise is *worse* than
     leaving C clean.
3. **One formula fits every off-diagonal cell (post hoc).** With f(z) = whole Φ for a single noise z,
   every cell with unequal noises in all three grids equals f(larger) × (1 − smaller), to 3.331e-16.
   Grid B follows the same formula on its diagonal too (1.665e-16); grids A and C jump above it on the
   diagonal (largest gap 0.8357, at 0.05). So the ridge is a bonus that appears only when the two
   noisy links are matched in level *and* placed in a balanced way (both into the mediator, both out
   of it as in #1419, or both on one party's loop), not on a path W → S → C.

**Whole Φ, grid B** (rows u_W, columns d_C)

| u_W \ d_C | 0.00 | 0.05 | 0.10 | 0.15 | 0.20 | 0.30 | 0.40 | 0.50 |
|---|---|---|---|---|---|---|---|---|
| 0.00 | 2.000 | 0.880 | 0.763 | 0.651 | 0.542 | 0.340 | 0.158 | 0.000 |
| 0.05 | 0.880 | 0.836 | 0.725 | 0.618 | 0.515 | 0.323 | 0.150 | 0.000 |
| 0.10 | 0.763 | 0.725 | 0.687 | 0.586 | 0.488 | 0.306 | 0.142 | 0.000 |
| 0.15 | 0.651 | 0.618 | 0.586 | 0.553 | 0.461 | 0.289 | 0.134 | 0.000 |
| 0.20 | 0.542 | 0.515 | 0.488 | 0.461 | 0.434 | 0.272 | 0.126 | 0.000 |
| 0.30 | 0.340 | 0.323 | 0.306 | 0.289 | 0.272 | 0.238 | 0.110 | 0.000 |
| 0.40 | 0.158 | 0.150 | 0.142 | 0.134 | 0.126 | 0.110 | 0.095 | 0.000 |
| 0.50 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |

Grids A and C have the same off-diagonal values; their diagonal is 2.000, 1.671, 1.374, 1.106, 0.868,
0.476, 0.189, 0.000.

## Limits

One gate (AND), flip noise only, no mediator output noise. The f(max)(1 − min) fit is post hoc and
was checked only on these 192 cells.

