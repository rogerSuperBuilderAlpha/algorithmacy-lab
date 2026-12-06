# Facet C: Argument III (principal-agent delegation / terminal ratification)

Run date: 3 Dec 2026. Every entry below comes from a database record retrieved in this session (Consensus, Crossref, Semantic Scholar) or from a document read in this session. Nothing is drawn from model memory. Quotations are verbatim from text extracted this session, and each carries a locator.

Access labels:
- **READ IN FULL**: the full text was downloaded and searched this session.
- **ABSTRACT ONLY**: only the database abstract was read. Where an entry says "+ Consensus excerpt", I also read Consensus's full-text snippets, but not the whole paper.
- **NOT ACCESSIBLE**: the text could not be reached.

## Search log

**Source problems on 3 Dec 2026:**
- OpenAlex refused every request: the shared IP's daily budget was exhausted (HTTP error "Insufficient budget"). No OpenAlex counts are available.
- Scholar Gateway returned ACCESS_DENIED for all three queries.
- The arXiv API returned HTTP 429 for every query.
- Semantic Scholar search returned 429 for 5 of 6 queries even after retries. Its citation and reference endpoints did work, and were used for snowballing.
- So in practice each query ran in **Consensus + Crossref**, plus Semantic Scholar where it answered.
- Consensus reports how many records it returned (top-N), not a total hit count.
- Crossref's totals count loose matches across everything, so they are inflated.

| # | Source | Query (exact) | Results | Date |
|---|---|---|---|---|
| 1a | Crossref (query.bibliographic) | `AI Act Article 14 human oversight` | 7,740,739 total (loose match); top 12 screened | 3 Dec 2026 |
| 1b | Consensus | `EU AI Act Article 14 human oversight of high-risk AI systems` | 20 returned | 3 Dec 2026 |
| 1c | Semantic Scholar | `AI Act Article 14 human oversight` | HTTP 429 (no result) | 3 Dec 2026 |
| 1d | Scholar Gateway | `What does Article 14 of the EU Artificial Intelligence Act require for human oversight of high-risk AI systems, including the ability to override or reverse the output?` | ACCESS_DENIED | 3 Dec 2026 |
| 2a | Crossref | `meaningful human control autonomous systems` | 10,117,226 total; top 10 screened (first attempt errored; rerun) | 3 Dec 2026 |
| 2b | Consensus | `meaningful human control over autonomous systems philosophical account` | 20 returned | 3 Dec 2026 |
| 2c | Semantic Scholar | `meaningful human control autonomous systems` | HTTP 429 | 3 Dec 2026 |
| 3a | Crossref | `human-AI decision making AI recommendation accept reject` | 5,179,903 total; top 12 (mostly noise) | 3 Dec 2026 |
| 3b | Consensus | `human-AI decision making AI recommendation human accepts or rejects survey` | 20 returned | 3 Dec 2026 |
| 3c | Semantic Scholar | `AI-assisted decision making human final decision recommendation` | 8,347 total; top 12 screened | 3 Dec 2026 |
| 3d | Scholar Gateway | `In AI-assisted decision making, the AI provides a recommendation and the human makes the final decision to accept or reject it; how should humans retain final decision authority and accountability?` | ACCESS_DENIED | 3 Dec 2026 |
| 4a | Crossref | `GDPR Article 22 meaningful human involvement automated decision` | 7,444,452 total; top 12 | 3 Dec 2026 |
| 4b | Consensus | `GDPR Article 22 meaningful human involvement automated decision-making human intervention` | 20 returned | 3 Dec 2026 |
| 4c | Semantic Scholar | `GDPR Article 22 meaningful human involvement` | HTTP 429 | 3 Dec 2026 |
| 5a | Crossref | `governing AI agents principal agent` | 1,325,671 total; top 12 | 3 Dec 2026 |
| 5b | Consensus | `governing AI agents principal-agent problems delegation legal` | 20 returned | 3 Dec 2026 |
| 5c | Semantic Scholar | `governing AI agents principal-agent` | HTTP 429 | 3 Dec 2026 |
| 6a | Crossref | `human approval LLM agent actions human-in-the-loop` | 3,702,031 total; top 12 | 3 Dec 2026 |
| 6b | Consensus | `human approval of LLM agent actions human-in-the-loop confirmation before executing tool calls` | 20 returned | 3 Dec 2026 |
| 6c | Semantic Scholar | `human approval LLM agent actions` | HTTP 429 | 3 Dec 2026 |
| 7a | Crossref | `human oversight algorithmic decision final decision authority accountability` | 4,285,034 total; top 12 | 3 Dec 2026 |
| 7b | Consensus | `human-on-the-loop supervisory control autonomous weapons human veto over machine-selected targets` | 10 returned | 3 Dec 2026 |
| 7c | Scholar Gateway | `Human-in-the-loop versus human-on-the-loop control of lethal autonomous weapon systems: human operator approves or vetoes targets selected by the machine` | ACCESS_DENIED | 3 Dec 2026 |
| 8 | Consensus | `model for types and levels of human interaction with automation: computer suggests one alternative, executes if the human approves` | 10 returned | 3 Dec 2026 |
| 9 | Consensus | `humans in the loop legal roles of human oversight of automated systems Crootof Kaminski Price` | 10 returned | 3 Dec 2026 |
| 10 | Consensus | `practices for governing agentic AI systems requiring human approval before consequential actions` | 10 returned | 3 Dec 2026 |
| 11 | Crossref | `Governing AI Agents Kolt`; `Humans in the Loop Crootof Kaminski Price`; `Navigating the Jagged Technological Frontier Dell'Acqua` | record lookups (5, 5, 3 rows) | 3 Dec 2026 |
| 12 | arXiv API | 7 abstract-field queries (e.g., `abs:"meaningful human control"`, `abs:"human approval" AND abs:"agent"`) | all HTTP 429 | 3 Dec 2026 |

**Primary texts fetched:**
- EU AI Act, Art. 14 and Recital 73. EUR-Lex returned HTTP 202 with an empty body (a bot challenge), both to curl and to WebFetch. The text was therefore read from artificialintelligenceact.eu, which states it reproduces the text "exactly as published in the Official Journal".
- GDPR Art. 22, read from gdpr-info.eu.
- Article 29 Working Party, WP251rev.01, read as a PDF from ec.europa.eu.
- Government of Canada, Directive on Automated Decision-Making, read from tbs-sct.canada.ca.

## Entries

Entries run from the most explicit proponents to the critics and "richer than veto" accounts.

### 1. Regulation (EU) 2024/1689 (Artificial Intelligence Act), Art. 14 "Human oversight" and Recital 73

- **Source:** Official Journal L, 2024/1689. ELI: https://eur-lex.europa.eu/eli/reg/2024/1689/oj. EUR-Lex was blocked, so the text was read at https://artificialintelligenceact.eu/article/14/ and /recital/73/.
- **Access:** READ IN FULL (Art. 14(1)–(5) and Recital 73), from a reproduction site, not EUR-Lex.
  - Before any quotation goes into the paper, re-check it against EUR-Lex.
  - The reproduction site gives application dates of "2 December 2027 (high-risk under Annex III) / 2 August 2028 (high-risk under Annex I)". These are later than the 2024 OJ dates and presumably reflect a later amendment. **UNVERIFIED** against an official source.
- **Premises supported:** 3.2 and 3.3, and C3 in part. This is the regulatory model of the human as the party able to "disregard, override or reverse" an output that someone else produced.
- **Quotes:**
  - Art. 14(4)(d): natural persons to whom oversight is assigned are to be enabled "to decide, in any particular situation, not to use the high-risk AI system or to otherwise disregard, override or reverse the output of the high-risk AI system".
  - Art. 14(4)(e): "to intervene in the operation of the high-risk AI system or interrupt the system through a 'stop' button or a similar procedure that allows the system to come to a halt in a safe state."
  - Art. 14(4)(a)–(b): enabled "to properly understand the relevant capacities and limitations of the high-risk AI system and be able to duly monitor its operation", and "to remain aware of the possible tendency of automatically relying or over-relying on the output ... (automation bias), in particular for high-risk AI systems used to provide information or recommendations for decisions to be taken by natural persons".
  - Recital 73 adds that overseers need "the necessary competence, training and authority".
- **Strength:** explicit about the veto and override powers (P3.2/3.3).
- **Nuance:** the provision is richer than a bare veto, in three ways.
  - It requires understanding, monitoring, interpretation (14(4)(c)) and awareness of automation bias, so the overseer is meant to be epistemically equipped, not only empowered.
  - 14(4)(b) assumes exactly the Argument III configuration: AI recommends, a human decides. It treats over-reliance as a risk inside that configuration rather than questioning the configuration.
  - Art. 14(5) requires two-person verification for remote biometric identification, which is a ratification requirement doubled.

### 2. Government of Canada, Treasury Board, Directive on Automated Decision-Making, Appendix C, "Ensuring human involvement (section 6.3.13)"

- **Source:** https://www.tbs-sct.canada.ca/pol/doc-eng.aspx?id=32592. The page shows "Date modified: 2025-06-24".
- **Access:** READ IN FULL (the Appendix C row and §6.3.13–6.3.14).
- **Premises supported:** C3, P3.2 and P3.3. This is the most explicit policy statement of terminal ratification found.
- **Quote:** Appendix C, "Ensuring human involvement", Level III (Level IV: "Same as level III"): "The final decision must be made by a human. Decisions cannot be made without having clearly defined human involvement during the decision-making process. Humans review the decisions or recommendations made by the system for accuracy and appropriateness."
- **Strength:** explicit. The system produces the "decisions or recommendations", and a human reviews them and makes the final decision.
- **Nuance:**
  - Levels I–II allow decisions "without direct human involvement", so terminal ratification is tied to impact level rather than being universal.
  - Green (2022, p. 5) quotes an earlier (2021) version: "the final decision must be made by a human". The current wording is close but not identical. Cite the version and date.

### 3. Article 29 Data Protection Working Party, *Guidelines on Automated individual decision-making and Profiling for the purposes of Regulation 2016/679*, WP251rev.01

- **Dates:** adopted 3 Oct 2017; last revised 6 Feb 2018.
- **URL:** https://ec.europa.eu/newsroom/article29/redirection/document/49826
- **Access:** READ IN FULL (PDF, 37 pp.).
- **Premises supported:** 3.3, the "meaningful" version of the veto. This is the canonical gloss on GDPR Art. 22 human involvement.
- **Quotes:**
  - p. 21, Ch. IV.A "'Decision based solely on automated processing'": "To qualify as human involvement, the controller must ensure that any oversight of the decision is meaningful, rather than just a token gesture. It should be carried out by someone who has the authority and competence to change the decision. As part of the analysis, they should consider all the relevant data."
  - Same page: "The controller cannot avoid the Article 22 provisions by fabricating human involvement."
  - The loan example in Ch. II contrasts the following case with the solely automated one: "a human decides whether to agree the loan based on a profile produced by purely automated means".
- **Strength:** explicit that authority to change the decision, plus competence, makes the human's involvement count. The machine-generated profile with human sign-off is presented as the paradigm of a decision that is *not* solely automated.
- **Nuance:** "consider all the relevant data" asks for more than ratifying a pre-packaged output.

### 4. Regulation (EU) 2016/679 (GDPR), Art. 22

- **Source:** text read at https://gdpr-info.eu/art-22-gdpr/, a reproduction. Re-check against EUR-Lex before citing.
- **Access:** READ IN FULL (article text).
- **Premises supported:** 3.2 and 3.3, in the weak form of a right to human intervention after the fact.
- **Quotes:**
  - Art. 22(1): "The data subject shall have the right not to be subject to a decision based solely on automated processing, including profiling, which produces legal effects concerning him or her or similarly significantly affects him or her."
  - Art. 22(3): "at least the right to obtain human intervention on the part of the controller, to express his or her point of view and to contest the decision."
- **Strength:** implicit. A human anywhere in the decision takes it outside "solely automated". Green (2022, p. 7) argues this creates the "rubber stamp" incentive.

### 5. Green, B. (2022). The flaws of policies requiring human oversight of government algorithms. *Computer Law & Security Review* 45, 105681.

- **DOI:** 10.1016/j.clsr.2022.105681. Published version read via arXiv:2109.05067.
- **Access:** READ IN FULL.
- **Role:** a seed text and a critic. It is also the best *catalogue of proponents*: it codes 41 policy documents into three approaches.
- **Premises supported:** documents P3.2/P3.3/C3 as the policy consensus.
- **Quotes:**
  - p. 2: "Human oversight policies enable governments to use algorithms—but only if a human has some form of oversight or control over the final decision. In other words, algorithms may assist human decision-makers but may not make final judgments on their own."
  - p. 5: policies "present human discretion as a safety valve that limits the influence of algorithms ... by granting decision-makers the discretion to override algorithmic judgments".
  - p. 6: quotes Northpointe (2015), the COMPAS vendor: "staff should be encouraged to use their professional judgment and override the computed risk as appropriate".
- **Note:**
  - This is the best one-stop source for primary proponents: Canada's Directive, Northpointe, Arnold Ventures, the Wisconsin Supreme Court in *Loomis*, the UK ICO and WP29. Cite those through Green or fetch each one.
  - Green's own position (p. 7) is that "Even when human oversight moves beyond 'rubber stamp' approaches ... human oversight is unlikely to provide protections".

### 6. Lai, V., Chen, C., Liao, Q. V., Smith-Renner, A., & Tan, C. (2021). Towards a Science of Human-AI Decision Making: A Survey of Empirical Studies. arXiv:2112.11471.

- **Later version:** FAccT 2023, "...An Overview of Design Space in Empirical Human-Subject Studies", DOI 10.1145/3593013.3594087 (Consensus record).
- **Access:** READ IN FULL (arXiv v1, 37 pp.). The FAccT version was not read; the ACM PDF returned 403.
- **Premises supported:** P3.2 and C3 as the *working assumption of a research field* (over 100 empirical papers).
- **Quote:** p. 1, §1: AI systems "are often introduced to augment or assist human decision makers—by providing a prediction or recommendation for a decision task, which humans can choose to follow or ignore and make their own decision."
- **Strength:** an implicit but foundational working assumption. The survey's own Fig. 2 (p. 13) lists "level of user agency" and workflow interventions (for example, the user decides before seeing the AI) as design variables, so the field already contains alternatives to the single-recommendation format.

### 7. Wang, X., Lu, Z., & Yin, M. (2022). Will You Accept the AI Recommendation? Predicting Human Behavior in AI-Assisted Decision Making. *Proc. ACM Web Conference 2022*.

- **DOI:** 10.1145/3485447.3512240
- **Access:** ABSTRACT ONLY (Consensus and Semantic Scholar records). The ACM PDF was not fetched.
- **Premises supported:** C3, the explicit definition of the paradigm.
- **Quote:** abstract: "AI-assisted decision making—in which an AI model provides decision recommendations and confidence, while the humans make the final decisions—has emerged as a new paradigm of human-AI collaboration."
- **Strength:** explicit as a definition of the paradigm. The study is descriptive (which recommendations people adopt), not normative.

### 8. Parasuraman, R., Sheridan, T. B., & Wickens, C. D. (2000). A model for types and levels of human interaction with automation. *IEEE Trans. SMC, Part A* 30(3).

- **DOI:** 10.1109/3468.844354
- **Access:** ABSTRACT ONLY (Consensus). The paper is behind a paywall.
- **Premises supported:** P3.1, the classic decomposition of a task into separable functions.
- **Quote:** abstract: "automation can be applied to four broad classes of functions: 1) information acquisition; 2) information analysis; 3) decision and action selection; and 4) action implementation. Within each of these types, automation can be applied across a continuum of levels".
- **Strength:** partial. It supplies the decomposition P3.1 needs, plus a level where the machine proposes and the human approves.
  - I did **not** read the levels table itself. Wickens et al. (2010, abstract, Consensus) paraphrases the levels as "executing a choice unless vetoed, versus offering the human several choices".
  - The abstract also says automation "does not merely supplant but changes human activity", which counts against P3.2's clean substitution.

### 9. Amoroso, D., & Tamburrini, G. (2020). Autonomous Weapons Systems and Meaningful Human Control: Ethical and Legal Issues. *Current Robotics Reports*.

- **DOI:** 10.1007/s43154-020-00024-3
- **Access:** ABSTRACT ONLY + Consensus excerpt (uncorrected-proof text).
- **Premises supported:** a typology of approve and veto roles, presented together with a critique of the veto-only role.
- **Quotes:** from the Consensus excerpt, the section reproducing Sharkey's levels:
  - "L3. A program selects targets, and a human must approve before the attack."
  - "L4. A program selects and engages targets but is supervised by a human who retains the power to override its choices and abort the attack."
  - Same excerpt: "the automation bias ... is demonstrably exacerbated by a distribution of control privileges that entrusts humans solely with the power of overriding decisions autonomously taken by the machines".
- **Note:**
  - L3 is terminal ratification in its purest form, and the authors reject it as sufficient by default.
  - The companion paper, Amoroso & Tamburrini (2021), *Ethics & International Affairs*, DOI 10.1017/s0892679421000241 (ABSTRACT ONLY + excerpt), quotes US DoD Directive 3000.09: human-supervised AWS are designed "to provide human operators with the ability to intervene and terminate engagements". That directive is the proponent text. **Not read directly.**

### 10. Miller, S. (2025). Lethal autonomous weapon systems (LAWS): meaningful human Control, collective moral responsibility and institutional design. *Ethics and Information Technology*.

- **DOI:** 10.1007/s10676-025-09874-x
- **Access:** ABSTRACT ONLY + Consensus excerpt.
- **Premises supported:** C3, a steelman for the military domain. It defends human-on-the-loop override as morally acceptable.
- **Quotes:**
  - Abstract: "whereas human out-of-the loop weapons should be prohibited, nevertheless, under certain restrictive conditions some human on-the-loop LAWSs (as well as human in-the-loop LAWSs) may be morally acceptable."
  - Excerpt: "the human analyst, the commander and the human operator have sufficient time and sufficient information to make their respective morally informed, reasonably reliable judgements whether or not to override LAWS' target selection".
- **Strength:** explicit, but conditional on time, information and prior collective decisions. This is the strongest version: the veto is legitimate *because of* upstream institutional responsibility, not by itself.

### 11. Kolt, N. (2025). Governing AI Agents. *Notre Dame Law Review* 101 (forthcoming).

- **Identifiers:** arXiv:2501.07913 (manuscript dated 11 Feb 2025). SSRN DOI 10.2139/ssrn.4772956.
- **Access:** READ IN FULL (arXiv, 48 pp.).
- **Premises supported:** the principal-agent framing behind P3.1/P3.2, delegation of a principal's goal to an agent. Kolt rejects P3.3 as sufficient.
- **Quotes:**
  - p. 19: "For economists, the alignment problem is a form of principal-agent problem, i.e., a scenario that produces 'agency costs' resulting from the divergence between the goals of a principal and the behavior of an agent".
  - p. 30: "To govern the behavior of agents and facilitate the efficient delegation of economic activity, the common law produced several strategies ... (a) mechanisms for incentive design ... (b) mechanisms for monitoring ... (c) mechanisms for enforcement".
  - p. 34, §III.B: "Any attempt to overcome these challenges must begin by recognizing that human oversight and monitoring are not, on their own, an adequate solution for the challenges presented by AI agents."
- **Note:**
  - Kolt is the leading legal statement of the principal-agent frame.
  - His fn. 159 (p. 35) cites Crootof, Kaminski & Price, "Humans in the Loop", 76 Vand. L. Rev. 429 (2023), and EU AI Act art. 14. See Unverified leads.

### 12. Salfeld-Nebgen, J. (2026). Governing Actions, Not Agents: Institutional Attestation as a Governance Model for Autonomous AI Systems. arXiv.

- **DOI:** 10.48550/arxiv.2606.26298
- **Access:** ABSTRACT ONLY (Consensus). Preprint, not peer reviewed.
- **Premises supported:** C3, in its sharpest form for LLM agents: the AI plans, and execution is gated.
- **Quote:** abstract: "an agent retains full autonomy over planning and reasoning but holds no execution authority over designated high-risk actions. Execution is conditional on preconditions that are each independently attested by a separate authoritative source".
- **Strength:** explicit about the planning/execution split.
- **Nuance:** the gate here is institutional attestation, not a single human's veto.

### 13. Kumar, M., & Singh, D. (2026). Balancing autonomy and oversight in reliable agentic artificial intelligence through adaptive human interaction architectures. *Discover Artificial Intelligence*.

- **DOI:** 10.1007/s44163-026-01373-2
- **Access:** ABSTRACT ONLY + Consensus excerpt.
- **Premises supported:** P3.1, formalised almost literally, and P3.2.
- **Quotes:**
  - Excerpt, "Problem statement": "Let G denote a userspecified task goal and let T = {t₁, t₂, …, tₙ} denote the sequence of n decision steps generated by a Worker Agent in pursuit of G."
  - Abstract: "Traditional Human-in-the-Loop systems address these risks by inserting human approval gates at fixed checkpoints".
- **Strength:** explicit about a fixed goal G and machine-generated steps with human approval.
- **Nuance:** the paper's own move is to *reduce* human approvals to 14.5% of steps for throughput. Approval is treated as a cost to minimise.

### 14. Enarsson, T., Enqvist, L., & Naarttijärvi, M. (2021). Approaching the human in the loop – legal perspectives on hybrid human/algorithmic decision-making in three contexts. *Information & Communications Technology Law*.

- **DOI:** 10.1080/13600834.2021.1958860
- **Access:** ABSTRACT ONLY + Consensus excerpt.
- **Premises supported:** P3.3, stated descriptively as the legal rationale.
- **Quotes:**
  - Abstract: "humans will often need to be kept in the loop of such decision-making to maintain human agency and accountability, provide legal safeguards, or perform quality control."
  - Excerpt, §5.1: the human in the loop "has increasingly become a standard solution for solving the issues of transparency, bias, legal security and systemic risks relating to automation."
- **Strength:** explicit as a report of the legal rationale; the authors are critical.

### 15. Santoni de Sio, F., & van den Hoven, J. (2018). Meaningful Human Control over Autonomous Systems: A Philosophical Account. *Frontiers in Robotics and AI* 5:15.

- **DOI:** 10.3389/frobt.2018.00015
- **Access:** READ IN FULL (PDF, 15 pp.).
- **Role:** richer than the veto view, and explicitly against P3.3 as sufficient.
- **Quote:** p. 4: "simple human presence or 'being in the loop' is not a sufficient condition for being in control of a (military) activity ... (b) not having enough information or options to influence the process, for instance, if the human task consists in 'merely pushing a button in a reflex when a light goes on' (Horowitz and Scharre, 2015)."
- **Note:**
  - Their two conditions (abstract) are:
    - "tracking": the system should respond to the moral reasons of humans along the chain.
    - "tracing": outcomes should be traceable to at least one human who understands.
  - Control can sit with designers and policy-makers upstream (p. 8).
  - This is the canonical "MHC is not a veto" text.

### 16. Elish, M. C. (2019). Moral Crumple Zones: Cautionary Tales in Human-Robot Interaction. *Engaging Science, Technology, and Society* 5, 40–60.

- **DOI:** 10.17351/ests2019.260
- **Access:** READ IN FULL. Seed text.
- **Role:** critic of P3.3.
- **Quotes:**
  - p. 41: "the human in a highly complex and automated system may become simply a component—accidentally or intentionally—that bears the brunt of the moral and legal responsibilities when the overall system malfunctions." (verified against the PDF text, 3 Dec 2026.)
  - p. 55: "A prevailing rhetoric of human-computer interaction design suggests that keeping a 'human in the loop' assures that human judgment will always be able to supplement automation as needed."
- **Note:** the p. 55 sentence names the proponent view as a "prevailing rhetoric". Elish does not cite a single proponent for it.

### 17. Laux, J. M. (2023). Institutionalised distrust and human oversight of artificial intelligence: towards a democratic design of AI governance under the European Union AI Act. *AI & Society*.

- **DOI:** 10.1007/s00146-023-01777-z
- **Access:** ABSTRACT ONLY + Consensus excerpt. The Springer PDF URL returned HTML, not the PDF.
- **Role:** interprets Art. 14; constitutive versus corrective oversight.
- **Quote:** excerpt: "For fully automated systems, the user's execution of human oversight might amount to nothing more than interrupting the system (i.e. pressing the 'stop button') to avoid harm. If this was enough to fulfil the demands of Article 14 AIA, then human oversight would amount to a very thin requirement."
- **Note:** the clearest scholarly statement that a stop-button reading of Art. 14 gives a thin veto. Useful for the "bare veto versus richer" contrast.

### 18. Sterz, S., Baum, K., et al. (2024). On the Quest for Effectiveness in Human Oversight: Interdisciplinary Perspectives. *FAccT '24*.

- **DOI:** 10.1145/3630106.3659051
- **Access:** ABSTRACT ONLY. The ACM PDF returned 403.
- **Role:** richer than the veto view.
- **Quote:** abstract: "for human oversight to be effective, the oversight person has to have (a) sufficient causal power with regard to the system and its effects, (b) suitable epistemic access to relevant aspects of the situation, (c) self-control, and (d) fitting intentions for their role."
- **Note:** (a) is the veto. (b)–(d) are what P3.3 leaves out.

### 19. Dell'Acqua, F., McFowland III, E., Mollick, E., Lifshitz-Assaf, H., et al. (2023). Navigating the Jagged Technological Frontier: Field Experimental Evidence of the Effects of Artificial Intelligence on Knowledge Worker Productivity and Quality.

- **Identifier:** SSRN, DOI 10.2139/ssrn.4573321
- **Access:** record only (Crossref). Not read this session. Seed text.

## Snowball notes

- **Green 2022** (Semantic Scholar citations and references; 100 of each returned):
  - The references confirm the human-factors base: Bainbridge 1983 "Ironies of automation"; Parasuraman & Manzey 2010; Dietvorst et al. 2015.
  - Citing papers include:
    - Baum, Kiener et al. 2026, "Anticipatory Human Oversight of Agentic AI: A Philosophical Account" (arXiv 2609.24242 / SSRN 10.2139/ssrn.7497218)
    - Nitchals 2026, "Meaningful human authority in AI mediated decision making..." (*AI and Ethics*, 10.1007/s43681-026-01414-7)
    - Chiodo et al. 2026 (ICLR, arXiv 2505.10426). Their HITL formalism distinguishes "single endpoint human action (i.e., many-one reductions)" from "highly involved human-AI interaction (i.e., Turing reductions)" (abstract, Consensus). This maps almost exactly onto terminal ratification versus richer involvement. **High-value lead.**
  - Semantic Scholar's reference metadata contains obvious mismatches (for example, "Made in America: ... Modernist Poets"). Treat those rows as noise.
- **Santoni de Sio & van den Hoven 2018** (citations): Mitchell & Ghosh et al. 2026, "AI Agents Push Humans Out of the Loop" (arXiv 2608.23642). This directly concerns LLM agents and approval; ABSTRACT not yet read. The citing set is dominated by 2026 agentic-AI responsibility papers.
- **Kolt 2025:** Semantic Scholar returned 0 citations and 0 references for arXiv:2501.07913, which looks like an indexing gap. Kolt's own footnotes point to Crootof, Kaminski & Price (2023) and to Varian (1991) "Monitoring Agents with Other Agents" (p. 35, fn. 160).
- **Agentic approval-gate cluster** (Consensus Q6 and Q10): Weng 2026, "What You Approve Is What Executes" (arXiv 2606.02668); Kumar 2026, "Loopjacking" (arXiv 2609.21081); Wang 2026, "Approval Laundering" (arXiv 2609.38983). All are preprints, and all show that the approval dialog the human ratifies is *authored by the agent*. That is a direct empirical attack on P3.3 in the LLM-agent setting. ABSTRACT ONLY (Weng); the others are title-level only.

## Unverified leads

None of these has been read. Each needs a record check and a read before use.

- **Crootof, R., Kaminski, M. E., & Price, W. N. II. "Humans in the Loop."**
  - Crossref record: SSRN 2022, DOI 10.2139/ssrn.4066781.
  - Cited by Kolt as 76 Vand. L. Rev. 429 (2023).
  - The Vanderbilt PDF returned 403. Content not read. Probably the leading US legal taxonomy of what humans in the loop are for; high priority.
- **US Department of Defense Directive 3000.09, "Autonomy in Weapon Systems".** Quoted only second-hand via Amoroso & Tamburrini. Need the current (2023) text.
- **Parasuraman, Sheridan & Wickens (2000), levels table.** The "executes if human approves" wording is not verified from the paper itself.
- **Mozannar, Bansal et al. (2025). "Magentic-UI: Towards Human-in-the-loop Agentic Systems."** arXiv 2507.22358 (Consensus record). Title only; possibly a proponent of approval gates with co-planning (richer).
- **Haitsma & Brink (2025). "From Human Intervention to Human Involvement..."** *Digital Government: Research and Practice*, 10.1145/3716173. A systematic review; abstract read via Consensus but not entered as an entry.
- **Zheng et al. (2026). "Separating Capability from Permission..."** arXiv 2607.23438. The Consensus excerpt defines A3 as "Actions taken by agents require human approval".
- **Banks (2026). "Judges-in-the-loop?"** *IJLIT*, 10.1093/ijlit/eaag001. The abstract describes judges who "review each output the system generates and decide whether to override, disregard, or defer to it". This is the Art. 14 ratifier role in court settings.
- **Re-checks needed before any quote enters a draft:**
  - The application dates on artificialintelligenceact.eu (2027/2028).
  - AI Act and GDPR quotations against EUR-Lex.
