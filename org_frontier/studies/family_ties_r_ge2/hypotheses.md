# Hypotheses (committed before the grid ran): when the two cut families of a group of three or four tie, the score does not double

**Question.** For a pair (hub plus one person), `pair_in_context` (PR #1167) found that at an exact tie of the two cut families PyPhi reports the both-links cut and **doubles** phi. The backlog of `triad_in_context` (PR #1170) and `whole_vs_parts` (PR #1174) asked whether the same happens for a group of r >= 2 people (a triad or a tetrad, alone or inside a bigger hub). The closed-form laws for those groups (`system_phi_closed_form`, `triad_in_context`) report the smaller family and do not double. Which is right at the exact tie?

**Claim.** The doubling is special to the pair. For r >= 2, at the people-noise q* where the two family values are equal, PyPhi still reports a single family and phi equals the undoubled law. The both-families cut is not selected.

**Why (derivation, no PyPhi).** PyPhi's tie rule, as pinned and as used in `pair_in_context`, is: smallest normalised phi (raw phi divided by the number of cells the cut removes), then largest raw phi. Count cells of the cut matrix on the r + 1 system nodes, including the people-to-people cells (there are no such links, but the cut still covers them; this is the same counting `system_phi_closed_form` uses):

- Each single family removes r directional cells plus r(r-1) people-to-people cells: N_one = r^2.
- The both-families cut removes both directional bundles plus the people-to-people cells once: N_both = r + r + r(r-1) = r(r+1).

At a value-tie each family has raw phi = Φ. If the both-families cut adds the two directional values (people-to-people contribute 0), its raw phi is 2Φ. Normalised: Φ/r^2 versus 2Φ/(r(r+1)). These are equal iff 2r = r + 1 iff r = 1. For r >= 2, 2r > r + 1, so the both-families cut has a strictly worse (larger) normalised phi and loses. Phi stays Φ; the reported cut is one family, not both.

**q*.** For fixed (r, b, p), q* is the unique people-noise in (0, 1/2) at which the two family values of `triad_in_context.laws.law` are equal. For b = 0 this is the closed-form switch point of `system_phi_closed_form.laws.q_star`. For b > 0 the cause and effect logs differ, so q* is found by bisection (pure arithmetic in `laws.py`; no PyPhi). A bisection check: every b = 0 root in this grid matches `q_star` to 1e-12.

**Predictions (from `laws.py`, stored in `predictions.json`, no PyPhi call).** Fresh commit-noise values p in {0.07, 0.14, 0.21, 0.29, 0.37} (not used in the exploratory PyPhi probes below). Five systems: a stand-alone triad (r = 2, b = 0), a triad inside a four-party hub (2, 1) and inside a five-party hub (2, 2), a stand-alone tetrad (3, 0), and a tetrad inside a five-party hub (3, 1). For each of the 25 (r, b, p) triples, three cells: q*, q* - 0.001, and q* + 0.001 (75 group cells). Plus 7 pair controls: the stand-alone pair at its known tie q = p for the same five p, and a pair inside a triad at its b = 1 tie for p = 0.07 and 0.21. Smallest predicted undoubled group-tie phi: 0.0309; largest: 1.455.

**Disclosure of what I had seen before writing this.** I computed q* from the formula (no PyPhi) for p in {0.08, 0.12, 0.18, 0.25, 0.33}. I then ran PyPhi at p = 0.12 only, for (r, b) in {(2, 0), (2, 1), (3, 0)}, at q*, at q* + 0.002, and at q = 0.08 (nine cells). In all nine, phi matched the undoubled law (largest difference consistent with float noise; the ratio to the undoubled law was 1, never 2), and the reported cut was a single family (including the people-to-people cells), never both families. I had not run any cell of this grid, and I had not run (2, 2) or (3, 1) at any tie, nor any of the seven pair-control cells at these p values. (The pair doubling itself was established on other cells in `pair_in_context`.)

Systems per cell, PyPhi pinned at b78d0e342: the subsystem {hub + r people} of the m = r + b all-on k = m hub, all-on present state; for the pair controls, the stand-alone pair or the pair inside a three-party hub, as in `pair_in_context`.

Controls (run first; any miss means stop and write no result post):
- **C1 (pair doubling still happens).** For each of the five stand-alone pair ties (q = p) and the two in-triad pair ties, phi equals the doubled pair law and the reported cut is '0110' (both links), <= 1e-9. This is the known r = 1 rule, on fresh p.
- **C2 (the undoubled law holds a step off the tie).** For every group cell at q* - 0.001 and at q* + 0.001 (50 cells), phi equals the undoubled law (<= 1e-9), the reported cut equals the single-family cut the law names (hub->people or people->hub, including people-to-people cells), and that cut is not the both-families cut.
- **C3 (the two sides of q* are opposite families).** In every one of the 25 (r, b, p) triples, the q* - 0.001 cell reports the people->hub family and the q* + 0.001 cell reports the hub->people family (the hub->people value falls as q rises, so it becomes the smaller family just after q*).

Hypotheses (every bar must be met in all cells; a miss is a refutation as written):
- **H1 (no doubling at the tie).** For all 25 group cells at q*, |phi - undoubled law| <= 1e-9. Equivalently, phi is not the doubled value: |phi - 2 × undoubled law| is greater than 0.05 in every cell (the smallest undoubled phi is 0.0309, so a true double would miss the undoubled law by at least that much).
- **H2 (the reported cut at the tie is one family, not both).** For all 25 group cells at q*, the reported cut equals one of the two single-family cut strings in `laws.CUTS` and is not the both-families cut. (Which of the two families is reported can follow a 1e-16 residual of the bisection, so I do not pre-register a particular family at q* itself.)

Refutation: any bar missed counts as refuted as written. A failed control means I stop. Post-hoc looks are labelled.
