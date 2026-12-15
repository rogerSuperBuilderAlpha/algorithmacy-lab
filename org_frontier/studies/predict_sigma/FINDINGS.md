# predict_sigma — findings

Exact IIT 4.0 whole-system Φ (`new_big_phi.sia`, state 0…0) and, for every point, every partition of `system_partitions(…, "SET_UNI/BI")` through `evaluate_partition`, PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), 2 workers, cached on disk (cache not committed).
**Disclosure:** the runs used `/workspace/obgs-venv`, where `graphillion` is a one-file stub; system Φ does not use it. Hypotheses committed first (`fe2ccd293`), before any study code on this branch or any PyPhi evaluation of the 360 points; not amended.
Outputs: `results/quick_output.txt`, `results/run_output.txt` (all 360 rows), `results/results.json`.

**Scores: H1–H9 all SUPPORTED (9 of 9).**

## The answer

**σ is a threshold on P1.** The effect side picks σ = 1 iff h(P1) > 0, with h(x) = x[log2(x/F) + c] − (1 − x)[log2((1 − x)/(1 − F)) + c]. h has exactly one sign change at all 360 points (H2), so σ = 1 iff P1 > θ, θ the root of h in (0, ½). Here P1 = T(0…0) depends on the table, η and p; F on the fraction f of 1s in the table and p; c on q and n. Measured: PyPhi's effect state was (σ, 0…0) with σ as predicted at 360/360 points (H3); σ = 1 at 145 of them. The simple rule "σ = 1 iff P1 > ½" would be right at 340 of 360; the 20 points it misses all have σ = 1 with P1 < ½ (down to P1 = 0.379), which the threshold rule gets right. P1 ≥ ½ gave σ = 1 at all 125 such points (H4). The pattern of σ across η matched in all 72 (table, p, q) cells (H5), including the 12 cells where σ flips with η.

**The combined test works.** Taking σ from the threshold and applying the push rule of #1524 (Φ < 0 iff some voter's push points towards σ) gave the sign of Φ at 360/360 points (H6): 192 negative (down to −0.0464), 168 positive (smallest 8.8e-06, largest 0.0162), none zero. By category (H7, 240/240 monotone, antimonotone and mixed points): the 60 monotone points all have σ = 0 and Φ > 0; the 100 antimonotone points have σ = 1 and Φ > 0 at 94 and σ = 0 and Φ < 0 at 6; all 80 mixed points have Φ < 0. The 120 non-unate points split 106 negative and 14 positive, and Φ changes sign with η in 9 of the 72 (table, p, q) cells (6 antimonotone, 3 non-unate), each predicted. At every negative point the winning cut and its Φ matched #1524's formula with predicted σ (H8, 192/192). Cause-side φ was never negative and the cause state was (0, x*) at 360/360 (H9).

**`sia` next to the true minimum (reported, not studied).** `sia` Φ equals the all-cuts minimum at 225 of 360 points: all 168 positive points and 57 of the 192 negative ones. At the other 135 points, all negative (only on the mixed tables at 76 of 80 points and the non-unate tables at 59 of 120), `sia` is above the minimum, by 4% to 99% of it. My plain-float version of PyPhi's key (m_exact) differs from the tie-rule minimum at 1 point.

## Hypotheses

| | statement | result |
|---|---|---|
| H1 | study code reproduces the prediction table; the root of h agrees with the information comparison | 360/360 — SUPPORTED |
| H2 | h has exactly one sign change | 360/360 — SUPPORTED |
| H3 | PyPhi effect state (σ, 0…0) with σ predicted | 360/360 — SUPPORTED |
| H4 | P1 ≥ ½ ⇒ σ = 1 | 125/125 — SUPPORTED |
| H5 | pattern of σ across η in every (table, p, q) cell | 72/72 — SUPPORTED |
| H6 | combined test: sign of Φ | 360/360 — SUPPORTED |
| H7 | monotone: Φ < 0 iff σ = 1; antimonotone: Φ < 0 iff σ = 0; mixed: Φ < 0 | 240/240 — SUPPORTED |
| H8 | negative-point winner and Φ | 192/192 — SUPPORTED |
| H9 | cause φ ≥ 0 and cause state (0, x*) | 360/360 — SUPPORTED |

## Limits and disclosures

- The threshold rule was developed on #1520 and #1524 points (development data); the 18 tables and the (p, q, η) values of this grid were not used for any development. Disclosed in hypotheses.md, along with the simpler rule P1 > ½, which was not the registered rule.
- The tables are those that passed the filters in hypotheses.md: only 3 monotone and 5 antimonotone tables exist (3 or 4 voters, f < ½, no dummy input, not used before), so the grid has 18 tables rather than the 24 targeted, and monotone tables never reach σ = 1 here.
- θ is found by bisection; no closed form is claimed. At no grid point is P1 within 0.0005 of θ (a table filter), so the test does not probe the exact boundary.
- State 0…0 only, n = 3, 4, f < ½; no unequal voter reliabilities, dummy tables, six voters, or study of the `sia` early stop.
- study.py was written after the pre-registration, from the scratch copy that generated the table (a copy of #1524's code with σ replaced); H1 checks they agree.

Reproduce: `python -m org_frontier.studies.predict_sigma.study --quick`; `--compute --jobs 2` for all 360 points (cached).
