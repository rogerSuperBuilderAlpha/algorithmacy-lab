# winning_cut — findings

Exact IIT 4.0 whole-system Φ (`new_big_phi.sia`, state 0…0) and, for every point, every partition of `system_partitions(…, "SET_UNI/BI")` through `evaluate_partition`, PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), 2 workers, cached on disk (cache not committed).
**Disclosure:** the runs used `/workspace/obgs-venv`, where `graphillion` is a one-file stub; system Φ does not use it. Hypotheses committed first (`4e167606f`), before any study code on this branch or any PyPhi evaluation of the 440 points; not amended.
Outputs: `results/quick_output.txt`, `results/run_output.txt` (all 440 rows), `results/results.json`.

**Scores: H1–H6, H8, H9, H10 SUPPORTED; H7 REFUTED (9 of 10).**

## The answer

**When Φ turns negative.** The cause side of every cut is never negative (H2: smallest PyPhi cause φ over all partitions and points is 4.08e-05). So Φ < 0 exactly when some cut makes the hub's predicted next output σ more likely on the effect side. That reduces to single voters. Let Δ_j(η) be how much voter j reading 1 instead of 0 moves the hub towards outputting 1, with the other voters reading 0 through noise η. This depends on the table and η only. **Φ < 0 iff some voter pushes towards σ** (Δ_j > 0 with σ = 1, or Δ_j < 0 with σ = 0). Measured: the sign matched at 440/440 points by the all-cuts test (H3) and by the single-voter test (H4); 286 points are negative (down to −0.0672) and 154 positive (4.43e-05 to 0.0212), none zero. At the 280 points where one voter pushes up and another pushes down, Φ < 0 whatever p and q are (H10, 280/280). All 154 positive points are on the 8 monotone or antimonotone tables, where every voter pushes the same way: 80 with σ = 0 and 74 with σ = 1.

**Which cut wins.**
- **Negative points (H5, 286/286):** the winner is the voter set K* minimising log2(P_σ / P_σ^K) / (|K|(n + 1 − |K|)), and Φ = (1 − q)^n P_σ log2(P_σ / P_σ^{K*}) agrees with the all-cuts minimum. One-voter cuts won 242, two-voter cuts 38, three-voter 3, all four voters 3.
- **All points, family F (H6, 440/440):** the winner is always a cut of voter→hub edges only, or the cut of the hub's signal to all voters; no mixed cut and no partial hub→voter cut won. At positive points: one-voter 112, two-voter 35, hub's signal to all voters 7 (all at q = 0.495).
- **Cause-only shortcut (H7, 153/154, refuted):** ranking positive cuts by the cause side alone picks the winner at 153 of 154. The miss is R4_1111100000000000 at p = 0.25, q = 0.495, η = 0.33: the shortcut picks K = {0}, but the winner is the cut of the hub's signal to all voters (Φ = 1.957e-03), because there the effect side is the smaller one.

**Replication of #1520 (H8, 440/440)** and the specified states (H9, 440/440): the sign-aware rule gives the all-cuts minimum and its class at every point.

**`sia` next to the true minimum (reported, not studied).** `sia` Φ equals the all-cuts minimum (tie rule) at 341 of 440 points: all 154 positive points and 187 of 286 negative ones. At the other 99, all negative, `sia` is above the minimum, by 10% to 100% of it in relative terms. My plain-float version of PyPhi's key (m_exact) differs from the tie-rule minimum at 6 points.

## Hypotheses

| | statement | result |
|---|---|---|
| H1 | study code reproduces the prediction table | 440/440 — SUPPORTED |
| H2 | PyPhi cause φ ≥ −1e-12 for every partition | 440/440 — SUPPORTED |
| H3 | sign by the all-cuts test | 440/440 — SUPPORTED |
| H4 | sign by the single-voter push test | 440/440 — SUPPORTED |
| H5 | negative-point winner and its Φ | 286/286 — SUPPORTED |
| H6 | family-F winner and its Φ | 440/440 — SUPPORTED |
| H7 | cause-only winner at positive points | 153/154 — REFUTED |
| H8 | sign-aware Φ and winner (#1520) | 440/440 — SUPPORTED |
| H9 | effect state (σ, 0…0), cause state (0, x*) | 440/440 — SUPPORTED |
| H10 | mixed pushes give Φ < 0 | 280/280 — SUPPORTED |

## Limits and disclosures

- The rules were derived and checked on #1520's committed results (development data) before registering. The 22 tables and the (p, q, η) values are new to #1512, #1517 and #1520 (also up to voter relabelling).
- Table selection, in hypotheses.md: the first 11 random tables predicted Φ < 0 at every point, so I added 3 unate n = 3 tables and 8 monotone or antimonotone tables before registering, to test the positive case. The monotone and antimonotone tables have relabelling symmetries, so classes are compared up to those.
- The sign test still needs σ, which comes from the full effect-side comparison. Only Δ_j is a table-and-η quantity.
- State 0…0 only, n = 3, 4; no unequal voter reliabilities, dummy tables, six voters, or study of the `sia` early stop.
- study.py was written after the pre-registration, from a scratch copy that generated the table; H1 checks that they agree. After the commit I added the H10 scoring, which the scratch copy lacked.

Reproduce: `python -m org_frontier.studies.winning_cut.study --quick`; `--compute --jobs 2` for all 440 points (cached).
