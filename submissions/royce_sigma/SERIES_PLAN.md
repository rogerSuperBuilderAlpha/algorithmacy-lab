# Royce System Σ series: plan

Written 3 Dec 2026. Paper 1 is "Beyond the Epistemic Customs Officer" (`main.tex` in this folder,
arXiv version, November 2026). Line numbers below refer to that file.

Each paper expands one topic in Paper 1 and settles its open issue as a self-contained argument
with its own method. Each hands one result to the next. Titles are working titles.

**Next round: Papers 2 and 3.**

## Rules for the series

- Each paper opens with the same short Σ primer, written once by hand and reused, so notation
  stays consistent.
- A paper cites earlier papers for their results, never for their arguments. A referee can read
  any one paper without the others.
- Dependency runs one way, 2 → 11. Data collection for Papers 10 and 11 can start early once the
  definitions from Papers 4–6 are fixed.

## Fix in Paper 1 before the series cites it

1. **DONE 3 Dec 2026 (CHANGES_v2.md, C1).** Case-study inconsistency at line 387: the prose fixed
   b₂ = 0 while q = {w₀₀, w₀₄} includes w₀₄ (b₂ = 1). Roger chose to cut the b₂ = 0 clause, so q
   stands as written and the P₁ step that drops w₀₄ (line 406) does real work.
2. **Uncited figures:** r = 0.01 [−0.15, +0.17], p = 0.90; 36.6% and 8.5% (line 192); the v_bal
   verifiability findings (line 194); d = 0.72 (line 198). The ~90% retention figure (line 196)
   is attributed to "related ChatGPT evaluations" near Dell'Acqua et al., which is vague.
3. **Law 5 wording (line 121):** "If A ≠ B (so that O(A B) holds)" treats inequality as if it
   implied incompatibility.

Checked 3 Dec 2026 by brute-force computation: Theorem 5.1 counts (N=10, m=2: 127/127/1 at k=1,
63/191/1 at k=2, 31/223/1 at k=3; N=8, k=2, m=2: 15/47/1), P₁ = {0, 2, 3, 7, 8, 10, 11, 15},
β = {9, 11, 13, 15}. All match the paper. Under P₂ (b₀ forced to 0), β has no feasible states.

Not yet checked: any cited source (Sheffer, Scanlan, Pratt, Burch, Royce page references). [4 Dec: Scanlan and the Royce pp. 359/379 citations now checked; see CHANGES_v2 F6–F9.] Run
`reading-papers` and `auditing-citations` before anything enters a draft.

---

## Paper 2. Who guards the border? The verificationist position, steelmanned *(next round)*

- **Expands:** §3.1, Arguments I–III (lines 164–186).
- **Question:** Who actually holds the verificationist view, and what is its strongest form?
- **Method:** Close reading of named proponents in the HITL, calibrated-trust (Lee & See) and
  alignment literatures.
- **Passes on:** A precise statement of the view's commitments, chief among them that the unit of
  judgment is a proposition Y.
- **First step:** `reviewing-literature` run to find the real proponents.
- **[Status, 4 Dec 2026]** Drafts v1 (`paper2/`), v2 (`paper2/v2/`) and v3 (`paper2/v3/`) exist. v3
  evaluates all three outside reviews (`v3/REVIEW_LEDGER.md`, `v3/EVALUATION.md`) and adds Appendix
  B, an expected-cost model of checking. It has 5 [NEEDS] for Roger.

## Paper 3. Modes of action: the primitive of judgment *(next round)*

- **Expands:** §2.2 and §5.1, the tension between modes as Peircean generals (line 70) and modes
  as sets of states (line 260).
- **Builds on:** Paper 2's claim that the verificationist unit is the proposition; argues for the
  mode of action instead.
- **Question:** What is a mode of action? Can a set-of-states model keep what makes it a general?
  How is an AI output translated into one?
- **Method:** Philosophical analysis (Royce, Peirce, Pratt), plus a translation procedure that can
  be checked for reliability.
- **Passes on:** A definition of a mode relative to a parameter.
- **[Note, 4 Dec 2026]** Paper 2 v3 found the nearest work on the unit of judgment, which Paper 3
  must engage:
  - Rothstein Cohen 2026 (SSRN 10.2139/ssrn.6879379; lifecycle involvement "from problem
    definition"; abstract only, read in full first);
  - Baum, Kiener, Langer & Laux 2026 (anticipatory oversight);
  - Haselager et al. 2024 (reflection machines);
  - Dewey 1938, p. 108 (institution of the problem);
  - Dorst & Cross 2001 (co-evolution of problem and solution).
  Schön 1983 was not accessible.

## Paper 4. "With respect to": the parameter-bound conditional

- **Expands:** §2.4 and §4.2, ◇(¬C ⊃ B), A (lines 140–144).
- **Builds on:** Paper 3's definition of a mode within a parameter.
- **Question:** Semantics of a parameter-bound conditional. ◇ or □? (The text at line 144 reads as
  necessity; the formula uses possibility.) Comparison with Lewis's strict implication, relevance
  logic, ceteris-paribus conditionals.
- **Method:** Formal semantics and comparative logic.
- **Passes on:** Precise definitions of O and E relative to a parameter.

## Paper 5. Between yes and no: Kempe's betweenness in finite action spaces

- **Expands:** Law 5 (line 120), the betweenness equation (line 314), Theorem 5.1.
- **Builds on:** Paper 4's O and E.
- **Question:** What does Law 5 ("dense mediation") become in a finite Boolean ring with N = 2^m
  states? Where does the betweenness condition come from? What share of false resultants should
  be expected when sampling is not uniform?
- **Method:** Proofs, plus simulation of the probabilistic theorem.
- **Passes on:** Betweenness as a defined relation, the material of the F-relation.

## Paper 6. The origin of order: Sheffer's theorem and the human judge

- **Expands:** §2.4, the Sheffer–Scanlan–Pratt critique (lines 132–136).
- **Builds on:** Paper 5's betweenness.
- **Question:** What exactly does an origin add to symmetric structure? Could a machine supply a
  legitimate one, or only a hidden one?
- **Method:** Reconstruction of Sheffer (1908) from the source, then formal proof.
- **[Note, 4 Dec 2026]** The Paper 2 run-2 review found a formal System Σ literature to read first:
  - Scanlan 2010 (TCSPS 46(2):178–201);
  - Pratt, "The Politics of Disjunction" (TCSPS 46(2):202–220);
  - Crouch and Burch (same issue);
  - Pratt 2007 (HPL 28(2));
  - Grattan-Guinness 2007 (HPL 28(3));
  - Lewis 1916 (*Philosophical Review* 25(3)).

  Scanlan's abstract says Sheffer disproved Royce's claim to have shown the definition, and the SEP
  says "challenged". Both are weaker than Paper 1 line 134's "proved … cannot" (CHANGES_v2.md F6).
  The SEP also says no full exposition of System Σ exists apart from Royce's own.
  **[4 Dec, library pass]** Scanlan's full text scopes Sheffer's result to "the system of the 1905
  paper" (p. 178). It locates his objection in the choice of origin (p. 181), which gives this
  paper its starting point. Royce's "common root" passage is *Trans.* p. 361. Paper 1's Scanlan bib
  entry is wrong (CHANGES_v2 F6–F9).
- **Passes on:** The origin as a formal object; the F-relation as an act of commitment.

## Paper 7. When the parameter shifts: revising a commitment in System Σ

- **Expands:** the P₂ shift in the case study (line 412), where β becomes empty, so the "fallback"
  w₁₀ abandons the commitment rather than keeping it.
- **Builds on:** Paper 6's origin; revision is what happens when the origin itself fails.
- **Question:** How does an agent revise a core commitment rather than reorder around it? What
  does Royce's "irrevocability of the deed" require?
- **Method:** Formal treatment of commitment change, read with *The Problem of Christianity*
  (loyalty, betrayal, atonement).
- **Passes on:** Commitment carried across time: the past self interpreted to the future self.

## Paper 8. Can a machine interpret? AI in the Community of Interpretation

- **Expands:** §2.5 and Phase 5 (lines 355–364).
- **Builds on:** Paper 7's self over time, Royce's own model of interpretation.
- **Question:** Can an LLM fill the interpreter's role (B), or is it only a sign that human
  interpreters read?
- **Method:** Royce 1913 and 1916, connected to the AI-as-animation / artificial-life work.
- **Passes on:** A defined distribution of roles among human, machine and downstream reader.

## Paper 9. The Foreclosure Ledger: recording sacrifice, assigning responsibility

- **Expands:** Phase 4 and Table 2 (lines 341–353).
- **Builds on:** Paper 6 (what is foreclosed), Paper 7 (revision triggers), Paper 8 (who answers).
- **Question:** Does a ledger reduce the moral crumple zone, or concentrate blame on the person
  who signs it? (Line 353 claims the former without argument or test.)
- **Method:** Theory of responsibility (Royce on loyalty, Elish, legal accountability), ending in
  testable hypotheses.
- **Passes on:** The ledger as a specified design element, plus predictions.

## Paper 10. What does the work in debate? Ablating the Σ multi-agent protocol

- **Expands:** §4.1 (the Liang reading, line 210) and Phases 2–3.
- **Builds on:** Paper 5's filter, Paper 4's parameter perturbation, Paper 9's ledger, as parts
  that can be switched off.
- **Question:** Which component produces the gains: obverse agent, E-filter, or perturbation agent?
  (Liang et al. tested arithmetic and translation, not O-relations.)
- **Method:** Machine-only experiments with ablations.
- **Passes on:** A pared-down protocol with checked components.

## Paper 11. Judgment, not inspection: a human study of the Σ protocol

- **Expands:** §3.2, the empirical claims (r = 0.01, d = 0.72, ~90% retention).
- **Builds on:** Paper 10's protocol, Paper 9's predictions, Paper 2's claims as hypotheses.
- **[Note, 4 Dec 2026]** Paper 2 v3 Appendix B gives a testable cost model (sensitivity, false
  alarms, base rate). It also cites designs to compare against: Buçinca et al.'s "update" condition
  and Schemmer et al.'s two-stage paradigm.
- **Question:** Against a single recommendation and a Luminate-style design space, does the
  protocol improve felt agency, reliance and homogenization?
- **Method:** Three-arm experiment, hypotheses written down before data collection. Sources or
  replaces Paper 1's uncited figures.
