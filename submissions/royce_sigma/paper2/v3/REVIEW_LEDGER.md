# Review ledger: every finding and suggestion in the three outside reviews (4 Dec 2026)

Written by hand.

**The reviews:**
- **R1:** the first, short review (pasted 4 Dec, before v2).
- **DR:** the long "Deep Review", pasted twice; the longer text is used here.
- **GK:** Grok's review, pasted with the v2 request.

GK's text is nearly the same as R1's. Both read v1, which had its `\unchecked` tags.

**Types:**
- **F:** a fact claim about a source.
- **L:** logic or formal.
- **S:** structure.
- **Lit:** literature to add.
- **P:** prose or craft.
- **D:** a decision that is Roger's.

**Status after v2:**
- **fixed:** v2 acts on it, verified.
- **refuted:** the source contradicts the review.
- **unverified:** not yet checked.
- **open:** a structural or literature item still to evaluate.
- **Roger:** his to decide.

## Fact claims about sources

| ID | From | Claim | Status after v2 | Where checked / to check |
|---|---|---|---|---|
| F1 | DR | Zhu: 0.717→0.602 is the FP cell, not v_bal | fixed | Zhu §7.1, App. A Table 3 |
| F2 | DR | Zhu ran a human-subject study with high human–LLM agreement | fixed | Zhu p. 2 |
| F3 | DR | Bowman's sentence continues "though this technique is not guaranteed…"; it is a naive baseline | fixed | arXiv 2211.03540 |
| F4 | DR | Athey et al.: the human searches independently, the AI is a backstop; Replacement AI holds authority | fixed | NBER pp. 4, 5, 7–8 |
| F5 | DR | Royce quote is on p. 387, not p. 361 | refuted | Royce *Trans.* scan, p. 361 (notes/H) |
| F6 | DR | "last line of defense" is Schoeffer quoting Passi & Vorvoreanu 2022 | fixed | JAIR PDF p. 1 |
| F7 | DR | Fok & Weld reject outcome-graded reliance | fixed | arXiv Fig. 6 |
| F8 | DR | Pyae "8.5%" not found | refuted | Pyae §IV.E p. 4 (AUDIT) |
| F9 | DR | Naor 1996 is a 10-page STOC paper on learning distributions (Kearns et al. 1994) | venue fixed; content unverified | Cluster B |
| F10 | DR | Dell'Acqua 0.87 is across inside-frontier tasks; outside the frontier, −19 pp; 84.4 / 70.5 / 60.0 | 0.87 refuted (one experiment); −19 pp unverified | Cluster A |
| F11 | DR | Langer is vol. 35 art. 1 (2025) | partly: Crossref has online 2024, vol. 35, art. 1, no print date | Crossref |
| F12 | DR | Scanlan: Spring 2010 issue, 2011 DOI | consistent with notes/H | — |
| F13 | DR | Table 2 omits P2.2 | fixed | — |
| F14 | DR | Pronoun slip between de Véricourt and Lebovitz | fixed | — |
| F15 | DR | Binns is R&G 16(1) 2022 | fixed in v2 bib | Crossref |
| F16 | DR | Santoni key "di" not "de" | key only, nothing printed | — |
| F17 | DR | Henderson treats written reasons as the object of review, and rejects post-hoc XAI as equivalent to a black box | unverified | Cluster A (actual PDF) |
| F18 | DR | Khan: 81% of judges relied on quotes | fixed | App. B.7 p. 30 |
| F19 | DR | Khan App. C: capability-asymmetric debate failed vs. 0-shot; symmetric self-improvement failed on 9 of 10 | unverified | Cluster B |
| F20 | DR | Kenton et al. 2024: nine tasks, "weakly positive indication" | unverified | Cluster B |
| F21 | DR | Chandna: RM lacked the story; 482-token truncation; 88.6% / 86.4% unanswerable; APPS 35% truncated, 384-token cap; restoring context removes hacking, 49%→72% | unverified | Cluster A |
| F22 | DR | Vaccaro et al. 2024 figures (g = −0.23 etc.) | unverified | Cluster C |
| F23 | DR | Kirchner et al. 2024: legibility tax; follow-up 80%→60% | unverified | Cluster B |
| F24 | DR | Bainbridge 1983: skill erosion, vigilance | unverified | Cluster C |
| F25 | DR | EU AI Act Art. 14(4)(d): decide "not to use" the system | unverified | Cluster D |
| F26 | DR | SCHUFA C-634/21: the score itself is an Art. 22(1) decision when third parties draw strongly on it | unverified | Cluster D |
| F27 | DR | Sterz et al. 2024: four necessary and sufficient conditions | unverified | Cluster D |
| F28 | DR | Salloch & Eriksen reject the "one-way conveyor belt" (O'Neill "fellow workers") | conveyor belt fixed; O'Neill unverified | full text |
| F29 | DR | de Véricourt: oscillating beliefs under low priors; false convergence under high priors | unverified (abstract only) | Cluster A |
| F30 | DR | Lebovitz: "unengaged augmentation" in the other two departments | unverified | Cluster A |
| F31 | DR | Schemmer: two-stage paradigm, AoR = RAIR + RSR | unverified | local copy |
| F32 | DR | Leike: chip-design illustration of evaluation-easier | unverified | local copy |
| F33 | DR | Wentworth: certifying the absence of flaws is harder than generation | unverified | forum post |
| F34 | DR | Ouyang: ~40 contractors, 72.6% inter-labeler agreement | unverified | local copy |
| F35 | DR | Vasconcelos formally test a cost–benefit model of Premise E | fixed in v2 (p. 129:3) | — |
| F36 | DR | Goldman distinguishes veritism from verificationism, rejects universal checking of testimony | unverified | Cluster E |
| F37 | DR | Dell'Acqua dates: 2023 WP and 2026 journal | consistent with notes/G | — |

## Logic and formal

| ID | From | Claim | Status |
|---|---|---|---|
| L1 | DR | P1.2* as an expected-value "theorem" is false under imperfect detection; the exact SDT inequalities | fixed in v2 with my own counterexample; the review's inequalities and "four of five regimes" are unverified (Step 3) |
| L2 | DR | P1.2 symbolization drops the deontic modality | fixed (operator **O**) |
| L3 | DR | I*'s "adequate sensitivity" is circular unless tied to the threshold | partly fixed; to tie to Appendix B |
| L4 | DR | Base-rate trap: as p falls and s falls, p·s shrinks while the false-alarm penalty grows | open (Step 3) |
| L5 | DR, R1, GK | "Check the verifier" in Prop. 1(1) is a regress; checking the checker is outside 𝒟 | fixed |
| L6 | DR | Premise E is a static cost; skill atrophy makes c_ver endogenous | open (needs Bainbridge, F24) |
| L7 | DR | §4.2 stops at NP; debate deliberately moves to IP (= PSPACE) | open (Cluster B) |
| L8 | DR | Wentworth: soundness asymmetry; missing flaws tolerable vs. certifying absence | open (F33) |

## Structure

| ID | From | Claim | Status |
|---|---|---|---|
| S1 | DR, R1, GK | "Premise E is the common root of all three" is unfulfilled; qualify it | fixed (§4.1) |
| S2 | DR, R1, GK | II*'s legal clause and III* exit verificationism; split §8 | fixed (Props. 1 and 2) |
| S3 | R1, GK | Own III*'s abandonment of the ratifier | fixed (A) |
| S4 | DR, R1, GK | §9 underdeveloped; gloss Σ; link to modes of action | partly fixed; to strengthen with Cluster E |
| S5 | DR | §8 relies on Paper 1 shorthand; gloss the objections | fixed |
| S6 | DR | Debate evidence: P2.3a works only with certificates | fixed with Khan; to extend with Kenton etc. |
| S7 | DR | Athey reframed as a defence of independent search | fixed |
| S8 | DR | Promote Vasconcelos to §4 | fixed |
| S9 | DR | Link de Véricourt's verification bias to §5 (calibration) | open (F29) |
| S10 | DR | Use Chandna as positive evidence that losing the certificate (source text) produces sophistry | open (F21) |
| S11 | DR | Use Henderson's XAI point in §6 | open (F17) |

## Literature

| ID | From | Suggested | Status |
|---|---|---|---|
| Lit1 | DR | Social epistemology: Goldman, Freiman, Alvarado, Simion & Kelp, Koskinen | open (Cluster E) |
| Lit2 | DR | Pragmatist inquiry: Dewey 1938, Schön 1983 (Dorst, Cross, Maher) | open (Cluster E) |
| Lit3 | DR | Human factors: Bainbridge, Suchman, Horvitz, Wagner, Buçinca, Vaccaro, Collins | open (Cluster C) |
| Lit4 | DR | Scalable oversight: Christiano et al., Burns et al., Brown-Cohen et al., Kirchner et al., Kenton et al. | open (Cluster B) |
| Lit5 | DR | Law and formal oversight: Sterz et al., Art. 14(4)(d), SCHUFA | open (Cluster D) |
| Lit6 | DR, R1 | PhilPapers search not done; the novelty claim is at risk | open (Cluster F) |
| Lit7 | DR | Royce vs. Dewey/Schön: what the formal point adds | open; Roger's stance needed |

## Prose and craft

| ID | From | Claim | Status |
|---|---|---|---|
| P1 | DR, R1, GK | Machine cadence, triadic framing, smooth transitions | Roger (cannot be fixed by Claude) |
| P2 | DR | Title metaphor absent; "border" may suggest migration AI | partly (named in §1); the title is Roger's |
| P3 | DR | Fold the uncontroversial premises into the narrative | open |

## Roger's decisions

| ID | From | Item | Status |
|---|---|---|---|
| D1 | all | Concession rationale (DR suggests "a feature of Σ": the yes/no check is the limit where the origin is fixed) | Roger |
| D2 | all | Method section to an appendix | applied in v2 per the reviews; reversible |
| D3 | all | 𝒟 boundary case (DR suggests client-software defect absence, or citation-stance fidelity) | Roger |
| D4 | all | Legal clause as a rival | applied in v2; reversible |
| D5 | all | Paper 1 corrections out of the body | applied in v2 (footnote); reversible |
| D6 | all | Last sentence (DR suggests "who draws the map") | Roger |
| D7 | DR | Keep or change the title | Roger |
