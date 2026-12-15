# set_only_reach — findings

Exact IIT 4.0 whole-system Φ (`new_big_phi.sia`, state 0 0 0 0) and, for every point, every partition of `system_partitions(…, "SET_UNI/BI")` through `evaluate_partition`, PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), 2 workers, cached on disk (cache not committed).
**Disclosure:** the runs used `/workspace/obgs-venv`, where `graphillion` is a one-file stub; system Φ does not use it. Hypotheses committed first (`3fcc95b28`), before the study code was pushed and before any PyPhi evaluation of the 82 points; not amended. The closed form, both grid scans and the choice of points were made with formula code only before registering (hypotheses.md says so).
Outputs: `results/quick_output.txt`, `results/run_output.txt` (all 82 rows), `results/results.json`.

**Scores: H1–H7 all SUPPORTED (7 of 7). No hypothesis was refuted.**

## The answer

**The region is a threshold in q.** Write P1 = p + (1 − 2p) τ0(η) (the hub's chance of reading 1 when all voters read 0), F = p + (1 − 2p)(3/8), c(q) = log2(2 / (1 + (q/(1 − q))³)) and h0(x, F) = x log2(x/F) − (1 − x) log2((1 − x)/(1 − F)). The hub's effect state is 1 exactly when h0(P1, F) + c (2 P1 − 1) > 0. Both tables have P1 < ½ in their windows, so σ = 1 iff **c < c\* = h0(P1, F)/(1 − 2 P1)**, and since c falls as q rises this is a threshold q\* = r/(1 + r), r = (2^(1 − c\*) − 1)^(1/3) (q\* = 0 if c\* ≥ 1). The closed form agreed with the root-based σ at 300 lattice points and with PyPhi's effect state at all 82 points (H2, H5, H6).

- **X = 01101000 (σ = 0 needed):** set-only with the right σ iff 0.190983 < η ≤ 1/3 **and q < q\*(p, η)**. The region exists only for η below **η_sup = 0.2580725** (it is a supremum, reached as p → ½ and q → 0, never attained); at q = 0.001 the region ends at η = 0.25752 (p = 0.05), 0.25783 (p = 0.2), 0.25805 (p = 0.4) and 0.25807 (p = 0.495); at q = 0.2 it ends near 0.2562 to 0.2567, and at q = 0.4 near 0.2351 to 0.2353.
- **Y = 10010001 (σ = 1 needed):** set-only with the right σ iff 0.313859 < η ≤ 0.381966 **and q > q\*(p, η)**. The whole window is reachable. q\* rises with η from 0.3200587 at the start of the window to 0.4898376 at its end (p = 0.0001), is at most 0.4898567 for p up to 0.495, and depends on p only in the fourth decimal (e.g. at η = 0.36: 0.4718 for p = 0.0001 and 0.4719 for p = 0.495). Every (p, η) in the window has some q below ½ that works.

**Why σ = 0 stops X.** Below η = 0.2713 only the set of all three voters moves X's reading toward σ = 0, and the all-voter cut does so iff P1 > F. So the point needs F < P1 < θ, where θ is the hub's threshold (σ = 1 iff P1 > θ, θ between F and ½). Measure everything as how far it is from F toward ½. P1 is at 8 τ0 − 3 = 24 η (1 − η)² − 3 of the way, for every p and q (0 at η = 0.190983, 0.409 at η = 0.2581, 0.556 at η = 1/3). The threshold θ is at most ln 2 / (1 + ln 2) = 0.409384 of the way: that is the limit as p → ½ (the expansion is in hypotheses.md) and q → 0, and it is smaller for any other (p, q). Setting P1's position equal to the largest possible θ position gives 24 η (1 − η)² − 3 = ln 2 / (1 + ln 2), i.e. η_sup = 0.2580725. Past that, P1 is beyond θ for every p and q: σ = 1, the sign s flips, the three single voters then move the reading (Δ_j > 0), and the point is a single-voter point. The 12 PyPhi points beyond η_sup (η = 0.26, 0.28, 0.30, 0.33) all had a single class negative.
For Y the strip runs the other way (σ = 1 needs ρ_Y(η) = 5 − 24 η + 32 η² − 8 η³ above ρθ), and ρθ → 0 as q → ½, so every η is reachable with q near ½; the cost rises as ρ_Y falls from 0.372 to 0.056 across the window.
What is exact and what is checked: the closed form, the q-monotonicity of ρθ (h falls with c below ½) and the p → ½ limit are exact. That ρθ rises with p, so that the supremum is the corner, was checked on a 99 × 14 grid (every column and row monotone), not proved; the largest region end on the grid is 0.2580724, within 7e-8 of η_sup.

**A correction to #1538.** Its limits paragraph said X had σ = 0 only up to η = 0.2561 and Y σ = 1 only up to 0.3815. The true limits are 0.2581 (X, supremum) and 0.381966 (Y, the full window). The 0.2561 matches where the region ends for q near 0.2, not the overall limit; I did not trace how the coarse scan stopped there.

## PyPhi

82 points: 35 in the region (X 19, Y 16), 35 just outside it but inside the η window (X 19, Y 16) and 12 for X beyond η_sup. The in-region and out-of-region points come in 35 pairs at the same (p, η) with q on the two sides of q\* (about 10% of the distance, or half way to ½ for X when 1.1 q\* would pass it).
- **In region (H3a, 35/35):** set-only. The negative classes were exactly the all-voter set {0, 1, 2} for X (19 points) and exactly the pair {0, 1} for Y (16 points) (H7, 35/35). Φ (all-cuts minimum) from −0.05406 to −2.0e-4 for X and from −0.0041 to −5.5e-5 for Y.
- **Out of region (H3b, 35/35):** PyPhi's effect state was the other σ (every pair of inside and outside points flipped σ; H2), a single class was negative, and the point was not set-only. Φ was negative at all 82 points.
- **Beyond η_sup (H3c, 12/12):** σ = 1 and single classes negative; at the 9 points with η = 0.28, 0.30 and 0.33 the only negative classes are the three singles, and at the 3 points with η = 0.26 the pairs are negative as well.
- **Class signs (H4):** at all 82 points, all 574 classes: φ_e(K, ∅) < −1e-9 exactly when G_K > 1e-9.

**`sia` next to the true minimum (reported, not studied).** The sign of `sia` Φ matched at all 82 points. `sia` equals the minimum (smallest Φ/E, ties to the larger Φ) at 41; at the other 41 it is above the minimum (less negative; |sia|/|min| from 0.017 to 0.674), never below. In region it equals the minimum at 32 of 35 (the three exceptions are Y points at η = 0.38 and 0.3815, p = 0.01 and 0.1; sia −0.00106, −0.00020 and −0.00135 against minima −0.00407, −0.00334 and −0.00409); out of region it equals it at 9 of 47.

## Hypotheses

| | statement | result |
|---|---|---|
| H1 | study code reproduces the prediction table | 82/82 — SUPPORTED |
| H2 | effect state is (σ, 0, 0, 0) with σ from c < c\*, no negative cause value | 82/82 — SUPPORTED |
| H3 | (a) in region: set-only; (b) just outside, in window: single class negative, not set-only; (c) X beyond η_sup: the same | 35/35, 35/35, 12/12 — SUPPORTED |
| H4 | φ_e(K, ∅) < 0 iff G_K > 0, every class | 82/82 points (574 classes) — SUPPORTED |
| H5 | X scan: ρθ below ln2/(1 + ln2), rising in p, falling in q; region end below η_sup, within 1e-6 of it; σ closed form = root form | all hold (1,386 grid points, 225 lattice points) — SUPPORTED |
| H6 | Y scan: q\* in (0, ½), rising in p and η, 0.3200587 → 0.4898376, at most 0.4898567; σ forms agree | all hold (20,000 grid points, 75 lattice points) — SUPPORTED |
| H7 | negative classes in region are exactly {0, 1, 2} (X) and {0, 1} (Y) | 35/35 — SUPPORTED |

## Limits and disclosures

- Three voters, tables X and Y only. The other six tables of #1538 are complements with f = 5/8, outside the f < ½ model, and were not tested.
- The p-dependence of ρθ (hence "the supremum is the p → ½ corner") is grid-checked, not proved. The closed form for σ, the q-monotonicity and the limit value are exact.
- The 82 PyPhi points were chosen at the formula boundary, ±10% of the way to the nearest relevant limit, plus fixed X points beyond η_sup; they test the boundary, not a random sample of the region.
- Extreme q values (up to 0.4971) were used for the Y points near the window end; all those Φ values were far above the 1e-9 tolerance (smallest 5.5e-5 in region).
- Fixed state 0 0 0 0, f < ½, p < ½, q < ½, one hub, equally reliable voters. No reliability ε vectors, dummy tables, six voters, κ or the fifth-voter threshold, and no study of the `sia` early stop.
- `study.py` was written after the pre-registration from a trimmed copy of #1538's code (that PR is open and not on contrib, so nothing is imported from it); H1 checks that it agrees with the table.

Reproduce: `python -m org_frontier.studies.set_only_reach.study --quick`; `--compute --jobs 2` for all 82 points (cached; about a minute); `--formulas` for the two grid scans (about 25 s).
