# Hypotheses (committed before the fresh grid ran): a law for a group of people inside a bigger hub (the triad inside the four-party hub, and beyond)

**Question.** `pair_in_context` (PR #1167) gave an exact law for a hub plus one person taken from inside a bigger hub. The next question is the triad inside the four-party hub, and any group of r people inside a hub of m = r + b people (b held on in the background). The tetrad-versus-best-triad comparison (next study) needs this law.

**Derivation (by hand from the pinned PyPhi source `pyphi/tpm.py::backward_tpm`, as for the pair).**
1. PyPhi's cause table weights each background person's past state by the likelihood of the whole present state. For the system {hub + r people}: the people's present-state factors depend only on the hub's past state, the background people's present-state factors too, so they cancel from the weights; the hub's factor, summed over the system people's past states, is A = 1 + (2^r - 2)p when all b background people were on, and 2^r p otherwise. So the weight of "all background people were on" is w = A/(A + (2^b - 1) 2^r p), independent of q.
2. The hub then behaves, on the cause side, like a threshold hub whose chance of firing when all r people were on is c = p + (1-2p)w instead of 1-p (and p otherwise). Written with this c, the cause-side quantities of the stand-alone laws change as: P_c = c a (a = (1-q)^r), normaliser D = (c + (2^r - 1)p)(a + q^r) (for b = 0 this is the old D), lam_c = p + 2^-r (c - p), Ls_c = log2(c/lam_c). The cause values are (P_c/D) r Lh (hub->people) and (P_c/D) Ls_c (people->hub), with Lh = log2(2(1-q)).
3. The effect table is conditioned on the background state (all on), so it is the stand-alone one: P_e = (1-p) a, Ls_e = log2((1-p)/(p + 2^-r(1-2p))); effect values P_e r Lh and P_e Ls_e.
4. Each family's phi is the smaller of its cause and effect values; the system phi is the smaller family, which is also the reported cut family. (For r = 1 the effect never binds and this is the pair law.)
Closed form in `laws.py`, predictions in `predictions.json` (no PyPhi call).

**Disclosure.** Before writing this file I checked the law for (r = 2, b = 1) against the triads inside the tetrad on the old `triad_vs_dyad` grid (35 cells, not reused here): all 35 phi values agreed to 1e-9. That grid is exploration. (r = 2, b = 2), (r = 3, b = 1) and (r = 1, b = 3) have not been run on any grid, and nothing of the grid below has been run. The effect-binding and cause-binding regimes are both present: the law has the effect side binding in 13, 9, 11 and 0 of the 35 cells for (2,1), (2,2), (3,1), (1,3).

**Fresh grid (35 cells).** Commit noise p in {0.05, 0.11, 0.20, 0.30, 0.40} x people noise q in {0.03, 0.08, 0.12, 0.18, 0.25, 0.35, 0.45}; all-on present state. No cell has the two families within 1e-6 of each other in any system (smallest gap 0.0007, in the pair), so there are no ties.
Systems per cell, PyPhi pinned at b78d0e342: the four-party hub (4 nodes: hub + 3 people) with the subsystems {hub, 1, 2} (r = 2, b = 1) and {1, 2, 3} (people only, hub held on); the five-party hub (5 nodes: hub + 4 people) with {hub, 1, 2} (r = 2, b = 2), {hub, 1, 2, 3} (r = 3, b = 1) and {hub, 1} (r = 1, b = 3); the whole hubs of 2, 3 and 4 people.

Controls (run first; any miss means stop and write no result post):
- **C1** the people-only subsystem {1, 2, 3} of the four-party hub (hub held on) has phi 0 (35/35, |phi| <= 1e-9).
- **C2** the stand-alone closed form (`system_phi_closed_form.laws.predict`) matches PyPhi's whole-hub phi for m = 2, 3, 4 in all 35 cells each (<= 1e-6).

Hypotheses (every bar must be met in all 35 cells; a miss is a refutation as written):
- **H1 (r = 2, b = 1, triad inside the four-party hub), H2 (r = 2, b = 2), H3 (r = 3, b = 1, tetrad inside the five-party hub), H4 (r = 1, b = 3).** For each system: (a) phi within 1e-9 of the law; (b) the reported cut family (hub->people if every one of the r links out of the hub is cut and no link into the hub, people->hub if the reverse) equals the predicted family; (c) the reported cause value and effect value (of the reported cut) each within 1e-9 of the predicted ones.
- **H5 (power).** The stand-alone law (b = 0) would fail (a) for (2,1), (2,2), (3,1) and (1,3) in at least 30 cells each (computed after the run, from the same rows).

Refutation: any bar missed counts as refuted as written. A failed control means I stop. Post-hoc looks are labelled.
