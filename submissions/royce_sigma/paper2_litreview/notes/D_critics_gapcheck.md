# Facet D: Critics and gap check

Run date: 3 Dec 2026. Every reference below comes from a database record retrieved in this session: Consensus search records, Crossref `api.crossref.org/works` records, Crossref reference-list metadata, or OpenCitations index and meta records. Some come from a paper read in this session. Access labels: READ IN FULL / READ IN PART / ABSTRACT ONLY / NOT ACCESSIBLE.

**Source availability on 3 Dec 2026:**
- **Unavailable all session:**
  - OpenAlex: HTTP 429 "Insufficient budget" (shared IP daily budget used up).
  - Semantic Scholar Graph API: HTTP 429 on four tries spread over the session.
  - arXiv export API: HTTP 429 on three tries.
  - Scholar Gateway MCP: `ACCESS_DENIED` on all three queries.
  - PhilPapers search page: HTTP 403 via WebFetch.
- **Sources used instead:** Consensus MCP (semantic search over Semantic Scholar, OpenAlex and PubMed records), the Crossref REST API, OpenCitations (citations and meta), and WebSearch (a general web index, used only to find leads, each then checked against a record).
- **Consequence:** the Job 2 searches cover Consensus, Crossref and web search. They do not cover OpenAlex, Semantic Scholar, arXiv or PhilPapers directly. Consensus indexes Semantic Scholar and OpenAlex records, so those corpora are reached indirectly through semantic ranking, not through keyword search. **A rerun of the Royce and "verificationist" queries on OpenAlex, Semantic Scholar and PhilPapers is still owed** (see the last section).

## Search log

Consensus returns the top N records it ranks as relevant, capped by `page_size`, so its "results" column gives returned/requested, not a corpus count. Crossref's count is its total-results figure. Crossref ranks by relevance across about 4 million matches per query, so only the top 3–8 were screened.

| # | Job | Source | Exact query | Results | Date |
|---|---|---|---|---|---|
| 1 | 1 | Consensus | critique of human oversight of algorithms as ineffective rubber stamping | 23/25 | 3 Dec 2026 |
| 2 | 1 | Consensus | effectiveness of human oversight under the EU AI Act Article 14 | 25/25 | 3 Dec 2026 |
| 3 | 1 | Consensus | human in the loop legal scholarship meaningful human control automated decision-making critique | 24/25 | 3 Dec 2026 |
| 4 | 1 | Consensus | critique of appropriate reliance as the goal of human-AI decision making | 20/20 | 3 Dec 2026 |
| 5 | 1 | Consensus | AI as provocateur or critic rather than assistant to improve critical thinking instead of accepting AI outputs | 20/20 | 3 Dec 2026 |
| 6 | 1 | Consensus | contestability by design alternative to human-in-the-loop oversight of algorithmic decisions | 20/20 | 3 Dec 2026 |
| 7 | 1 | Crossref | human oversight artificial intelligence rubber stamp | 4,626,673 (top 8 screened) | 3 Dec 2026 |
| 8 | 1 | Crossref | human in the loop automated decision-making critique meaningful human control | 7,615,898 (top 8) | 3 Dec 2026 |
| 9 | 1 | Crossref | automation bias human oversight AI Act | 4,392,525 (top 8) | 3 Dec 2026 |
| 10 | 1 | Crossref | appropriate reliance AI critique | 768,526 (top 8) | 3 Dec 2026 |
| 11 | 1 | Crossref | AI should challenge not obey critical thinking | 2,181,583 (top 8) | 3 Dec 2026 |
| 12 | 1 | Crossref | contestability alternative human in the loop | 3,609,660 (top 8) | 3 Dec 2026 |
| 13 | 1 | Crossref | moral crumple zones human-robot interaction | 4,263,420 (top 8) | 3 Dec 2026 |
| 14 | 1 | Crossref | institutionalised distrust human oversight AI Act | 3,848,587 (top 8) | 3 Dec 2026 |
| 15 | 1 | OpenAlex | flaws of policies requiring human oversight of government algorithms | FAILED (429) | 3 Dec 2026 |
| 16 | 1 | Semantic Scholar | flaws of policies requiring human oversight of government algorithms; human oversight rubber stamping automated decisions | FAILED (429) | 3 Dec 2026 |
| 17 | 1 | arXiv | abs:"human oversight" AND abs:"rubber stamp" | FAILED (429) | 3 Dec 2026 |
| 18 | 2b | Consensus | Josiah Royce artificial intelligence | 20/20 | 3 Dec 2026 |
| 19 | 2b | Consensus | Royce community of interpretation applied to technology, machines or algorithms | 20/20 | 3 Dec 2026 |
| 20 | 2b | Consensus | Royce System Sigma logic of modes of action | 20/20 | 3 Dec 2026 |
| 21 | 2b | Consensus | Apprehending AI moral purpose in practical wisdom Royce community of interpretation | 5/5 | 3 Dec 2026 |
| 22 | 2c | Consensus | Peirce triadic semiotics interpretant large language model outputs human interpretation | 20/20 | 3 Dec 2026 |
| 23 | 2c | Consensus | Peircean semiotics human oversight of AI decisions interpretation rather than verification | 20/20 | 3 Dec 2026 |
| 24 | 2a | Consensus | human as verifier of generative AI outputs: critique of the verification model of human-AI collaboration | 20/20 | 3 Dec 2026 |
| 25 | 2a | Consensus | epistemic gatekeeper role of humans reviewing AI or LLM outputs | 20/20 | 3 Dec 2026 |
| 26 | 2a | Consensus | verificationism verificationist account of human judgment over AI outputs | 20/20 | 3 Dec 2026 |
| 27 | 2a | Consensus | human judgment with AI as interpretation rather than accept or reject verification of outputs, hermeneutic or pragmatist account | 20/20 | 3 Dec 2026 |
| 28 | 2a–c | Consensus | triadic interpretation human AI third party mediator rather than dyadic human checks machine output | 15/15 | 3 Dec 2026 |
| 29 | 2b | Crossref | Josiah Royce artificial intelligence | 1,444,809 (top 8) | 3 Dec 2026 |
| 30 | 2b | Crossref | Royce community of interpretation artificial intelligence | 2,645,612 (top 8) | 3 Dec 2026 |
| 31 | 2b | Crossref | Royce System Sigma | 3,683,860 (top 8) | 3 Dec 2026 |
| 32 | 2b | Crossref | Royce logic modes of action | 895,616 (top 8) | 3 Dec 2026 |
| 33 | 2b | Crossref | Royce interpretation human-computer interaction | 6,332,368 (top 8) | 3 Dec 2026 |
| 34 | 2b | Crossref | Royce algorithm governance | 1,134,432 (top 8) | 3 Dec 2026 |
| 35 | 2c | Crossref | Peirce semiotics large language models | 3,264,603 (top 8) | 3 Dec 2026 |
| 36 | 2c | Crossref | Peirce interpretant artificial intelligence oversight | 1,455,387 (top 8) | 3 Dec 2026 |
| 37 | 2a | Crossref | verificationist human oversight artificial intelligence | 4,519,864 (top 8) | 3 Dec 2026 |
| 38 | 2a | Crossref | human as verifier generative AI | 3,738,799 (top 8) | 3 Dec 2026 |
| 39 | 2a | Crossref | epistemic gatekeeper artificial intelligence | 1,468,897 (top 8) | 3 Dec 2026 |
| 40 | 2a | Crossref | gatekeeping human judgment AI outputs | 3,721,529 (top 8) | 3 Dec 2026 |
| 41 | 2b | WebSearch (extended) | "Josiah Royce" "artificial intelligence" OR "large language models" interpretation community | 9 links | 3 Dec 2026 |
| 42 | 2b | WebSearch | Royce "System Sigma" OR "modes of action" AI OR computing OR "human-computer" | 10 links, none on Royce | 3 Dec 2026 |
| 43 | 2b | WebSearch | "Royce" interpretation triadic "artificial intelligence" OR "machine learning" OR "human-AI" philosophy paper 2023 2024 2025 2026 | 10 links, no Royce–AI paper | 3 Dec 2026 |
| 44 | 2a | WebSearch | "verificationist" model human oversight AI outputs critique | 10 links, none uses the term | 3 Dec 2026 |
| 45 | 2a | WebSearch | "epistemic gatekeeper" OR "epistemic gatekeeping" human LLM generated output judgment | 10 links, none uses the term | 3 Dec 2026 |
| 46 | 2c | WebSearch (extended) | Peirce semiotics "human oversight" OR "human-in-the-loop" AI interpretant LLM outputs | 9 links | 3 Dec 2026 |
| 47 | 2b | Semantic Scholar | Josiah Royce artificial intelligence; Royce community of interpretation artificial intelligence | FAILED (429) | 3 Dec 2026 |
| 48 | 2b | arXiv | all:Royce AND all:interpretation | FAILED (429) | 3 Dec 2026 |
| 49 | 2b | PhilPapers | philpapers.org/s/Royce artificial intelligence | FAILED (403) | 3 Dec 2026 |
| 50 | 2b | Scholar Gateway | three natural-language queries on Royce/AI, Peirce/oversight, verifier critiques | FAILED (ACCESS_DENIED) | 3 Dec 2026 |
| 51 | snowball | OpenCitations COCI v2 | citations of doi:10.1016/j.clsr.2022.105681 (Green) | 141 citing (127 with metadata) | 3 Dec 2026 |
| 52 | snowball | OpenCitations COCI v2 | citations of doi:10.1007/s00146-023-01777-z (Laux) | 50 citing (46 with metadata) | 3 Dec 2026 |
| 53 | snowball | OpenCitations COCI v2 | citations of doi:10.1145/3649404 (Sarkar) | 34 citing (27 with metadata) | 3 Dec 2026 |
| 54 | snowball | Crossref reference lists | references of Green 2022 (145) and Laux 2023 (75), filtered by keyword | 13 + 14 kept | 3 Dec 2026 |
| 55 | check | Crossref | six title look-ups for snowballed items and leads (Strange loops; Binns; Graves 2022; Legg; Green & Chen 2019; Cohen et al. 2023) | see entries | 3 Dec 2026 |

**Snowball filter.** Citing-work titles were kept if they matched the regex `verif|gatekeep|rubber|interpret|semiot|Peirce|Royce|contest|deliberat|provoc|critic|loop|oversight|reliance|judg`. **No citing title of Green, Laux or Sarkar contains "Royce", "Peirce" or "semiot".**

## Critics

Ordered by importance to the paper. Quotes are verbatim from text read this session. Where page numbers were not available in the text I read, the locator is a section heading.

### C1. Green, B. (2022). The flaws of policies requiring human oversight of government algorithms. *Computer Law & Security Review*, 45, 105681.
- **DOI:** 10.1016/j.clsr.2022.105681. Records: Consensus and Crossref. CC BY open access.
- **Access:** READ IN PART. Abstract, §1 and the headings through §4.1.1 read via Consensus full text (chars 0–39,729 of 116,525). §4.2 and §5 not read.
- **What it criticises:** 41 policies that make a human the quality-control check on each algorithmic decision. Two flaws:
  - people cannot perform the oversight functions;
  - the policies legitimise flawed algorithms and push accountability down onto operators.
- **Alternative proposed:** institutional oversight. Agencies give written, evidence-backed justification for adopting an algorithm, including evidence that any proposed human oversight works. The justification then goes to democratic public review and approval before adoption (Abstract; §1).
- **Quotes:**
  - "These policies are intended to ensure that a human plays a role of quality control, protecting against mistaken or biased algorithmic predictions." (§1 Introduction)
  - "Throughout this paper, 'human oversight' refers to human judgment at the moment an algorithm renders a specific prediction or decision." (§1, footnote 1)
  - "human oversight policies create a regulatory loophole: it provides a false sense of security in adopting algorithms and enables vendors and agencies to foist accountability for algorithmic harms onto lower-level human operators." (§1)
- **Relevance:** Green's footnote-1 definition is close to the paper's "terminal gatekeeper" (one human, at the moment of output, as quality control). Green attacks how well the gatekeeper performs, not the epistemic model behind the role. His fix moves the gate up to the institution.

### C2. Laux, J. (2023). Institutionalised distrust and human oversight of artificial intelligence: towards a democratic design of AI governance under the European Union AI Act. *AI & Society*.
- **DOI:** 10.1007/s00146-023-01777-z. Records: Consensus and Crossref. The Consensus record dates it 6 Oct 2023; the OpenCitations meta record dates it 2024 (issue year).
- **Access:** READ IN PART (chars 0–39,853 of 60,074; §§1–3 read).
- **What it criticises:** Art. 14 of the AI Act. It demands "effective" oversight without saying how. Overseers lack competence or have harmful incentives.
- **Taxonomy:** first-degree overseers (counterfactual influence on the output) versus second-degree overseers (corrective, ex post).
- **Alternative proposed:** six principles that institutionalise distrust *of the human overseers*: justification; periodical mandates; collective decisions; limited competence of institutions; justiciability and accountability; transparency.
- **Quotes:**
  - "Commanding human oversight by law is thus no panacea for defusing AI's risks. To be effective, it requires careful calibration." (§1)
  - "if even nominal human involvement is enough to exclude an AI system from the reach of Article 22 GDPR, then there is a risk of humans merely "rubber stamping" the use of AI without any substantial oversight" (§2, citing Veale and Edwards 2018; Wachter et al. 2017)
  - "in such systems the AI provides the prediction and humans execute judgement, i.e. they determine the importance or value attached to the AI's prediction" (§3, paraphrasing Agrawal et al. 2022: 147)
- **Relevance:** Laux keeps the verify-then-decide structure and redesigns the institution around a fallible verifier. The Agrawal prediction/judgement split he adopts is a candidate steelman source for the verificationist view.

### C3. Sarkar, A. (2024). AI Should Challenge, Not Obey. *Communications of the ACM*, 67(10), 18–21.
- **DOI:** 10.1145/3649404. Records: Consensus and Crossref.
- **Access:** READ IN FULL, but in the **author's extended version** (16,195 chars). Its front matter says it is "a strict superset of the published version", with added text marked in red; the red marking was not visible in the text I read. Page numbers in the CACM print are therefore not mapped, and quotes below may include text absent from the CACM print. **Check them against the published pages before use.**
- **What it criticises:** the "assistant" paradigm and "critical integration". In that workflow AI produces material and the human integrates, curates and assesses it "for accuracy and usefulness". Sarkar says this rests on an idealised workflow of error removal.
- **Alternative proposed:** AI as *provocateur*. It critiques the user's work and offers counterarguments, alternatives and questions, as "a tool of thought" rather than a tool of work.
- **Quotes:**
  - "Such claims cannot be reduced to 'correct' and 'incorrect'; concepts such as 'error' and 'hallucination' break down when complex qualitative judgements are involved." (Abstract/opening section)
  - "AI handles the material production, while humans integrate and curate that material." (Abstract/opening section)
  - "double-loop learning and critical integration are still predicated on an idealised workflow of error removal and linear progress." (Abstract/opening section)
  - "Conceiving of AI as a provocateur requires us to move away from the legacy of AI as deriving an objectivist statistical truth, to producing fallible provocations representing the stochastic replay of subjective human judgements." (§ AI as Provocateur)
- **Relevance:** this is the closest critic to the paper's target. It names the produce-then-check workflow and rejects a ground-truth (T) test for qualitative outputs. It does not theorise judgment, and it uses no Royce or Peirce.
- **Related empirical follow-up (ABSTRACT ONLY):** Drosos, Sarkar et al. 2025, "It makes you think": Provocations Help Restore Critical Thinking to AI-Assisted Knowledge Work. arXiv, DOI 10.48550/arxiv.2501.17247 (Consensus record).

### C4. Salloch, S., & Eriksen, A. (2024). What Are Humans Doing in the Loop? Co-Reasoning and Practical Judgment When Using Machine Learning-Driven Decision Aids. *The American Journal of Bioethics*.
- **DOI:** 10.1080/15265161.2024.2353800. **The Consensus record line was truncated at "10.1080/15265161.2024.23"; the full DOI given here is NOT verified. Check it.**
- **Access:** READ IN PART (chars 0–39,864 of 64,351; through § "B) Integration").
- **What it criticises:** the vague "human in the loop" as "final arbiter", and the competitive human-versus-machine picture of clinical AI.
- **Alternative proposed:** a neo-Kantian (O'Neill) "political" conception of reason. Patients become "fellow workers" and co-reasoners in *interpreting* the outputs of ML clinical decision support. The structure is triadic (clinician, patient, output): doctors must articulate reasons to a patient for relying on the output.
- **Quotes:**
  - "Appeals to the 'human in the loop' as the final arbiter are intuitively plausible, especially in light of high-risk applications in health care. As noted, however, the 'human factor' here remains thoroughly vague" (§ The Ethics of CDSS)
  - "By encouraging patients to take active part in a process of reasoning, doctors need to articulate reasons to support their reliance on automated decisions." (§ A) Co-Reasoning)
  - "Considering the patient as a 'fellow worker' in the interpretation of computerized outputs might prevent clinicians from unjustly undermining the patient's credibility" (§ A) Co-Reasoning)
- **Relevance:** this is the nearest *structural* analogue to a Roycean triad: one party interprets the output to a third. It is Kantian/O'Neill, not Royce or Peirce, and confined to medicine.

### C5. Elish, M. C. (2019). Moral Crumple Zones: Cautionary Tales in Human-Robot Interaction. *Engaging Science, Technology, and Society*, 5.
- **DOI:** 10.17351/ests2019.260. Crossref record; the 2016 SSRN preprint is 10.2139/ssrn.2757236.
- **Access:** ABSTRACT ONLY this session. Not re-read; it is already a seed in the paper.
- **What it criticises:** the nominal human operator absorbs moral and legal responsibility for failures of an automated system.
- **Alternative:** not checked this session. Do not state it without reading.

### C6. Sterz, S., Baum, K. L., et al. (2024). On the Quest for Effectiveness in Human Oversight: Interdisciplinary Perspectives. *ACM FAccT 2024*.
- **DOI:** 10.1145/3630106.3659051 (Consensus record).
- **Access:** ABSTRACT ONLY (full text available as open access; not read).
- **What it addresses:** what makes oversight effective. Per the abstract, effectiveness requires causal power, epistemic access, self-control and fitting intentions, and is equated with the overseer being morally responsible.
- **Alternative:** facilitators and inhibitors across technical design, individual factors and environment. This reforms the gatekeeper rather than rejecting the role. Useful for the steelman.

### C7. Fok, R., & Weld, D. S. (2024). In search of verifiability: Explanations rarely enable complementary performance in AI-advised decision making. *AI Magazine*.
- **DOI:** 10.1002/aaai.12182 (Consensus record).
- **Access:** ABSTRACT ONLY.
- **Role:** not a critic of verification. It is the clearest **proponent** of a verificationist criterion. The abstract argues "that explanations are only useful to the extent that they allow a human decision maker to verify the correctness of the AI's prediction". It also notes "most tasks fundamentally do not allow easy verification". **Prime steelman source.**

### C8. Zhu, L., Lu, Q., et al. (2026). Designing meaningful human oversight in AI. *AI and Ethics*.
- **DOI:** 10.1007/s43681-026-01147-7 (Consensus record).
- **Access:** ABSTRACT ONLY, plus Consensus full-text excerpts.
- **Role:** proponent of "verification-centred oversight" built on a "solve-verify asymmetry". It warns against "reducing human agency to a rubber stamp" (abstract). **Steelman source.** It names verification as the design goal, which is the paper's target stated affirmatively.

### C9. Other critics, by alternative proposed (all ABSTRACT ONLY unless stated; records from Consensus or Crossref)

**Critiques of the "in the loop" framing itself**
- Brennan-Marquez, K., Levy, K., & Susser, D. (2019). Strange loops: apparent versus actual human involvement in automated decision making. *Berkeley Technology Law Journal*, 34(3), 745–772.
  - Record: **Crossref reference-list metadata only** (cited in Laux 2023 and Green 2022). A Crossref title search returned no standalone record; no DOI found.
  - Not read. Treat as a lead to confirm.
- Jones, M. L. (2017). The right to a human in the loop: Political constructions of computer automation and personhood. *Social Studies of Science*.
  - DOI 10.1177/0306312717699716 (Consensus record).
- Chiodo, M., Müller, D., et al. (2025/2026). Formalising Human-in-the-Loop: Computational Reductions, Failure Modes, and Legal-Moral Responsibility.
  - ICLR (per the Consensus record); DOI 10.48550/arxiv.2505.10426.
  - Alternative: a taxonomy of HITL setups (trivial monitoring, single endpoint, Turing-reduction-style involvement) and legal recognition that avoids human "scapegoating".
- Haitsma, L. M., & Brink, B. (2025). From Human Intervention to Human Involvement: A Critical Examination of the Role of Humans in (Semi-)Automated Administrative Decision-Making. *Digital Government: Research and Practice*.
  - DOI 10.1145/3716173 (Consensus record; also a Green citer in OpenCitations).

**Contestability as the alternative**
- Alfrink, K., Keller, I., et al. (2022). Contestable AI by Design: Towards a Framework. *Minds and Machines*.
  - DOI 10.1007/s11023-022-09611-z.
  - Alternative: contestability across the system lifecycle.
  - A Consensus full-text excerpt (§2) summarises Sarra (2020): "A 'human in the loop' is insufficient if there is no possibility of a 'dialectical exchange' between decision subject and human controller." This is a Consensus-supplied excerpt, not read in full by me.
- Veluwenkamp, H., & Buijsman, S. (2025). Design for operator contestability: control over autonomous systems by introducing defeaters. *AI and Ethics*.
  - DOI 10.1007/s43681-025-00657-0.
- Henin, C., & Le Métayer, D. (2021). Beyond explainability: justifiability and contestability of algorithmic decision systems. *AI & Society*.
  - DOI 10.1007/s00146-021-01251-8.
- Karusala, N., et al. (2024). Understanding Contestability on the Margins. *CHI 2024*.
  - DOI 10.1145/3613904.3641898.

**Institutional and legal routes, and empirical evidence on overseers**
- Cohen, I. G., Babic, B., Gerke, S., et al. (2023). How AI can learn from the law: putting humans in the loop only on appeal. *npj Digital Medicine*.
  - DOI 10.1038/s41746-023-00906-8 (Consensus and Crossref).
  - Alternative: human review only on appeal.
- Laux, J., & Ruschemeier, H. (2025). Automation Bias in the AI Act: On the Legal Implications of Attempting to De-Bias Human Oversight of AI. *European Journal of Risk Regulation*.
  - DOI 10.1017/err.2025.10033 (Consensus and Crossref).
- Langer, M., Baum, K., & Schlicker, N. (2024). Effective Human Oversight of AI-Based Systems: A Signal Detection Perspective on the Detection of Inaccurate and Unfair Outputs. *Minds and Machines*.
  - DOI given in the Consensus record as 10.1007/s11023-024-097…; the OpenCitations meta record gives 10.1007/s11023-024-09701-0.
  - Formalises oversight *as* detection of wrong outputs. **Steelman source.**
- van Esch, Cui, Nirjar (2026). When the gate is a rubber stamp: How to tell whether human oversight changes AI decisions. *Business Horizons*.
  - DOI 10.1016/j.bushor.2026.11.003 (Crossref record).
- Wagner, B. (2019). Liable, but Not in Control? Ensuring Meaningful Human Agency in Automated Decision-Making Systems. *Policy & Internet*.
  - DOI 10.1002/poi3.198.
- Binns, R. (2020). Human Judgment in algorithmic loops: Individual justice and automated decision-making. *Regulation & Governance*.
  - DOI 10.1111/rego.12358 (Crossref).
- Green, B., & Chen, Y. (2019). The Principles and Limits of Algorithm-in-the-Loop Decision Making. *PACM HCI (CSCW)*.
  - DOI 10.1145/3359152 (Crossref).

**Reflection and critical-thinking interventions (Sarkar citers, OpenCitations meta records)**
- A Taxonomy of Questions for Critical Reflection in Machine-Assisted Decision-Making. AIES 2025. DOI 10.1609/aies.v8i1.36602.
- A Reflection Machine to Support Critical Reflection During Decision-Making. 2025. DOI 10.1145/3708557.3716151.

**Appropriate reliance: on the critique of it as a goal, little was found**
- Schoeffer, J., et al. (2025). AI Reliance and Decision Quality. *JAIR*. DOI 10.1613/jair.1.15873. The abstract argues that reliance and decision quality are "inappropriately conflated".
- Ferrario, A. (2025). Being Pragmatic About Reliance and Trust in AI. *Minds and Machines*. DOI 10.1007/s11023-025-09754-9.
- Neither rejects appropriate reliance as a goal. **I found no paper in Consensus query 4 or Crossref query 10 that argues appropriate reliance is the wrong goal. This is a thin spot, not a confirmed gap.**

## Gap check

### (a) Work that names or critiques a "verificationist", "verification", "gatekeeping" or "epistemic gatekeeper" model of human judgment over AI or LLM outputs

**Closest hits**

1. **Sarkar 2024** (C3, read in full, extended version): *close*.
   - It critiques the produce-then-check, error-removal workflow ("critical integration"). It argues 'correct'/'incorrect' breaks down for qualitative judgements.
   - *Not the same contribution:* it never names a "verification" or "gatekeeper" model as such. Its alternative is a design role for the AI (provocateur), not a theory of human judgment.
2. **Razeghi, B. (2026). Human-AI Co-Interpretation for Responsible AI: A Hermeneutic Perspective.** arXiv 2609.00334 v1, 2 Aug 2026; DOI 10.48550/arXiv.2609.00334. Consensus record plus arXiv abstract page.
   - Access: READ IN PART. I grep-searched the arXiv HTML v1 full text for key terms; I did not read it sequentially.
   - Names "interpretive misplacement": LLM readings treated as settled meanings. It treats "LLM outputs ... as candidate readings, whereas hermeneutic understanding is reserved for accountable human interpreters" (abstract).
   - *Not the same:* hermeneutic (modern hermeneutics), not verificationist-critique. In the body it *endorses* "human verification" for sensitive matters ("without human verification" passage, body text). It has 0 mentions of Royce or Peirce in the full text.
3. **Salloch & Eriksen 2024** (C4): *moderately close*.
   - Critiques the "final arbiter" human in the loop and proposes co-reasoning in interpreting outputs.
   - *Not the same:* it does not name a verification model, and its frame is O'Neill/Kant.
4. **Fok & Weld 2024; Zhu et al. 2026; Langer et al. 2024:** *proponents, not critics*.
   - They make verification (or detection) the criterion of good oversight.
   - **These are the best published statements of the view the new paper steelmans.** They show the model is held explicitly, not only implicitly.
5. Also screened and *not the same*:
   - Pyae, A. (2026). Verification Without Distrust: Reframing User-Side Oversight as Routine Epistemic Governance in Everyday Human–Chatbot Interaction. Consensus record, ABSTRACT not opened. It reframes verification as routine, so it defends verification.
   - Several "verification bottleneck" papers (Hümmer et al. 2026; Tan 2026). Titles only.

**Verdict for (a):** I found no work that names a "verificationist" model, or an "epistemic gatekeeper" or "epistemic customs officer" model, of human judgment over AI or LLM outputs and critiques it as such. Searches: Consensus queries 24–27; Crossref queries 37–40; WebSearch queries 44–45; all 3 Dec 2026. Two of the web searches explicitly returned no source using "verificationist" or "epistemic gatekeeper" for this purpose. OpenAlex, Semantic Scholar, arXiv and PhilPapers could not be queried (rate limits). **The functional critique** (human as rubber-stamp or quality-control checker) **is well established**: Green 2022, Laux 2023, Sarkar 2024. The paper should not claim novelty for criticising post-hoc checking. Its defensible novelty is naming the epistemic model (Y checked against T, R or a mental model) and replacing it with a different account of judgment.

### (b) Work that uses Josiah Royce (System Σ, logic of modes of action, theory of interpretation, community of interpretation) in AI, HCI, human-AI interaction or AI governance

**Closest hits**

1. **Graves, M. (2017). Shared Moral and Spiritual Development Among Human Persons and Artificially Intelligent Agents.** *Theology and Science*. DOI 10.1080/14746700.2017.1335066. Consensus record; ABSTRACT ONLY.
   - Uses Royce's Loyalty-to-Loyalty and "semiotic philosophy of community" to guide "an agent's interpretive processes".
2. **Graves, M. (2021). Emergent Models for Moral AI Spirituality.** *IJIMAI*. DOI 10.9781/ijimai.2021.08.002. Consensus full text.
   - Access: READ IN PART (chars 0–39,876 of 78,213).
   - Uses the Roycean community of interpretation for a human-AI community and an emergent "Interpreter-Spirit".
   - Quote: "interpreting one's models of a second person to a third underlies the social cognition of Josiah Royce's community of interpretation that forms the basis for his philosophy of spirituality." (§II.B Models of Modeling)
3. **Graves, M. (2022). Apprehending AI moral purpose in practical wisdom.** *AI & Society*. DOI 10.1007/s00146-022-01597-7. Consensus and Crossref records; ABSTRACT ONLY.
   - Abstract: "Josiah Royce's community of interpretation characterizes one way of organizing a sociotechnical process to synthesize diverse interpretations of the Good, orient AI moral practice, and align AI development with human and AI moral purpose."
   - **This is the nearest governance-flavoured use of Royce.**
4. **Anderson, M. M. (2023). How We Will Discover Sentience in AI.** *Journal of Social Computing*. DOI 10.23919/jsc.2023.0019. Consensus record; ABSTRACT ONLY.
   - Applies Royce's dyadic, symmetric negation relation (from his logic) to AI sentience. This is the only hit found that applies **Royce's formal logic** to AI.
   - Related: Anderson's 2011 dissertation "Hyperthematics: An Extension of Josiah Royce's Philosophy of Interpretation". He describes it as semi-formalising the logic of interpretation latent in System Sigma (Anderson 2017, *The Pluralist*, DOI 10.5406/pluralist.12.3.0001, Consensus record). That work is not about AI.
5. **System Σ background, not AI:**
   - Pratt, S. L. (2007). 'New continents': The logical system of Josiah Royce. *History and Philosophy of Logic*. DOI 10.1080/01445340701204175.
   - Auxier, R. E. (2025). Royce, Whitehead, and the Context of Philosophy at Harvard. *Process Studies*. DOI 10.5406/21543682.54.2.02.
   - Crossref chapter "Set Theory and Royce's Modes of Action", in *Peirce's Logic of Relations and Other Studies*. DOI 10.1515/9783110856019.148.
6. **Web-only, not peer reviewed:**
   - A Substack series, "Roycean Communities Series" #2–#5 (rogerhuntphdcand.substack.com). The web-search summary says it argues that "the algorithmic mediator is not loyal to the community's cause, and is not a member of the community it mediates". I did not open it. **It appears to be the series author's own earlier writing; Roger to confirm. If so, it is self-prior-art to cite or acknowledge, not a competitor.**

**How close.** Graves (2017, 2021, 2022) is the established Royce-in-AI line. It is about *moral and spiritual AI development and alignment*, treating AI as a potential member of a community of interpretation. It does not address human judgment over AI outputs, human oversight, or System Σ and the logic of modes of action. Anderson 2023 uses Royce's logic, but for sentience detection.

**Verdict for (b):** I found no work that uses Royce's System Σ or logic of modes of action in AI, HCI, human-AI interaction or AI governance. I also found no work that uses Royce's theory of interpretation or community of interpretation to model **human oversight or judgment of AI outputs**. Searches: Consensus 18–21 and 28; Crossref 29–34; WebSearch 41–43; OpenCitations citers of Green, Laux and Sarkar screened for "Royce"; all 3 Dec 2026. **Not covered:** Semantic Scholar, arXiv and PhilPapers failed (429/403), and OpenAlex was unavailable. Royce work in AI ethics and alignment does exist (Graves 2017/2021/2022; Anderson 2023) and must be cited and distinguished.

### (c) Work that uses Peircean triadic semiotics or interpretation to recast human oversight of AI or LLM outputs

**Closest hits**

1. **Omar, M. A., & AlAhmad, A. A. (2026). A Peircean framework for explainable and human-centred artificial intelligence.** *Frontiers in Artificial Intelligence*, 9, 1962744. DOI 10.3389/frai.2026.1962744. Consensus record; PMC13658564.
   - Access: READ IN PART. I downloaded the PMC full text and grep-searched it, and read the abstract and a WebFetch section summary. Not read sequentially.
   - **Very close on (c).** It recasts explainability *and human oversight* through Peirce's semiosis, abduction, fallibilism and community of inquiry. AI outputs are signs whose meaning is constituted in human interpretation.
   - Quotes:
     - "Oversight is therefore not merely a technical safeguard but a condition for responsible knowledge formation." (§3.5.3 Human oversight and responsible AI)
     - "Human oversight is not merely a safeguard against technical failure; it is an epistemological requirement because the meaning and validity of AI-generated outputs emerge only through interpretive practices conducted within communities of inquiry." (§6.1 Comparison with mainstream explainable AI approaches)
     - "A worked example involving generative AI illustrates how an AI-generated explanation can move through interpretation, questioning, evidence checking, contestation, and revision rather than being accepted as a final epistemic product." (Abstract)
   - **Differences from the series:**
     - Its target is XAI (explanation), not a named verification or gatekeeper model.
     - It keeps "Question and verify claims" as one human step (Table 2).
     - "Royce" does not appear in the text (0 matches).
     - It uses the interpretant for explanation, not as a structural account of the human's position in a triad.
     - It does not use the logic of modes of action.
   - **The new paper must cite and distinguish it.** It is the strongest prior claim that oversight is interpretation rather than safeguard-checking.
2. **Manheim, D. (2026). Language Models' Hall of Mirrors Problem: Why AI Alignment Requires Peircean Semiosis.** *Philosophy & Technology*. DOI 10.1007/s13347-025-00975-5. Consensus record; ABSTRACT ONLY.
   - Peircean semiosis applied to LLM *alignment and grounding*, not to human oversight.
3. **de Souza, C., Barbosa, G., et al. (2026). Thinking Through Signs: PEEL as a Semiotic Scaffolding for Epistemically Accountable AI-Enabled Research.** arXiv, DOI 10.48550/arxiv.2606.04152. Consensus record; ABSTRACT not opened.
   - A semiotic scaffold for accountable AI-assisted research. **Read before submission;** it may be close.
4. **Other Peirce–LLM work, closer to (c) in method than in object; it concerns what LLMs are or produce, not human oversight:**
   - Friedman & Thellefsen 2025, The Peircean theory of AI. DOI 10.33919/dasc.25.8.3.
   - Friedman & Thellefsen 2026, Reading without understanding. *DSH*. DOI 10.1093/llc/fqag133.
   - Thellefsen, Dewi & Sørensen 2026, The meaning of prompts. *J. Documentation*. DOI 10.1108/jd-03-2026-0140.
   - Picca 2025, Not Minds, but Signs. arXiv 2505.17080.
   - Cabitza & Colombo 2026, Beyond Epistemia. arXiv 2607.25620.
   - Fazi 2026, Causation as Sign Action: Peirce, Pearl, and Large Language Models. *New German Critique*. DOI 10.1215/0094033x-12578230. Crossref record.
   - All ABSTRACT ONLY or title only.

**Verdict for (c):** Omar & AlAhmad 2026 already uses Peircean semiotics and the community of inquiry to recast human oversight of AI outputs as interpretation. So the claim "no one has used Peirce to recast oversight" would be false. I found no work that uses Peirce's *triadic sign relation* to recast the **verify-then-accept/edit/reject** structure of human judgment over LLM outputs specifically. I also found none that combines Peirce with Royce for this purpose. Searches: Consensus 22, 23, 27, 28; Crossref 35–36; WebSearch 46; all 3 Dec 2026. Semantic Scholar, arXiv and PhilPapers not reached.

## Unverified leads

| Lead | Status / next step |
|---|---|
| Legg (2026), a PDF at cs.uwaterloo.ca/~jhoey/teaching/cogsci600/papers/Legg2026.pdf | Seen only as a web-search result; a web-search summary says it argues current LLMs do not perform full "artificial sign interpretation". Crossref title search found no record. Peirce/LLM; check for oversight content. |
| Brennan-Marquez, Levy & Susser (2019), "Strange loops", *Berkeley Tech. L.J.* 34(3):745–772 | Only in Crossref reference lists of Green and Laux; no standalone record or DOI. Likely real; confirm via the journal site or OpenAlex. |
| Salloch & Eriksen (2024) full DOI | Record truncated at "10.1080/15265161.2024.23"; the full DOI in C4 is unconfirmed. |
| "Roycean Communities Series" Substack | Not opened; possible self-prior-art (see (b)). |
| Graves, "Theological Foundations for Moral Artificial Intelligence", *J. Moral Theology* (2022), DOI 10.55476/001c.34130 | Consensus record; Royce use not confirmed from the abstract. |
| Torrecilla-Pinero (2026), "Judgment Cannot Be Delegated", *Philosophy & Technology*, DOI 10.1007/s13347-026-01140-2; Stader (2024), "Algorithms Don't Have A Future", *P&T*, DOI 10.1007/s13347-024-00705-3 | Titles only; possible philosophical critics of output-checking judgment. Read before claiming (a). |
| Deyu Jing (2026), "When Does an Interpretation Count as Established?", arXiv 2609.04766 | Title only; possibly close to (a) or (c). |
| Owed reruns | Royce, verificationist and epistemic-gatekeeper queries on OpenAlex, Semantic Scholar, arXiv and PhilPapers once rate limits reset. Also a Google Scholar check of "community of interpretation" + "AI". |
