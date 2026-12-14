# crossover_resum — hypotheses (committed before any code of this study)

PyPhi pin b78d0e342 (1.2.1.dev1470+gb78d0e342), exact IIT 4.0, built with a **stub graphillion** module (the SET_UNI/BI partitions and every quantity used here do not call it). --jobs 2 at most, no other run of this study at the same time.

## Disclosure

- I wrote #1518, #1523, #1525, #1528, #1531 and #1534 (all unmerged, not edited here). #1534 left two open items: the crossover η_c of G_B = G_A (a fifth voter stops raising ε_∞ and starts lowering it) is reproduced by the order-6 series only for η_c ≳ 0.40 (H7b: 31 of 42 within 0.005; 9 of 18 in [0.30, 0.35)), and its size bound (c_1 δ)² failed at the 28 rows with |c_1| < 1. This study (a) resums the expansion for η_c below 0.40 and (b) adds the δ³ term, with a bound K·δ² fixed in advance.
- **Feasibility checks run before this file** (the tolerances and constants below were set knowing them; none of the tests below is on the same pairs or rules):
  1. *Resummed forms on the 42 crossovers of #1534* (its 113 pairs, 4 → 5 voters, both hubs, exact η_c in [0.30, 0.495]). Padé [4/4] of the series difference (order 9): within 5e-5 at 42 of 42, including the 18 in [0.30, 0.35) and the 13 in [0.35, 0.40). Padé [3/3] (order 7): within 0.005 at 13 of 18 in [0.30, 0.35), 12 of 13 in [0.35, 0.40) (largest errors 0.150 and 0.061). The logarithm of G replaced by its Padé [2/2] (all else exact): within 5e-5 at 42 of 42; Padé [1/1]: within 6e-4 at 42 of 42; the exact logarithm with the exact polynomials: exact.
  2. *The δ³ term on the 48 rules of #1531 and #1534* (996 rows, η ∈ {0.455, 0.475, 0.4875, 0.4975}, the same state, hub and d conventions as #1534): max err(L1)/δ² = 71.2 (at η = 0.455; 55.6, 47.8, 42.4 at 0.475, 0.4875, 0.4975); max err(L2)/δ³ = 237.6 (181.3, 153.6, 134.7); max err(L2) = 0.0024 at η = 0.4875 and 0.00002 at 0.4975; L2 closer than L1 at 996 of 996. The relative deviation of the L1 error from the leading −c_2 δ² was at most 0.159 at η = 0.4875 and 0.030 at 0.4975.
  3. *Size of the fresh sets:* 9 new weighted threshold functions with n = 5 exist (weights ≤ 7, f > ½, no dummy voter, not among #1531's 19 or #1534's 29); their pairs and the 3 → 4 voter pairs give 10 exact crossovers in [0.20, 0.495] (9 below 0.40) at untied P_d, and more when ties are included.
- The test sets below are new rules, new pairs (the 4 → 5 pairs with B among the 9 new functions; all 3 → 4 pairs, not used before) and new η; the 48 prior rules at new η are scored for (b) as a second set. The 42 crossovers of #1534 are the feasibility set above and are reported, not scored.

## Definitions (as #1534)

State: voter d at 0 against the other n − 1 voters at 1; a = 1 (rows with a ≠ 1 are skipped and counted). δ := 1 − 2η. G_n as #1528/#1531, from the closed form (exact in η). Weighted threshold rules (w, q), weights non-increasing, d = index in the weight tuple, one d per distinct weight value; both hubs s0 ∈ {0, 1}.

- **Series.** G = Σ_{k ≥ 1} g_k δ^k from exact Fourier arithmetic on the truth table (as #1534, carried to order 9). c_1 = g_2/g_1 (#1534); **c_2 := g_3/g_1**. L0 = g_1 δ, L1 = L0 (1 + c_1 δ), **L2 = L0 (1 + c_1 δ + c_2 δ²)**; err(·) = |·/G − 1|.
- **Exact polynomial form.** P_a(x), P_a(x^d) and q0 are polynomials in δ of degree ≤ n (Fourier); with z = (P_a(x^d) − P_a(x))/(2 P_a(x)), G = (2^n f_{s0}/q0) · P_a(x) · ln(1 + z)/ln 2. The **resummed log forms** replace ln(1 + z) by Padé [1/1] 2z/(2 + z) or [2/2] z(6 + z)/(6 + 4z), everything else unchanged; G^{[1/1]}, G^{[2/2]}.
- **Crossover.** For A (n voters) and B (n + 1) with a shared voter d: η_c = first sign change of G_B − G_A as η decreases from 0.495 to 0.20 (a = 1 at both members), by bisection; pairs with a crossover in this range are scored whether P_d is tied or not. Predictions: **(T44)** the smallest root in δ ∈ (0.002, 0.7] of the numerator of the Padé [4/4] of (g^B − g^A)(δ)/δ (series coefficients g_1 … g_9); **(T33)** the same with Padé [3/3] (g_1 … g_7); **(R22)**, **(R11)** the smallest root in δ ∈ (0, 0.7] (grid 0.0005, then bisection) of G_B^{[·]} − G_A^{[·]}. η_c^{pred} = (1 − δ_c)/2.

## Test points (fixed here)

- **η for (b):** 0.455, 0.475, 0.4875, 0.4975 (none used by #1511–#1534). **η for the sign grid (H10):** 0.275, 0.325, 0.375, 0.425, 0.455.
- **New rules:** w54322q8, w54321q7, w54221q6, w53321q7, w53311q6, w53221q5, w53211q5, w52221q6, w52211q5 (weights then quota; n = 5; f > ½, no dummy voter). **Prior rules:** the 19 of #1531 and the 29 of #1534.
- **Pairs (fresh):** (4 → 5) A = B minus one voter (one removal per distinct weight), B one of the 9 new rules, A kept if f_A > ½ with no dummy voter; (3 → 4) the same with B among the 9 rules with n = 4 of #1531 and #1534. d among the shared voters (one per distinct weight value), both hubs.
- **PyPhi roots (dissenter = voter 1, others 1e-6; the weights are reordered so that d is voter 1):** the first 3 fresh 4 → 5 crossovers with η_c ∈ [0.30, 0.40], in the order of the sorted list (pair name, d, hub); for each, both members at η = round(η_c^{pred}, 2) − 0.01 and + 0.01 (12 roots). Each root of A − K by the scan to ½ of #1531; at e* − 1e-6, e*, e* + 1e-6 every partition is scored by evaluate_partition, true minimum by (normalized φ, −φ), PyPhi's tie rule, sia beside it. A family without a unique root is reported and not scored; at least 4 roots must be found.
- **Quick (CI) subset:** all formula-level hypotheses on the full sets (they take seconds to minutes) and the PyPhi roots of the first crossover only (4 roots). **QUICK PASS requires every hypothesis below to hold on the quick subset and every set to be non-empty.**

## Hypotheses (SUPPORTED only if it holds at every point of its set)

- **H1 (the L1 error is second order with a fixed constant).** err(L1) ≤ 80 δ² at every row of the new rules and of the prior rules, at the four η of (b).
- **H2 (L2 error is third order with a fixed constant).** err(L2) ≤ 260 δ³ at every row of both sets.
- **H3 (L2 beats L1).** err(L2) < err(L1) at every row with err(L1) > 1e-9.
- **H4 (size of L2).** err(L2) ≤ 0.5% at every row with η ∈ {0.4875, 0.4975}.
- **H5 (the δ³ term is the L1 error).** |(L1/G − 1) + c_2 δ²| ≤ 0.10 |c_2| δ² at every row with η = 0.4975 and ≤ 0.25 |c_2| δ² at η = 0.4875 (rows with |c_2| δ² > 1e-7).
- **H6 (T44).** |η_c^{pred} − η_c| ≤ 0.002 at every fresh crossover in [0.20, 0.495]; reported separately for η_c < 0.40 and ≥ 0.40, and at tied rows.
- **H7 (R22).** The same tolerance 0.002 for the Padé [2/2] log form at every fresh crossover.
- **H8 (R11).** The same tolerance 0.002 for the Padé [1/1] log form at every fresh crossover.
- **H9 (T33 is not enough).** At least one fresh crossover has |η_c^{T33} − η_c| > 0.005.
- **H10 (sign grid).** At every (pair, hub, η) of the sign grid with a = 1 at both members and |G_B − G_A| > 1e-6: sign(G_B − G_A) equals the sign of the Padé [4/4] rational function δ·N(δ)/D(δ) of (T44) at δ = 1 − 2η, and equals sign(G_B^{[2/2]} − G_A^{[2/2]}).
- **H11 (PyPhi at the crossovers).** At every root found: weakest cut branch A at e* − 1e-6 and branch B (the cut out({1}), voter 1's input only) at e* + 1e-6, both at e*; per-partition φ as derived (≤ 1e-9); |e* − ε_∞(G)| ≤ 1e-4; and for each pair, sign(e*_B − e*_A) = −sign(G_B − G_A) at both η, with the sign differing between η_c^{pred} − 0.01 and + 0.01.
- **H12 (sia, descriptive).** sia equals the list-order scan that stops at the first non-positive partition at every cut point; I report sia − true minimum. Not studied.

## Controls (a failure stops the run)

- **C1** TPM builder equals input_tpm at ε = 0 for the PyPhi rules; f > ½ and no dummy voter for every rule used.
- **C2** The derived ordered partition list equals PyPhi's as a sequence (N = 5, 6).
- **C3** The exact polynomial form (exact logarithm) equals the closed-form G within 1e-9 relative at every row of (b) and at every sign-grid point.
- **C4** The order-9 series reproduces G within 1e-9 relative at η = 0.4975 at every row.

## What would change my mind

- If H6 fails while H7 holds, the series difference is the problem (convergence or spurious roots) and the rational form is the one to use.
- If H7 and H8 both fail on the fresh pairs but held on the 42 of #1534, the forms were tuned to those pairs.
- If H1 or H2 fail at η = 0.4975, the constants 80 and 260 were set from rules that are not representative of the new ones.
- If H9 fails (T33 is within 0.005 everywhere), the failures of Padé [3/3] seen on #1534's pairs do not generalise, and "order 9 is needed" is not claimed.

## Amendment 1 (after the first quick run, before the full run and before any PyPhi result of this study)

The first quick run showed that the fresh 4 → 5 crossovers lie at η_c = 0.2048, 0.2334, 0.2394, 0.2432, 0.2802, 0.2075 (none in [0.30, 0.40]); the 4 fresh 3 → 4 crossovers have η_c = 0.2177, 0.3139, 0.3148, 0.4071. The PyPhi family of H11 (the first 3 fresh 4 → 5 crossovers with η_c ∈ [0.30, 0.40]) is therefore **empty**. I do not change it: **H11 as registered is reported as not scored (N)**. A replacement is registered here, as a new hypothesis, before any PyPhi root of this study was computed:

- **H11′ (PyPhi at the crossovers, amended set).** Roots at the first 3 fresh 4 → 5 crossovers with η_c ∈ [0.20, 0.30) in the sorted list (pair name, d, hub), and at every fresh 3 → 4 crossover with η_c ∈ [0.30, 0.40) (2 of them), the same η = round(η_c^{pred}, 2) ∓ 0.01 for both members, same checks as H11 (branch A below / B above, φ as derived ≤ 1e-9, |e* − ε_∞(G)| ≤ 1e-4, sign(e*_B − e*_A) = −sign(G_B − G_A) at both η and a flip between them). At least 4 roots must be found. 3 → 4 pairs have 4 and 5 nodes; control C2 is extended to N = 4.
- **Quick (CI) subset** for H11′: the first 3 → 4 crossover only.
- The quick verdict ignores H11 (N) and requires every other hypothesis to hold.

The formula-level results of the first quick run (H1–H10) were seen before this amendment; they are not changed by it, and the code was not changed for them.
