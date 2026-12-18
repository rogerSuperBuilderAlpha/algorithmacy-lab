# set_only_reach — pre-registration

**Question.** #1538 found two three-voter tables whose set-only windows exist: X = 01101000 and Y = 10010001 (a table where voter sets, but no single voter, move the hub's reading toward the hub's next move σ). Each window sits on an η interval and needs a particular σ: X needs σ = 0 and Y needs σ = 1. Which (p, q, η) give the right σ, exactly, and why does σ = 0 stop X early?

Model as in #1517–#1538: hub S (node 0) reads three voters through table t with input noise η; the voters copy S, each flipped with probability q (< ½); S's own output is flipped with probability p (< ½); state 0 0 0 0. Exact IIT 4.0 (PyPhi pin `b78d0e342`, `/workspace/obgs-venv/bin/python`, 2 workers; `graphillion` is a one-file stub there, which system Φ does not use).

## Disclosure

- **Formulas only so far.** Before committing this file I used only formula code (the same exact code that is in `study.py`) to derive the closed form below, to run the two grid scans (H5, H6) and to choose the 82 points. **No PyPhi evaluation of any point of this study has been run.** PyPhi was run on X and Y points in #1538 (29 set-only points and others); no point of this study is a #1538 point as far as I know, but I did not compare the lists.
- **Windows and sign rule carried from #1538, not re-proved here:** with s = +1 if σ = 1 and s = −1 if σ = 0, G_K = s (T_K(0) − T(0)) = s (1 − 2p) Σ over nonempty S ⊆ K of (½ − η)^|S| Δ_S; a set K moves the reading toward σ iff G_K > 0; Φ < 0 iff some G_K > 0. X (s = −1, σ = 0): window η in (0.190983, 1/3], where only the three voters together flip up to η = 0.2713 (a pair joins above). Y (s = +1, σ = 1): window (0.313859, 0.381966], where the pair {0, 1} flips. The window formulas do not depend on p or q; only the sign s does, and s is set by σ. #1538 is an open PR; contrib (85d73c17c at the start of this run) does not contain it, so `study.py` here is a trimmed copy of its code and does not import it.
- **A correction to #1538's limits paragraph.** That paragraph says that on a coarse scan X had σ = 0 only up to η = 0.2561 (and Y's σ = 1 only to 0.3815). I cannot reproduce 0.2561 as a limit: by the closed form below the region's end is 0.2575 to 0.2581 for q ≤ 0.1 and falls with q (0.2562 at q = 0.2, p = 0.05). The exact supremum is 0.2580725 (H5). Y's window is reachable up to its end 0.381966 (H6); the coarse scan was cut off by its η step.
- The 82 points are chosen at the formula boundary `q*` (inside and outside) so that each side has a margin of about 10%; the choice is not a random sample.

## The closed form

Notation. P1 = p + (1 − 2p) τ0(η), where τ0(η) is the probability that the table reads 1 with all voters at 0 through noise η; F = p + (1 − 2p)(3/8) (both tables have three 1s out of eight); c = log2(2 / (1 + (q/(1 − q))³)), which falls from 1 (q → 0) to 0 (q → ½); h0(x, F) = x log2(x/F) − (1 − x) log2((1 − x)/(1 − F)).
τ0 is 3η(1 − η)² for X and (1 − η)³ + η²(1 − η) + η³ = 1 − 3η + 4η² − η³ for Y (ones at 000, 110, 111).

**Step 1 — σ in closed form.** The hub's effect state is 1 iff its intrinsic information for the state 1 exceeds that for the state 0: (1 − q)³ [P1 (log2(P1/F) + c)] > (1 − q)³ [(1 − P1)(log2((1 − P1)/(1 − F)) + c)]. That is h0(P1, F) + c (2 P1 − 1) > 0. Both tables have P1 < ½ at every η in their windows (τ0 ≤ 4/9), so
**σ = 1 iff c < c* = h0(P1, F) / (1 − 2 P1)**, and σ = 0 iff c > c*. This is exact; the study code's other σ (the root θ of h in (0, ½), with σ = 1 iff P1 > θ) agrees with it at every point (H2 and the lattice check in H5, H6).
Because c falls with q, this is a threshold in q: **q* = r/(1 + r) with r = (2^(1 − c*) − 1)^(1/3)** (q* = 0 if c* ≥ 1). So:

- **X is in its region iff η is in its window and q < q*(p, η)** (σ = 0).
- **Y is in its region iff η is in its window and q > q*(p, η)** (σ = 1).

**Step 2 — where P1 sits.** Let ρ(x) = (x − F)/(½ − F) be the position of x between F and ½. Since F = ½ − (1 − 2p)/8 and P1 = ½ − (1 − 2p)(½ − τ0), ρ(P1) = 8 τ0 − 3, **the same for every p and q**: ρ_X(η) = 24 η (1 − η)² − 3 and ρ_Y(η) = 5 − 24 η + 32 η² − 8 η³. Let ρθ(p, q) = (θ − F)/(½ − F), where θ is the root of h in (F, ½). Then σ = 0 iff ρ(P1) < ρθ, and σ = 1 iff ρ(P1) > ρθ.
- ρ_X rises from 0 at η = 0.190983 to 0.5556 at η = 1/3. ρ_Y falls from 0.3723 at η = 0.313859 to 0.0557 at η = 0.381966.
- **Exactly monotone in q:** h(x) = h0(x, F) + c (2x − 1) and 2x − 1 < 0 below ½, so θ rises with c, and c falls with q: ρθ falls as q rises.
- **p-dependence:** weak. Checked on a grid (H5), not proved: ρθ rises with p. In the limit p → ½, with x = ½ − a, F = ½ − b, the expansion h = −2(a − b)/ln 2 − 2 a c + (higher order) gives a = b / (1 + c ln 2), so ρθ → c ln 2 / (1 + c ln 2).

**Why σ = 0 stops X (the mechanism).** In X's window, below η = 0.2713 only the set of all three voters moves the reading toward σ = 0, and the all-voter cut does so iff P1 > F (it replaces P1 by F; the gain is s (F − P1) with s = −1). So set-only needs F < P1 < θ, a strip between F and the threshold, and σ = 0 puts the upper edge θ on P1. In units of the distance from F to ½, P1 climbs through the strip as ρ_X(η) = 24 η (1 − η)² − 3 and the strip's top is at ρθ(p, q) ≤ (limit) ln2 / (1 + ln2) = 0.409384, reached as p → ½ and q → 0 and never attained. P1 leaves the strip when ρ_X(η) = ρθ; the largest such η over all (p, q) solves

**24 η (1 − η)² − 3 = ln 2 / (1 + ln 2), η_sup = 0.2580725** (0.25807249…).

Above η_sup no (p, q) has σ = 0 and the all-voter cut together, and X has no set-only point with σ = 0. With σ = 1 the sign s flips: the three single voters then move the reading (Δ_j > 0 for X below 1/3), so the point is a single-voter point, not set-only. The coarse number in #1538 (0.2561) is where the region ends for q ≈ 0.2; smaller q goes further (table below).
For Y the strip runs the other way: σ = 1 needs ρ_Y(η) > ρθ(p, q), which a q near ½ always allows (c → 0 makes θ → F, ρθ → 0), so the whole window is reachable but the price rises with η as ρ_Y falls to 0.0557.

**Formula predictions of q*(p, η) for X (the region is q < q*):**

| eta | q* at p = 0.05 | q* at p = 0.2 | q* at p = 0.4 |
|---|---|---|---|
| 0.2 | 0.4865 | 0.4865 | 0.4865 |
| 0.22 | 0.4465 | 0.4467 | 0.4469 |
| 0.24 | 0.3785 | 0.3794 | 0.3800 |
| 0.25 | 0.3110 | 0.3134 | 0.3151 |
| 0.255 | 0.2369 | 0.2436 | 0.2479 |
| 0.2575 | 0.0582 | 0.1354 | 0.1560 |

**For Y (the region is q > q*):**

| eta | q* at p = 0.0001 | q* at p = 0.1 | q* at p = 0.3 | q* at p = 0.495 |
|---|---|---|---|---|
| 0.32 | 0.3704 | 0.3712 | 0.3723 | 0.3726 |
| 0.34 | 0.4414 | 0.4416 | 0.4419 | 0.4419 |
| 0.36 | 0.4718 | 0.4718 | 0.4719 | 0.4719 |
| 0.37 | 0.4813 | 0.4813 | 0.4813 | 0.4814 |
| 0.38 | 0.4886 | 0.4886 | 0.4886 | 0.4886 |
| 0.3815 | 0.4896 | 0.4896 | 0.4896 | 0.4896 |

**Where X's region ends (the largest η) for given p and q:**

| q | region ends at eta = (p = 0.05) | region ends at eta = (p = 0.2) | region ends at eta = (p = 0.4) | region ends at eta = (p = 0.495) |
|---|---|---|---|---|
| 0.001 | 0.25752 | 0.25783 | 0.25805 | 0.25807 |
| 0.01 | 0.25752 | 0.25783 | 0.25805 | 0.25807 |
| 0.05 | 0.25751 | 0.25782 | 0.25803 | 0.25806 |
| 0.1 | 0.25740 | 0.25771 | 0.25793 | 0.25795 |
| 0.2 | 0.25619 | 0.25649 | 0.25670 | 0.25673 |
| 0.3 | 0.25104 | 0.25130 | 0.25148 | 0.25151 |

## Predictions

1. **σ.** For every point, PyPhi's effect state is (σ, 0, 0, 0) with σ from c < c*, and no partition has a negative cause value (below −1e-12).
2. **Region.** In region (35 points): set-only, i.e. Φ negative, no single-voter class negative, some class of two or more voters negative. Out of region but in the window (35 points) and beyond η_sup for X (12 points): the single-voter classes are negative (the hub reads the other σ).
3. **Which sets.** In region, the only negative class is {0, 1, 2} for X and {0, 1} for Y; out of region the three singles (and more) are negative.
4. **Supremum and reach (formula scans).** X: ρθ < ln2/(1 + ln2) at all 1,386 grid points (p = 0.005 … 0.495, 14 values of q from 0.0005 to 0.499), rising in p and falling in q; largest region end on the grid 0.2580724 at p = 0.495, q = 0.0005, within 1e-6 of η_sup = 0.2580725. Y: q* lies in (0, ½) at all 20,000 (p, η) grid points (p = 0.0001 and 0.005 … 0.495; 200 η values through the window), rises in p and in η, from 0.3200587 (first η, p = 0.0001) to 0.4898376 (window end, p = 0.0001), and is at most 0.4898567.
5. **Every one of the 82 points has Φ < 0.** (All 82 predicted Phi_sa values below are negative.)

## Hypotheses (scored; each can be refuted)

- **H1.** The study code reproduces the prediction table below at all 82 points (σ by root and by c < c*, region, voter sets, set-only, sign, and Phi_sa to 2e-6 relative).
- **H2.** At all 82 points PyPhi's effect state is (σ, 0, 0, 0) with σ the closed-form σ, and no cause value is below −1e-12.
- **H3.** (a) At the 35 in-region points the PyPhi point is set-only (Φ < −1e-9, no single class below −1e-9, a class of two or more voters below −1e-9). (b) At the 35 out-of-region window points a single class is negative and the point is not set-only. (c) At the 12 X points beyond η_sup the same as (b).
- **H4.** At every point, for every class (7 per point), φ_e(K, ∅) < −1e-9 exactly when G_K > 1e-9.
- **H5.** The X scan: all of the checks in prediction 4 hold, and the closed-form σ agrees with the root-based σ at 225 lattice points.
- **H6.** The Y scan: all of the checks in prediction 4 hold, and the two σ agree at 75 lattice points.
- **H7.** At every in-region point the negative classes are exactly {0, 1, 2} (X) and {0, 1} (Y).

**Reported, not scored:** sia Φ against the true minimum over the SET_UNI/BI partitions (smallest Φ/E, ties to the larger Φ) at every point.

## Limits

- Three voters, tables X and Y only (with Y's two relabellings the same by symmetry); the other six tables of #1538 are complements with f = 5/8, outside the f < ½ model, and are not tested.
- p = ½ and q = 0 are the limit, not points; the supremum is not attained.
- The p-monotonicity of ρθ is checked on a grid, not proved; the supremum depends on it (the limit value ln2/(1 + ln2) and q-monotonicity are exact).
- Fixed state 0 0 0 0, f < ½, equally reliable voters; no reliability ε vectors, dummy tables, six voters, κ or the fifth-voter threshold.
- The extreme q values (up to 0.4971) make Φ small; the 1e-9 tolerance and the points' formula margins were checked in the prediction table, not by PyPhi yet.

## Prediction table (82 points)

Columns: c(q) and c* as above; q* the boundary; "sigma (root)" is σ from P1 > θ; "sigma (c < c*)" from the closed form; Phi_sa is the predicted all-cuts minimum from the model's cut formulas (`-` means negative).

| rule | group | p | q | eta | in eta window | c(q) | c* | q* | sigma (root) | sigma (c < c*) | in region | voter sets that move the reading toward sigma | set-only | Phi_sa | sign |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01101000 | X-in | 0.05 | 0.4379 | 0.2 | yes | 0.441431 | 0.112142 | 0.486502 | 0 | 0 | yes | 012 | yes | -2.061609e-03 | - |
| 01101000 | X-out | 0.05 | 0.4933 | 0.2 | yes | 0.056834 | 0.112142 | 0.486502 | 1 | 1 | no | 0 1 2 01 02 12 | no | -1.466695e-02 | - |
| 01101000 | X-in | 0.05 | 0.3763 | 0.23 | yes | 0.713566 | 0.544779 | 0.418113 | 0 | 0 | yes | 012 | yes | -1.046889e-02 | - |
| 01101000 | X-out | 0.05 | 0.4591 | 0.23 | yes | 0.311628 | 0.544779 | 0.418113 | 1 | 1 | no | 0 1 2 01 02 12 | no | -1.240149e-02 | - |
| 01101000 | X-in | 0.05 | 0.2799 | 0.25 | yes | 0.917671 | 0.873106 | 0.310981 | 0 | 0 | yes | 012 | yes | -2.192542e-02 | - |
| 01101000 | X-out | 0.05 | 0.3421 | 0.25 | yes | 0.810209 | 0.873106 | 0.310981 | 1 | 1 | no | 0 1 2 01 02 12 | no | -1.653264e-02 | - |
| 01101000 | X-in | 0.05 | 0.2132 | 0.255 | yes | 0.971578 | 0.957463 | 0.236908 | 0 | 0 | yes | 012 | yes | -3.019301e-02 | - |
| 01101000 | X-out | 0.05 | 0.2606 | 0.255 | yes | 0.938181 | 0.957463 | 0.236908 | 1 | 1 | no | 0 1 2 01 02 12 | no | -2.156417e-02 | - |
| 01101000 | X-in | 0.05 | 0.0524 | 0.2575 | yes | 0.999756 | 0.999660 | 0.058194 | 0 | 0 | yes | 012 | yes | -5.406174e-02 | - |
| 01101000 | X-out | 0.05 | 0.064 | 0.2575 | yes | 0.999539 | 0.999660 | 0.058194 | 1 | 1 | no | 0 1 2 01 02 12 | no | -4.185833e-02 | - |
| 01101000 | X-in | 0.2 | 0.4379 | 0.2 | yes | 0.441431 | 0.112024 | 0.486517 | 0 | 0 | yes | 012 | yes | -1.377078e-03 | - |
| 01101000 | X-out | 0.2 | 0.4933 | 0.2 | yes | 0.056834 | 0.112024 | 0.486517 | 1 | 1 | no | 0 1 2 01 02 12 | no | -1.014590e-02 | - |
| 01101000 | X-in | 0.2 | 0.3767 | 0.23 | yes | 0.712235 | 0.542770 | 0.418530 | 0 | 0 | yes | 012 | yes | -7.019284e-03 | - |
| 01101000 | X-out | 0.2 | 0.4593 | 0.23 | yes | 0.310304 | 0.542770 | 0.418530 | 1 | 1 | no | 0 1 2 01 02 12 | no | -8.456864e-03 | - |
| 01101000 | X-in | 0.2 | 0.2821 | 0.25 | yes | 0.915016 | 0.868870 | 0.313438 | 0 | 0 | yes | 012 | yes | -1.463941e-02 | - |
| 01101000 | X-out | 0.2 | 0.3448 | 0.25 | yes | 0.803720 | 0.868870 | 0.313438 | 1 | 1 | no | 0 1 2 01 02 12 | no | -1.107253e-02 | - |
| 01101000 | X-in | 0.2 | 0.2192 | 0.255 | yes | 0.968427 | 0.952595 | 0.243604 | 0 | 0 | yes | 012 | yes | -1.989691e-02 | - |
| 01101000 | X-out | 0.2 | 0.268 | 0.255 | yes | 0.930880 | 0.952595 | 0.243604 | 1 | 1 | no | 0 1 2 01 02 12 | no | -1.416578e-02 | - |
| 01101000 | X-in | 0.2 | 0.1219 | 0.2575 | yes | 0.996145 | 0.994468 | 0.135410 | 0 | 0 | yes | 012 | yes | -2.901607e-02 | - |
| 01101000 | X-out | 0.2 | 0.149 | 0.2575 | yes | 0.992277 | 0.994468 | 0.135410 | 1 | 1 | no | 0 1 2 01 02 12 | no | -2.128351e-02 | - |
| 01101000 | X-in | 0.4 | 0.4379 | 0.2 | yes | 0.441431 | 0.111943 | 0.486527 | 0 | 0 | yes | 012 | yes | -4.604069e-04 | - |
| 01101000 | X-out | 0.4 | 0.4933 | 0.2 | yes | 0.056834 | 0.111943 | 0.486527 | 1 | 1 | no | 0 1 2 01 02 12 | no | -3.532869e-03 | - |
| 01101000 | X-in | 0.4 | 0.3769 | 0.23 | yes | 0.711568 | 0.541399 | 0.418813 | 0 | 0 | yes | 012 | yes | -2.364843e-03 | - |
| 01101000 | X-out | 0.4 | 0.4594 | 0.23 | yes | 0.309642 | 0.541399 | 0.418813 | 1 | 1 | no | 0 1 2 01 02 12 | no | -2.899368e-03 | - |
| 01101000 | X-in | 0.4 | 0.2836 | 0.25 | yes | 0.913166 | 0.865973 | 0.315081 | 0 | 0 | yes | 012 | yes | -4.928264e-03 | - |
| 01101000 | X-out | 0.4 | 0.3466 | 0.25 | yes | 0.799293 | 0.865973 | 0.315081 | 1 | 1 | no | 0 1 2 01 02 12 | no | -3.736921e-03 | - |
| 01101000 | X-in | 0.4 | 0.2231 | 0.255 | yes | 0.966234 | 0.949264 | 0.247872 | 0 | 0 | yes | 012 | yes | -6.646327e-03 | - |
| 01101000 | X-out | 0.4 | 0.2727 | 0.255 | yes | 0.925888 | 0.949264 | 0.247872 | 1 | 1 | no | 0 1 2 01 02 12 | no | -4.719783e-03 | - |
| 01101000 | X-in | 0.4 | 0.1404 | 0.2575 | yes | 0.993727 | 0.990915 | 0.156019 | 0 | 0 | yes | 012 | yes | -9.234601e-03 | - |
| 01101000 | X-out | 0.4 | 0.1716 | 0.2575 | yes | 0.987233 | 0.990915 | 0.156019 | 1 | 1 | no | 0 1 2 01 02 12 | no | -6.663053e-03 | - |
| 01101000 | X-in | 0.45 | 0.1418 | 0.2575 | yes | 0.993507 | 0.990587 | 0.157585 | 0 | 0 | yes | 012 | yes | -4.616932e-03 | - |
| 01101000 | X-out | 0.45 | 0.1733 | 0.2575 | yes | 0.986771 | 0.990587 | 0.157585 | 1 | 1 | no | 0 1 2 01 02 12 | no | -3.325128e-03 | - |
| 01101000 | X-in | 0.45 | 0.0752 | 0.258 | yes | 0.999225 | 0.998905 | 0.083605 | 0 | 0 | yes | 012 | yes | -5.805905e-03 | - |
| 01101000 | X-out | 0.45 | 0.092 | 0.258 | yes | 0.998500 | 0.998905 | 0.083605 | 1 | 1 | no | 0 1 2 01 02 12 | no | -4.364928e-03 | - |
| 01101000 | Xlow-in | 0.05 | 0.4448 | 0.195 | yes | 0.401429 | 0.048901 | 0.494252 | 0 | 0 | yes | 012 | yes | -9.071278e-04 | - |
| 01101000 | Xlow-out | 0.05 | 0.4971 | 0.195 | yes | 0.024885 | 0.048901 | 0.494252 | 1 | 1 | no | 0 1 2 01 02 12 | no | -1.511719e-02 | - |
| 01101000 | Xlow-in | 0.4 | 0.4448 | 0.195 | yes | 0.401429 | 0.048861 | 0.494257 | 0 | 0 | yes | 012 | yes | -2.020357e-04 | - |
| 01101000 | Xlow-out | 0.4 | 0.4971 | 0.195 | yes | 0.024885 | 0.048861 | 0.494257 | 1 | 1 | no | 0 1 2 01 02 12 | no | -3.661466e-03 | - |
| 10010001 | Y-in | 0.01 | 0.3834 | 0.32 | yes | 0.689187 | 0.732455 | 0.370453 | 1 | 1 | yes | 01 | yes | -1.046141e-03 | - |
| 10010001 | Y-out | 0.01 | 0.3575 | 0.32 | yes | 0.770696 | 0.732455 | 0.370453 | 0 | 0 | no | 0 1 2 02 12 012 | no | -2.920753e-02 | - |
| 10010001 | Y-in | 0.01 | 0.4632 | 0.35 | yes | 0.284113 | 0.311914 | 0.459057 | 1 | 1 | yes | 01 | yes | -3.300524e-03 | - |
| 10010001 | Y-out | 0.01 | 0.455 | 0.35 | yes | 0.338346 | 0.311914 | 0.459057 | 0 | 0 | no | 0 1 2 02 12 012 | no | -1.380296e-02 | - |
| 10010001 | Y-in | 0.01 | 0.4832 | 0.37 | yes | 0.138156 | 0.152907 | 0.481296 | 1 | 1 | yes | 01 | yes | -3.910577e-03 | - |
| 10010001 | Y-out | 0.01 | 0.4794 | 0.37 | yes | 0.167414 | 0.152907 | 0.481296 | 0 | 0 | no | 0 1 2 02 12 012 | no | -9.888986e-03 | - |
| 10010001 | Y-in | 0.01 | 0.4897 | 0.38 | yes | 0.086417 | 0.095254 | 0.488609 | 1 | 1 | yes | 01 | yes | -4.070141e-03 | - |
| 10010001 | Y-out | 0.01 | 0.4875 | 0.38 | yes | 0.104169 | 0.095254 | 0.488609 | 0 | 0 | no | 0 1 2 02 12 012 | no | -8.471338e-03 | - |
| 10010001 | Y-in | 0.1 | 0.3841 | 0.32 | yes | 0.686695 | 0.730109 | 0.371197 | 1 | 1 | yes | 01 | yes | -8.517532e-04 | - |
| 10010001 | Y-out | 0.1 | 0.3583 | 0.32 | yes | 0.768472 | 0.730109 | 0.371197 | 0 | 0 | no | 0 1 2 02 12 012 | no | -2.399925e-02 | - |
| 10010001 | Y-in | 0.1 | 0.4632 | 0.35 | yes | 0.284113 | 0.311348 | 0.459142 | 1 | 1 | yes | 01 | yes | -2.705203e-03 | - |
| 10010001 | Y-out | 0.1 | 0.4551 | 0.35 | yes | 0.337704 | 0.311348 | 0.459142 | 0 | 0 | no | 0 1 2 02 12 012 | no | -1.134693e-02 | - |
| 10010001 | Y-in | 0.1 | 0.4832 | 0.37 | yes | 0.138156 | 0.152752 | 0.481316 | 1 | 1 | yes | 01 | yes | -3.210199e-03 | - |
| 10010001 | Y-out | 0.1 | 0.4794 | 0.37 | yes | 0.167414 | 0.152752 | 0.481316 | 0 | 0 | no | 0 1 2 02 12 012 | no | -8.121669e-03 | - |
| 10010001 | Y-in | 0.1 | 0.4898 | 0.38 | yes | 0.085604 | 0.095191 | 0.488617 | 1 | 1 | yes | 01 | yes | -3.341099e-03 | - |
| 10010001 | Y-out | 0.1 | 0.4875 | 0.38 | yes | 0.104169 | 0.095191 | 0.488617 | 0 | 0 | no | 0 1 2 02 12 012 | no | -6.952696e-03 | - |
| 10010001 | Y-in | 0.3 | 0.385 | 0.32 | yes | 0.683468 | 0.726737 | 0.372257 | 1 | 1 | yes | 01 | yes | -4.246745e-04 | - |
| 10010001 | Y-out | 0.3 | 0.3595 | 0.32 | yes | 0.765102 | 0.726737 | 0.372257 | 0 | 0 | no | 0 1 2 02 12 012 | no | -1.224237e-02 | - |
| 10010001 | Y-in | 0.3 | 0.4633 | 0.35 | yes | 0.283432 | 0.310537 | 0.459265 | 1 | 1 | yes | 01 | yes | -1.362543e-03 | - |
| 10010001 | Y-out | 0.3 | 0.4552 | 0.35 | yes | 0.337061 | 0.310537 | 0.459265 | 0 | 0 | no | 0 1 2 02 12 012 | no | -5.779427e-03 | - |
| 10010001 | Y-in | 0.3 | 0.4832 | 0.37 | yes | 0.138156 | 0.152530 | 0.481345 | 1 | 1 | yes | 01 | yes | -1.622486e-03 | - |
| 10010001 | Y-out | 0.3 | 0.4795 | 0.37 | yes | 0.166653 | 0.152530 | 0.481345 | 0 | 0 | no | 0 1 2 02 12 012 | no | -4.121242e-03 | - |
| 10010001 | Y-in | 0.3 | 0.4898 | 0.38 | yes | 0.085604 | 0.095100 | 0.488628 | 1 | 1 | yes | 01 | yes | -1.690363e-03 | - |
| 10010001 | Y-out | 0.3 | 0.4875 | 0.38 | yes | 0.104169 | 0.095100 | 0.488628 | 0 | 0 | no | 0 1 2 02 12 012 | no | -3.524161e-03 | - |
| 10010001 | Ylow-in | 0.01 | 0.3415 | 0.3145 | yes | 0.811627 | 0.849587 | 0.323857 | 1 | 1 | yes | 01 | yes | -1.377206e-04 | - |
| 10010001 | Ylow-out | 0.01 | 0.3062 | 0.3145 | yes | 0.881025 | 0.849587 | 0.323857 | 0 | 0 | no | 0 1 2 02 12 012 | no | -3.838453e-02 | - |
| 10010001 | Yhigh-in | 0.01 | 0.4906 | 0.3815 | yes | 0.079084 | 0.087615 | 0.489552 | 1 | 1 | yes | 01 | yes | -4.085321e-03 | - |
| 10010001 | Yhigh-out | 0.01 | 0.4885 | 0.3815 | yes | 0.096131 | 0.087615 | 0.489552 | 0 | 0 | no | 0 1 2 02 12 012 | no | -8.281599e-03 | - |
| 10010001 | Ylow-in | 0.3 | 0.3447 | 0.3145 | yes | 0.803963 | 0.842395 | 0.327462 | 1 | 1 | yes | 01 | yes | -5.541081e-05 | - |
| 10010001 | Ylow-out | 0.3 | 0.3102 | 0.3145 | yes | 0.874428 | 0.842395 | 0.327462 | 0 | 0 | no | 0 1 2 02 12 012 | no | -1.599170e-02 | - |
| 10010001 | Yhigh-in | 0.3 | 0.4906 | 0.3815 | yes | 0.079084 | 0.087484 | 0.489569 | 1 | 1 | yes | 01 | yes | -1.698002e-03 | - |
| 10010001 | Yhigh-out | 0.3 | 0.4885 | 0.3815 | yes | 0.096131 | 0.087484 | 0.489569 | 0 | 0 | no | 0 1 2 02 12 012 | no | -3.444057e-03 | - |
| 01101000 | Xbeyond | 0.45 | 0.001 | 0.26 | yes | 1.000000 | 1.032128 | 0.000000 | 1 | 1 | no | 0 1 2 01 02 12 | no | -5.597838e-03 | - |
| 01101000 | Xbeyond | 0.45 | 0.001 | 0.28 | yes | 1.000000 | 1.351491 | 0.000000 | 1 | 1 | no | 0 1 2 | no | -3.636080e-03 | - |
| 01101000 | Xbeyond | 0.45 | 0.001 | 0.3 | yes | 1.000000 | 1.614082 | 0.000000 | 1 | 1 | no | 0 1 2 | no | -2.010872e-03 | - |
| 01101000 | Xbeyond | 0.45 | 0.001 | 0.33 | yes | 1.000000 | 1.801671 | 0.000000 | 1 | 1 | no | 0 1 2 | no | -1.638116e-04 | - |
| 01101000 | Xbeyond | 0.2 | 0.01 | 0.26 | yes | 0.999999 | 1.036255 | 0.000000 | 1 | 1 | no | 0 1 2 01 02 12 | no | -3.200161e-02 | - |
| 01101000 | Xbeyond | 0.2 | 0.01 | 0.28 | yes | 0.999999 | 1.357592 | 0.000000 | 1 | 1 | no | 0 1 2 | no | -2.094327e-02 | - |
| 01101000 | Xbeyond | 0.2 | 0.01 | 0.3 | yes | 0.999999 | 1.621892 | 0.000000 | 1 | 1 | no | 0 1 2 | no | -1.165367e-02 | - |
| 01101000 | Xbeyond | 0.2 | 0.01 | 0.33 | yes | 0.999999 | 1.810736 | 0.000000 | 1 | 1 | no | 0 1 2 | no | -9.559546e-04 | - |
| 01101000 | Xbeyond | 0.05 | 0.05 | 0.26 | yes | 0.999790 | 1.041773 | 0.000000 | 1 | 1 | no | 0 1 2 01 02 12 | no | -4.182554e-02 | - |
| 01101000 | Xbeyond | 0.05 | 0.05 | 0.28 | yes | 0.999790 | 1.365738 | 0.000000 | 1 | 1 | no | 0 1 2 | no | -2.750988e-02 | - |
| 01101000 | Xbeyond | 0.05 | 0.05 | 0.3 | yes | 0.999790 | 1.632313 | 0.000000 | 1 | 1 | no | 0 1 2 | no | -1.536966e-02 | - |
| 01101000 | Xbeyond | 0.05 | 0.05 | 0.33 | yes | 0.999790 | 1.822825 | 0.000000 | 1 | 1 | no | 0 1 2 | no | -1.266535e-03 | - |
