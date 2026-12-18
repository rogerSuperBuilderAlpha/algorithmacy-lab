# competency_ces — hypotheses (fixed before any script exists)

**Question.** The platform competency study (`org_frontier/studies/platform_competency_triad/`, PR #1407)
measured one number per form: system Φ. Integrated information theory also gives a structure: the
cause-effect structure (CES), the list of distinctions (each mechanism's irreducible cause and effect) and
the relations among them. Does the structure tell the same story as Φ? In particular, PR #1421 found that
under the AND arbiter the worker–arbiter pair alone has more Φ than the whole triad. Does the triad still
carry more structure than the pair?

**Model (fixed, identical to platform_competency_triad).** Three binary nodes A (arbiter), P (worker),
C (client), noise 0.1. Bare platform A' = C, C' = A, P' has no inputs (on with probability 0.5).
Specifying Intent (S): A' = g(P, C), g = AND or XOR. Interpreting (I): P' = A. Keeping Track (K): P' = P.
I and K together: P' = A AND P. 8 competency sets × 2 gates = 16 forms.

**Measurement (fixed).** Exact IIT 4.0 with PyPhi `new_big_phi` (feature/iit-4.0 pin in requirements.txt).
For each form:

- Best state = the state with the largest system Φ over all 8 states (ties: first state in little-endian
  order, the same rule as platform_competency_triad).
- At the best state, the CES of the full three-node subsystem: number of distinctions, Σφ_d (sum of
  distinction φ), number of relations, Σφ_r (sum of relation φ), and whether the third-order mechanism
  {A, P, C} is a distinction.
- For S+I and S+I+K, also the CES of the two-node subsystem {A, P} (C held fixed as background) at the
  same state, and its system Φ.

**Hypotheses.**

- **H1. Structure without a system.** Every form whose best-state Φ is 0 still has at least one
  distinction (Σφ_d > 0) in its three-node CES.
- **H2. The triadic distinction marks the integrated forms.** The third-order distinction {A, P, C}
  exists at the best state in S+I and S+I+K under both gates, and in none of the other 12 forms.
- **H3. Keeping Track in the structure mirrors Φ.** Under AND, adding K to S+I leaves Σφ_d unchanged
  (|Δ| ≤ 1e-6); under XOR, adding K raises Σφ_d.
- **H4. The triad carries more structure than the pair.** For S+I under AND, the three-node CES has
  larger Σφ_d and larger Σφ_r than the {A, P} CES at the same state, even though (as PR #1421 found) the
  pair has more system Φ.
- **H5. Structure is not Φ rescaled.** Among the 16 forms there is at least one pair where one form has
  strictly higher Φ and strictly lower Σφ_d than the other.

A failed prediction is reported as failed. No hypothesis is changed after the run.
