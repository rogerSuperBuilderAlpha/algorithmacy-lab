# asymmetric_noise_gates — findings

Hypotheses: [`hypotheses.md`](hypotheses.md), pushed in commit 2256b56b before `run.py` existed. Every
number below is in [`results/run_output.txt`](results/run_output.txt) and
[`results/results.json`](results/results.json)
(`python -m org_frontier.studies.asymmetric_noise_gates.run --write`, PyPhi b78d0e342).

**Form.** `W' = S`, `C' = S`, mediator S is AND, OR, XOR or MAJ(W, S, C); flip noise η_W on W and
η_C on C, 8 × 8 grid, η_S = 0 (256 cells).

**Control C1: PASS.** AND reproduces #1419 exactly: (0, 0) 2.000000, (0.05, 0.05) 1.671429,
(0, 0.05) 0.879699 (largest difference from #1419's grid over all 64 cells: 0.0).

| | verdict | what the run shows |
|---|---|---|
| H1 OR = AND | **SUPPORTED** | largest whole-or-core difference over 64 cells 4.441e-16 |
| H2 mirror (XOR, MAJ) | **SUPPORTED** | largest gap 3.331e-16 |
| H3 a pure-noise party breaks the whole | **SUPPORTED** | whole Φ 0 in every cell with η = 0.5, all four gates |
| H4 XOR keeps the ridge | **REFUTED** | rows 0.05–0.2 peak at η_C = 0 (0.500000), not on the diagonal (e.g. row 0.05: 0.498619); rows 0.3 and 0.4 peak on the diagonal (0.410102, 0.182101) |
| H5 MAJ keeps the ridge | **SUPPORTED** | every row peaks on the diagonal (1.671429, 1.373755, 1.106198, 0.867932, 0.475718, 0.189385) |
| H6 XOR needs noise | **REFUTED** | noiseless XOR already has whole Φ 0.500000 (4 irreducible states); 49 of 64 cells are > 0 |

## What it shows

1. **The ridge belongs to the "needs both" and "needs either" gates, not to triads in general.** AND,
   OR and majority all peak where the two parties are equally noisy, with the same numbers: OR equals
   AND to 4.4e-16, and post hoc, majority's whole Φ equals AND's in all 64 cells (largest
   difference 0.0). Majority differs only in its core: the full triad W+S+C is the core in 14 of 64
   cells for MAJ against 6 for AND and 7 for OR.
2. **XOR (an app that flags disagreement) shrugs off one careless party.** With one party clean, XOR's
   whole Φ stays at 0.500000 while the other party's noise goes from 0 to 0.2; it falls only at 0.3
   (0.242713). Matching the noise does not help there: both at 0.05 gives 0.498619, below the 0.500000
   of (0.05, 0). The ridge reappears only at heavy noise (0.3 and 0.4).
3. **XOR's triad is weak but sturdy.** XOR never exceeds 0.500000 (AND reaches 2.000000), but its core
   is the full triad W+S+C in all 49 cells where whole Φ > 0. AND's core is the full triad in only 6.
4. Post hoc count of rises (Φ going up as η_C goes up, η_W fixed): AND 6, OR 6, MAJ 6, XOR 2.

**XOR whole Φ** (rows η_W, columns η_C)

| η_W \ η_C | 0.00 | 0.05 | 0.10 | 0.15 | 0.20 | 0.30 | 0.40 | 0.50 |
|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.500 | 0.500 | 0.500 | 0.500 | 0.500 | 0.243 | 0.132 | 0.000 |
| 0.05 | 0.500 | 0.499 | 0.497 | 0.495 | 0.494 | 0.237 | 0.127 | 0.000 |
| 0.10 | 0.500 | 0.497 | 0.494 | 0.490 | 0.486 | 0.232 | 0.122 | 0.000 |
| 0.15 | 0.500 | 0.495 | 0.490 | 0.485 | 0.479 | 0.226 | 0.118 | 0.000 |
| 0.20 | 0.500 | 0.494 | 0.486 | 0.479 | 0.471 | 0.219 | 0.113 | 0.000 |
| 0.30 | 0.243 | 0.237 | 0.232 | 0.226 | 0.219 | 0.410 | 0.102 | 0.000 |
| 0.40 | 0.132 | 0.127 | 0.122 | 0.118 | 0.113 | 0.102 | 0.182 | 0.000 |
| 0.50 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |

The AND, OR and MAJ grids are the η_S = 0 table in
[`asymmetric_party_noise/FINDINGS.md`](../asymmetric_party_noise/FINDINGS.md) (PR #1419), cell for cell.

## Limits

Three-node triads, two-input gates plus one three-input majority, flip noise on the parties only
(η_S = 0). H6 rested on a wrong argument: noisy-free XOR does settle with the two parties agreeing,
but that settled state still carries Φ 0.5.

