# competency_ces_noise — hypotheses (fixed before any script exists)

**Question.** PR #1427 (`competency_ces`) read the cause-effect structure (CES) of the 16 platform competency
forms at one noise level, 0.1, and found that structure and Φ move independently: Keeping Track (K) leaves Φ
unchanged under the AND arbiter but grows the structure (Σφ_d 3.352154 → 4.350888, relations 8 → 39, and the
third-order distinction {A, P, C} appears), while under the XOR arbiter K raises Φ (0.376945 → 0.618190) and
leaves the structure slightly smaller with almost no relations (Σφ_r 1.144796 → 0.095400). Is that a
property of the forms, or a property of one noise setting? This study repeats the whole measurement at six
noise levels.

**Model (fixed, identical to `platform_competency_triad` and `competency_ces`).** Three binary nodes A
(arbiter), P (worker), C (client). Bare platform A' = C, C' = A, P' has no inputs (on with probability 0.5).
Specifying Intent (S): A' = g(P, C), g = AND or XOR. Interpreting (I): P' = A. Keeping Track (K): P' = P.
I and K together: P' = A AND P. 8 competency sets × 2 gates = 16 forms. Every noisy node is on with
probability 1 − η when its rule says on and η when it says off.

**Sweep (fixed).** η ∈ {0.01, 0.05, 0.1, 0.2, 0.3, 0.4}. (The first level, 0.01, is the near-deterministic
end; 0.5 is excluded because every node becomes a coin flip.) 16 forms × 6 levels = 96 form-levels.

**Measurement (fixed, identical to `competency_ces`).** Exact IIT 4.0 with PyPhi `new_big_phi` (pin
b78d0e342). For each form-level: best state = the state with the largest system Φ over all 8 states (ties:
first state in little-endian order). At that state, the three-node CES: Φ, number of distinctions,
Σφ_d, number of relations, Σφ_r, and whether {A, P, C} is a distinction. Runs are sequential, one process.

**Disclosure.** Before this file was written, a runtime smoke test ran S+I+K under AND and XOR at η = 0.1
and η = 0.4 (to size the full run, about 0.2 s per form). At η = 0.1 it matched PR #1427. At η = 0.4 it
showed, for S+I+K AND, {A, P, C} present with 39 relations, and for S+I+K XOR, two distinctions and one
relation. No other form or level was run. H1 and H2 therefore partly overlap what was already seen at
η = 0.4; the other six η levels and all other forms were unseen when these were written.

**Hypotheses.** All statements are over the full grid unless stated. Tolerance 1e-6.

- **H1. The triadic spike is unique and persistent.** {A, P, C} is a distinction in S+I+K under AND at all
  six levels, and in none of the other 15 forms at any level (90 other form-levels).
- **H2. Relation counts do not change with noise.** The number of relations is 39 for S+I+K AND, 8 for S+I
  AND, and 1 for S+I+K XOR, at all six levels.
- **H3. The Φ tie under AND is not an accident of η = 0.1.** |Φ(S+I+K, AND) − Φ(S+I, AND)| ≤ 1e-6 at all
  six levels, while Σφ_d(S+I+K, AND) > Σφ_d(S+I, AND) at all six levels.
- **H4. The XOR split holds at every noise level.** Under XOR, adding K to S+I raises Φ (by more than 1e-6)
  and lowers Σφ_r (by more than 1e-6) at all six levels.
- **H5. Distinctions without a system fade smoothly.** Take the 12 forms with Φ = 0 at η = 0.1. Each has
  Σφ_d > 1e-6 at all six levels, and each one's Σφ_d strictly decreases as η increases.
- **H6. Φ and structure disagree at every noise level.** At each level there is at least one pair of forms
  where one has strictly higher Φ and strictly lower Σφ_d than the other.
- **H7. Φ falls as noise rises.** For each of the four integrated forms (S+I and S+I+K, under AND and XOR),
  Φ never increases from one level to the next across the six levels.
- **H8. K's structural gain under AND is large at every level.** Σφ_d(S+I+K, AND) / Σφ_d(S+I, AND) ≥ 1.2 at
  all six levels (at η = 0.1 it is 1.298).

**Controls.**

- **C1.** At η = 0.1 every form reproduces PR #1427 exactly (best state, Φ, distinctions, Σφ_d, relations,
  Σφ_r, {A, P, C}), all 16 forms to 1e-6.
- **C2.** The four gate-irrelevant sets (bare, K, I, I+K) give identical structures under AND and XOR at every
  level.

A failed prediction is reported as failed. No hypothesis is changed after the run.
