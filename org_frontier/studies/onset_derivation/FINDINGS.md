# onset_derivation — findings

Exact IIT 4.0, PyPhi pin `b78d0e342` (`1.2.1.dev1470+gb78d0e342`, built with a **stub `graphillion`** module),
`SYSTEM_PARTITION_TYPE = SET_UNI/BI`. Hypotheses committed first (`0cd36679`); Amendment 1 (`541e7bc0`) corrected
control C2's η before anything was scored (see below). Full run: `--jobs 2 --write`, 6 s. Output:
`results/run_output.txt`, `results/results.json`.

**Scores: 6 of 6 supported (H1–H6).** C1 and C2 passed (C2 after Amendment 1).

## The result

#1476's onset equation follows exactly from the IIT 4.0 effect-side definitions. It was found by fitting; here it
is derived, with no PyPhi value used as input. `derive.py` (from #1478) builds the TPM from the rule (S' = t(observed
x), each voter read through an independent flip with probability η; voters copy S), keeps every probability as an
exact polynomial in η with rational coefficients, and applies the definitions in its docstring. From state 0…0,
with n voters and f = share of 1s in the table:

| term | next state 10…0 (S flips to 1) | next state 0…0 |
|---|---|---|
| forward probability p(e \| 0…0) | p1 = P(S' = 1 \| voters all 0) | 1 − p1 |
| unconstrained p_unc(e) = mean over current states of p(e \| s) | **f/2** | **(1 − f)/2** |
| intrinsic information p·log2(p/p_unc) | p1·[log2(p1/f) + 1] | (1 − p1)·[log2((1 − p1)/(1 − f)) + 1] |
| probability at the cut {S}/{voters} (voter → S cut) | f | 1 − f |

The code finds every p_unc and p_cut entry above as a constant polynomial with exactly these values, for all 13
rules (H1, H2). So:

    onset η*:  p1·[log2(p1/f) + 1] = (1 − p1)·[log2((1 − p1)/(1 − f)) + 1]
    just above η*:  φ_effect at {S}/{voters} = p1·log2(p1/f)   (negative, since p1 < f there)

**Where the "+1" comes from.** Next state "voters all 0" needs the current S to be 0, because every voter copies S.
Averaged over all current states that is probability 1/2, whatever n is: the voters carry one bit between them.
The other half of p_unc is S's own next value, whose average over voter inputs is f (each observed pattern y has
Σ_x P(y | x) = 1, so the average is the share of 1s). Hence p_unc(10…0) = f/2 and log2(p1/(f/2)) = log2(p1/f) + 1.
The code also computes the "independent voters" version (product of each node's own average), which gives f/2ⁿ
(for example 3/16 for 1of2, 27/1024 for (2,1,1,1,1) q2). That is #1476's refuted "+ n" equation. PyPhi uses the
joint version.

## Checks

- **C1 PASS.** The derived TPM equals the probe's `input_tpm` to 1e-15 for all 13 rules at η = 0.25 and 0.45.
- **C2 PASS (after Amendment 1).** The derived φ for 1of2 at η = 0.40906249999999994 is −0.133212191, #1476's
  published value. As first written, C2 used the rounded η = 0.409062, where the value is −0.133212922; the
  first `--quick` run stopped there, and the amendment (committed before any hypothesis was scored) fixed only
  that η.
- **H1 SUPPORTED.** p_unc(10…0) = f/2 and p_unc(0…0) = (1 − f)/2 exactly; independent product = f/2ⁿ; and
  p(0…0 | 0…0) = 1 − p1 exactly, for all 13 rules.
- **H2 SUPPORTED.** At {S}/{voters}, p_cut(10…0) = f and p_cut(0…0) = 1 − f exactly.
- **H3 SUPPORTED.** The derived equation's first root equals #1476's corrected η* for all 13 rules: largest gap to
  the 9-decimal published values 4.5e-10 ((2,1,1,1) q2), and 0 to #1476's formula re-run here.
- **H4 SUPPORTED.** 52 PyPhi checks (13 rules × η* − 1e-6, η* + 1e-6, 0.25, 0.45): the specified effect state and
  effect intrinsic information match the derived ones within 1e-12 in all 52. At η* + 1e-6 PyPhi's φ_effect at
  {S}/{voters} equals p1·log2(p1/f) within 1e-12 for all 13.
- **H5 SUPPORTED.** For the 8 rules with n ≤ 4, the derived whole-system value (all system partitions, ranked with
  PyPhi's normalization factors) is positive at η* − 1e-6 and negative at η* + 1e-6, where the weakest cut is
  {S}/{voters} in every case.
- **H6 SUPPORTED.** p1 < f at η* for all 13 rules.

## Derived η* (all 13 rules)

| rule | n | f | p1 (polynomial in e) | derived η* | #1476 |
|---|---:|---:|---|---:|---:|
| 1of2 | 2 | 3/4 | 2e − e² | 0.409062234927 | 0.409062235 |
| 1of3 | 3 | 7/8 | 3e − 3e² + e³ | 0.357989281023 | 0.357989281 |
| 1of4 | 4 | 15/16 | 4e − 6e² + 4e³ − e⁴ | 0.320830269773 | 0.320830270 |
| 2of4 | 4 | 11/16 | 6e² − 8e³ + 3e⁴ | 0.451808471053 | 0.451808471 |
| (2,1,1) q2 | 3 | 5/8 | e + e² − e³ | 0.459929629202 | 0.459929629 |
| (2,1,1,1) q2 | 4 | 3/4 | e + 3e² − 5e³ + 2e⁴ | 0.426717457545 | 0.426717458 |
| (3,2,1,1) q2 | 4 | 13/16 | 2e − 2e³ + e⁴ | 0.395245000639 | 0.395245001 |
| (3,2,1,1) q3 | 4 | 11/16 | e + 2e² − 3e³ + e⁴ | 0.442093476927 | 0.442093477 |
| 1of5 | 5 | 31/32 | 5e − 10e² + 10e³ − 5e⁴ + e⁵ | 0.291647825070 | 0.291647825 |
| 2of5 | 5 | 13/16 | 10e² − 20e³ + 15e⁴ − 4e⁵ | 0.416772829919 | 0.416772830 |
| (2,1,1,1,1) q2 | 5 | 27/32 | e + 6e² − 14e³ + 11e⁴ − 3e⁵ | 0.398633732866 | 0.398633733 |
| (2,1,1,1,1) q3 | 5 | 5/8 | 4e² − 2e³ − 3e⁴ + 2e⁵ | 0.469249349575 | 0.469249350 |
| (2,2,1,1,1) q2 | 5 | 7/8 | 2e + 2e² − 8e³ + 7e⁴ − 2e⁵ | 0.376718620156 | 0.376718620 |

## Limits

The derivation covers the effect side from state 0…0 and the {S}/{voters} cut. That this cut is the weakest one at
the onset uses PyPhi's normalization factors (not re-derived) and was checked only for n ≤ 4, and only at
η* ± 1e-6. It does not rule out a negative value somewhere else below η*. The new-rule test of the equation is
FS-45's work, not this study's.
