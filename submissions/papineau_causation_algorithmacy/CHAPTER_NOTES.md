# Chapter-by-Chapter Technical Notes: David Papineau, *Causation: Science, Statistics and Metaphysics* (2026 Preprint)

- **Source file:** `/workspace/papineau-causation-algorithmacy/source/papineau_causation_preprint.pdf`
- **Extracted text:** `/workspace/papineau-causation-algorithmacy/source/papineau_causation_preprint.txt` (and `_paged.txt`)
- **PDF metadata:** 232 PDF pages (printed pages 0 to 231; `printed page = PDF page - 1`), created December 23, 2026.
- **Structure:** Front matter (pp. 0–3), Preface (pp. 4–6), Chapter 1 (pp. 7–34), Chapter 2 (pp. 35–56), Chapter 3 (pp. 57–70), Chapter 4 (pp. 71–94), Chapter 5 (pp. 95–107), Chapter 6 (pp. 108–134), Chapter 7 (pp. 135–145), Chapter 8 (pp. 146–163), Chapter 9 (pp. 164–183), Chapter 10 (pp. 184–212), Personal Postscript (pp. 213–216), References (pp. 217–228), Index (pp. 229–231).

---

## Preface (pp. 4–6; PDF pp. 5–7)
- Originates in two CUNY Graduate Center seminars (Spring 2017, Spring 2020).
- Early drafts posted on PhilSci-Archiv ("The Causal Structure of Reality") and published in *The Monist* (2022, "The Statistical Nature of Causation"), later revised with Davide Pigoli's help to handle multivariate Gaussian symmetry, and summarized in *Synthese* (2025, "Causal Inference and the Metaphysics of Causation").
- Key intellectual debts: Barry Loewer, David Albert, Alison Fernandes, Katie Robertson, Alex Franklin, David Wallace, Clark Glymour (collider bias), Franz Huber (macro-micro distinction), Sander Beckers, Jenn McDonald, Brad Weslake, Athamos Stradis, Jim Woodward, Dan Hausman.

---

## Chapter 1: Overview plus Analytic Table of Contents (pp. 7–34; PDF pp. 8–35)
- **Sections:** 1.1 Return to Regularity (p. 7), 1.2 Adding the Arrows (p. 9), 1.3 On Reduction (p. 10), 1.4 Inferring Causes from Correlations (p. 11), 1.5 Probabilistic Theories of Causation (p. 12), 1.6 Problems with Probabilistic Theories (p. 12), 1.7 Recursive Structures of Laws with Exogenous Independence—"RLIs" (p. 14), 1.8 Causal Inference Explained (p. 16), 1.9 Causation as RLI-Ancestry (p. 18), 1.10 Asymmetries in Time (p. 18), 1.11 RLIs Are All We Need (p. 19), 1.12 Token Causation and Lewis's Programme (p. 20), 1.13 Causal Models and Their Meaning (p. 21), 1.14 Generic Causal Claims as Guides to Action (p. 22), 1.15 Indeterminism (p. 23), 1.16 Causation Is Prior to Rational Action (p. 25), 1.17 Interventionism (p. 26), 1.18 Other Agency Theories (p. 28), Analytic Table of Contents (pp. 30–34).
- **Methodological stance (p. 7):** Rejects the split between "scientific" philosophy of science and a priori "metaphysics." Aims at the real a posteriori nature of causation, like carbon or heat; where scientific findings clash with a priori intuition, "so much the worse for intuition."
- **Core architecture:** A modernized Humean regularity theory grounded in undirected lawlike covariation plus directionality supplied by probabilistic independence of exogenous noise terms in recursive systems of laws (RLIs). Neutral on the metaphysics of lawhood (though favoring pure powers in Ch. 4).
- **Primary explanandum:** Why non-experimental causal inference from correlations works (bridge principles), alongside token causation, temporal asymmetry, indeterminism, and rational action.

---

## Chapter 2: Causes from Correlations (pp. 35–56; PDF pp. 36–57)
- **Sections:** 2.1 An Illustrative Example (p. 35), 2.2 Some Real Cases (p. 36), 2.3 Directed Acyclic Structures (p. 36), 2.4 Quantities, Correlations, Probabilities, Fields (pp. 37–43: 2.4.1 Objects and Quantities, 2.4.2 Correlations, 2.4.3 Probabilities, 2.4.4 Background Fields), 2.5 Bridge Principles (p. 43), 2.6 Identifying Causal Structure (p. 46), 2.7 Hidden Confounders (p. 49), 2.8 Causal Sufficiency and the Causal Markov Condition (p. 51), 2.9 Controlling for Colliders (p. 53), 2.10 Equivalence of Reichenbach's Principle and the Causal Markov Condition (p. 55).
- **Key examples:** School funding (S), examination results (E), household spending (H) (screening off of S–E by H); Doll & Hill (1950, 1952) on smoking and lung cancer; Framingham Heart Study (spelled "Framlingham" in text, p. 36); birth control pills and thromboses (Marks, 1999); grandparental wealth (G) as hidden confounder; school endowment (A) and concentration powers (B) resolving Markov equivalence.
- **Technical apparatus:**
  - Uses **DAS** (Directed Acyclic Structure) and **quantities** rather than DAGs and variables to emphasize worldly structures over representations (p. 37).
  - **Correlation:** Any probabilistic dependence (`Prob(P, Q) != Prob(P) * Prob(Q)`), broader than Pearson linear correlation (pp. 39–40).
  - **Objective relative probabilities** over repeatable objects of kind K, not restricted to single-case chances; separates causal inference (from lawlike probability distributions to causal structure) from statistical inference (from finite samples to lawlike distributions) (pp. 41–42).
  - **Background fields:** Lawlike probability distributions hold only relative to a constant background field of factors assumed not to vary (pp. 42–43).
  - **Reichenbach's Principle** (refined with d-separation in 2.9–2.10, pp. 44, 54–55): Correlated X and Y not screened off by {Z} cannot be d-separated by {Z}.
  - **Faithfulness Condition** (pp. 45–46): Uncorrelated X and Y (or screened off by {Z}) are not causally linked (by chains omitting {Z}).
  - **Causal Sufficiency** (pp. 49–52): {V} includes every common cause of any pair in {V} (intermediate causes may be omitted; causation is dense).
  - **Causal Markov Condition (CMC)** (p. 52, 55): Every X in causally sufficient {V} is probabilistically independent of every non-descendant given its parents. Proved equivalent to d-separation Reichenbach's Principle across all causally sufficient sets (pp. 55–56, citing Pearl, 2000, Theorem 1.2.4; Spirtes et al., 2000, Theorem 4.6).
  - **Collider bias / controlling for colliders** (pp. 53–55): Conditioning on a common effect (e.g., exam score E) induces a negative correlation between independent causes (H and B).

---

## Chapter 3: Probabilistic Theories of Causation (pp. 57–70; PDF pp. 58–71)
- **Sections:** 3.1 A Gift from the Gods (p. 57), 3.2 Nothing Over and Above (p. 58), 3.3 Probabilistic Theories (p. 60), 3.4 Statistical Positivism (p. 61), 3.5 Assuming Causal Sufficiency (p. 62), 3.6 The Richness of the Reductive Base (p. 63), 3.7 Problems with Reichenbach (p. 65), 3.8 The Wrong Sort of Correlations (p. 67), 3.9 Failures of Faithfulness (p. 68), 3.10 Token Causation (p. 70).
- **Core dialectics:**
  - Rejects Pearl's (2018, p. 116) quip that the alignment of causal and correlational patterns is "a gift from the gods" (a brute contingency, like saying temperature and mean kinetic energy merely happen to coincide, pp. 57–58).
  - Distinguishes **correlation-DASs** from **causal-DASs** (p. 59). Reviews reductive probabilistic theories (Good, 1961–62; Suppes, 1970; Salmon, 1970; Spohn, 2001; Glymour, 2004; Papineau, 1992, 2001a).
  - Defends probabilistic theories against bad objections: reduction is not elimination (3.4); causal sufficiency can be finessed as stability under expansion (3.5); under **Independent Variation**, explicit probabilistic definition works (inspired by Hausman, 1998): `X causes Y iff (a) X corr Y, (b) everything corr X is corr Y, (c) something corr Y is not corr X` (p. 64).
  - **Decisive objections against probabilistic reduction:**
    1. *Counterexamples to Reichenbach's Principle ("wrong sort of correlations", pp. 65–68):* (1) Time series correlations (Sober, 1987, 2001: Venice water levels and London bread prices); (2) Collider bias correlations (conditioning background field on common effect E); (3) Quantum EPR correlations (Einstein et al., 1935; Bell, 1964; Aspect et al., 1981; also notes Salmon's billiard balls and Cartwright's chemical factory as under-described common causes).
    2. *Failures of Faithfulness (pp. 68–70):* Hesslow (1976) cancelling-out paths (birth control pills B -> +T and B -> -P -> +T); Pearl's (2009, p. 43) XOR bell-ringing coins. Even if Lebesgue measure zero (Spirtes et al., 2000, Theorem 3.2), metaphysical reduction requires impossibility, not mere improbability.
    3. *Token causation (p. 70):* Generic claims ("smoking causes lung cancer") are too coarse-grained to determine whether Jane Doe's cancer was caused by smoking vs. asbestos.

---

## Chapter 4: Structural Equations and the Bridge Principles (pp. 71–94; PDF pp. 72–95)
- **Sections:** 4.1 Regression Equations (p. 71), 4.2 Causal Interpretation (p. 75), 4.3 Independent Exogenous Terms (p. 76), 4.4 Causation as Recursive Laws with Exogenous Independence (p. 79), 4.5 The Markov Theorem (p. 80), 4.6 The Bridge Principles Recovered (p. 81), 4.7 The Wrong Sort of Correlations Again (p. 83), 4.8 Collider Bias Correlations (p. 85), 4.9 Time Series Correlations (p. 86), 4.10 Challenges to the RLI Hypothesis (p. 89), 4.11 Varieties of Powers (p. 91).
- **Formal core:**
  - Introduces **equation-DASs** via linear regression (`H = eH`, `S = aH + eS`, `E = bH + cS + eE`), generalizing to arbitrary deterministic functions over any quantity type: `Xi = F(X1, ..., Xi-1, eXi)` with all exogenous noise terms `eXi` probabilistically independent (pp. 71–79).
  - Rearranging linear equations (e.g., `S = e*S`, `H = (1/a)S + e*H`) destroys exogenous independence because `e*S` and `e*H` become linear functions of overlapping original noise terms, destroying forward predictability of means (pp. 75–78).
  - **HYPOTHESIS (p. 79):** *X causes Y if and only if X is an ancestor of Y in a recursive structure of deterministic laws with probabilistically independent exogenous error terms (an RLI).*
  - Rejects Ehring (1987) / Sosa & Tooley (1993) single-collision world intuition: conceivable a priori, metaphysically impossible a posteriori (p. 80).
  - **Markov Theorem (p. 81, citing Pearl & Verma, 1991):** Any macroscopic quantity in an RLI is probabilistically independent of every non-descendant conditional on its RLI-parents. Combined with HYPOTHESIS, this mathematically *derives* CMC and Reichenbach's Principle for RLI-related quantities, while leaving Faithfulness as a reliable rule of thumb open to cancelling-out exceptions (pp. 81–83).
  - **Resolving "wrong sort" of correlations (pp. 83–89):**
    - *Collider bias (4.8):* Restricting background field `b` to `d` (fixing collider E) destroys exogenous independence of `eA` and `eB`, so `d`'s distribution is not generated by an RLI.
    - *Time series (4.9):* Equations `Ly = aL_{y-1} + eLy` relate *different* instances (years), not features within a single repeatable entity. Grouping into 3-year periods still leaves initial terms `eL1, eV1` correlated; true RLI requires hypothetical repeated whole sequences whose initial values are probabilistically independent (pp. 86–89).
  - **Powers (4.11, pp. 91–94):** Distinguishes **pure powers** (fundamental symmetric lawhood; Bird, 2007, which Papineau personally favors over neo-Humean best systems and nomic necessitarianism because it avoids quiddities, while distinguishing fundamental necessary laws from contingent mixed laws) from **robust powers** (macroscopic capacities like aspirin relieving headaches across fields; Cartwright, 1989; Anjum & Mumford, 2018), which are merely patterns across RLIs, not an extra metaphysical ingredient.

---

## Chapter 5: Causal and Thermodynamic Asymmetry (pp. 95–107; PDF pp. 96–108)
- **Sections:** 5.1 The Asymmetry of Causation (p. 95), 5.2 Physical Asymmetries in Time (p. 96), 5.3 The Mentaculus (p. 99), 5.4 Wallace on Thermodynamic Asymmetry (p. 101), 5.5 Forwards Predictability (p. 103), 5.6 The Analogy with Causation (p. 105), 5.7 Independent Incoming Influences (p. 106).
- **Core argument:**
  - Defends causal asymmetry against loops (resolved by time-indexing: health at t1 -> wealth at t2 -> health at t3) and mutually leaning planks (dynamic negative feedback, p. 95).
  - Fundamental physics is temporally symmetric (block universe, time-reversible dynamics, ignoring K-meson decay). Rejects adding primitive temporal directionality; seeks emergent explanation of entropy increase, expanding radiation, quantum decoherence, and causation (pp. 96–98).
  - Critiques David Albert's (2003) **Mentaculus** (Past Hypothesis + Statistical Postulate, named by Loewer, 2023): qualitative only, faces Winsberg's (2004a) branch-system worry, and ignores quantitative non-equilibrium statistical mechanics.
  - Adopts **David Wallace's** (2015, 2023, forthcoming; Robertson, 2020) analysis of coarse-graining techniques (Boltzmann's *Stosszahlansatz* / H-theorem, BBGKY hierarchy, Brownian motion): forward predictability requires probabilistic independence of initial micro-conditions, which fails in reverse because post-collision momenta are correlated (pp. 101–105).
  - **Key concession in Footnote 31 (p. 105):** Strict probabilistic independence is stronger than needed; general *non-conspiratoriality* (exogenous micro-conditions not arranging themselves conspiratorially to undermine forward predictability, citing Myrvold, 2021) suffices.
  - **Unfinished business (5.7, pp. 106–107):** Following Huw Price's (1996) Principle of Independent Incoming Influences (PI3), the asymmetry of initial vs. final boundary independence remains unexplained from an atemporal standpoint, but the analogy with thermodynamics justifies taking RLIs to pervade reality.

---

## Chapter 6: Expandability and Independent Mechanisms (pp. 108–134; PDF pp. 109–135)
*(Note: Listed in TOC as "Error Terms and Independent Mechanisms," titled in body as "Expandability and Independent Mechanisms.")*
- **Sections:** 6.1 Faithfulness Failure Cases (p. 108), 6.2 One Distribution, Many RLIs? (p. 111), 6.3 Equations and Laws (p. 114; misnumbered "10.9" in Analytic TOC on p. 32), 6.4 Multivariate Expandability (p. 115), 6.5 Cartwright's Example (p. 118), 6.6 Macroscopic and Microscopic (p. 120), 6.7 Expansions of RLIs (p. 122), 6.8 Levels of Analysis (p. 124), 6.9 No Universal Causal Structure (p. 126), 6.10 Robustness Across Fields (p. 127), 6.11 The Principle of Independent Mechanisms (p. 129).
- **Core technical developments:**
  - **Faithfulness-failure bogus RLIs (6.1):** Cancelling-out allows minimal RLI `B = eB; T = e*T` with independent errors, wrongly omitting `B -> T`. Adding P exposes it because `e*T` and `e*P` fail independence.
  - **HYPOTHESIS-EXPANDABLE (p. 111):** *X causes Y iff X is an ancestor of Y in an expandable RLI* (one embeddable without altering dependency order in any larger macroscopic quantity set `{V'}`).
  - **Non-uniqueness and Gaussians (6.2–6.4):** Any joint distribution can be generated by reversed structural equations (Peters et al., 2017/2018, Prop. 4.1); linear/smooth additive noise models exclude reversals *except* for multivariate Gaussian distributions (Peters et al., Thms. 4.2, 4.5; Khatri & Rao, 1976). Papineau resolves Gaussian symmetry via **multivariate expandability** (adding Z correlated with Y but not X eliminates the reversed regression, modulo faithfulness failures handled by 6.1).
  - **Cartwright's (2003, p. 92) counterexample (6.5) & Macro-Micro distinction (6.6):** Cartwright's algebraic reordering `Y = aeX + eY; X = [a/(a^2+1)]Y + (eX - aeY)/(a^2+1)` preserves zero covariance of errors by flattening the macro slope and hiding macro covariation inside the error term. Following correspondence with Franz Huber, Papineau adopts a strict **macro-micro distinction**: *only macroscopic quantities* (multiply realizable "real patterns" entering RLIs) can be causes or effects; microscopic noise terms merely represent variable realization and are never causes or effects (pp. 120–122).
  - **Levels of analysis (6.8):** Horizontal vs. vertical (Cummins, 1975; Craver et al., 2024) expansion; bans metaphysically intertwined macro-quantities in the same RLI; notes Yablo's (1992) proportionality and proxy measurement (fn. 45).
  - **Localism & Meta-RLI impossibility (6.9–6.10):** No universal RLI exists; causation is local (repeatable objects) and contextual (fixed background field), yet objective once object and field are fixed. "You can project slopes, but not variances" (p. 127). Citing Hausman et al. (2014) (switching gas pressure/volume causal direction), Papineau concedes we cannot always build a single **meta-RLI** combining causing a causal structure to obtain with operating within that structure (pp. 128–129).
  - **Principle of Independent Mechanisms (6.11, pp. 129–134):** Engages Peters, Janzing, & Schölkopf (2017) (altitude A -> temperature T across Switzerland and Austria). Argues the stability of `Prob(T|A)` under shifts in `Prob(A)` is a *corollary* of RLI ancestry, not an independent ground of causal asymmetry, and declines to build cross-field robustness into the essence of causation.

---

## Chapter 7: Token Causation (pp. 135–145; PDF pp. 136–146)
- **Sections:** 7.1 Counterfactual Dependence and Actual Causation (p. 135), 7.2 The Lewisian Programme (p. 136), 7.3 Help from Causal Models (p. 137), 7.4 Interventionist Semantics for Counterfactuals (p. 138), 7.5 Actual Causation (p. 140), 7.6 Limitations of Interventionist Semantics (p. 141), 7.7 Which Models are Apt? (p. 142).
- **Core argument:**
  - Generic RLI laws `(x)(Cx -> Ex)` are prior to token causation, unlike Lewis (1973a, 1979) who took token counterfactuals (via possible-world similarity metrics) as primary.
  - **RLIs ground causal models (7.3):** Post-Lewisian causal-model theories (Beebee & Menzies, 2020; McDonald, 2024a) leave structural-equation asymmetry unexplained or primitive; RLIs supply its non-primitive grounding.
  - **Interventionist semantics for counterfactuals (7.4):** Set antecedent X to counterfactual value `p`, hold all non-descendants (including error terms) at actual values, crank equations (Galles & Pearl, 1998; Hiddleston, 2005; Briggs, 2012). Illustrated with Suzy and Billy throwing stones at a bottle (with explicit `e != disconnect` error terms).
  - **Actual causation (7.5):** Counterfactual dependence along a path holding off-path variables fixed; handles preemption (Suzy vs. Billy) and notes symmetric overdetermination; endorses Brad Weslake's (forthcoming) INUS-chain analysis (Mackie, 1965).
  - **Limitations (7.6):** Interventionist semantics cannot alone handle *entailment*, *cyclic* (Alice/Bob/Carol party), or *backtracking* counterfactuals (20th-story window parachute; keys in trouser pockets, citing Edgington).
  - **Model aptness (7.7):** Three indeterminacies: (1) what goes in the model vs. background field (King of England not watering my plant); (2) range of values for variables (pigeon trained on red/green vs. blue); (3) non-binary contrast class (endorses Schaffer's, 2005, contrastive causation). Neutral on whether aptness is pragmatic or objective, because in rational choice (Ch. 8), the agent's total knowledge and action options fix an apt model (p. 145).

---

## Chapter 8: The Practical Importance of Generic Causal Claims (pp. 146–163; PDF pp. 147–164)
- **Sections:** 8.1 Actions that Make a Causal Difference (p. 146), 8.2 Causal Ancestry and Causal Decisiveness (p. 148), 8.3 Average Effects (p. 148), 8.4 Background Fields and Total Evidence (p. 151), 8.5 Efficacy and Effectiveness (p. 152), 8.6 Confounding Causes (p. 153), 8.7 Controlling for Confounders (p. 154), 8.8 Faithfulness Failures Again (p. 158), 8.9 Multi-Valued Actions and Results (p. 162).
- **Core argument:**
  - Generic causal claims ("smoking causes cancer") are too coarse-grained to decide token causation, yet essential as **guides to rational action**.
  - **Causal decisiveness (8.1–8.2):** Action A is causally decisive for R at t iff R counterfactually depends on A at t (A completes an INUS conjunction for R when no backup conjunction Y obtains). RLI-ancestry entails potential causal decisiveness.
  - **Average effects = probability of causal decisiveness (8.3):** For `R <-> AX or Y` with A independent of other causes, `Prob(R|A) - Prob(R|not-A) = Prob(X) - Prob(XY)`. Notes actual causation tracks responsibility, whereas rational choice cares only about counterfactual decisiveness (p. 150).
  - **Total Evidence & Source vs. Choice Fields (8.4–8.5):** Following Beebee & Papineau (1997), rational agents must act on probabilities in the **choice field** defined by their total evidence, not single-case chances. Distinguishes **efficacy** (potential causal decisiveness in a source field / RCT) from **effectiveness** (probability of decisiveness in the agent's choice field, sensitive to exogenous variances).
  - **Confounders (8.6–8.7):** Only other causes O of R that share a common cause with A must be controlled for via weighted average (`[Prob(R|A&O) - Prob(R|not-A&O)]Prob(O) + ...`); intermediates and causes acting solely through A must *not* be controlled for. Notes Pearl's back-door/front-door criteria, RCTs' external-validity limits (Papineau, 1994), and instrumental variables (fn. 62).
  - **Partial faithfulness failures (8.8):** When both A and not-A can be decisive (`R <-> AX or not-A&Z or Y`), `Prob(R|A) - Prob(R|not-A) = [Prob(X) - Prob(XY)] - [Prob(Z) - Prob(ZY)]`, giving the *net difference* in probabilities of decisiveness — which is still exactly what expected-utility maximization needs!
  - **Multi-valued actions/results (8.9):** Generalizes to full **Causal Decision Theory (CDT)** expected utility maximization over `Prob(X_Q = j | A = k)` purged of confounders.

---

## Chapter 9: Indeterminism (pp. 164–183; PDF pp. 165–184)
- **Sections:** 9.1 RLIs and Indeterminism (p. 164), 9.2 Determinism and the Markov Condition (p. 166), 9.3 EPR Correlations (p. 167), 9.4 The Markov Condition without Determinism? (p. 168), 9.5 Pseudo-Determinism and the Markov Condition (p. 169), 9.6 Indeterministic Token Causation (p. 171), 9.7 Causal Inference Recovered (p. 174), 9.8 Indeterministic Rational Action (p. 175), 9.9 EPR Correlations Revisited (p. 177), 9.10 "C causes E" (p. 180), 9.11 The Russo-Williamson Thesis (p. 181).
- **Core argument:**
  - Relaxes internal determinism to accommodate chancy quantum mechanics (`Ch(Xi) <- F(X1, ..., Xi-1, eCh(Xi))`).
  - **Breakdown of Markov Theorem under indeterminism (9.2–9.3):** Without determinism, chancy outcomes have room to coordinate even after common ancestors are fixed — realized in EPR/Bell correlations (Einstein et al., 1935; Bell, 1964; Aspect et al., 1981).
  - **Pseudo-determinism (9.4–9.5):** Outside contrived EPR setups, chancy "collapses" occur independently once chances are fixed, so macroscopic probability distributions satisfy the Markov Condition just as in deterministic RLIs.
  - **Indeterministic token causation (9.6):** Counterfactuals with explicit chance consequents work via interventionist semantics; remains neutral on definite undetermined consequents (Hawthorne, 2005; Hájek, 2024; Edgington, 2024; Morgenbesser cases); endorses Fenton-Glynn's (2011) probability-increasing path analysis for indeterministic actual causation.
  - **Final hypothesis: HYPOTHESIS-EXPANDABLE-PSEUDO-DETERMINISTIC (p. 174):** *X causes Y iff X is an ancestor of Y in an expandable recursive structure of deterministic or pseudo-deterministic equations with probabilistically independent exogenous terms.*
  - **Indeterministic rational action (9.8):** `Prob(R|A) - Prob(R|not-A)` equals the weighted average of chances `k_i` weighted by net causal decisiveness for fixing `Ch(R) = k_i` — practically identical to the deterministic case.
  - **EPR & Quantum Causal Modelling (9.9):** Favors Everettianism (Wallace, 2012) aligned with Quantum Causal Markov Condition (Shrapnel, 2019; Wood & Spekkens, 2015) over superluminal GRW/Bohmian accounts.
  - **Everyday "C causes E" & Russo-Williamson Thesis (9.10–9.11):** Everyday "C causes E" requires *both* RLI-ancestry (mechanism) *and* positive average effect (explaining why "aspirins cause headaches" sounds wrong). Endorses an ontological reading of Russo & Williamson (2007, 2011; Illari, 2011) and notes Bayesian feedback from mechanism priors to statistical inference (citing Bem, 2011 — spelled "Bern" in text, p. 183 — on precognition and the replication crisis).

---

## Chapter 10: Causation and Rational Action (pp. 184–212; PDF pp. 185–213)
- **Sections:** 10.1 Agency Theories (p. 184), 10.2 "Predicting" the Results of Actions (p. 187), 10.3 Causal Decisions in Disguise (p. 188), 10.4 Interventions (p. 191), 10.5 Woodward's Theory of Causation (p. 194), 10.6 Evidential Agency Theories (p. 196), 10.7 The Free Will Defence (p. 199), 10.8 The Tickle Defence (p. 200), 10.9 Getting What You Want (p. 203), 10.10 The Asymmetry of Records (p. 205), 10.11 Loewer on Counterfactuals (p. 207).
- **Core argument:** Defends the metaphysical priority of causation over rational action against three species of agency theory:
  1. **Interventionist agency theories (10.2–10.5):** Rejects the idea that actions obey different probability distributions from observed events (actions are natural events, not magical intrusions). Distinguishes human actions from technical **interventions** (which decorrelate C from other causes of E without disrupting downstream equations). Argues Woodward's (2003) official interventionist theory collapses into a partial probabilistic theory vulnerable to faithfulness failures (citing Strevens, 2007, 2008).
  2. **Evidential agency theories (10.6–10.9):** Reviews EDT (Jeffrey, 1983) vs. CDT (Skyrms, 1980; Lewis, 1981). Rejects the **Free Will Defence** (Price, 1991, 1993; Meek & Glymour, 1994; Hitchcock, 1996): free rational actions (like rich parents choosing schools) are not randomized and are routinely correlated with other causes of desired results; pretending other-cause independence is merely a device to compute causal impact. Rejects the **Tickle Defence** (Skyrms, 1980; Eells, 1981 — spelled "Ells" in text; Fernandes, 2017): fails for self-ignorant and incontinent agents whose decisions are nudged by hidden confounders. Discusses Simpson's paradox and Newcomb's paradox (Gibbard & Harper, 1978): "Getting what you want isn't always proof that you have acted rationally" (p. 204).
  3. **Mentaculist agency theories (10.10–10.11):** Reviews Lewis's (1979) asymmetry of overdetermination and Elga's (2000) thermodynamic refutation; endorses Frisch (2023) and Stradis (2021, 2024) in deriving the probabilistic **asymmetry of records** from common-cause RLIs. Critiques **Barry Loewer's** (2007, 2020; Albert, 2003, 2014) account of counterfactuals (`Prob(E|not-C & M) = k` conditional on present macro-facts M): fails on **no-trace cases** where past events happen to leave no present macro-records, because Loewer works with fallible *symptoms* (records) rather than underlying RLIs.
- **Naturalist conclusion (p. 212):** We are causal beings evolved in a causally structured world; rational action cannot be defined without prior causal structure.

---

## Personal Postscript (pp. 213–216; PDF pp. 214–217)
- Traces Papineau's 50-year intellectual arc from teaching methodology at Reading University (1973, reading Blalock, 1964) and his 1978 paper "Salmon, Statistics, and Backwards Causation," through exchanges with Nancy Cartwright and Dan Hausman ("Causal Asymmetry," 1985), his 1990s detour into direct probabilistic reduction (1992, 2001a) and brief flirtation with manipulationism before "Evidentialism Reconsidered" (2001b), to his CUNY seminars (2017, 2020) uniting structural equations, Bayesian networks, counterfactual semantics, and statistical mechanics.

---

## References (pp. 217–228; PDF pp. 218–229) & Index (pp. 229–231; PDF pp. 230–232)
- Full scholarly bibliography of ~150+ works spanning philosophy of science, causal inference, statistical mechanics, quantum foundations, and decision theory, followed by a 3-page subject/author index.
