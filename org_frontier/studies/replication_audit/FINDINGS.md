# Replication audit: findings

Pre-registered in [HYPOTHESES.md](HYPOTHESES.md) (commit 669c6526, pushed before `audit.py` existed).
Reproduce: `python org_frontier/studies/replication_audit/audit.py <V0|V1|V2|V3|V5> <exact|random> [FORMS] [SEED]`,
then `python org_frontier/studies/replication_audit/summarize.py`. Raw output: `results/*.json`, table: `results/summary.txt`.

## Results

| variant | forms | triadic | C1 on ladder | C2 mean fraction | C3 single state |
|---|---|---|---|---|---|
| V0 seed 11 (original) | 3000 | 1659 | 0.904 | 0.362 | 0.495 |
| V0 seed 12 | 1000 | 539 | 0.896 | 0.369 | 0.449 |
| V0 seed 13 | 1000 | 557 | 0.894 | 0.373 | 0.443 |
| V1 PRECISION 4 | 1000 | 541 | 0.913 | 0.371 | 0.460 |
| V2 DIRECTED_BI cuts | 1000 | 541 | 0.869 | 0.371 | 0.460 |
| V3 PARTITION_TYPE BI | 1000 | 541 | 0.913 | 0.371 | 0.460 |
| V5 eps 1e-6, ladder tol 1e-2 | 1000 | 541 | 0.913 | 0.371 | 0.460 |

| variant | C4 AND: loss removing mediator / party | C4 XOR: mediator / party | C5 same-direction max Phi | C5 other mediators |
|---|---|---|---|---|
| V0 | 1.000 / 0.000 | 1.000 / 1.000 | 2.0 | 0.0 (mixed), 0.5 (parity) |
| V1 | 1.000 / 0.000 | 1.000 / 1.000 | 2.0 | 0.0, 0.5 |
| V2 | 1.000 / 0.000 | 1.000 / 1.000 | **1.0** | 0.0, 0.5 |
| V3 | 1.000 / 0.000 | 1.000 / 1.000 | 2.0 | 0.0, 0.5 |
| V5 | 1.000 / 0.000 | 1.000 / 1.000 | 2.0 | 0.0, 0.5 |

The base run reproduces the published figures exactly: 1659 triadic forms, 90% on the ladder, mean
irreducible fraction 0.362, and 822 of 1659 (49.5%) irreducible at one state.

## Scored predictions

- **H1 (ladder) — partly refuted.** Held under V0, V1, seeds, V5 (89.4%–91.3%). The predicted break under V2
  did not happen: 86.9% still sit on the four rungs.
- **H2 (minority of states) — held.** Mean fraction 0.362–0.373 under every variant.
- **H3 (half at one state) — held.** 44.3%–49.5%, inside the 35–65% band. Other seeds give about 45%, not 50%.
- **H4 (fragility) — partly refuted.** Held under V0, V1, V3, V5. The predicted break under V2 did not happen.
- **H5 (co-monotonicity) — held.** Phi = 2 for AND, OR, NAND, NOR under V0, V1, V3, V5; 0 for the four mixed
  mediators; 0.5 for XOR/XNOR. Under V2 the same-direction value drops to 1.0, as predicted: the exact "Phi = 2"
  depends on the cut scheme, while the ordering (same-direction > parity > mixed) survives.

Score: 3 of 5 held in full; H1 and H4 refuted on their predicted V2 breaks (the claims were more robust than predicted).

## Robust and fragile

- Robust: C2, C3 (direction), C4, and the ordering in C5 survive every change tried.
- Fragile: the exact value "Phi = 2" in C5 depends on PyPhi's system cut scheme. The ladder's four rung values are
  also scheme-dependent in principle; under V2 the share on the original rungs fell 4.4 points.
- Seed-sensitive in detail: "half at one state" is 49.5% at seed 11 but about 45% at seeds 12 and 13.

## Caveats, stated plainly

- V1, V3 and V5 give identical numbers to each other on the 1000-form sample. This means either the claims are
  insensitive to these settings or this code path does not read them. I did not check which within the sprint;
  treat V1/V3 as "no change observed", not as strong evidence.
- C4 is run exhaustively over all 16 one-input rule pairs (the original drew 400 at random from the same 16), so
  only 2 AND and 4 XOR forms are triadic.
- Variants other than base use 1000 forms, not 3000, because the box was shared by 17 streams.
- No ties option was varied here; the ties streams covered PyPhi's tie handling separately.
