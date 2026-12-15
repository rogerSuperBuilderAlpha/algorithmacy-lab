# asymmetric_party_noise — findings

Hypotheses: [`hypotheses.md`](hypotheses.md), fixed on 7 Dec 2026 in commit fbfe9e6e before `run.py`
existed, and pushed unchanged as the first commit of this branch. Every number below is in
[`results/run_output.txt`](results/run_output.txt) and [`results/results.json`](results/results.json)
(`python -m org_frontier.studies.asymmetric_party_noise.run --write`, PyPhi b78d0e342).

**Form.** Canonical triad `S' = W∧C, W' = S, C' = S`; flip noise η_W on W, η_C on C, η_S on S;
8 × 8 grid of party noise at η_S = 0 and η_S = 0.1 (128 cells).

**Control C1: PASS.** No noise: whole Φ 2.000000, core W+S+C.

| | verdict | what the run shows |
|---|---|---|
| H1 mirror | **SUPPORTED** | Φ(η_W, η_C) = Φ(η_C, η_W), whole and core, all 128 cells |
| H2 a pure-noise party breaks the whole | **SUPPORTED** | whole Φ 0 in every cell with η_W or η_C = 0.5 |
| H3 spread noise beats piled noise | **SUPPORTED** | sum 0.2: (0.1, 0.1) 1.373755 vs (0.05, 0.15) 0.618169 vs (0, 0.2) 0.542458; sum 0.4: (0.2, 0.2) 0.867932 vs (0.1, 0.3) 0.305819 vs (0, 0.4) 0.157821 |
| H4 more noise never helps | **REFUTED** | 12 rises at η_S = 0, and every one ends on η_W = η_C, e.g. (0.05, 0) 0.879699 → (0.05, 0.05) 1.671429 |
| H5 the core drops the noisy party | **SUPPORTED** | (0, 0.4): core W+S, Φ 2.000000 |

## What it shows

1. **Matched noise counts for more than the amount.** At η_S = 0 the whole-system Φ has a ridge
   along η_W = η_C. Off the ridge it falls by half or more at once: one party with 5% noise and the
   other with none gives 0.879699; both at 5% gives 1.671429. Adding noise to the cleaner party,
   up to the other's level, *raises* Φ every time the grid allows it (all 12 rises).
2. **Off the ridge the triad is not the core.** At η_S = 0 the core is W+S+C only on the diagonal
   (0 to 0.3); everywhere else it is the mediator plus the cleaner party.
3. **Mediator noise widens the ridge into a block.** At η_S = 0.1, whole Φ is 1.188722 for
   (0, 0), (0, 0.05), (0, 0.1) and their mirrors, and the core stays W+S+C for every cell with both
   party noises at or below 0.1. Once one party is noisier than the mediator (0.15 and up) and the
   two parties are unequal, Φ drops by half or more and the core becomes the mediator plus the
   cleaner party. Equal party noise keeps the core W+S+C up to 0.4.

**Whole Φ, η_S = 0** (rows η_W, columns η_C)

| η_W \ η_C | 0.00 | 0.05 | 0.10 | 0.15 | 0.20 | 0.30 | 0.40 | 0.50 |
|---|---|---|---|---|---|---|---|---|
| 0.00 | 2.000 | 0.880 | 0.763 | 0.651 | 0.542 | 0.340 | 0.158 | 0.000 |
| 0.05 | 0.880 | 1.671 | 0.725 | 0.618 | 0.515 | 0.323 | 0.150 | 0.000 |
| 0.10 | 0.763 | 0.725 | 1.374 | 0.586 | 0.488 | 0.306 | 0.142 | 0.000 |
| 0.15 | 0.651 | 0.618 | 0.586 | 1.106 | 0.461 | 0.289 | 0.134 | 0.000 |
| 0.20 | 0.542 | 0.515 | 0.488 | 0.461 | 0.868 | 0.272 | 0.126 | 0.000 |
| 0.30 | 0.340 | 0.323 | 0.306 | 0.289 | 0.272 | 0.476 | 0.110 | 0.000 |
| 0.40 | 0.158 | 0.150 | 0.142 | 0.134 | 0.126 | 0.110 | 0.189 | 0.000 |
| 0.50 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |

**Whole Φ, η_S = 0.1** (rows η_W, columns η_C)

| η_W \ η_C | 0.00 | 0.05 | 0.10 | 0.15 | 0.20 | 0.30 | 0.40 | 0.50 |
|---|---|---|---|---|---|---|---|---|
| 0.00 | 1.189 | 1.189 | 1.189 | 0.574 | 0.488 | 0.306 | 0.142 | 0.000 |
| 0.05 | 1.189 | 1.185 | 1.182 | 0.556 | 0.464 | 0.291 | 0.135 | 0.000 |
| 0.10 | 1.189 | 1.182 | 1.155 | 0.527 | 0.439 | 0.275 | 0.128 | 0.000 |
| 0.15 | 0.574 | 0.556 | 0.527 | 0.996 | 0.415 | 0.260 | 0.121 | 0.000 |
| 0.20 | 0.488 | 0.464 | 0.439 | 0.415 | 0.781 | 0.245 | 0.114 | 0.000 |
| 0.30 | 0.306 | 0.291 | 0.275 | 0.260 | 0.245 | 0.428 | 0.099 | 0.000 |
| 0.40 | 0.142 | 0.135 | 0.128 | 0.121 | 0.114 | 0.099 | 0.170 | 0.000 |
| 0.50 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |

## Limits

One form (the AND triad), flip noise only, two mediator noise levels. The ridge was not tested on
other gates or with more parties.
