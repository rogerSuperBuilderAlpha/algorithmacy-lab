# input_noise_onset_five_party (FS-39) — findings

Exact IIT 4.0 whole-system Φ (`new_big_phi.sia` on all nodes), PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), `--jobs 2`,
`/workspace/obgs-venv`. **Disclosure:** that venv has a one-file stub `graphillion` (exposing only `setset`); system Φ does not use Graphillion's
relation enumeration, and controls C1–C4 pass. Hypotheses committed first (`e7bb0059`).

**Second disclosure (interrupted first run, trimmed design).** The first full run (the design in the original `hypotheses.md`: 15 tables × 21 rates × 4
states, no checkpointing) was still in its grid after 37 minutes, because a positive-Φ five-voter state costs about 15 s per call (negative or zero states
0.3 s). It had produced no scored output (only the two quick controls) and was stopped by me. **Amendment 1** (committed before the rerun, `ac07aaa7`)
trimmed the design: five-voter tables are evaluated directly only at states 000000 and 100000 (011111 and 111111 follow by bit-flip duality from the
dual table); direct tables are 1of5, 2of5, 3of5, (2,1,1,1,1) q2 and q3 and the self-dual (3,1,1,1,1) q4 and (2,2,1,1,1) q4 (4of5 and 5of5 only in C3);
rates are a 0.02 grid from 0.26 (1of5 from 0.22) to 0.48, plus 0.49 and 0.50, and only 0.30, 0.40, 0.45, 0.49 for the three self-dual tables; the #1460
controls are re-bisected from #1460's grid neighbours instead of re-gridded. The rerun (`study.py` pushed before it, `8d8e5906`) caches every Φ to disk;
it took 1349 s at `--jobs 2`. The 4-voter grid and the unevaluated states of the five-voter tables are therefore **not** rechecked here; this
study's claims about "all negatives" cover the 166 grid states plus the bisection states it evaluated. Output: `results/run_output.txt`; data: `results/results.json`.

**Scores: H1–H8 all SUPPORTED** (8 of 8). Controls PASS: C1 (six #1460 onsets reproduced to the printed digit), C2 (#1465 values), C3 (1of5 vs 5of5 and 3of5 vs
its bit flip, all four states at η = 0.30, 0.40, 0.45: max difference 8.99e-15), C4 (Φ = 0 at η = 0.50 in all 8 evaluated states).

## The five-voter onsets

State 0…0 unless marked; interval = bisected to ≤ 1e-5 (the upper end is the first negative rate).

| table | voters | onset interval | Φ below → above the onset | cause φ below → above | effect φ below → above |
|---|---:|---|---|---|---|
| 1of2 | 2 | (0.409053, 0.409062] | 0.168394 → −0.133212 | 0.168394 → 0.168372 | 0.168394 → −0.133212 |
| 1of3 | 3 | (0.357988, 0.357998] | 0.286327 → −0.184418 | | |
| 1of4 | 4 | (0.320830, 0.320840] | 0.376048 → −0.198396 | | |
| **1of5** | 5 | **(0.291641, 0.291650]** | 0.448147 → −0.195207 | 0.448147 → 0.448098 | 0.448147 → −0.195207 |
| 2of4 | 4 | (0.451807, 0.451816] | 0.005812 → −0.102734 | | |
| **2of5** | 5 | **(0.416768, 0.416777]** | 0.006933 → −0.160975 | 0.006933 → 0.036968 | 0.041598 → −0.160975 |
| (2,1,1) q2 | 3 | (0.459922, 0.459932] | 0.004844 → −0.070258 | | |
| (2,1,1,1) q2 | 4 | (0.426709, 0.426719] | 0.007642 → −0.133210 | | |
| **(2,1,1,1,1) q2** | 5 | **(0.398633, 0.398643]** | 0.007979 → −0.173409 | 0.007979 → 0.050433 | 0.039896 → −0.173409 |
| **(2,1,1,1,1) q3** | 5 | **(0.469248, 0.469258]** | 0.000956 → −0.070242 | 0.000956 → 0.006505 | 0.011475 → −0.070242 |

State 100000 crosses in the very same interval as 000000 for 1of5 (Φ 0.000070 → −0.195207), 2of5 (0.000786 → −0.160975), (2,1,1,1,1) q2 (0.000623 → −0.173409)
and q3 (0.000537 → −0.070242).

**How the onset moves with the number of voters.**
- (2,1,…,1) q2: 0.459932 (3 voters), 0.426719 (4), 0.398643 (5). Steps: 0.033213, then 0.028076. The five-voter onset is at η ≈ 0.3986, so #1465's 0.35 → 0.40
  bracket was right: it is just under 0.40.
- 1-of-n: 0.409062, 0.357998, 0.320840, 0.291650 for n = 2, 3, 4, 5. Steps: 0.051064, 0.037158, 0.029189. Each step is smaller than the one before.
- The unanimous hub always goes negative first, by 0.1019 (n = 3), 0.1059 (4) and 0.1070 (5).

**Why it starts.** At the upper end of each of the 14 bisected intervals the weakest cut is S alone | all voters and only the effect side is negative; the cause
side stays positive through the crossing. The 56 negative states evaluated in the grid are all effect-side.

## Self-dual tables

3of5, (3,1,1,1,1) q4 and (2,2,1,1,1) q4 are never negative at any evaluated state below η = 0.50: 30 states, smallest Φ 0.000113. (Their other two states are the bit flips
of the evaluated ones; this is checked exactly for 3of5 in C3.) (2,1,1,1,1) q3, whose dual is q4, is not self-dual and does go negative, at η ≈ 0.4692.

## Hypotheses

- **H1 SUPPORTED.** (2,1,1,1,1) q2 onset (0.398633, 0.398643] ⊂ (0.3935, 0.4000).
- **H2 SUPPORTED.** 100000 crosses in the identical interval.
- **H3 SUPPORTED.** 1-of-n onsets 0.409062 > 0.357998 > 0.320840 > 0.291650; step 4→5 (0.029189) < step 3→4 (0.037158); 1of5 onset above 0.283692.
- **H4 SUPPORTED.** 14 of 14 onsets are effect-side (effect φ < 0, cause φ ≥ 0) with the S-alone cut; all 56 evaluated negatives are effect-side.
- **H5 SUPPORTED.** 0 negatives in 30 self-dual states.
- **H6 SUPPORTED.** 2of5 onset 0.416777 < 2of4's 0.451816.
- **H7 SUPPORTED.** (2,1,1,1,1) q3 has 4 negative grid states (000000 and 100000 at two rates), onset (0.469248, 0.469258].
- **H8 SUPPORTED.** 1of3 < (2,1,1) q2, 1of4 < (2,1,1,1) q2, 1of5 < (2,1,1,1,1) q2.

## What this means

The input-noise negative arrives earlier the more voters there are, for both the unanimous and the weighted hubs, and the gaps between successive voter counts shrink. The
mechanism and sign stay the same at five voters: the effect side turns negative when the cut S | everyone takes over, and the cause side does not. Hubs whose truth table is its own
mirror image (majority-type) never turn negative below η = 0.50.

## Limits

Five voters at most (a six-voter Φ costs 132 s per call); coarse rates away from the onset and only two states per five-voter table (Amendment 1); the four-voter grid of #1460 and the
states 011111 and 111111 of the five-voter tables were not recomputed except in C3. No closed form for the onsets; the shrinking steps are an observation on 3–5 voters.
