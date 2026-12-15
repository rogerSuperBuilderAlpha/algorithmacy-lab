# mixed_noise_onset — pre-registered hypotheses

Written and committed before any mixed-noise PyPhi run. Formula values below come from `/workspace/fs48/pred.py` (the #1476/#1480 onset
equation with the substitution below; no PyPhi). One timing/sanity call on the box's load was made earlier for #1481, nothing for this study.

## Question

#1476/#1480: under INPUT noise η the first η where Φ(0…0) goes negative is where the specified effect state of the whole system switches from
0…0 to 10…0, solving ii(1) = ii(0), with ii(1) = P1·[log2(P1/F) + 1], ii(0) = (1 − P1)·[log2((1 − P1)/(1 − F)) + 1]; just above it Φ = P1·log2(P1/F)
on the S-alone cut, effect side. #1481: hub OUTPUT noise p alone never produces a negative Φ at 0…0. Does adding p to the input noise move η*?

## Model (the repo's own code, composed)

Hub with n voters, table t (as `table_of`), state 0…0, whole system (`new_big_phi.sia`): `input_tpm(t, n, η)` (voters copy S exactly;
S reads each voter through independent input noise η), then S's column is flipped with probability p: tpm[:, 0] = (1 − p)·tpm[:, 0] + p·(1 − tpm[:, 0])
(the `noisy_hub_tpm` update used in #1481 Model H). At p = 0 this is #1476's model.

## Derivation (pre-registered)

Keep the #1476/#1480 argument: the voters copy S, so "all voters 0 next" has unconstrained probability 1/2 (the "+1"), and the two candidate
effect states are 10…0 and 0…0. Only the two probabilities of S' = 1 change:

- p1(η) = Σₓ t(x)·η^|x|·(1 − η)^(n − |x|) (unchanged: chance S reads "yes" with every voter at 0),
- **P1 = p1(η)·(1 − p) + (1 − p1(η))·p** (S' = 1 from 0…0 after the output flip),
- f = Σₓ t(x)/2ⁿ (unchanged share of 1s), and **F = f·(1 − p) + (1 − f)·p = f + p − 2fp** — the output flip also changes the unconstrained probability of S' = 1
  (uniform voters give S an observed table of the same share f, then the flip).

**Onset η\*(p) = first η in (0, 0.5) with ii(1) > ii(0) using P1 and F above**, i.e. the root of
P1·[log2(P1/F) + 1] = (1 − P1)·[log2((1 − P1)/(1 − F)) + 1]. Just above it, predicted Φ = P1·log2(P1/F) (negative since P1 < F there), effect side,
S-alone cut, effect state 10…0; cause φ stays positive.
Both inputs move: for f > 1/2, F = f + p(1 − 2f) falls toward 1/2 and P1 moves toward 1/2 (p1 < 1/2 at the onset), so the crossing shifts; the equation is solved
numerically (bisection to 1e-13), not by a first-order expansion.

## Rules (≤ 4 voters)

1of2, 1of3, 1of4 (one-voter-suffices), 2of4, (2,1,1) q2, (2,1,1,1) q2.

## Predicted η\*(p) (formula, 9 decimals) and shift η\*(p) − η\*(0)

| rule | p = 0 (#1476) | p = 0.01 | p = 0.05 | p = 0.10 |
|---|---:|---:|---:|---:|
| 1of2 | 0.409062235 | 0.408939049 (−1.23e-4) | 0.408487207 (−5.75e-4) | 0.408004795 (−1.057e-3) |
| 1of3 | 0.357989281 | 0.357295475 (−6.94e-4) | 0.354957954 (−3.031e-3) | 0.352756530 (−5.233e-3) |
| 1of4 | 0.320830270 | 0.318883315 (−1.947e-3) | 0.313170004 (−7.660e-3) | 0.308627374 (−1.2203e-2) |
| 2of4 | 0.451808471 | 0.451775997 (−3.2e-5) | 0.451654807 (−1.537e-4) | 0.451521757 (−2.867e-4) |
| (2,1,1) q2 | 0.459929629 | 0.459918562 (−1.1e-5) | 0.459876832 (−5.3e-5) | 0.459830235 (−9.9e-5) |
| (2,1,1,1) q2 | 0.426717458 | 0.426617089 (−1.00e-4) | 0.426248906 (−4.69e-4) | 0.425855753 (−8.62e-4) |

Every predicted shift is negative: output noise moves the onset earlier, by about 0.1% to 4% of η\*, by more for rules with larger n and f near 1.

## Protocol

For each rule and p ∈ {0, 0.01, 0.05, 0.10} (24 cells): the predicted η\* (p = 0: #1476's corrected value in the table) is the centre of a window ±0.01.
Evaluate exact Φ(0…0) at both window ends; if Φ(lower) ≥ −1e-9 and Φ(upper) < −1e-9 hold, bisect to width 1e-5 (Φ < −1e-9 counts as negative); otherwise widen the
window by 0.01 per side, up to 5 times, and record it. Bracket = (lo, hi] with lo non-negative and hi negative. At most 2 workers; every value cached.
Controls: p = 0 brackets must contain #1476's η\* for all 6 rules (they use the exact #1472/#1476 values listed in `study.py`); at p = 0 the tpm equals `input_tpm`.

## Hypotheses

- **H1.** For all 18 cells with p > 0, the predicted η\*(p) lies inside the PyPhi bracket (lo, hi].
- **H2.** For all 6 cells with p = 0, the #1476 η\* lies inside the bracket (control; must hold, else the run is invalid).
- **H3.** Output noise moves the onset earlier for every one of the 18 cells with p > 0: the bracket at p lies entirely below the p = 0 bracket for the three
  one-voter-suffices rules (shifts ≥ 1.2e-4, larger than the 1e-5 width); for the other three rules the bracket midpoint at p is below the p = 0 midpoint.
- **H4.** Within each rule, the bracket midpoints fall strictly with p (0 > 0.01 > 0.05 > 0.10 in onset), for all 6 rules.
- **H5.** At each p ∈ {0.01, 0.05, 0.10} the onset shift grows in magnitude with n among 1of2, 1of3, 1of4 (|shift 1of2| < |shift 1of3| < |shift 1of4|), using bracket midpoints.
- **H6.** At the upper end of every one of the 18 brackets with p > 0: Φ < −1e-9, equals the effect φ, the effect state is 10…0, and Φ equals P1·log2(P1/F) to within 1e-6.
- **H7.** The measured shift at p = 0.10 (bracket midpoint minus p = 0 bracket midpoint) exceeds 1e-3 in magnitude for all three 1-of-n rules and is below 1e-3 for
  the other three (2of4, (2,1,1) q2, (2,1,1,1) q2).
- **H8.** At the upper end of every one of the 18 brackets, the cause φ is positive (> 1e-9), as it was at p = 0 in #1476.

## Prediction

H2 true by construction of the control. H1, H3, H4, H5, H7 predicted true. H6 and H8 predicted true but are the riskiest: output noise could change the
cheapest cut or the cause side, in which case the onset equation (a statement about the effect state alone) can still hold while H6 fails.
The null reading "output noise barely matters" would put every shift near 0. The table says the shifts are small in absolute terms (≤ 1.2e-2) but, apart from
(2,1,1) q2 at p = 0.01 (−1.1e-5, about the bracket width), all exceed 3e-5, so a 1e-5 bracket resolves them; H3's midpoint comparison for that one cell can go either way.

## Amendment 1 (committed before the full run; after a 3-cell `--quick` run that used the original window)

The protocol window ±0.01 centred on the predicted η\* is aligned with the bisection grid: the first midpoint is exactly the predicted η\*, so the bracket's
upper end *is* the prediction whenever Φ is negative there, and "inside (lo, hi]" would be close to automatic. The quick run showed exactly this (brackets
(0.407995030, 0.408004795], (0.354948188, 0.354957954], (0.409052469, 0.409062235] for 1of2 p = 0.1, 1of3 p = 0.05, 1of2 p = 0, each ending at the prediction, with Φ
negative at the prediction and non-negative about 1e-5 below it; these three values are therefore not used as evidence). **Change:** the window is
[η\* − 0.0123, η\* + 0.0077] (no bisection midpoint coincides with the prediction); widening rule, tolerances, hypotheses and call rules are unchanged.
