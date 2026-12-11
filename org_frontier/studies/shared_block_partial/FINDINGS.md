# shared_block_partial — findings

**Verdict: two refuted, three supported.** With two shared readings, a five-party majority's Φ
slides steadily to zero as sharing grows (H1, H2 held). With three shared readings it does not
stay positive until full sharing (H4 refuted). It crosses zero by half-sharing and turns
negative (H5 refuted), so the negative value from #1366 is not confined to full sharing.

Hypotheses committed alone in `d6a1f9dd`, then `run.py` in `4be2af89`, before any Φ. C1 passed.
C2 passed: at η = 0.2, ρ = 0 gives 0.004260 (`five_six_node_quorum_ties`, main), and ρ = 1 gives
0.000000 (k = 2) and −0.067251 (k = 3), matching #1366. Full output: `results/run_output.txt`.

**Disclosure.** After the scored run I added a `--quick` flag to `run.py` for CI. It runs k = 3 at
η = 0.2 only, with the C2 check on those rows and no scoring. The scored path is unchanged.

## Results (3-of-5; whole-system Φ)

| k | η | ρ = 0 | 0.25 | 0.5 | 0.75 | 1 |
|---|---|---:|---:|---:|---:|---:|
| 2 | 0.1 | 0.001770 | 0.001324 | 0.000881 | 0.000439 | 0.000000 |
| 2 | 0.2 | 0.004260 | 0.003176 | 0.002104 | 0.001045 | 0.000000 |
| 3 | 0.1 | 0.001770 | 0.000505 | **−0.011894** | **−0.031564** | **−0.050925** |
| 3 | 0.2 | 0.004260 | 0.002060 | **−0.001384** | **−0.034810** | **−0.067251** |

| hypothesis | result |
|---|---|
| H1 k = 2 positive for ρ < 1 | SUPPORTED |
| H2 k = 2 strictly decreasing in ρ | SUPPORTED |
| H3 k = 3 not positive at ρ = 1 | SUPPORTED (−0.050925, −0.067251) |
| H4 k = 3 positive for ρ < 1 | **REFUTED** (negative at ρ = 0.5 and 0.75) |
| H5 no negative value before full sharing | **REFUTED** (four cases) |

My prediction (H1, H2, H3, H5) failed on H5. H4, my less sure hypothesis, failed too.

## Reading

With two shared readings, the decline is smooth and close to proportional to 1 − ρ. At η = 0.2 the
values are 0.004260, 0.003176, 0.002104 and 0.001045, against 0.003195, 0.002130 and 0.001065
for exact proportionality. So there is no cliff at full sharing.

With three shared readings, Φ falls faster, passes zero between ρ = 0.25 and 0.5, and keeps falling.
The negative values grow steadily with sharing, which suggests something systematic rather than
noise in the computation. What it means in IIT 4.0 terms is still open (#1366's post hoc check
found the cut {P1} | rest at ρ = 1). By the pre-registered rule, every negative case counts as not
positive.

## Limits

One quota (3 of 5), two noise levels, five sharing levels. Whole-system Φ only; cores were not
computed. These are toy hubs.

## Reproduce

```
python -m org_frontier.studies.shared_block_partial.run --write   # ~16 min
python -m org_frontier.studies.shared_block_partial.run --quick   # CI subset
```
