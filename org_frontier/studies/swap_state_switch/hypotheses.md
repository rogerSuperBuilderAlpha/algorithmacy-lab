# What overtakes the swap law: a change of the strongest state?

Fixed before `run.py` exists (committed first; the commit is cited in the pull request).

## Gap

`noise_swap` tested W(η, ε) = (1 − min(η, ε))^n · W(max(η, ε), 0) on 1-of-n (OR) and n-of-n (AND) votes, where η is the
reading noise, ε the party flip rate and W the whole Φ (the largest Φ of the whole group over reachable states, exact IIT 4.0,
PyPhi pin `b78d0e342`). Its post-hoc finding: measured whole Φ was never below the law, and the law failed at the widest gaps
(OR3 at (0.15, 0.45), OR4 and OR5 at (0.05, 0.35)). Its backlog item 1 asks what term overtakes the law there.

## What I saw while choosing this design (disclosed; the tests below are not blind on these points)

After `noise_swap` was merged I ran three exploratory scripts (not kept in the repo) that print the Φ of every reachable
state for OR3, AND3 and OR4 at (η, ε) = (0.05, 0.35), (0.15, 0.45), (0.15, 0.25), (0.45, 0.15), (0.35, 0.05), and for OR4
and OR5 with ε = 0 at η = 0.30. What I saw:
- OR3, whole Φ at (0.15, 0.45) is 0.042148, reached in the state with every node 0 ("quiet state"). The law's value 0.009021
  is the Φ of a different state (S = 0 with all parties 1) at (0.45, 0.15).
- OR4 at (0.05, 0.35): whole Φ 0.220134 is again the quiet state; the law's value 0.007582 is the S = 0, parties = 1 state at
  (0.35, 0.05).
- OR4 at η = 0.30, ε = 0: the quiet state is the strongest (0.4662). OR5 at η = 0.30, ε = 0: only the S = 0, parties = 1
  state has Φ above 1e-4. AND3 shows the same picture with every bit flipped.
- So my reading is that the strongest state of W(x, 0) moves from the quiet state to the "S = 0, parties all 1" state as x
  grows, and that the law fails exactly when it has moved. I have not checked anything finer than the grid values above.

## Model

As in `noise_swap`: node 0 = S, nodes 1..n = parties, equal weights; OR_n quota 1, AND_n quota n; reading noise η, party flip
ε through `dummy_party_noise.noisy_tpm`. Quiet state: every node 0 for OR_n (every node 1 for AND_n). "Strongest state":
the reachable state with the largest Φ; the quiet state counts as strongest when its Φ is within 1e-9 (relative) of the
maximum. Law value: (1 − η)^n · W(ε, 0). A "hit" is agreement to 1e-9 relative.

## Cases (all new: none of these (η, ε) pairs and none of these η values were run in `noise_swap`)

- Scan A: W(x, 0), every reachable state, for x = 0.250, 0.275, …, 0.475 (step 0.025) on OR3 and OR4; x = 0.250 … 0.350
  (step 0.025) on OR5.
- Pairs B: η ∈ {0.025, 0.10, 0.20} crossed with ε ∈ {0.30, 0.375, 0.425, 0.475}, on OR3 and OR4 (24 cases).
- Pairs C: OR5 at η = 0.10, ε ∈ {0.25, 0.30, 0.35} (3 cases).
- Mirror D: AND3 and AND4 at η = 0.10, ε ∈ {0.30, 0.375, 0.425, 0.475} (8 cases).

## Predictions

Let x_hi(n) be the smallest scan-A value at which the quiet state is not the strongest state of W(x, 0).
- **H1 (switch point, exact).** x_hi(OR3) = 0.400, x_hi(OR4) = 0.325, x_hi(OR5) = 0.275. Scored as three separate exact
  matches (I will also report the miss in grid steps). Weaker part, H1b: above x_hi the strongest state is S = 0 with all
  parties 1 at every larger scan value, with no return to the quiet state.
- **H2 (when the law holds).** In pairs B and C, the law is a hit exactly when ε < x_hi(n), where x_hi is the value measured
  in scan A (not my guess), for every η. If my H1 values are right the expected hit counts are OR3 6 of 12 (ε = 0.30, 0.375 hit),
  OR4 3 of 12 (only ε = 0.30), OR5 1 of 3. H2 is scored on the "exactly when" rule over all 27 cases.
- **H3 (what is strongest).** In every case of pairs B and C, the strongest state of W(η, ε) is the quiet state.
- **H4 (the law as a floor).** In all 27 cases the measured whole Φ is at least the law value, and at every miss the measured
  value is more than 4 times the law value.
- **H5 (mirror).** AND3 and AND4 whole Φ equals the matching OR value to 1e-9 relative at all 8 mirror cases, and the strongest
  state is the bit-flipped OR strongest state.

Anything about why the quiet state wins at large ε, or a closed form for its Φ, is outside these predictions; if I look into
it afterwards it will be labelled post-hoc.
