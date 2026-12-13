# input_noise_onset_five_party (FS-39) — hypotheses

Committed before any script for this study exists. **Pre-registration timing checks (disclosed):** (1) one `new_big_phi.sia` on
(2,1,1,1,1) q2 at η = 0.40, state 000000, to time it (0.15 s; Φ = −0.170938178, already published in #1465); (2) one sia on the
six-voter (2,1,1,1,1,1) q2 hub at η = 0.01 and an attempt on the 7-voter and 1-of-5 / 1-of-6 hubs, printing only run times
(132 s for the six-voter sia; the later ones did not finish). Because a six-voter sia costs 132 s, **this study stops at five voters.**

## Question

Backlogs of #1465 (`five_party_high_noise_swap`), #1460 (`input_noise_onset`: `input_noise_negative_onset`) and #1462 each list follow-ups.
The most informative unrun item, shared by #1465 and #1460: *where exactly does the (2,1,1,1,1) q2 input-noise negative start
(between 0.35 and 0.40), and how does the onset move with the number of voters?* #1460 bisected the onsets for 2–4 voters; #1465 only
showed (2,1,1,1,1) q2 is positive at 0.35 and negative at 0.40. This study maps the five-voter onsets and, because five-voter
hubs are cheap (0.15 s per Φ), also tests the #1460 backlog question about self-dual tables.

## Design (fixed here)

- Model: #1460 exactly: input-noise hub (`probe_input_noise.input_tpm`), parties copy S, reachable states are those with all parties
  equal: 000…, 100…, 011…, 111… (S first). Exact IIT 4.0 whole-system Φ, `new_big_phi.sia` on all nodes, PyPhi `1.2.1.dev1470+gb78d0e342`,
  pinned venv with stub graphillion (system Φ does not use it), at most 2 worker processes, tolerance 1e-9.
- Tables (voters; weights; quota): controls from #1460: 1of2, 1of3, 1of4, 2of4, w211q2 = (2,1,1) q2, w2111q2 = (2,1,1,1) q2.
  New five-voter tables: 1of5, 2of5, 3of5, 4of5, 5of5, (2,1,1,1,1) q2, (2,1,1,1,1) q3, and two self-dual tables (3,1,1,1,1) q4 and
  (2,2,1,1,1) q4. Reported once per distinct truth table, with aliases.
- Rates η = 0.30, 0.31, …, 0.50 (21 values), all four reachable states. For every (table, state) whose Φ goes from ≥ −1e-9 at one
  grid rate to < −1e-9 at the next, bisect to width ≤ 1e-5 with the same procedure as #1460 (mid = (lo+hi)/2, grid neighbours as end
  points), recording Φ, cause φ, effect φ and the MIP at both ends.
- Side of a negative: cause, effect or both by the sign of cause φ and effect φ (< −1e-9), as in #1460.

## Controls (must pass before scoring)

- **C1** #1460 onsets reproduce exactly (same procedure): 1of3 (0.357988, 0.357998], 1of4 (0.320830, 0.320840], 2of4 (0.451807, 0.451816],
  w211q2 (0.459922, 0.459932], w2111q2 (0.426709, 0.426719] (end points within 1e-9 of the published ones), 000000 state.
- **C2** #1465 values: (2,1,1,1,1) q2, η = 0.35: Φ(000000) = 0.013281697, η = 0.40: Φ(000000) = Φ(100000) = −0.170938178 (within 1e-8).
- **C3** Bit-flip duality: the dual table (1of5↔5of5, 2of5↔4of5, 3of5, the two self-dual tables, q2↔(its dual)) gives equal Φ, cause φ and
  effect φ at bit-flipped states, at every grid rate (max diff < 1e-9).
- **C4** η = 0.50: Φ = 0 at all states of all tables.

## Hypotheses and predicted verdicts

- **H1.** The (2,1,1,1,1) q2 onset at state 000000 lies in (0.3935, 0.4000): the step from four to five voters (0.426714 → onset) is
  smaller than the step from three to four voters (0.459927 → 0.426714 = 0.033213). *Predicted: SUPPORTED* (medium confidence).
- **H2.** State 100000 of (2,1,1,1,1) q2 crosses in the same bisection interval as 000000. *Predicted: SUPPORTED* (#1460 saw this pair-wise for every table).
- **H3.** The 1-of-n onsets fall strictly with n for n = 2…5 and the step from n = 4 to 5 is smaller than from 3 to 4 (0.037148),
  so 1of5 onset > 0.283692. *Predicted: SUPPORTED.*
- **H4.** Every crossing found is effect-side at the upper end of its interval (effect φ < 0, cause φ ≥ 0) and has MIP "S alone | all parties".
  *Predicted: SUPPORTED.*
- **H5.** The three self-dual five-voter tables (3of5, (3,1,1,1,1) q4, (2,2,1,1,1) q4) are never negative at any state at any η < 0.50. *Predicted: SUPPORTED* (medium).
- **H6.** 2of5 (and its dual 4of5) goes negative below 0.50 and earlier than 2of4: onset < 0.451807. *Predicted: SUPPORTED* (low confidence).
- **H7.** (2,1,1,1,1) q3 (dual quota q4, not self-dual) goes negative at some state below 0.50. *Predicted: SUPPORTED* (low confidence).
- **H8.** At every voter count 3–5 the unanimous 1-of-n onset is earlier than the (2,1,…,1) q2 onset (n = 3: 0.357998 < 0.459932; n = 4: 0.320840 < 0.426719;
  n = 5: 1of5 onset < (2,1,1,1,1) q2 onset). *Predicted: SUPPORTED.*

## Values seen beforehand

All #1460 onsets and values; #1465's values at η = 0.25–0.40 for (2,1,1,1,1) q2/q3 (including that q2 000000 and 100000 are negative
at 0.40, positive at 0.35; q3 positive at all four rates through 0.40). No five-voter Φ at any other rate has been computed.

## Amendment 1 (committed after the first full run was interrupted, before any rerun; no result of this study had been produced)

The first run (design above, no checkpointing) was still in its grid after 37 minutes: positive-Φ states of five-voter hubs cost about 15 s each
(w21111q2 and 3of5 at η = 0.30: 31 s for two states), negative or zero states 0.3 s, and the run printed nothing until the grid finished. It was stopped
by me at 15:20 ET with **no scored output** (only the two quick controls had printed: C2 and the 1of3 check, both PASS). The rerun trims the design as follows
and caches every Φ evaluation to disk so an interruption cannot lose finished cells.

- States: for the five-voter tables only 000000 and 100000 are evaluated directly (S free, parties all 0). States 011111 / 111111 follow by bit-flip duality
  from the dual table and are not evaluated, except in C3.
- Direct five-voter tables: 1of5, 2of5, 3of5, w21111q2, w21111q3, w31111q4, w22111q4. 5of5 and 4of5 (duals of 1of5 and 2of5) are not evaluated except in C3.
- Rates: 1of5, 2of5, w21111q2, w21111q3 on η = 0.22 to 0.48 in steps of 0.02 plus 0.49 and 0.50 (1of5 needs the low end; the others 0.26 to 0.50 only — the
  grid for each table begins at 0.26 except 1of5, which begins at 0.22); the three self-dual tables only at η = 0.30, 0.40, 0.45, 0.49. Onsets are bisected to width ≤ 1e-5 from the coarse bracket.
- Controls from #1460: not re-gridded. C1 bisects 1of2 (0.40, 0.41), 1of3 (0.35, 0.36), 1of4 (0.32, 0.33), 2of4 (0.45, 0.46), w211q2 (0.45, 0.46),
  w2111q2 (0.42, 0.43), state 0…0, from #1460's grid neighbours (same procedure, so the intervals must equal the published ones).
- C3 duality: 1of5 vs 5of5 and 3of5 against its own bit flip, all four states at η = 0.30, 0.40, 0.45. C4: Φ = 0 at η = 0.50 for every evaluated state.
- Hypothesis changes: H1, H2, H4, H7, H8 unchanged. H3 uses the 1-of-n onsets for n = 2…5 as bisected here (1of5 may fall below 0.30; the grid covers it).
  H5 is scored on the 2 evaluated states of the three self-dual tables (the other two follow by duality, checked in C3 for 3of5). H6 concerns 2of5 only
  (4of5 follows by duality). Predictions are unchanged.
