# competency_ces_relations (FS-33) — hypotheses (fixed before any study code exists)

**Question.** PR #1447 (`competency_ces_noise`) found that in the platform triad (A = agent/worker, P = platform,
C = client) under S+I+K AND, all 39 IIT 4.0 relations and the full-triad distinction {A, P, C} were still present at
η = 0.40, while whole-system Φ had fallen 21.2× (1.898808 → 0.089648). Two questions were left open in that
study's `BACKLOG.md`:

1. **Where does the structure collapse?** Does it survive up to η = 0.499 and vanish only at the independent-noise
   limit η = 0.50, or is there a sharp finite threshold η* < 0.50? Does the structure's total φ (Σφ_d + Σφ_r) decay
   at the same rate as whole-system Φ, or faster, or slower?
2. **Anatomy.** Which distinctions and relations make up the 39 relations, by degree (how many distinctions a
   relation joins), and what roles do {A, P} and {A, P, C} play across η? Compare S+I AND and S+I+K XOR. Which
   pieces lose φ first?

**Model (fixed, identical to `competency_ces_noise`, `competency_ces`, `platform_competency_triad`).** Three binary
nodes A (arbiter), P (worker), C (client), little-endian state order (A, P, C). Bare platform: A' = C, C' = A, P' has
no inputs (on with probability 0.5). Specifying Intent (S): A' = g(P, C), with g = AND or XOR. Interpreting (I):
P' = A. Keeping Track (K): P' = P. I and K together: P' = A AND P. Every noisy node is on with probability 1 − η
when its rule says on and η when it says off.

**Forms read (fixed).** S, S+I, S+I+K, I+K, each under AND and XOR (I+K does not use the gate, so its two gates
must agree). 8 form-gate cells. K alone with an OR or XOR arbiter is not run: K alone has no arbiter, so there is
no gate to vary, and the model above has no OR rule.

**Noise grid (fixed).** η ∈ {0.01, 0.1, 0.2, 0.3, 0.35, 0.4, 0.42, 0.44, 0.45, 0.46, 0.47, 0.48, 0.49, 0.495,
0.499, 0.4999, 0.49999, 0.5}. The levels 0.01, 0.1, 0.2 anchor the earlier study; 0.3 to 0.5 are the requested
fine grid; 0.4999 and 0.49999 are added to see whether a threshold hides between 0.499 and 0.5. 18 levels × 8
cells = 144 form-levels.

**Measurement (fixed, as in `competency_ces_noise`).** Exact IIT 4.0 with PyPhi `new_big_phi` (pinned venv,
`1.2.1.dev1470+gb78d0e342`, with a stub `graphillion`). Best state = the state with the largest system Φ over the
8 states (ties: first state in little-endian order). At that state: Φ (`sia.phi`), the distinctions from
`compute.ces` (congruence-filtered when the system has a defined state), the relations from
`new_big_phi.compute_relations`, Σφ_d, Σφ_r, and **Φ_structure = Σφ_d + Σφ_r** (this is our own sum of the two
parts, not a separate PyPhi quantity). For every relation: its degree (number of distinctions it joins), the
distinctions it joins, and its φ.

**Disclosure.** No code for this study has been written or run before this file. What is known beforehand is
the committed output of PR #1447 (its `FINDINGS.md` and `results/results.json`), which covers η ≤ 0.4 for these
forms. Some predictions below therefore overlap what is already known at η ≤ 0.4. Nothing is known for η > 0.4,
for the relation-level anatomy, or for η = 0.5.

## Controls (a failed control stops the run)

- **C1 (reproduce #1447).** At η = 0.4, to 1e-6: S+I+K AND is read at state 111 with Φ = 0.089648, 6 distinctions
  (A, P, C, AP, PC, APC), Σφ_d = 0.646282, 39 relations, Σφ_r = 1.638687, {A, P, C} present. S+I AND: 111,
  Φ = 0.089648, 4 distinctions, Σφ_d = 0.539371, 8 relations, Σφ_r = 0.843378. S+I+K XOR: 011, Φ = 0.056815,
  2 distinctions, Σφ_d = 0.181837, 1 relation, Σφ_r = 0.026303. At η = 0.01: S+I and S+I+K AND both Φ = 1.898808;
  S+I+K AND Σφ_d = 5.825776, Σφ_r = 17.216396, 39 relations.
- **C2 (independent-noise limit).** At η = 0.50 every one of the 8 cells has Φ = 0.000000, 0 distinctions and 0
  relations.
- **C3 (gate-irrelevant).** I+K under AND and under XOR give identical results at every level.
- **C4 (relation bookkeeping).** For every form-level, the per-relation list sums to the reported Σφ_r (to 1e-6)
  and has the reported count.

## Hypotheses (tolerance 1e-6 unless stated; "grid" = the 18 levels)

- **H1. No finite collapse threshold up to 0.499.** For S+I+K AND, at every η ≤ 0.499 (16 levels, the grid minus
  0.4999, 0.49999 and 0.5) the form has Φ > 0, 6 distinctions, 39 relations and {A, P, C} present, and at η = 0.5 it
  has none of them. (0.4999 and 0.49999 are exploratory: no prediction, they are reported as found.)
- **H2. Only S+I+K AND ever has the triad.** {A, P, C} is a distinction in no cell other than S+I+K AND, at every
  level η < 0.5.
- **H3. The other counts are constant too, except one.** For η ≤ 0.499: S+I AND has 4 distinctions and 8
  relations, S+I+K XOR has 2 distinctions and 1 relation, and S+I+K AND has 39 relations. The exception is I+K:
  the earlier study counted 4 relations at η = 0.1 (via `competency_ces`) and 3 at η = 0.4, so I+K's relation
  count changes at least once between η = 0.1 and 0.4 and is then constant from 0.4 to 0.499.
- **H4. Structure outlives Φ.** For S+I+K AND, Φ_structure / Φ rises strictly at every step of the grid from
  η = 0.3 to η = 0.499 (Φ falls faster than the structure does), and Φ_structure > 0 wherever Φ > 0.
- **H5. Rates near the limit.** Write δ = 1 − 2η. For S+I+K AND between η = 0.49 and η = 0.499 (δ from 0.02 to
  0.002), the log-log slope d ln(quantity) / d ln δ lies in [0.9, 2.1] for each of Φ, Σφ_d and Σφ_r, and the
  slope of Φ is larger than the slope of Σφ_d.
- **H6. The 39 relations are the same 39 at every η.** For S+I+K AND, the set of relations (identified by the set
  of distinctions each joins, with its purview overlap) is identical at every η ≤ 0.499, so the degree histogram
  is also constant.
- **H7. The full-triad distinction is the hub.** In S+I+K AND, {A, P, C} is one of the joined distinctions in at
  least 20 of the 39 relations at every η ≤ 0.499, and at least 31 of the 39 relations join AP or APC.
- **H8. Order of loss is stable.** For S+I+K AND, the ranking of the 6 distinctions by φ is the same at every grid
  level from η = 0.3 to η = 0.499, and the single relation with the smallest φ is the same relation at every
  level from 0.4 to 0.499.
- **H9. K's Φ gain under XOR shrinks but stays positive.** Φ(S+I+K, XOR) − Φ(S+I, XOR) is positive at every η ≤ 0.45
  and never increases from one grid level to the next from η = 0.2 on (it was +0.091899 at 0.2 and +0.002185 at
  0.4).
- **H10. Best states do not move.** S+I and S+I+K AND are read at 111 and S+I XOR at 000 and S+I+K XOR at 011, at
  every η ≤ 0.499.

A failed prediction is reported as failed. No hypothesis is changed after the run.
