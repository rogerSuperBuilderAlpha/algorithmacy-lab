# other_state_steps: do the other states of (3,1,1,1) q=4 share the table-derived step, and does the all-off state follow the zeros formula?

Written and committed before any new Phi was computed. Status: pre-registered.

## Background
In `weighted_state_step` (#1181) the rule (3,1,1,1), quota 4, had a per-state step in the all-on state 11111 at the ones-class table position eps*_ones = g(all minus i*) / (g(all) + g(all minus i*)), with jump factor 4, at eta = 0.15, 0.30 and 0.40. Two other states, 01111 (source off, every voter on) and 10000 (source on, every voter off), shared that same bracket at eta = 0.30, with the same MIP type (a 2-part cut of one weight-1 party's outputs, then the 5-part full partition). State 01111 had the same Phi values as 11111; state 10000 had different Phi values but the same position and jump.

I have not bisected 01111 or 10000 at eta = 0.15 or 0.40, and I have not bisected state 00000 (everyone off) at all. A post-hoc look in #1181 already showed that at eta = 0.15, state 10000 set whole Phi on both sides of the 11111 ones-class bracket, with values 0.002783102 and 0.002782541 (ratio 0.9998). So I have already seen that 10000 does not jump at the ones-class position at eta = 0.15; I have not looked at 10000 near the zeros-class position, and I have not looked at 01111 at 0.15 or 0.40, or at 10000 at 0.40, or at 00000 anywhere.

The zeros-class formula from `weighted_step_test/derivation.py` is the bit-flip dual, written for the all-parties-off state: eps*_zeros = h(one party on, best i) / (h(none) + h(one party on, best i)), with h(x) = 1 - g(x). It was marked exploratory there because it did not reproduce R3's second step. State 00000 is the all-off state that formula describes. At eta = 0.30 and 0.40, whole Phi was set by 00000 just below the ones-class step (already high: 0.005169 and 0.004058) and by 10000 just above it, which is consistent with 00000 having stepped earlier, but I have not measured that.

Setup as before: node S plus four parties with weights (3,1,1,1), quota 4, reading noise eta, flip noise eps, `dummy_party_noise.noisy_tpm`, PyPhi pin b78d0e342, per-state Phi from `new_big_phi.sia` for a single state. Derivation imported from `weighted_step_test/derivation.py`. Predicted positions below are from that file's `step(w, q, eta, cls)` (table only; no new Phi).

## Cases and predicted eps*
Ones-class (already confirmed for 11111 at these eta):
- A15: state 01111, eta = 0.15, eps*_ones = 0.4960177 (new)
- A40: state 01111, eta = 0.40, eps*_ones = 0.4913043 (new)
- B40: state 10000, eta = 0.40, eps*_ones = 0.4913043 (new)
- B15-ones: state 10000, eta = 0.15, eps*_ones = 0.4960177 (already seen nearly flat at the 11111 bracket ends)

Zeros-class (not previously measured for these states):
- B15-zeros: state 10000, eta = 0.15, eps*_zeros = 0.4790247 (new; I have not looked near this value)
- C15: state 00000, eta = 0.15, eps*_zeros = 0.4790247 (new)
- C30: state 00000, eta = 0.30, eps*_zeros = 0.4809955 (new as a step measurement; I already know 00000's Phi later, at the ones-class bracket, is 0.005169)
- C40: state 00000, eta = 0.40, eps*_zeros = 0.4892857 (new as a step measurement; I already know 00000's Phi later, at the ones-class bracket, is 0.004058)

Control (stop as written if it fails): MAJ4 eta = 0.25, whole Phi at eps = 0.4165 is 0.019033 and at 0.4168 is 0.075863 (1e-6).

## Method
Per state, Phi at the predicted eps* -1e-4 and +1e-4. If the ratio is above 2.0, bisect to 1e-6 on the geometric-mean level and call it a bracket; the position holds if the predicted value lies in the bracket within 1e-6. Record the jump factor and the MIP type on both sides. Cached under /workspace/votes_scratch/cache.

## Hypotheses (confidence)
- H1 (75%): at A15 and A40, state 01111 has a bracket containing the predicted ones-class eps*, the jump factor is 4 within 2%, and the partition just below is a 2-part cut of one weight-1 party's outputs and just above is the 5-part full partition.
- H2 (70%): at B40, state 10000 has a bracket containing the predicted ones-class eps*, the jump factor is 4 within 2%, and the MIP type is the same as in H1.
- H3 (80%): at B15-ones, state 10000 has no up-step (ratio above 2.0) in the ones-class +-1e-4 window. This is not fully prospective: I have already seen this state's whole-Phi values nearly equal at the 11111 bracket ends at this eta.
- H4 (45%, exploratory): at B15-zeros, state 10000 has a bracket containing the predicted zeros-class eps*, and the jump factor is 4 within 2%. I have no Phi near 0.479 at this eta. Confidence is modest because the zeros formula was already exploratory, and at eta = 0.30 this same state stepped at the ones-class position, not the zeros-class one.
- H5 (50%, exploratory): at C15, C30 and C40, state 00000 has a bracket containing the predicted zeros-class eps*, and the jump factor is 4 within 2%. C30 and C40 are slightly informed by 00000 already being high at the later ones-class window; C15 is fully new. The zeros formula itself remains exploratory.

## Scoring rule
SUPPORTED only if every case named meets the test; a case without a bracket counts as refuted (except H3, which requires the absence of a bracket). Post-hoc findings are labelled and not scored.

## Limits written first
One rule only; four parties. H3 is not fully prospective. H4 and H5 use the exploratory zeros-class formula. I will not scan for steps outside the pre-registered windows before scoring; any such search is post-hoc.
