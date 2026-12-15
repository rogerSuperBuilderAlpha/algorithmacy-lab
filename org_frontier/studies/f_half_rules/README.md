# f_half_rules

Rules with f < ½ and f = ½ at state 0…0: is there an onset, where does it fall, and what replaces the slope law? Nine rules in four classes, 162 grid points, 25 bracketed state crossings, 10 sign probes and 54 edge values. Both `sia` Φ and the minimum over all cuts are reported. Predictions committed first. Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`.

**Result:** all 25 predicted state crossings are inside their brackets and the specified state is the predicted one at all 162 grid points. Rules with t(0) = 0 and p1 ≤ f have no onset (Φ > 0 throughout, 90/90). NOR-type rules (t(0) = 1, f < ½) have a reverse crossing, 10…0 → 0…0, with Φ positive before and negative after, at the same η as the complementary f > ½ rules, and the slope law holds in value. The non-monotone rules have two crossings (exactly1of3) or a fixed crossing at 1 − 1/√2 (exactly1of3_or_111). The predicted Φ equals PyPhi only at 22 of 162 grid points, all but 4 of them points with negative predicted Φ, because for positive Φ a cut that isolates one voter is usually cheaper than S against all voters. Scores: H1, H2, H4, H6, H9 supported; H3, H5, H7, H8, H10 refuted (5 of 10). At 10 of 222 points the all-cuts minimum is below the `sia` Φ.

```
python -m org_frontier.studies.f_half_rules.study --quick
python -m org_frontier.studies.f_half_rules.study --compute --jobs 2
```

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [study.py](study.py), [BACKLOG.md](BACKLOG.md), `results/`.
Plain-language post: [`substack/experiments/2026-12-13-f-half-rules.md`](../../../substack/experiments/2026-12-13-f-half-rules.md).

PyPhi pinned at b78d0e342; `graphillion` is an import stub in the run environment (disclosed).
