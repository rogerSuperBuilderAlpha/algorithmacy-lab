# Hypotheses: the leftover unit and the peel costs still hold at six platforms

Fixed before any six-platform leftover-unit or six-platform free-cut system is built or scored. Written 2026-11-30.

## Gap

The leftover unit m × log2(2^r / (2^r − 1)), with r = k + 1, has been tested at one, two, three, and four platforms, and with several Family B listener rules. The peel costs of the free-cut model — incoming-only cause φ = k, outgoing-only cause φ = k, both-ways cause φ = 2k — have been tested at two, three, four, and five platforms. Neither family has been tested at six platforms.

## Peek (disclosed)

No six-platform leftover-unit system and no six-platform free-cut system has been built or scored. This note only re-reads the already-published leftover-unit and peel formulas and the already-known partition counts at smaller sizes (6 people: 7,896 partitions; 7 people: 61,888 partitions). Those re-readings are not new tests.

## Derivation (written before any six-platform system is scored)

The leftover-unit argument does not use the number of platforms except as r = k + 1. With six platforms and one off XOR listener on P1, the cheapest cut should isolate only P1, leaving a leftover group of r = 7 people (P2..P6, A, and E1). The isolated platform is an AND of those 7 inputs, all of them noised, so the forward-looking score should be log2(2^7 / (2^7 − 1)) = log2(128/127). With two off XOR listeners on P1 and P2, the cheapest cut should isolate P1 and P2, with the same leftover size r = 7, and the score should be 2 × log2(128/127).

The peel-cost argument also does not use the number of platforms except as the count k of AND-rules that read P1 (the other platforms and the hub). At six platforms, with one listener on each platform, the outgoing-only cut of {P1, E1} should have cause φ = 6, and cutting both ways should have cause φ = 12. The incoming-only cut should also have cause φ = 6, as already derived in `cause_scale_with_platforms`.

## Computability

A six-platform leftover-unit system with one listener has 8 people. A full partition scan at 7 people was already computable (61,888 partitions, on the order of a minute or two). The 8-person scan is expected to be several times larger, on the order of ten to twenty minutes. A two-listener leftover-unit system has 9 people; that scan may be several million partitions and may not finish in time. A six-platform free-cut system with six listeners has 13 people; only three directed cuts are scored, but the intact system information may be slow.

Protocol, fixed before any of these systems is built:

- Leftover k = 6, m = 1: attempt a full partition scan. If the intact calculation plus the scan does not finish in 45 minutes, stop the scan and evaluate only these targeted cuts: isolate P1 (incoming-only, the predicted cheapest cut); isolate P2; isolate A; isolate P1 and E1 together; all singletons. In that case H1 is about the raw φ of the targeted leftover-unit cut, and the report will say that a full cheapest-cut search was not completed.
- Leftover k = 6, m = 2: attempt a full scan only if the k = 6, m = 1 full scan finished in under 20 minutes. Otherwise evaluate only these targeted cuts: isolate P1 and P2; isolate only P1; isolate P1, P2, and P3; all singletons. H2 is then about the raw φ of the targeted leftover-unit cut, with the same disclosure.
- Peel k = 6: attempt the intact calculation plus the three directed cuts of {P1, E1}. If the intact calculation does not return in 30 minutes, H3 is marked not computable and is not counted as a test.

## Systems

(1) k = 6 platforms, m = 1 XOR listener on P1 (no listeners on P2..P6). Nodes (P1, P2, P3, P4, P5, P6, A, E1). Each platform is the AND of A, the other five platforms, and its own listener if it has one. A is the AND of the six platforms. E1 is the XOR of P1 and A. State (1, 1, 1, 1, 1, 1, 1, 0). Leftover group after isolating P1 would be {P2, P3, P4, P5, P6, A, E1}, so r = 7. Full partition scan if computable as above; reported value = PyPhi's choice, or the targeted leftover-unit cut if a full scan is not completed.

(2) k = 6 platforms, m = 2 XOR listeners on P1 and P2 (no listeners on P3..P6). Nodes (P1, P2, P3, P4, P5, P6, A, E1, E2). Same rules as (1), with E2 the XOR of P2 and A. State (1, 1, 1, 1, 1, 1, 1, 0, 0). Leftover group after isolating P1 and P2 would be {P3, P4, P5, P6, A, E1, E2}, so r = 7. Full scan or targeted cuts as above.

(3) k = 6 platforms, listeners (NOR, XOR, XOR, XOR, XOR, XOR). Nodes (P1..P6, A, E1..E6). State (1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0). The three directed cuts of {P1, E1} against the rest, if computable as above. No full partition scan.

Controls: m = 2 AND-rule listeners, all-ones whole φ 2.0; the already-published k = 3, one-XOR-listener leftover-unit system, whole φ = log2(16/15) (to 1e-9), with P1 a singleton and P2, P3 not singletons; the already-run k = 3 S3 free-cut system (XOR, XOR, NOR) incoming-only cause φ = 3, raw φ = 0, and effect φ = 0 (to 1e-9). Stop as written if any of these fails. The two published systems are reproductions, not new tests.

## Predictions

- H1: system (1) has whole φ = log2(128/127) (to 1e-9). If a full scan completes, the chosen cut has P1 as a singleton part and does not have P2, P3, P4, P5, or P6 as a singleton part. If only targeted cuts are scored, the isolate-P1 cut has raw φ = log2(128/127) (to 1e-9), and that is the prediction that is counted.
- H2: system (2) has whole φ = 2 × log2(128/127) (to 1e-9). If a full scan completes, the chosen cut has P1 and P2 as singleton parts and does not have P3, P4, P5, or P6 as a singleton part. If only targeted cuts are scored, the isolate-P1-and-P2 cut has raw φ = 2 × log2(128/127) (to 1e-9), and that is the prediction that is counted.
- H3: if system (3) is computable, the incoming-only and outgoing-only directed cuts have cause φ = 6, and the both-ways cut has cause φ = 12 (to 1e-9). If it is not computable, H3 is not counted as a test.
