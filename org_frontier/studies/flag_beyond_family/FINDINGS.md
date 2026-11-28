# The numbering flag matched direct PyPhi in 2,910 of 2,910 checks on 3-, 4- and 5-node networks outside the four-party family

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), threshold 1e-9. Hypotheses H1-H7 are in `hypotheses.md` (commit `490f6b4e` on `study/flag-beyond-family`,
together with `run.py`, `numbering.py` and `cli.py`). The addendum H8-H12 (ring-relay family) was committed in `802a33ea` before `run_ring.py` ran; it
was written after seeing that the first relay family never binds, which is disclosed in the addendum. `run.py` was not edited after the first commit.
Disclosure: before the first run I checked without PyPhi that `relabel_rules` agrees with moving the bits of the state (ats_triad_mediator). The unit
test file `org_frontier/tie_aware/test_numbering.py` was written before the run but its PyPhi tests were first run after it.

## Results (`results/score.json`, `results/score_ring.json`)

| Prediction | Result |
|---|---|
| H1 forms: 30/30 verdicts and Φ, 0 of 5 sensitive | **held**: 30/30, 30/30, 0 of 5 |
| H2 random 3-node: 1,200/1,200 verdicts; at most 4 of 200 sensitive | **refuted**: verdicts 1,200/1,200 (held) but 9 of 200 sensitive |
| H3 random 4-node: 960/960; at most 4 of 40 sensitive | **held**: 960/960; 1 of 40 |
| H4 relay: 3 to 20 of 80 classes sensitive | **refuted**: 0 of 80 (no class binds under any tie choice) |
| H5 relay direct checks all match | **untestable**: no class binds, so no direct checks were picked |
| H6 no effect-side tie in 325 networks | **held**: 0 of 325 |
| H7 flag phase under 15 min, direct under 40 min | **held**: 13.5 s and 443.5 s |
| H8 ring relay: flag applies to 80 of 80 | **held**: 80 of 80 |
| H9 ring relay: 8 to 40 classes bind under some tie choice | **held**: 28 |
| H10 ring relay: 1 to 15 classes sensitive | **held**: 2 |
| H11 ring relay: all direct checks match | **held**: 720/720 verdicts and Φ (6 classes x 120 renamings: both sensitive classes plus 4 non-sensitive binders) |
| H12 ring relay direct phase under 30 min | **refuted**: 1,901 s (31.7 min; the machine was shared and loaded) |

Totals: 30 + 1,200 + 960 + 720 = 2,910 direct checks, all agreeing with the flag.

Counts: random 3-node, 109 of 200 bind under some tie choice; random 4-node, 39 of 40. Flag phase for the ring family: 78 s.

## Why the first relay family never binds (explained and then tested by the ring family)

Nodes [P1,P2,P3,S1,R] with R copying S1 and nothing reading R: R can be split off with no loss, so Φ is 0 whatever h is. The ring family (R feeds the
parties) binds for 28 of 80 classes, which supports this reading.

## After the fact (post hoc, `posthoc.py`)

- Random 3-node sensitive networks: 9; binding renamings out of 6 are 2, 3, 3, 3, 3, 3, 4, 4, 4. So the "counts are always even" pattern of the four-party family
  does not carry over: 6 of the 9 have an odd count. (Random 4-node: the one sensitive network binds under 12 of 24.)
- Ring relay: both sensitive classes (h = 106 and 135) bind under 40 of 120 renamings, with best-tie Φ 0.25. 54 of 80 never bind by default, 24 always.
- Ring-relay best-tie Φ values among the 28 binders: 0.4717 (12 classes), 1.0 (6), 0.25 (6), 0.5 (4).

## Limits

Deterministic networks only; no effect-side ties occurred, so the "not applicable" branch of the tool was exercised only by a synthetic table in the unit tests.
Random 3- and 4-node networks are samples (seeds 3101, 3102), not all networks. The ring relay checks 6 of 80 classes directly.
