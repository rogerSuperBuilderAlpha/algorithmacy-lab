# tie_robust_phi — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`, `SYSTEM_PARTITION_TYPE = SET_UNI/BI`, `PRECISION = 13`.
Hypotheses committed first (`cface29b`). Results: `results/run_output.txt`, `results/results.json`.
The scored run was the first run.

**Scores: H1, H2, H3, H4 supported (4 of 4), as predicted.**

**Rule R.** Score every partition. Among the partitions whose normalized φ is within 1e-9 of the
smallest, report the smallest raw φ. PyPhi reports the largest raw φ among normalized ties.

## Results

Three-party OR hub, P1/P2 shared errors (`pair_tpm` from #1364/#1370), state 0000. 150 partitions.

| η | ρ | PyPhi Φ | Φ_R | near-ties (1e-9) | PyPhi's partition |
|---:|---:|---:|---:|---:|---|
| 0.1 | 0 | 1.854569 | 0.618190 | 7 | 4 parts {S,P1,P2,P3} |
| 0.1 | 1e-6 | 0.618190 | 0.618190 | 1 | {S,P1,P2} \| {P3} |
| 0.1 | 1e-4 | 0.618197 | 0.618197 | 1 | {S,P1,P2} \| {P3} |
| 0.1 | 1e-3 | 0.618258 | 0.618258 | 1 | {S,P1,P2} \| {P3} |
| 0.1 | 1e-2 | 0.618877 | 0.618877 | 1 | {S,P1,P2} \| {P3} |
| 0.2 | 0 | 1.041518 | 0.347173 | 7 | 4 parts {S,P1,P2,P3} |
| 0.2 | 1e-6 | 0.347173 | 0.347173 | 1 | {S,P1,P2} \| {P3} |
| 0.2 | 1e-4 | 0.347181 | 0.347181 | 1 | {S,P1,P2} \| {P3} |
| 0.2 | 1e-3 | 0.347260 | 0.347260 | 1 | {S,P1,P2} \| {P3} |
| 0.2 | 1e-2 | 0.348041 | 0.348041 | 1 | {S,P1,P2} \| {P3} |

Four-party OR hub, independent input noise, η = 0.1, state 00000, 1061 partitions: PyPhi Φ 2.225483,
Φ_R 0.556371, 15 near-ties, ratio 4.000000.

- **C1 PASS.** PyPhi reproduces 1.854569, 1.041518, 0.618258 and 2.225483.
- **H1 SUPPORTED.** The jump is there at ρ = 1e-6 already. PyPhi's Φ at ρ = 0 is 2.9999997 times
  (η = 0.1) and 2.9999993 times (η = 0.2) its value at ρ = 1e-6.
- **H2 SUPPORTED.** Φ_R does not jump. Φ_R at ρ = 0 differs from Φ_R at ρ = 1e-6 by 1.1e-7
  (η = 0.1) and 2.5e-7 (η = 0.2), relative.
- **H3 SUPPORTED.** Wherever ρ > 0 there is a single near-tie, and Φ_R equals PyPhi's Φ.
- **H4 SUPPORTED.** In OR4, Φ_R is PyPhi's Φ divided by 4.

## Reading

R changes the reported value only at the exactly symmetric point. There it reports the cheapest
single-party cut, the value every nearby asymmetric hub also reports. So R is continuous where
PyPhi's value jumps by a factor of n. Away from symmetry the two agree to 1e-9 in all 8 cases
tested.

We suggest reporting Φ_R next to PyPhi's Φ for any hub with interchangeable parties. Φ_R needs a
full partition scan, which `sia` already does unless it stops early at a non-positive cut. It does
not change which partition is the MIP on the normalized scale. It only changes which of the tied
partitions supplies the raw number.

## Limits

One family (OR, three and four parties), one state each, one tolerance (1e-9). The rule is not
IIT 4.0 as specified; PyPhi's tie-break is the reference implementation's choice. At ρ = 1e-6 the
4-part partition is no longer within 1e-9 of the minimum, so the near-tie set already has one
member; we did not look for the ρ at which it leaves the set.

## Reproduce

```
python -m org_frontier.studies.tie_robust_phi.run   # about 20 s unloaded
```
