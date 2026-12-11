# Paper 2 literature review: synthesis

3 Dec 2026. Question and facets: REVIEW_PLAN.md. Per-source entries, quotes and search logs:
notes/A–D. Bibliography: references_raw.bib (39 records from doi.org). Audit: AUDIT.md.

**How to read the quotes below.** Quotes marked ✓ were checked by hand against the source text
this session (locators are to the copy checked). Unmarked quotes were read by a search agent and
are recorded in the notes, but I have not yet checked them myself; check them before any enters a
draft.

## 1. The verificationist view is held, and stated outright

The view Paper 1 reconstructs is not a strawman. Each argument has explicit proponents, and the
strongest statements come from careful work, not from hasty guidance.

**Argument I (truth gatekeeping)** is stated as a biconditional in the reliance literature.
Schoeffer et al. (2025, JAIR 82) write that the human "needs to adhere to AI recommendations if and
only if these recommendations are correct, and override them otherwise" ✓ (arXiv 2304.08804, p. 2),
and they quote the policy phrase "last line of defense against AI failures" ✓ (p. 1). Vasconcelos
et al. (2023) and Schemmer et al. (2023) define appropriate reliance the same way, and Schemmer's
metric scores each decision against a ground-truth label. Fok & Weld (2024, AI Magazine 45(3))
give the strongest version: "explanations are only useful to the extent that they allow a human
decision maker to verify the correctness of the AI's prediction" ✓ (arXiv, p. 1).

**Argument II (reasonableness auditing)** lives in alignment and scalable oversight, not in HCI.
Irving, Christiano & Amodei (2018) keep the human as final judge even for "Where should I go on
vacation?", under the rule "The winner is the agent who said the most useful true thing" ✓
(p. 3). Bowman et al. (2022) offer as a baseline "accepting only answers that the model gives
consistently on the basis of consistent and reasonable-sounding evidence" ✓ (p. 3). RLHF makes
the norm R operational as raters' preferences (Ouyang et al. 2022; Bai et al. 2022).

**Argument III (terminal ratification)** is policy text. Canada's Directive on Automated
Decision-Making, Appendix C, Levels III–IV: "The final decision must be made by a human … Humans
review the decisions or recommendations made by the system for accuracy and appropriateness" ✓
(page dated 2025-06-24). EU AI Act Art. 14(4)(d)–(e) (override, reverse, "stop" button), WP29's
gloss on GDPR Art. 22, and the HCI paradigm definition ("an AI model provides decision
recommendations and confidence, while the humans make the final decisions"; Wang, Lu & Yin 2022,
abstract) complete the set. Lai et al. (2021) show it is the working assumption of more than 100
empirical studies.

## 2. The common premise Paper 1 did not name: evaluation is easier than generation

All three arguments rest on one premise that the search turned up repeatedly and that Paper 1
never states. Leike et al. (2018) make it an explicit assumption: "evaluation of outcomes is easier
than producing the correct behavior" (Assumption 2, p. 3). Saunders et al. (2022) repeat it
("verifying a bug in code is easier than finding bugs"); Fok & Weld model verification on
NP-style certificate checking (§4.1); Zhu et al. (2026) build "verification-centred oversight" on a
"solve-verify asymmetry" (abstract only).

This is the strongest form of verificationism, and Paper 2 should attack it there. If evaluation
is cheaper than generation, the generate-then-check division of labour follows. Arguments I–III
are three applications of that one premise: to truth, to norms, and to authority.

**[Run 2, 4 Dec] What the premise rests on, and where it fails.** The machine-learning papers that
rely on the premise cite it rather than test it. Sun et al. (2024) build on "the observation that
evaluation is easier than generation" ✓ (§1) and cite Naor's "Evaluation may be easier than
generation" for it. Saunders et al. already concede the limit: "Evaluation is not always easier
than generation" ✓ (p. 19). Wentworth (2022, Alignment Forum, not peer-reviewed) gives the
complexity argument its sharpest form. The NP analogy holds only "among problems for which
verification is easy" ✓. For some tasks generation is trivial and "The verification problem is
uncomputable" ✓.

Two empirical results bear on Paper 2:

- **Zhu et al. (2026, preprint).** "Post-training and model scaling greatly improve accuracy but do
  not change or worsen verifiability. This degradation is concentrated on wrong answers" ✓ (§1).
  Their raters are mostly LLMs. The tested post-training is DPO.
- **Khan et al. (2024, ICML).** "judge accuracy decreases as consultants are more persuasive" ✓
  (§1). That holds for a single advocate; debate between two models raises judge accuracy.

**Do not cite Wen et al. (2025) on RLHF misleading humans on its own.** A 2026 ICLR blogpost
(Chandna, Fluri & Carroll) found preprocessing bugs; fixing them reverses the QuALITY result. Its
authors call their own evidence "only partial" (agent-recorded).

The steelman can concede a split. Evaluation is easier where a correct answer can be checked
(mathematics, code). Elsewhere the premise is asserted, not shown.

## 3. The proponents already limit their own claims

The steelman has to start from the bounded versions the proponents themselves give.

- **Argument I is limited to tasks with a demonstrable answer.** Fok & Weld separate intellective
  tasks from "judgmental tasks, where no demonstrable (i.e., verifiable) solution may exist" ✓
  (arXiv p. 9), and note that "most tasks fundamentally do not allow easy verification" ✓ (p. 1).
  Vasconcelos et al. exclude generative tasks; Kim et al. (2025) confine their claims to objective
  question answering. Chiou & Lee (2021) give up calibrated trust as the goal (abstract only), so
  Lee & See (2004) should be cited as the origin of "appropriate reliance", not as a proponent of
  case-by-case truth checking.
- **Argument II's norm R is local, not shared.** InstructGPT aligns to "the stated preferences of
  a specific group of people (mostly our labelers and researchers)"; Askell et al. (2021) say
  "those who deploy an AI will need to take responsibility for the way that alignment is defined" ✓
  (p. 5). The scalable-oversight authors also concede that direct judgment fails: "A human may be
  unable to judge whether an explained answer or exhibited behavior is correct" ✓ (Irving et al.,
  p. 2); "whether humans are sufficient judges is an empirical question" ✓ (p. 15). Their remedy
  moves the human from judging Y to judging arguments about Y: verificationism at one remove.
- **Argument III is defended mainly in policy, and philosophers reject the bare veto.** Art. 14
  also requires the overseer to understand, monitor and interpret the system. Santoni de Sio & van
  den Hoven (2018) hold that "simple human presence or 'being in the loop' is not a sufficient
  condition" (p. 4). Miller (2025) defends override only given time, information and prior
  institutional decisions. Kolt (2025) adopts the principal-agent frame but says oversight is "not,
  on their own, an adequate solution" (p. 34).

So the strongest opponent is narrower than Paper 1's version: check outputs where a correct answer
can be shown, judge arguments where it cannot, and make the veto meaningful by giving the overseer
competence and institutional support. Paper 2 should state that position and argue against it.

**[Run 2, 4 Dec] Stronger proponents outside alignment and policy.**

- **Argument I has a formal model.** Langer, Baum & Schlicker (2025, *Minds and Machines*) model
  oversight with signal detection theory: "effective human oversight equals effective error detection
  in combination with an effective intervention" ✓ (§2). They count unfairness as an error too. Per
  the agent's notes, they concede that unfairness lacks a clear signal standard.
- **Argument II has its strongest form in administrative law.** Oswald (2018), Cobbe (2019) and
  Henderson (2025) apply the rules on relevance, reasons and fettering of discretion, and *Vavilov*
  reasonableness review. Diab (2025, *Alberta Law Review*) argues that AI-generated decisions can
  pass reasonableness review (abstract, agent-recorded). Binns (2022) grounds the human role in
  individual justice. All but the Diab abstract are agent-recorded. Oswald's "fettering" quote and
  Henderson's pages are unchecked (sites blocked).
- **Argument III has an economic defence.** Athey, Bryan & Gans (2020) show that a human with the
  decision rights has more reason to learn, and that even "if α = 1 and there is goal congruence,
  the principal may not prefer a better E" ✓ (NBER w26673, post-proof remark). In plain terms, a
  more reliable AI can weaken the human's incentive to stay engaged. That cuts both ways for the
  veto.

The same literatures supply the limits (agent-recorded):

- Crootof, Kaminski & Price (2023) name the "MABA-MABA trap" of adding a human to patch a machine.
- de Véricourt & Gurkan (2026) model conditions under which a supervisor may never learn whether the
  machine is better.
- Lebovitz, Lifshitz-Assaf & Levina (2022) found that only one of three radiology departments
  engaged with AI outputs through "interrogation practices"; the other two dismissed them.

The bounded steelman (§3 above) gains three additions: formal signal detection for I, judicial
reasonableness review for II, and incentive design for III.

## 4. The critics attack performance, not the model of judgment

Green (2022), Laux (2023), Elish (2019), Sterz et al. (2024) and Chiodo et al. (2025) show that
people do not perform the gatekeeper role well, or that the role shifts blame. Their remedies
change the institution (Green: justification and public approval before adoption; Laux:
institutionalised distrust) or the AI's role (Sarkar 2024: AI as provocateur). Salloch & Eriksen
(2024) come closest to changing the structure: patients as co-reasoners who help interpret the
output, a three-party arrangement built on O'Neill and Kant.

None of these replaces the account of judgment that the gatekeeper role assumes. That is where
Paper 2 can contribute: it names the epistemic model (Y checked against T, R or a mental model),
traces it to the evaluation-is-easier premise, and sets up Paper 3's change of the basic unit from
proposition to mode of action. The functional critique (rubber-stamping) is established; Paper 2
must not claim it as new.

## 5. Gap check

Sources reached: Consensus, Crossref, web search, OpenCitations (3 Dec 2026). **Not reached:**
OpenAlex, Semantic Scholar search, arXiv search, PhilPapers, Scholar Gateway (rate limits or
access denied). The novelty statements below hold only for the sources reached; rerun before any
claim of novelty goes into a draft.

- **(a) Naming the model.** I found no work that names a "verificationist", "epistemic gatekeeper"
  or "epistemic customs officer" model of human judgment over AI outputs and critiques it as such.
  Closest: Sarkar 2024 (criticises the produce-then-check workflow without naming a model of
  judgment); Razeghi 2026 (hermeneutic "interpretive misplacement", yet endorses human
  verification).
- **(b) Royce.** I found no use of System Σ or Royce's theory of interpretation for human oversight
  of AI outputs. Must cite and distinguish: Graves 2017, 2021, 2022 (community of interpretation
  for AI moral development and alignment) and Anderson 2023 (Royce's logic of negation applied to
  AI sentience).
- **(c) Peirce.** Partly done already. Omar & AlAhmad (2026) state that human oversight "is an
  epistemological requirement because the meaning and validity of AI-generated outputs emerge only
  through interpretive practices conducted within communities of inquiry" ✓ (§ "Comparison with
  mainstream explainable AI approaches"). Their target is explainable AI; they keep a "verify
  claims" step ✓; they do not mention Royce ✓ (no match in the full text). Paper 2 must cite them
  and distinguish its argument.

**[Run 2, 4 Dec] Gap check rerun.** Sources reached in run 2: OpenAlex search and forward
citations (answered); Semantic Scholar (1 of 6 queries; the rest rate-limited); arXiv API (5 queries, nothing relevant);
Gemini's web-indexed searches. PhilPapers was not reached by API. Details are in SEARCH_LOG.md, Run 2.

- **(a) Naming the model: still open, with a possible near miss to read.** The nearest works are:
  - Goshu & Ridwan (2026, *LingLit Journal*), a short review contrasting conventional HITL, which
    puts "human oversight as verification of outputs and exception handling" ✓ (p. 195), with
    Goodlad's "humanities in the loop".
  - Lehle & Kaesmayr (2026, AHFE), whose abstract says "Conventional oversight is operationalised as
    post-hoc error detection" and moves oversight into design.
  - Torrecilla-Pinero (2026), who lets the system "inform, recommend, or flag; it may not decide" ✓
    (p. 16). That targets delegation, not checking.

  **Li & Ma (2026, *International Journal of Law, Crime and Justice* 86), "the 'Judge-as-Verifier'
  model in Chinese criminal justice", names a verifier model in its title. I could not reach the
  text (ScienceDirect blocked) and no abstract is indexed. Read it before any novelty claim.**

  **[Library pass, 4 Dec] Li & Ma read (ScienceDirect via Bentley; notes/H). Gap (a) holds.** They
  propose a "Judge-as-Verifier" design and do not name or critique verificationism. Their order
  reverses Paper 1's target. The judge decides first, and the AI's output is then checked against
  that decision: judges "will verify the outcomes of AI functions after they have independently made
  decisions" ✓ (§5.3). Use them as a near case. Paper 2 must also say which sense of "verifier" it
  attacks, since the word is already a design label in judicial AI.
- **(b) Royce: open, with one more work to cite.** Graves (2024, Routledge chapter) draws on "Josiah
  Royce's pragmatic philosophy of interpretive community" ✓ (abstract) for AI-affected
  sociotechnical communities. Add it to the Graves cluster and distinguish it (abstract only). I
  found nothing else applying Royce to AI in OpenAlex (3 queries) or in Gemini's search.
- **(c) Peirce: as before, plus a correction.** Ferrario (2026, *Minds and Machines*) does cite
  Peirce: "an orientation rooted in the pragmatist tradition" ✓ (§3.1). That contradicts Gemini.
  Ferrario still frames reliance as efficient monitoring, so the paper sits on the verificationist
  side. de Souza et al.'s PEEL sentence "verify any claim they intend to cite" ✓ is Claude's quoted
  verdict, not the authors' instruction.

## 6. Consequences for Paper 1

- **Possible source for the uncited figures.** Agent D logged Pyae (2026), "Verification Without
  Distrust: Reframing User-Side Oversight as Routine Epistemic Governance in Everyday Human–Chatbot
  Interaction" (Consensus record; abstract not opened). Paper 1, line 192 uses the phrase "routine
  epistemic governance" next to the uncited r = 0.01, 36.6% and 8.5%. It may be the source of
  those figures. Unverified: read it and check the numbers before citing.
- **Lee & See attribution.** Line 192 credits Lee & See (2004) with the assumption that "trust and
  verification sit at opposite ends of a single continuum". The notes suggest Lee & See is about
  calibrating trust across contexts. Read Lee & See before keeping that sentence.

**[Run 2, 4 Dec] Paper 1 figures traced.** Locators are to the copies listed in AUDIT.md Run 2.

| Line | Paper 1 says | Source found | Status |
|---|---|---|---|
| 192 | Lee & See assume "trust and verification sit at opposite ends of a single continuum" | Not in Lee & See: the manuscript never uses "continuum" ✓. The wording is Pyae's: "treats trust and verification as endpoints of a single continuum" ✓ (§I), which Pyae calls an "implicit assumption, carried into subsequent literature" ✓ (§II.A). | **Misattributed.** Credit the framing to Pyae, who attributes it to the post-Lee & See literature |
| 192 | r = 0.01 [−0.15, +0.17], p = 0.90; "routine epistemic governance"; 36.6%; 8.5% | Pyae 2026, arXiv 2607.24761: §IV.B, §V.A, §IV.E ✓ | **Traced**: one convenience survey, N = 153 frequent chatbot users |
| 194 | "Formal verifiability evaluations (v_bal)…"; scaling and RLHF make models "far more persuasive"; rephrasing and confidence don't help "human raters" | Zhu et al. 2026, arXiv 2604.04418 ✓ | **Partly supported.** The study tests DPO, not RLHF generally. It does not measure persuasiveness. Its raters are mainly LLMs. It also reports two methods of its own that improve verifiability (agent-recorded). |
| 196 | "participants in related ChatGPT evaluations retained roughly 90% of the model's generated output" | Nearest: Dell'Acqua et al. 2023 (WP 24-013), App. C: "The mode of average retainment is approximately 0.87" ✓. That is the mode of a similarity index on the creative task, in the same BCG study. | **Not found as stated** |
| 198 | "Quantitative studies … reveal a … satisfaction–control gap (d = 0.72)" | Pyae 2026 §IV.D: "Cohen's d = 0.72" ✓ | **Traced, overstated.** It is one study, not "studies". The causal clause ("because their interventions carry no persistent structural consequence") is Pyae's interpretation (agent-recorded). |
| 134 | Sheffer "proved that an asymmetric serial order relation cannot be defined solely in terms of a symmetric relation" | Scanlan abstract: Sheffer "disproves the claim of his teacher … that he had shown how to define" it ✓. SEP: Sheffer "challenged this conclusion" ✓ (note 13). | **Overstated relative to these sources.** Disproving Royce's claim to have shown it is weaker than proving impossibility. Check Scanlan's full text (Project MUSE) and Sheffer 1908. |
| 132 | Royce quote cited "p. 379" | The SEP gives the same quote as (1905, 387) ✓ | **Page conflict.** Check Royce 1905 itself |

**[Library pass, 4 Dec] Rows 134 and 132 resolved; two new items** (notes/H; CHANGES_v2 F6–F9).

| Line | Result |
|---|---|
| 134 | Scanlan's full text: Sheffer "shows more generally that an unsymmetric order relation cannot be defined in the system of the 1905 paper based on the O-relation" ✓ (p. 178). "Proved … cannot" stands once it is scoped to the 1905 Σ-system. The asymmetry arises "only … when an element is 'chosen' as the origin" ✓ (p. 181), which is direct support for Paper 1's agential reading. |
| 132 | The quote is on *Trans. AMS* p. 361 ✓. The SEP's 387 is the 1951 reprint's page, and 379 is the reprint's first page. The ellipsis drops Royce's point that F-relations are "the only natural means of expressing the geometrical ordinal relations" ✓. |
| 79 | "*par excellence* … 'yes' and 'no'" is not on p. 359 of Royce 1905. Its source is not located. |
| bib | Paper 1's Scanlan entry (vol. 47, pp. 202–212, 2011) is wrong; the record is 46(2), 2010, from p. 178. |

Pyae and Zhu are both 2026 arXiv preprints, not peer-reviewed. That matters for how much weight
lines 192–198 can carry.

## 7. Open items

- Rerun the Royce, "verificationist" and gatekeeper queries on OpenAlex, Semantic Scholar, arXiv
  and PhilPapers.
- Read in full: Crootof, Kaminski & Price, "Humans in the Loop" (not accessible); Zhu et al. 2026;
  Chiodo et al. 2025; Langer et al. 2024; Pyae 2026; de Souza et al. 2026 (PEEL);
  Torrecilla-Pinero 2026; Ferrario et al. 2026.
- Check the AI Act and GDPR quotations against EUR-Lex. Check the AI Act application dates the
  copy site gives (2027/2028); these suggest an amendment that has not been verified.
- Check Sarkar 2024 quotes against the published CACM pages (the agent read the extended version).
- Hand-check every unmarked quote above before it enters a draft.

**[Run 2, 4 Dec] Open items now.** These replace or add to the list above.

- **Done in run 2:**
  - OpenAlex reruns and forward citations;
  - AI Act Art. 14 checked (unchanged), with the application dates as amended by Reg. 2026/1744
    (2 Dec 2027 / 2 Aug 2028);
  - WP251 p. 21 checked;
  - Crootof et al. located (Vanderbilt Law Review 76(2)), but read only in part;
  - Pyae, Zhu and Ferrario read.
- **Still owed, from the database searches:** the Semantic Scholar reruns (rate-limited on
  4 Dec) and PhilPapers. The arXiv reruns are done and found nothing new.
- **Needs Roger's library access** (publisher sites blocked automated fetches):
  - Li & Ma 2026 ("Judge-as-Verifier"), which decides gap (a);
  - Scanlan 2010 full text (Project MUSE) and Sheffer 1908, which decide Paper 1 line 134;
  - Royce 1905 p. 379 vs 387;
  - Crootof et al.'s full roles section and last page;
  - Oswald's "fettering" passage;
  - Henderson's pages.
- **Read in full before drafting:** Lehle & Kaesmayr 2026; Baum et al. 2026 (anticipatory
  oversight); Graves 2024; Diab 2025; Langer et al. 2025 (the passage conceding unfairness);
  Athey et al. (AEA version).
- **Still to hand-check:** every unmarked quote in this file and in notes/E–G.

**[Library pass, 4 Dec]** Done through Bentley or open repositories: Li & Ma; Scanlan's full text;
Royce 1905 for line 132; Oswald's "fettering" passage (§5(a)); Crootof et al.'s pages (429–510) and
the nine roles (Part IV, pp. 473–487, table of contents only); Henderson's pages (415–473) and the
"cursory approval" quote (p. 418). Still owed:
- Sheffer 1908 (Harvard thesis), including its title;
- the source of Paper 1's line 79 quote;
- the Crootof role sections themselves;
- the AEA version of Athey et al.;
- Semantic Scholar and PhilPapers reruns.
