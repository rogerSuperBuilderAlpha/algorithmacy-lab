# voter_copy_noise_onset — pre-registered hypotheses

Written and committed before any PyPhi run for this study. The predicted values come from `/workspace/fs49/pred.py` (the formula below, no PyPhi).

## Question

#1476/#1480: under INPUT noise η the first η where Φ(0…0) goes negative is where the specified effect state of the whole system switches from 0…0 to 10…0.
#1484: hub OUTPUT noise p moves that onset earlier (P1 and F change; the "+1" does not). Here the noise is on the voters' COPY of the hub: each voter's next value
equals S's current value flipped with probability q. The voters are no longer exact copies, so the "+1" (the voters carry one shared bit) should change.

## Model (the repo's own code, composed)

Hub with n voters, table t, state 0…0, whole system (`new_big_phi.sia`): `input_tpm(t, n, η)` (S reads each voter through independent input noise η), then each voter
column is replaced by copy·(1 − q) + (1 − copy)·q (the update in `dummy_party_noise.run.noisy_tpm` with its first noise at 0; S's column is not touched). At q = 0 this is #1476's model.

## Derivation (pre-registered)

Write the next state as (s', v), v the voters' pattern, |v| = k ones. Given the current state 0…0 (S = 0, all voters 0):

- S' = 1 with probability p1(η) = Σₓ t(x)·η^|x|·(1 − η)^(n − |x|) (unchanged); each voter is 1 with probability q, independently: P(v | S = 0) = q^k (1 − q)^(n − k).
- Under the unconstrained (uniform current state) repertoire: S' = 1 with probability f = Σ t/2ⁿ, independent of the voters' next pattern, and v depends on the uniform S only:
  **U(v) = ½·[ (1 − q)^k q^(n − k) + q^k (1 − q)^(n − k) ]**. For v = 0…0: U₀ = ½·[ (1 − q)^n·... ] — precisely U(0…0) = ½·[ q^n + (1 − q)^n ], while the conditional probability is (1 − q)^n.

Intrinsic information of a next state (s', v) is π·log2(π/U) with π its conditional and U its unconstrained probability. For the two candidates with v = 0…0:

- ii(1) = p1·(1 − q)^n·[ log2(p1/f) + c ],  ii(0) = (1 − p1)·(1 − q)^n·[ log2((1 − p1)/(1 − f)) + c ],
- **c(q, n) = log2( (1 − q)^n / U(0…0) ) = log2( 2 / (1 + (q/(1 − q))^n) ).**

**The "+1" is replaced by c(q, n)** (c = 1 at q = 0; c → 0 as q → ½; c < 1 for q > 0, closer to 1 for larger n). The common factor (1 − q)^n cancels, so the
**onset η\*(q) is the first η solving  p1·[log2(p1/f) + c] = (1 − p1)·[log2((1 − p1)/(1 − f)) + c]**, solved numerically (bisection to 1e-13). A smaller c favours the state whose
log-ratio is larger, which moves the crossing **later** (to larger η): predicted shifts are all positive.

**Specified effect state:** unchanged, 0…0 below the onset and 10…0 (S flips, every voter copies the old S = 0 exactly, v = 0…0) above it. I checked with the formula only that
v = 0…0 maximises ii among all 2^(n+1) next states on either side of the predicted onset for every rule and q tabulated below.

**Weakest cut and Φ:** unchanged, the bipartition of S from all voters (the same partition string as at q = 0 for the same rule), effect side. On that cut the cut repertoire replaces
p1 by f for S' and leaves the voters' conditional alone, so just above the onset

**Φ = (1 − q)^n · p1 · log2(p1 / f)**  (selectivity p1·(1 − q)^n, cut probability f·(1 − q)^n), effect φ = Φ, cause φ > 0.
The factor (1 − q)^n is new relative to #1476 (where it is 1); if the weakest cut changed, this formula would fail.

## Rules (≤ 4 voters) and q values

1of2, 1of3, 1of4, 2of4, (2,1,1) q2, (2,1,1,1) q2; q ∈ {0 (control), 0.01, 0.05, 0.10, 0.20, 0.30} — 36 cells. The larger q (0.20, 0.30) are included because for n ≥ 3 the
shifts at q ≤ 0.10 are below the 1e-5 bracket width.

## Predicted η\*(q) (formula, 9 decimals) and shift η\*(q) − η\*(0)

| rule | q = 0 (#1476) | q = 0.01 | q = 0.05 | q = 0.10 | q = 0.20 | q = 0.30 |
|---|---:|---:|---:|---:|---:|---:|
| 1of2 | 0.409062235 | 0.409069510 (+7.28e-06) | 0.409259831 (+1.98e-04) | 0.409944031 (+8.82e-04) | 0.413558424 (+4.50e-03) | 0.422535285 (+1.35e-02) |
| 1of3 | 0.357989281 | 0.357989380 (+9.90e-08) | 0.358003289 (+1.40e-05) | 0.358121110 (+1.32e-04) | 0.359495038 (+1.51e-03) | 0.365673603 (+7.68e-03) |
| 1of4 | 0.320830270 | 0.320830271 (+1.08e-09) | 0.320831063 (+7.93e-07) | 0.320846019 (+1.57e-05) | 0.321234248 (+4.04e-04) | 0.324343810 (+3.51e-03) |
| 2of4 | 0.451808471 | 0.451808471 (+4.10e-10) | 0.451808774 (+3.03e-07) | 0.451814480 (+6.01e-06) | 0.451962535 (+1.54e-04) | 0.453143571 (+1.34e-03) |
| (2,1,1) q2 | 0.459929629 | 0.459929664 (+3.47e-08) | 0.459934537 (+4.91e-06) | 0.459975815 (+4.62e-05) | 0.460456452 (+5.27e-04) | 0.462601447 (+2.67e-03) |
| (2,1,1,1) q2 | 0.426717458 | 0.426717458 (+6.05e-10) | 0.426717903 (+4.46e-07) | 0.426726313 (+8.86e-06) | 0.426944507 (+2.27e-04) | 0.428685806 (+1.97e-03) |

Values of c(q, n): n = 2: 0.999853, 0.996009, 0.982298, 0.912537, 0.756729; n = 3: 0.999999, 0.999790, 0.998022, 0.977632, 0.890683; n = 4: 1.000000, 0.999989, 0.999780, 0.994375, 0.952132
(q = 0.01, 0.05, 0.10, 0.20, 0.30).

## Protocol

For each cell: window [η\*(q) − a, η\*(q) + b] around the predicted onset, with **a and b varying by cell** so that no bisection midpoint falls on the prediction (lesson of #1484):
a = 0.0103 + 0.00137·u, b = 0.0069 + 0.00113·u, u = (7·r + 3·j) mod 11, r the rule index (0…5, in the order of the table), j the q index (0…5). The code checks that the prediction
is at least 1e-7 from every bisection grid point of its window (to depth 12). Evaluate exact Φ(0…0) at both window ends; if Φ(lower) ≥ −1e-9 and Φ(upper) < −1e-9, bisect to width ≤ 1e-5
(Φ < −1e-9 counts as negative); otherwise widen by 0.01 per side, up to 5 times, and record it. Bracket = (lo, hi]. At most 2 workers, every value cached.
"Resolvable" cell = predicted shift ≥ 2e-5 (16 of the 30 cells with q > 0: 1of2 at q ≥ 0.05; 1of3 at q ≥ 0.10; 1of4, 2of4, (2,1,1,1) q2 at q ≥ 0.20; (2,1,1) q2 at q ≥ 0.10).

## Hypotheses

- **H1.** The predicted η\*(q) lies inside the PyPhi bracket (lo, hi] in all 30 cells with q > 0.
- **H2.** Control: the q = 0 brackets contain #1476's η\* in all 6 cells (and the q = 0 tpm equals `input_tpm`).
- **H3.** The onset moves LATER with q: in each of the 16 resolvable cells the bracket at q lies entirely above the q = 0 bracket of the same rule (lo(q) ≥ hi(0)).
- **H4.** The onset keeps rising with q: for each consecutive q pair of a rule whose predicted onsets differ by ≥ 2e-5 (16 pairs: 1of2 0.01→0.05, 0.05→0.10, 0.10→0.20, 0.20→0.30; 1of3 0.05→0.10 onward;
  1of4, 2of4, (2,1,1,1) q2 0.10→0.20 and 0.20→0.30; (2,1,1) q2 0.05→0.10 onward), the higher-q bracket lies entirely above the lower-q one.
- **H5.** The specified effect state at the bracket's upper end is 10…0 in all 36 cells, and 0…0 at the lower end.
- **H6.** At the upper end of all 36 cells: Φ < −1e-9, Φ equals the effect φ, and Φ equals (1 − q)^n·p1·log2(p1/f) to within 1e-6.
- **H7.** The partition at the upper end is the same string as the q = 0 partition for the same rule, in all 30 cells with q > 0 (weakest cut unchanged).
- **H8.** The cause φ at the upper end is > 1e-9 in all 30 cells with q > 0.

## Prediction

All of H1–H8 predicted true. The riskiest: H6/H7 (a changed weakest cut would break the (1 − q)^n factor while the onset equation, which only needs the effect state, could still hold) and H5/H1 at q = 0.30,
where c has fallen to 0.76 for n = 2 and the specified state could change.
