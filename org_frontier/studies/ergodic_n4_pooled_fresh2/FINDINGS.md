# ergodic_n4_pooled_fresh2 — findings

**Status: RUN.** Part A (pooled test of (g)) ran in full. Part B (second fresh seed, 131) ran but **hit its pre-registered 35-minute
guard**: 1,080 forms scored, **993 triadic instead of the 1,500 target**, because the box was heavily loaded by other jobs
(load average above 70; the first 360 forms took 656 s, the last 120 took 155 s). Per `hypotheses.md` the forms scored so far, in draw
order, are used with no selection. Hypotheses: [`hypotheses.md`](hypotheses.md), committed before any code.

## Part A — pooled within-(seed, F4) test of (g)

Seeds 71 + 89 + 107: 4,787 triadic forms (877 + 2,110 + 1,800). 12 F4 levels have ≥ 100 forms in the pool (F4 = 4.75 to 7.5); 35 (seed, F4)
cells have ≥ 30 forms, covering 4,484 forms. Bootstrap: 2,000 resamples within cells, numpy seed 11, percentile 95%.

| Quantity | Value | 95% interval | Call |
|---|---|---|---|
| Pooled within-(seed, F4) ρ(Φ, cycles) | **+0.0394** (unstratified on same forms +0.1313; ratio 0.3002) | [+0.0054, +0.0759] | PARTIAL |
| Old (seeds 71+89) | +0.0270 | [−0.0191, +0.0738] | — |
| Fresh (seed 107) | +0.0615 | [+0.0080, +0.1147] | — |
| Fresh − old | +0.0345 | [−0.0344, +0.1029] | NO_DIFFERENCE_DETECTED |
| Per seed: 71 / 89 / 107 | +0.0865 / +0.0229 / +0.0615 | [+0.0062, +0.1626] / [−0.0257, +0.0719] / [+0.0080, +0.1147] | no calls |
| Secondary: F4 levels only, ignoring seed | +0.0483 (ratio 0.3674) | [+0.0155, +0.0816] | no call |
| Secondary: four seeds (71+89+107+131, 5,780 forms) | +0.0438 (ratio 0.3088) | [+0.0106, +0.0771] | no call |

**Reading.** After fixing both seed and net sensitivity (F4), Φ keeps a small positive link to the number of cycles. The interval
excludes 0, so "absorbed" (#1466) does not hold on the pooled data; but only about 30% of the unstratified link remains, below the 0.5 bar
for PERSISTS, so the call is PARTIAL. The old and fresh estimates do not differ detectably (the interval for the difference is wide and includes 0): #1471's FAILS and
#1466's ABSORBED are consistent with one small effect (about +0.04) seen with different amounts of noise.

## Part B — second fresh seed (131), 993 triadic forms

| Test | Earlier | Seed 131 | 95% interval | Call |
|---|---|---|---|---|
| (b1) ρ(Φ, fixed points), unstratified | +0.0282 (71+89), +0.0509 (107) | −0.0026 | [−0.0691, +0.0569] | REPLICATES |
| (e1) F4-alone − none, fixed points (612 forms, 13 cells, 8 F4 strata) | +0.0471, +0.0021 | +0.0257 (none +0.0551, F4-alone +0.0808) | [−0.0333, +0.0844] | UNRESOLVED |
| (b2) ρ(Φ, fixed points), fresh 107+131 (2,793 forms) | — | +0.0316 | [−0.0058, +0.0704] | REPLICATES |
| (e2) F4-alone − none, fresh 107+131 (2,440 forms, 26 cells, 12 strata) | — | +0.0227 (none +0.0497, F4-alone +0.0724) | [−0.0064, +0.0512] | UNRESOLVED |

**Reading.** Across three independent streams (71+89, 107, 131) Φ's link to fixed points is small, between about −0.003 and +0.051.
Both fresh streams combined give +0.032 with an interval that includes 0. The F4 masking effect for fixed points (e) is small and positive in
every sample (+0.047, +0.002, +0.026, +0.023 pooled fresh) but never separable from 0 on fresh data, so it stays unresolved. Note that
the seed-131 sample is 993 forms, not 1,500, so its intervals are wider than planned.

## Hypotheses

H1 TRUE (pooled lower bound > 0); H2 FALSE (ratio 0.30 < 0.5, call PARTIAL); H3 TRUE (no detectable difference); H4 FALSE ((b1) interval includes 0
and the call is REPLICATES, not UNRESOLVED; the hypothesis predicted a positive interval); H5 TRUE ((e1) UNRESOLVED); H6 FALSE ((b2) interval
includes 0); H7 TRUE ((e2) UNRESOLVED). **4 of 7 true.** Predictions that missed: (b1) predicted +0.040, got −0.003; (b2) predicted +0.045, got +0.032;
A pooled predicted +0.050, got +0.039 (inside its predicted interval).

## Controls (all PASS, `results/analyze_output.txt`)

Gate; 3/3 spot recomputes; `Random(89)` reproduces the first 5 seed-89 specs; no overlap with seeds 23/37/53/71/89/107 and no duplicates;
attractor count and basin entropy recomputed from spec for all 993 seed-131 triadic forms, count − cycles = fixed points. The same
code reproduces #1471's numbers on seeds 71+89 (b +0.0282, common 2,629, none +0.0406, F4-alone +0.0877, (g) +0.0380 / +0.1106) and on seed 107
((a) +0.1533, (b) +0.0509, (e) none +0.0701 / F4-alone +0.0722, (g) +0.0599, ratio 0.5557, 8 levels, 1,421 forms).

## Caveats

Three or four random-form streams, four-node 3-input family only. Seed 131 is short of its target (guard hit). The cell rule drops forms in
thinner F4 levels (303 of 4,787 in Part A). PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
