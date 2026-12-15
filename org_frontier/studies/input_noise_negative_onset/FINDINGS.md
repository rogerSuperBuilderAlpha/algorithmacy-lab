# input_noise_negative_onset (FS-36) — findings

Exact IIT 4.0 whole-system Φ (`new_big_phi.sia` on all nodes), PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`),
`--jobs 2`, 751.5 s for the full run on a shared box. **Disclosure:** the run used `/workspace/obgs-venv`, where
`graphillion` is a one-file stub (exposing only `setset`). System Φ does not use Graphillion's relation enumeration,
and controls C1–C4 reproduce published values exactly. Hypotheses committed first (`e7ab83c9`); `study.py` pushed before
the full run (`28b836c2`) and not changed afterwards. One full run; output `results/run_output.txt`, data
`results/results.json`.

Question (backlog item 1 of #1456 `negative_phi_cause_vs_effect`): in input-noise hubs above η = 0.30, is the first
whole-system negative effect-side?

**Scores: H1 SUPPORTED, H2 SUPPORTED, H3 SUPPORTED, H4 REFUTED, H5 REFUTED, H6 SUPPORTED, H7 SUPPORTED.** C1–C4 PASS
(C1 OR3 0.311846 / −0.181471, ANY4 −0.184887; C2 −0.131783 effect-side; C3 8 dual pairs × 21 rates, max diff 1.67e-15;
C4 all 72 states at η = 0.50 have Φ = 0).

## Answer: yes, and every input-noise negative is effect-side

18 tables × 21 rates (η = 0.30…0.50), 4 analysable states per table per rate: 1,512 states. Below 0.50 (1,440 states)
**280 are negative, and all 280 are effect-side** (0 cause-side, 0 both). Under output noise #1456 found the exact
opposite: 1,535 of 1,535 negatives cause-side.

| table (aliases) | first negative rate (bisected) | negatives (η 0.30–0.49) | negative states | min Φ |
|---|---|---:|---|---:|
| 1of4 = w2111q1 = w3211q1; 4of4 = w2111q5 = w3211q7 | (0.320830, 0.320840] | 34 each | parties all 0 (1of4) / all 1 (4of4), S either | −0.184887 |
| 1of3 = w211q1; 3of3 = w211q4 | (0.357988, 0.357998] | 28 each | same pattern | −0.181471 |
| w3211q2; w3211q6 | (0.395244, 0.395254] | 20 each | same pattern | −0.153450 |
| 1of2; 2of2 | (0.409053, 0.409062] | 18 each | same pattern | −0.131840 |
| w2111q2; w2111q4 | (0.426709, 0.426719] | 14 each | same pattern | −0.127309 |
| w3211q3; w3211q5 | (0.442090, 0.442100] | 10 each | same pattern | −0.089025 |
| 2of4; 3of4 | (0.451807, 0.451816] | 8 each | same pattern | −0.085632 |
| w211q2; w211q3 | (0.459922, 0.459932] | 8 each | same pattern | −0.070142 |
| 2of3; w2111q3 = w3211q4 | never below 0.50 | 0 | — | min Φ 0.001811; 0.000452 |

Each negative table goes negative at exactly two states: the parties unanimous on the value the table is "quick" to
read (all 0 for low quotas, all 1 for high quotas), with S = 0 or S = 1. Both states cross in the same bisection interval
and land on the same value. Only the two self-dual tables (2of3, and the (2,1,1,1) q3 = (3,2,1,1) q4 table) never go negative.

**The mechanism at the crossing is a cut switch.** At the upper end of all 32 onset intervals the MIP is the same cut,
hub S | all parties, and the effect side is negative. Example (1of4, η = 0.33, state 00000): specified effect state
10000, p_uncut 0.798489, p_cut 0.937500, selectivity 0.798489 → effect φ = −0.184887 = Φ (cause φ 0.340339).
At the lower end the MIP was a different cut (for the high-Φ state the all-singletons cut, otherwise a one-party cut),
and the cause side stays positive straight through the crossing (e.g. 1of4 00000: cause φ 0.376048 → 0.376009).

## Hypotheses

- **H1 SUPPORTED.** In all 16 tables that go negative, the first negative (both states at the upper end of the earliest
  onset interval) has effect φ < 0 and cause φ > 0. No table was already negative at η = 0.30.
- **H2 SUPPORTED.** 280 of 280 negatives equal effect selectivity × log2(p_uncut / p_cut) with p_cut > p_uncut (within 1e-9).
- **H3 SUPPORTED.** 280 of 280 negative states have a noiseless predecessor (in fact all 1,512 scored states do, and the
  parties agree in all 1,512). The #1456 rule "negative only where the noise-free rule cannot reach" does not carry over to
  input noise: here the negatives sit in reachable, unanimous states.
- **H4 REFUTED.** Not only unanimous hubs: 10 non-unanimous tables (2of4, 3of4, w211q2, w211q3, w2111q2, w2111q4,
  w3211q2, w3211q3, w3211q5, w3211q6) go negative. Only the two self-dual tables stay ≥ 0.
- **H5 REFUTED.** Every crossing is discontinuous on the negative side (upper-end Φ ≤ −0.070258 within 1e-5 of the
  crossing), but only 6 of 32 lower ends have Φ ≥ 0.05 (the high-Φ unanimous states of 1ofn/nofn). The other 26 cross
  from a small positive value (smallest 0.000571). The jump is into the negative, not out of a large positive.
- **H6 SUPPORTED.** No (table, state) returns to ≥ 0 at a higher grid rate once negative.
- **H7 SUPPORTED.** Every table keeps a positive state at every η < 0.50 (0 cells with no positive state).

## What this means for lab conclusions

Negative whole-system Φ has two different signatures depending on where the noise sits. Output noise: cause-side, at
states the rule can never produce (#1449, #1456). Input noise: effect-side, at reachable unanimous states, appearing above
η ≈ 0.32 and only once the S | parties cut becomes the MIP. Any rule that predicts a negative from reachability alone
must name the noise model. Max-over-states Φ stays positive at every rate tested, so max-Φ results are unaffected.

Not tested: hubs above 4 parties, non-hub forms with input noise, mixed input and output noise, IIT 3.0.
