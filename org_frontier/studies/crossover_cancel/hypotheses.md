# crossover_cancel — hypotheses (committed before any code of this study)

PyPhi pin b78d0e342 (1.2.1.dev1470+gb78d0e342), exact IIT 4.0, built with a **stub graphillion** module (the SET_UNI/BI partitions and every quantity used here do not call it). --jobs 2 at most, no other run of this study at the same time.

## What this study tests

#1541 predicted the crossover η_c of G_B = G_A with the Padé [4/4] of the order-9 series of G_B − G_A (T44), the Padé [5/3] (T53) and the log-[2/2] form. T44 missed 70 of 1173 crossovers. In 26 of the 70 the [4/4] numerator and denominator have a root at the same place (within 1e-4), the prediction is that root, and the root is not a crossover. **The rule tested here (T44c):** take the numerator of the Padé [4/4] of (g^B − g^A)(δ)/δ, drop every real numerator root in (0, 0.8] that lies within 1e-4 (in δ) of a real denominator root in (0, 0.8], and predict the smallest remaining real root in (0.002, 0.7]. η^{pred} = (1 − δ^{pred})/2. The test is on pairs that none of #1534, #1537, #1541 used.

## Disclosure

- I wrote #1518 … #1541 (all unmerged, not edited here). The code is a copy of #1541's modules (cuts, derive, expand, lib, nhl, rules, pairs) with the module path renamed, plus a new study.py. pairs.py gained helpers only.
- **The rule was derived from #1541's data, after that study was scored.** On #1541's 1173 crossovers the rule gives 1127 within 0.002 against 1103 for plain [4/4]; it repairs all 26 doublet misses to within 0.004 (24 within 0.002; the other 2 are off by 0.0032) and harms none (no crossover that plain [4/4] hit is missed by the rule). The largest zero–pole gap (in δ) among the 26 doublet misses is 6.3e-6; the data hold 33 rows in all with a numerator and a denominator root within 1e-4, and the largest gap among those 33 is 7.6e-5 (the 7 rows that are not misses). **Tolerances H2 (0.004), H3 (80%) and H4 (1e-5) were set knowing this.** That data is not used to score anything below.
- **Why the sets below.** Feasibility counts, all with the exact crossover only (closed form of G, no [4/4], T44c or log-[2/2] value evaluated on any pair of the sets below):
  1. *The "B on n + 1 voters" universe is exhausted* for the monotone rules with f > ½ and no dummy at 3, 4, 5 voters (#1531, #1534, #1537, #1541; 2, 9, 84 classes at n = 3, 4, 5).
  2. *Lone dissenter at 1 (others at 0)*: 1 crossover in all 190 nested pairs, 9 in every 10th of the 4618 unnested pairs: too thin, not used.
  3. *Non-monotone rules* (1588 classes on 4 voters, random 5-voter samples): exact crossovers are plentiful (252 in every 5th of 6338 nested 4 → 3 pairs), but on one smoke-test pair PyPhi's per-partition φ differs from the derived value by 0.65 and e* is 0.02 from ε_∞(G) (and the closed form G was negative at some crossovers): the closed form and its derivation do not carry over to non-monotone rules. **Not used. This is a limit of the theory, not a result about the rule.**
  4. *Six voters* is not used (another line of work covers it).
  5. *What is left and fresh:* pairs of rules **of the same size** (5 vs 5, 4 vs 4, 3 vs 3) and pairs two sizes apart (3 vs 5), unnested: #1534, #1537 and #1541 only compared n with n + 1 voters. Counts (exact crossover only): 5 vs 5: 39802 pairs, 98 crossovers in a systematic sample of 399 pairs (every 100th), 70 below 0.40, 4 pairs (hub) with two sign changes; 3 vs 5: 852 pairs, 23 crossovers in 172 rows (every 10th); 4 vs 4: 142 pairs, 24 crossovers in 284 rows (all); 3 vs 3: 2 pairs, 4 rows, 0 crossovers.
  6. *PyPhi at larger systems (smoke test, not scored).* One nested pair of 5 and 6 voters (a set I do not use) at N = 7 ran in 468 s: TPM control passed, per-partition φ as derived (≤ 1e-14), branch A below e* and out({1}) above, e* equals ε_∞(G) within 1e-6. So the PyPhi block works as is for monotone rules; it was not run on any pair of the sets below.
- **The only code run on the sets below before this file:** the exact-crossover counts in item 5 (closed form of G only). The polynomial and series code (control C3) was run on two 5 → 6 pairs and the PyPhi block on one 5 → 6 pair, none of them in the sets.
- The three pair types are not "adding a voter". The question here is only about the numbers: G_B − G_A as a function of η and where it changes sign.

## Definitions (as #1541 unless stated)

State: voter d at 0 against the other voters at 1; a = 1 (rows with a ≠ 1 are skipped). δ := 1 − 2η. G as #1528/#1531 from the closed form; both hubs s0 ∈ {0, 1}. Rules are monotone truth tables (rules.py) with f > ½ and no dummy voter; the classes are the same universes as #1541 (84 at n = 5, 9 at n = 4, 2 at n = 3).
- **Crossover.** For rule A (voter d_A) and rule B (voter d_B): η_c = first sign change of G_B − G_A as η decreases from 0.495 to 0.20 on the grid 0.495, 0.490, …, 0.200 (a = 1 at both), by bisection; δ_c = 1 − 2η_c.
- **Predictions.** T44, T53, R22 (log-[2/2]: ln(1 + z) → z(6 + z)/(6 + 4z), smallest root in δ ∈ (0, 0.62]), R11, and T44c (above). A **[4/4] miss**: T44 has no root or |η^{T44} − η_c| > 0.002. A **doublet miss**: a miss whose T44 root is within 1e-4 of a real denominator root in (0, 0.8] (the kind "doublet" of #1541). A **doublet row**: any crossover with a real numerator root within 1e-4 of a real denominator root (both in (0, 0.8]).

## Test sets (fixed here)

- **S55.** A and B in the universe on 5 voters, canonical masks mask_A < mask_B, d_A one voter per symmetry class of A, d_B one per class of B: 39802 pairs in the order (A name, B name, d_A, d_B); **every 4th pair** (indices 0, 4, 8, …), both hubs.
- **S35.** A in the universe on 3 voters, B on 5 voters, d one per class each: all 852 pairs; both hubs.
- **S44.** A < B in the universe on 4 voters: all 142 pairs; both hubs. (S33: the one pair of the 3-voter rules, reported if it has a crossover.)
- **Crossover sets.** A (pair, hub) belongs to the crossover set if the exact crossover exists in [0.20, 0.495].
- **Quick (CI) subset:** every 80th pair of S55, every 8th of S35, every 4th of S44, S33; PyPhi at the first S55 crossover with η_c ∈ [0.30, 0.40) only (4 roots). QUICK PASS requires every set non-empty and every hypothesis below (except the sets' size remarks) to hold on it.
- **PyPhi roots (dissenter = voter 1, others 1e-6; the rule re-ordered so that d is voter 1):** the first 2 crossovers of S55, the first of S35 and the first of S44 with η_c ∈ [0.30, 0.40) (in list order); both members at η = round(η^{R22}, 2) − 0.01 and + 0.01 (4 roots each, 16 at most). A family without a unique root is reported and not scored; at least 4 roots must be found.

## Hypotheses (SUPPORTED only if it holds at every point of its set; refutations are reported as such)

- **H1 (no harm).** At every crossover where T44 is within 0.002 of η_c, T44c is within 0.002.
- **H2 (repair).** At every doublet miss, T44c has a root and is within 0.004 of η_c.
- **H3 (repair, tight).** T44c is within 0.002 of η_c at at least 80% of the doublet misses.
- **H4 (the cancellation is exact).** At every doublet miss, the numerator root and the denominator root differ by less than 1e-5 (in δ).
- **H5 (log-[2/2] on pairs that are not "add a voter").** |η^{R22} − η_c| ≤ 0.002 at every crossover.
- **H6 (no extra or missing sign change).** At every grid point of every (pair, hub) at which a = 1 for both and |G_B − G_A| > 1e-6: sign(G_B^{[2/2]} − G_A^{[2/2]}) = sign(G_B − G_A).
- **H7 (PyPhi at the crossovers).** At every root found: weakest cut branch A at e* − 1e-6 and branch B (cut out({1})) at e* + 1e-6, both at e*; per-partition φ as derived (≤ 1e-9); |e* − ε_∞(G)| ≤ 1e-4; for each pair, sign(e*_B − e*_A) = −sign(G_B − G_A) at both η, differing between η^{R22} − 0.01 and + 0.01.
- **H8 (sia, descriptive).** sia equals the list-order scan that stops at the first non-positive partition at every cut point; the true minimum is reported next to sia. Not studied.

H2–H4 are reported as **not scored (N)** if the sets hold no doublet miss. Descriptive lines (not hypotheses): the number of doublet rows (a numerator and a denominator root within 1e-4, miss or not) and the largest gap among them; misses of T44 and of T44c by kind (doublet, near-pole within 0.03, no pole, other) and how many T53 repairs.

## Controls (a failure stops the run)

- **C1** TPM builder equals input_tpm at ε = 0 for the PyPhi rules; f > ½, no dummy voter and monotone for every rule used.
- **C2** The derived ordered partition list equals PyPhi's as a sequence (N = 4, 5, 6).
- **C3** At every exact crossover the exact polynomial form equals the closed-form G within 1e-9 relative, for A and for B.
- **C4** The universes hold 2, 9, 84 classes for n = 3, 4, 5 and S55 holds 39802 pairs, S35 852, S44 142.
- **C5** No scored pair has A and B on n and n + 1 voters (the pairs of #1534, #1537, #1541); every scored pair is S55, S35, S44 or S33.

## What would change my mind

- If H1 fails, the rule removes a true root (a numerator and a denominator root that agree within 1e-4 but are a real crossover); the failing rows would be listed.
- If H2 or H3 fail, #1541's repairs were a fit to its own 26 rows.
- If the sets hold no doublet miss, the rule is untested here and I say so.
