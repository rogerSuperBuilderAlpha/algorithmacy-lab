# Findings: the leftover unit still holds at six platforms; the peel costs were not computable

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (`61efd3e35`, branch `study/nov30-topo-batch37b`) before any six-platform leftover-unit or six-platform free-cut system was built or scored. PyPhi IIT 4.0 (pin `b78d0e342`).
Controls passed (m = 2 AND-rule listeners, all-ones whole φ 2.0; the already-published k = 3, one-XOR-listener leftover-unit system, whole φ = log2(16/15) = 0.09310940439148145 to 1e-9, with P1 a singleton and P2, P3 not singletons; the already-run k = 3 S3 free-cut system (XOR, XOR, NOR) incoming-only cause φ = 3, raw φ = 0, and effect φ = 0 to 1e-9). The run was done once. The two published systems were reproductions and were not counted as new tests.

## Hypotheses

- H1 (k = 6, m = 1, XOR listener on P1, r = 7: if a full scan completes, whole φ = log2(128/127) to 1e-9, and the chosen cut has P1 as a singleton part and does not have P2, P3, P4, P5, or P6 as a singleton part): **SUPPORTED**. A full scan completed. Whole φ = 0.011315313227834127. Chosen parts: {P1}, {A, E1, P2, P3, P4, P5, P6}. One partition at the minimum. 510,313 partitions, 1,204.612s.
- H2 (k = 6, m = 2, XOR listeners on P1 and P2, r = 7: if only targeted cuts are scored, the isolate-P1-and-P2 cut has raw φ = 2 × log2(128/127) to 1e-9): **SUPPORTED**. The k = 6, m = 1 full scan took more than 20 minutes, so only targeted cuts were scored, as written down in advance. The isolate-P1-and-P2 cut has raw φ = 0.02263062645566843. The isolate-only-P1 cut has raw φ = 0.011315313227834127. Isolating P1, P2, and P3 has raw φ = 6.022630626455668. The all-singletons cut has raw φ = 32.022630626455665.
- H3 (k = 6 free-cut peel, if the intact calculation returns in 30 minutes: incoming-only and outgoing-only cause φ = 6, both-ways cause φ = 12): **NOT COMPUTABLE**. The intact calculation was stopped at the pre-registered 30-minute cap and was not counted as a test.

## What this does and does not show

- At six platforms the leftover unit is still log2(128/127) with one off listener, and twice that with two, and the cheapest cut (or the pre-registered leftover-unit cut, when a full search was not run) still isolates only the platforms that have off listeners. The leftover group has seven people.
- The six-platform free-cut peel, with a listener on every platform, was not computable in 30 minutes. No six-platform peel cost is reported here.
- Only this one state, XOR listeners, and AND-rule platforms.

## Reproduce

```
python org_frontier/studies/leftover_unit_and_peel_at_six/run.py --write
python org_frontier/studies/leftover_unit_and_peel_at_six/run.py --quick
```
