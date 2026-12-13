# four_party_tie_census — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`, `SYSTEM_PARTITION_TYPE = SET_UNI/BI`. Hypotheses committed
first (`8e2ac0d4`, 7 Dec 2026). Results: `results/run_output.txt`, `results/results.json`.

**Scores: H1, H2, H4, H5 supported; H3 refuted (4 of 5).** C1 and C2 passed.

**Disclosure.** On 7 Dec a first run was stopped after 7 cases (η = 0.1). It was stopped because the
three-party sister study (`three_party_weight_sweep`) failed C1. In that study our check did not
handle PyPhi's `None` partition for reducible (Φ = 0) systems. The same fix is in `census.py` here. It
changes only that case: C1 then requires Φ = 0 and some partition with raw φ = 0. We saw those 7 case
lines before scoring. The hypotheses did not change. The scored run is the full 13 Dec run.

## Setup

There are 25 classes of four-party weighted threshold rules (weights 1–6, all quotas, up to relabelling
the parties). 17 are strict, meaning every party can swing the outcome. 8 have an irrelevant party.
Each class was run at η = 0.1 and 0.2, with independent input noise, in the max-φ state: 50 cases.

## Results (whole Φ at η = 0.1 / 0.2)

| rule (first weights, quota) | swing counts | Φ | near-ties | ratio | weakest cut |
|---|---|---|---:|---:|---|
| OR (1,1,1,1) q1 and AND q4 | 1,1,1,1 | 2.225483 / 1.110953 | 15 | 4 | tie set |
| 2-of-4 / 3-of-4 (1,1,1,1) q2, q3 | 3,3,3,3 | 0.029591 / 0.035822 | 4 | 1 | any one party |
| (2,1,1,1) q2 and q4 | 4,2,2,2 | 0.024283 / 0.029299 | 3 | 1 | any one light party |
| (2,1,1,1) q3 | 6,2,2,2 | 0.006615 / 0.008897 | 3 | 1 | any one light party |
| (2,2,1,1) q2 and q5 | 3,3,1,1 | 0.015905 / 0.022686 | 2 / 1 | 1 | one light party / {S,P1,P2},{P3},{P4} |
| (2,2,1,1) q3 and q4 | 4,4,2,2 | 0.025613 / 0.032470 | 1 | 1 | {S,P1,P2},{P3},{P4} |
| (3,1,1,1) q3 and q4 | 7,1,1,1 | 0.009996 / 0.012972 | 1 | 1 | {S,P1},{P2},{P3},{P4} |
| (3,2,1,1) q3 and q5 | 5,3,1,1 | 0.014974 / 0.018807 | 1 | 1 | {S,P1,P2},{P3},{P4} |
| (3,2,2,1) q4 and q5 | 5,3,3,1 | 0.006792 / 0.008094 | 1 | 1 | {P4} alone |
| 8 classes with an irrelevant party | some 0 | 0 / 0 | – | – | a cut costing 0 |

- **C1 PASS. C2 PASS.** The all-off Φ of (2,1,1,1) q2 and q3 at η = 0.1 is 0.024282548 and 0.006615406,
  as in #1397.
- **H1 SUPPORTED.** Four-party OR and AND have ratio 4 and 15 near-ties at both η. This follows the
  ratio-equals-parties pattern of #1371, which had 3 and 5 parties.
- **H2 SUPPORTED.** All 30 other strict cases have ratio 1. No rule except OR and AND inflates.
- **H3 REFUTED.** In 16 of 30 strict cases, the near-tie set is exactly one single-party cut for each
  weakest party. In the other 14, PyPhi's weakest cut is one cut that splits off *all* of the weakest
  parties together: {S,P1,P2} / {P3} / {P4} or {S,P1} / {P2} / {P3} / {P4}. This happens in
  (2,2,1,1) at every quota at η = 0.2, and at quotas 3 and 4 at η = 0.1. It also happens in (3,1,1,1)
  and (3,2,1,1). It is the same kind of joint cut that #1397 found for (2,1,1) quota 3.
- **H4 SUPPORTED.** All 16 irrelevant-party cases have Φ = 0.
- **H5 SUPPORTED.** All 44 cases whose mirror is a different class have the same Φ as their mirror.

## What this means

With four parties, near-tie inflation still belongs only to "anyone" and "everyone". The weakest-party
rule does not hold, though. When the weakest parties are pivotal only together with others, the weakest
link is often a single cut that separates all of them at once, not any one of them. The same rule can
switch from one kind to the other as noise rises: (2,2,1,1) quota 2 does this between η = 0.1 and 0.2.

## Limits

Four parties, two noise levels, the max-φ state only. We have not tested what decides between a
single-party weakest cut and a joint one.
