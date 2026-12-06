# Facet A: Argument I (truth-correspondence gatekeeping)

Run date: 3 Dec 2026. Premises under test:
- **P1.1** Generative AI optimizes plausibility, not truth; any output Y may be faithful or fabricated.
- **P1.2** Safe rational action requires acting only on propositions verified as corresponding to reality.
- **P1.3** Human judgment is the faculty that compares Y against reality / ground truth.
- **C1** The proper role of human judgment is post-hoc gatekeeping: admit only verified-true outputs.

Access labels used: **READ IN FULL**; **READ IN PART** (sections named; the rest not read); **ABSTRACT + EXCERPTS** (abstract plus verbatim full-text snippets returned by the Consensus database, located by section; the paper was not opened); **ABSTRACT ONLY**; **RECORD ONLY** (metadata only). Quotations appear only where I read the text this session. Every quotation was copied from retrieved text; the four arXiv PDFs were string-checked against `pdftotext` output.

## Search log

Notes on counts: Consensus returns a ranked page of the size requested; the figure given is the number returned and screened, not a corpus total. Crossref `query.bibliographic` reports every record with any term match, so its totals are very large and say little; I screened the top 8 by relevance. OpenAlex refused every call (free daily budget exhausted on this IP). Semantic Scholar returned HTTP 429 on most calls; the calls that succeeded are logged. Scholar Gateway returned `ACCESS_DENIED`.

| # | Source | Query (exact) | Results | Date |
|---|---|---|---|---|
| 1 | Consensus | `LLM hallucination users must verify outputs human fact-checking` | 15 returned | 3 Dec 2026 |
| 1 | Crossref | `LLM hallucination users must verify outputs human fact-checking` | 3,384,202 total; top 8 screened | 3 Dec 2026 |
| 1 | OpenAlex | `hallucination large language models human verification fact-checking outputs` | 0 (rate limit, budget exhausted) | 3 Dec 2026 |
| 1 | Scholar Gateway | `Should users verify or fact-check the outputs of large language models because they hallucinate plausible but false content?` | ACCESS_DENIED | 3 Dec 2026 |
| 2 | Consensus | `trust in automation appropriate reliance calibration` | 15 returned | 3 Dec 2026 |
| 2 | Crossref | `trust in automation appropriate reliance calibration` | 807,344 total; top 8 screened | 3 Dec 2026 |
| 2 | Semantic Scholar | `trust in automation appropriate reliance` | 104 total; top 8 screened | 3 Dec 2026 |
| 3 | Consensus | `appropriate reliance on AI definition rely when correct override when wrong` | 15 returned | 3 Dec 2026 |
| 3 | Crossref | `appropriate reliance on AI definition rely when correct override when wrong` | 368,749 total; top 8 screened | 3 Dec 2026 |
| 4 | Consensus | `AI literacy competencies critically evaluate and verify generative AI outputs` | 15 returned | 3 Dec 2026 |
| 4 | Crossref | `AI literacy competencies critically evaluate and verify generative AI outputs` | 1,049,137 total; top 8 screened (all off-topic textbook chapters) | 3 Dec 2026 |
| 5 | Consensus | `large language models produce plausible text not truth bullshit indifference to truth` | 12 returned | 3 Dec 2026 |
| 5 | Crossref | `large language models produce plausible text not truth bullshit indifference to truth` | 210,103 total; top 8 screened | 3 Dec 2026 |
| 6 | Consensus | `verifiability of AI outputs human verification overreliance large language models` | 15 returned | 3 Dec 2026 |
| 6 | Crossref | `verifiability of AI outputs human verification overreliance large language models` | 6,948,841 total; top 8 screened | 3 Dec 2026 |
| 7 | Consensus | `ChatGPT medicine clinicians must verify output hallucinated references accountability` | 12 returned | 3 Dec 2026 |
| 7 | Crossref | `ChatGPT medicine clinicians must verify output hallucinated references accountability` | 4,481,829 total; top 8 screened | 3 Dec 2026 |
| 8 | Consensus (known item) | `In search of verifiability: Explanations rarely enable complementary performance in AI-advised decision making` | 8 returned | 3 Dec 2026 |
| 9 | Consensus (known item) | `What is AI literacy? Competencies and design considerations` | 3 returned | 3 Dec 2026 |
| 10 | Crossref (lead checks) | Long & Magerko 2020; Passi & Vorvoreanu; Laughlin & Ellis 1986; Parasuraman & Riley 1997; Buçinca et al. 2021 (bibliographic queries) | 2 screened each | 3 Dec 2026 |
| 11 | Semantic Scholar batch | DOI lookups for 12 candidate papers (OA links, arXiv IDs) | 11 of 12 resolved (Fok & Weld DOI not resolved) | 3 Dec 2026 |

Full texts came from arXiv PDFs (Schemmer 2302.02187v3; Vasconcelos 2212.06823v2; Kim 2502.08554v1; Schoeffer 2304.08804v4, which is the JAIR version of record), the Europe PMC open-access XML (Wachter et al., PMC11303832), and Consensus `get_full_text` (Fok & Weld; Hicks et al.). ACM, Wiley and Springer PDF endpoints returned HTML (blocked), so I did not use them.

## Entries

Entries are ordered by how directly the paper asserts the premises. Entries 1–5 come from the reliance literature and state C1 or its operational definition. Entries 6–8 supply P1.1. Entries 9–14 come from the fact-checking, literacy and domain-guidance literature. Entries 15–19 already resist the gatekeeping model; I list them so the paper can cite them as limits on the steelman.

### 1. Schoeffer, Jakubik, Vössing, Kühl & Satzger (2025)
Schoeffer, J., Jakubik, J., Vössing, M., Kühl, N., & Satzger, G. (2025). AI Reliance and Decision Quality: Fundamentals, Interdependence, and the Effects of Interventions. *Journal of Artificial Intelligence Research*, 82, 471–501.
- DOI: 10.1613/jair.1.15873 (arXiv 2304.08804v4; CC BY 4.0)
- Access: **READ IN PART** (abstract, §1, Fig. 1; §2–6 not read)
- Supports: **C1** (the cleanest biconditional statement found), **P1.3**
- Quotes:
  - "In order to complement the AI system, the human needs to adhere to AI recommendations if and only if these recommendations are correct, and override them otherwise." (§1, pp. 471–472)
  - "In AI-assisted decision-making, a central promise of having a human-in-the-loop is that they should be able to complement the AI system by overriding its wrong recommendations." (Abstract, p. 471)
  - "researchers and policymakers have often advocated for installing a human-in-the-loop as the “last line of defense against AI failures” (Passi & Vorvoreanu, 2022). This approach assumes that humans are capable of rectifying such AI failures when they occur." (§1, p. 471)
- Strength: **explicit** on C1, as the field's normative ideal. Nuance: the authors report that humans usually fail to meet this ideal, and they separate reliance from decision quality. They state C1 as the stated goal of the field, not as a claim about what humans can do. The "last line of defense" phrase gives the gatekeeper image in policy language.

### 2. Schemmer, Kühl, Benz, Bartos & Satzger (2023)
Schemmer, M., Kühl, N., Benz, C., Bartos, A., & Satzger, G. (2023). Appropriate Reliance on AI Advice: Conceptualization and the Effect of Explanations. In *Proceedings of the 28th International Conference on Intelligent User Interfaces (IUI '23), Sydney, March 27–31, 2023*. ACM.
- DOI: 10.1145/3581641.3584066 (arXiv 2302.02187v3; locators use the arXiv copy's pages 1–21)
- Access: **READ IN PART** (§1–4, §7–8 in full; §5–6 on the experiment not read)
- Supports: **C1**, **P1.3** (the metric is defined against a "ground truth label")
- Quotes:
  - "decision-makers have to exert discretion as to whether actually follow that advice: they have to “appropriately” rely on correct and turn down incorrect advice." (Abstract, arXiv p. 1)
  - "human decision-makers should not simply rely on AI advice, but should be empowered to differentiate when to rely on AI advice and when to rely on their own, i.e. they should display appropriate reliance (AR)" (§1, arXiv p. 2)
  - Nuance: "Maybe in such cases, the human should be seen less as a “judge” but instead more as a student of the AI." (§7, arXiv p. 16)
- Strength: **explicit**. The AoR metric (relative AI reliance, relative self-reliance) scores each human decision against a ground-truth label y_i (§3.2, p. 6), which makes P1.3 the measurement assumption. Nuance: the authors define AR by team performance (complementary team performance), not by truth per se, and §7 drops the "judge" role when the human learns from the AI.

### 3. Vasconcelos, Jörke, Grunde-McLaughlin, Gerstenberg, Bernstein & Krishna (2023), snowball seed
Vasconcelos, H., Jörke, M., Grunde-McLaughlin, M., Gerstenberg, T., Bernstein, M. S., & Krishna, R. (2023). Explanations Can Reduce Overreliance on AI Systems During Decision-Making. *Proceedings of the ACM on Human-Computer Interaction*, 7(CSCW1), Article 129.
- DOI: 10.1145/3579605 (arXiv 2212.06823v2)
- Access: **READ IN PART** (abstract, §1, Fig. 1, limitations; Studies 1–5 not read)
- Supports: **C1** (definition), **P1.3** (verification as the human's task)
- Quotes:
  - "Appropriate reliance occurs when the human accepts a correct AI prediction or corrects an incorrect AI prediction." (Fig. 1 caption, p. 129:2)
  - "the literature has repeatedly established that people are influenced by the AI and often accept incorrect decisions without verifying whether the AI was correct. This phenomenon is known as overreliance" (§1, p. 129:2)
  - Nuance: "Generative tasks often lack a “correct,” ground truth answer because of their open-ended nature." (Limitations, p. 129:30)
- Strength: **explicit** definition of C1, and the paper treats verification cost as the mechanism. The authors themselves fence the claim off from generative tasks and from tasks without a correct answer, which is close to the paper's own critique.

### 4. Fok & Weld (2024), snowball seed; strongest version of the argument
Fok, R., & Weld, D. S. (2024). In search of verifiability: Explanations rarely enable complementary performance in AI-advised decision making. *AI Magazine* (July 2024; volume and issue not checked against a record).
- DOI: 10.1002/aaai.12182
- Access: **READ IN FULL** (via Consensus full text; no page numbers, so locators are sections)
- Supports: **P1.3** and **C1** in the strongest form: the only useful aid to human judgment is one that lets the human verify correctness
- Quotes:
  - "we argue explanations are only useful to the extent that they allow a human decision maker to verify the correctness of the AI's prediction." (Abstract)
  - "Here, we refer to verification of a candidate answer as the process of determining its correctness." (§4)
  - Against the naive version: "It is impossible to know if one's reliance is 'appropriate' until after seeing the final result." (§5, on "outcome-graded reliance")
  - On the limit: "In contrast, tasks such as recidivism prediction and loan application evaluation, are examples of judgmental tasks, where no demonstrable (i.e., verifiable) solution may exist." (§6.4)
- Strength: **explicit and the strongest version**. Verification is the hinge of complementarity, and it is modelled on NP-style certificate checking (§4.1). Large nuance: the authors reject outcome-graded appropriate reliance as post hoc and nondeterministic and propose "strategy-graded reliance" (§5). They also confine verifiability to "intellective" tasks with demonstrable answers (Laughlin & Ellis 1986, §6.4). In effect they steelman C1 and draw its boundary in the same paper.

### 5. Kim, Vaughan, Liao, Lombrozo & Russakovsky (2025)
Kim, S. S. Y., Vaughan, J. W., Liao, Q. V., Lombrozo, T., & Russakovsky, O. (2025). Fostering Appropriate Reliance on Large Language Models: The Role of Explanations, Sources, and Inconsistencies. In *CHI Conference on Human Factors in Computing Systems (CHI '25)*. ACM.
- DOI: 10.1145/3706598.3714020 (arXiv 2502.08554v1)
- Access: **READ IN PART** (abstract, §1–2, §5–6; Study 1 and 2 methods and results not read)
- Supports: **P1.1** (in LLM form), **C1** (in LLM form), **P1.3** (sources as the means of checking)
- Quotes:
  - "Large language models (LLMs) can produce erroneous responses that sound fluent and convincing, raising the risk that users will rely on these responses as if they were correct." (Abstract, p. 1)
  - "Inaccurate LLM responses have the potential to mislead users, raising the risk that users will take actions based on the assumption that responses are correct" (§1, p. 1)
  - Nuance: "our studies were conducted in the context of objective question-answering and may not generalize to other contexts of LLM use (e.g., writing, idea generation, and task automation)." (§5.3)
- Strength: **explicit** for P1.1 and C1 applied to LLMs; the paper ties "taking actions" to correctness, which comes close to P1.2. Nuance: the authors confine the claims to objective QA, and they treat source-checking as one intervention among several, not as a norm of rationality.

### 6. Hicks, Humphries & Slater (2024)
Hicks, M. T., Humphries, J., & Slater, J. (2024). ChatGPT is bullshit. *Ethics and Information Technology* (June 2024; volume and article number not checked against a record). A correction exists: 10.1007/s10676-024-09785-3.
- DOI: 10.1007/s10676-024-09775-5 (CC BY 4.0)
- Access: **READ IN FULL** (via Consensus full text; locators are section titles)
- Supports: **P1.1**, the strongest philosophical statement
- Quotes:
  - "It's that they are not designed to represent the world at all; instead, they are designed to convey convincing lines of text." (§ "What is ChatGPT?")
  - "Like the human bullshitter, some of the outputs will likely be true, while others not. And as with the human bullshitter, we should be wary of relying upon any of these outputs." (§ "Bullshit? hallucinations? confabulations?")
  - "the inaccuracies show that it is bullshitting, even when it's right." (Conclusion)
- Strength: **explicit for P1.1, implicit at most for C1**. They prescribe wariness, not a verification procedure. Nuance for Roger: if even correct outputs are bullshit, a gatekeeper who admits verified-true outputs has not removed the problem the authors name (indifference to truth). Their argument may undercut C1 as much as it supports P1.1.

### 7. Wachter, Mittelstadt & Russell (2024)
Wachter, S., Mittelstadt, B., & Russell, C. (2024). Do large language models have a legal duty to tell the truth? *Royal Society Open Science*, 240197 (Crossref: Aug 2024; volume not checked).
- DOI: 10.1098/rsos.240197 (CC BY 4.0; PMC11303832)
- Access: **READ IN PART** (Abstract, §1, §2 incl. 2.1, §3 opening, §7; §4–6 legal survey not read)
- Supports: **P1.1** (explicit), **P1.2** (a commitment to ground truth for science and education), **P1.3** in part
- Quotes:
  - "LLMs are not designed to tell the truth in any overriding sense." (§1 Introduction)
  - "LLMs are incidental truth tellers. They produce accurate or truthful statements some percentage of the time [54]. True responses are an accident of probability and reinforcement via human feedback, not agency or a conception of truth or intent to tell the truth." (§2)
  - "While generating this content is quick and low-cost, identifying errors and misleading content requires independent expertise as well as the time and willingness to critically apply it." (§2.1)
  - "A full commitment to ground truth is essential for science and education to fulfil their important social role of advancing and applying knowledge." (§2.1)
- Strength: **explicit** on P1.1 and on the value of ground truth. Nuance: they place the duty on **providers**, not on users as gatekeepers (§7), and their account of truth is "procedural", not correspondence: "Our account of truth is procedural and focuses on epistemological requirements … without committing to a specific ontology" (§7). That makes them a partial ally and a partial counter-example.

### 8. Sobieszek & Price (2022)
Sobieszek, A., & Price, T. (2022). Playing Games with Ais: The Limits of GPT-3 and Similar Large Language Models. *Minds and Machines* (May 2022; volume and pages not checked).
- DOI: 10.1007/s11023-022-09602-0
- Access: **ABSTRACT ONLY** (Springer PDF blocked)
- Supports: **P1.1** (the plausibility/truth wording almost verbatim)
- Quote from the abstract (Consensus record): "We claim that these kinds of models cannot be forced into producing only true continuation, but rather to maximise their objective function they strategize to be plausible instead of truthful. This, we moreover claim, can hijack our intuitive capacity to evaluate the accuracy of its outputs." (Abstract)
- Strength: **explicit** P1.1. The second sentence bears on P1.3: human evaluation is itself compromised. A pre-ChatGPT anchor.

### 9. Lee & See (2004)
Lee, J. D., & See, K. A. (2004). Trust in Automation: Designing for Appropriate Reliance. *Human Factors*, 46(1), 50–80.
- DOI: 10.1518/hfes.46.1.50_30392 (Crossref also holds 10.1518/hfes.46.1.50.30392)
- Access: **ABSTRACT ONLY** (not OA)
- Supports: the genealogy of **C1**, through "appropriate reliance"; **P1.3** in part
- Quote: "Automation is often problematic because people fail to rely upon it appropriately." (Abstract)
- Secondary (read in Schemmer et al. 2023, §2, arXiv p. 3; I did not read it in Lee & See): Lee & See "do not define AR explicitly but provide examples of inappropriate reliance, such as “misuse and disuse are two examples of inappropriate reliance on automation that can compromise safety and profitability” [45, p. 50]."
- Strength: **partial**. In Lee & See, appropriateness means trust calibrated to the automation's capabilities across contexts, not case-by-case checking against truth; the case-level definition comes later (entries 1–3). Cite as origin, not as proponent of C1.

### 10. Augenstein, Baldwin, et al. (2024)
Augenstein, I., Baldwin, T., et al. [18 authors per the Consensus record] (2024). Factuality challenges in the era of large language models and opportunities for fact-checking. *Nature Machine Intelligence* (Aug 2024; volume and pages not checked; full author list still to be pulled from the record).
- DOI: 10.1038/s42256-024-00881-z (arXiv 2310.05189)
- Access: **ABSTRACT + EXCERPTS**
- Supports: **P1.1**, **P1.3** (fact-checking as the response)
- Quotes (Consensus excerpts):
  - "Thus, discerning fact from fiction in LLMgenerated content is difficult, and it is further complicated by the use of eloquent language and confident tone" (§1 Introduction; the Consensus text reads "LLMgenerated" without a hyphen)
  - From the abstract: "This makes fact-checking increasingly important."
- Strength: **explicit** P1.1. Their remedy mixes technical, regulatory and "AI literacy" measures, so the human gatekeeper is one part of their solution, not all of it.

### 11. Si, Goyal, Wu, Zhao, Feng, Daumé III & Boyd-Graber (2024)
Si, C., Goyal, N., Wu, S. T., Zhao, C., Feng, S., Daumé III, H., & Boyd-Graber, J. (2024). Large Language Models Help Humans Verify Truthfulness – Except When They Are Convincingly Wrong. In *Proceedings of NAACL-HLT 2024* (Vol. 1).
- DOI: 10.18653/v1/2024.naacl-long.81
- Access: **ABSTRACT + EXCERPTS**
- Supports: **P1.3**, **C1** (the human is the fact-checker)
- Quote (Abstract): "To help users make the right decisions about the information they get, LLMs should not only provide information but also help users fact-check it."
- Strength: **explicit** that the human is the final verifier of truth. Finding: users over-rely when the LLM explanation is wrong, so the gatekeeper is fallible.

### 12. Bearman, Tai, Dawson, Boud & Ajjawi (2024): education
Bearman, M., Tai, J., et al. [5 authors per the Consensus record; the other three still to be pulled] (2024). Developing evaluative judgement for a time of generative artificial intelligence. *Assessment & Evaluation in Higher Education* (Apr 2024).
- DOI: 10.1080/02602938.2024.2335321
- Access: **ABSTRACT + EXCERPTS**
- Supports: **C1** (in the education register: humans as arbiters of AI output), **P1.1** in part
- Quotes:
  - "We have a collective responsibility, as educators and learners, to ensure that humans do not relinquish their roles as arbiters of quality." (Abstract)
  - "This is not just a matter of 'hallucinations' - that is information that is clearly incorrect - but also the overall value of these outputs." (§ "Intersections between evaluative judgement and generative AI")
- Strength: **explicit on the arbiter role; partial on truth**. They widen the criterion from truth to "quality", and they say the relation "is more than just the application of human judgement to machine outputs" (Abstract). That makes them a model of a non-verificationist gatekeeper, useful as a contrast.

### 13. Literacy frameworks: Annapureddy, Fornaroli & Gática-Pérez (2025); Lau et al. (2026); Long & Magerko (2020)
- Annapureddy, R. R., Fornaroli, A., & Gática-Pérez, D. (2025). Generative AI Literacy: Twelve Defining Competencies. *Digital Government: Research and Practice*. DOI: 10.1145/3685680. **ABSTRACT + EXCERPTS**. Competency 6, "Ability to assess the output of generative AI tools", has the positive implication "Verify whether the generated content is relevant and useful for their purposes" (Table 3). The verification criterion here is relevance and usefulness, not truth: **partial**.
- Lau, G. R., Low, W. Y., et al. (2026). Understanding critical thinking in generative artificial intelligence use: Development, validation, and correlates of the critical thinking in AI use scale. *Computers in Human Behavior Reports*. DOI: 10.1016/j.chbr.2026.101103. **ABSTRACT ONLY**. "yet their fluency, opacity, and propensity to hallucinate mean that users must critically evaluate AI outputs rather than accept them at face value." The first factor of the scale is "Verification", and Study 6 scores "veracity judgement accuracy" in a chatbot fact-checking task (Abstract). **Explicit** on P1.1 → C1 as a measurable disposition.
- Long, D., & Magerko, B. (2020). What is AI Literacy? Competencies and Design Considerations. *CHI 2020*. DOI: 10.1145/3313831.3376727. **ABSTRACT ONLY**. The abstract asks "what competencies users need in order to effectively interact with and critically evaluate AI". **Partial**: this predates generative AI, and "critically evaluate AI" refers to the technology, not to output truth. Chee et al. 2024 (BJET, 10.1111/bjet.13556, excerpt) report that Long & Magerko's 17 competencies include "critically interpreting AI outputs" (secondary; not checked in the source).

### 14. Domain guidance in medicine: McGowan et al. (2023); Bhattacharyya et al. (2023)
- McGowan, A., Gui, Y., et al. (2023). ChatGPT and Bard exhibit spontaneous citation fabrication during psychiatry literature search. *Psychiatry Research*. DOI: 10.1016/j.psychres.2023.115334. **ABSTRACT ONLY**. "Our results underscore that output from conversational LLMs should be verified." (Abstract)
- Bhattacharyya, M., Miller, V. M., et al. (2023). High Rates of Fabricated and Inaccurate References in ChatGPT-Generated Medical Content. *Cureus*. DOI: 10.7759/cureus.39238. **ABSTRACT + EXCERPTS**. "Individuals are advised to verify medical information from reliable sources and avoid relying solely on artificial intelligence-generated content." (Abstract, Conclusions)
- Strength: **explicit, practitioner-grade** statements of P1.1 → C1. These are not careful theoretical work; they show the working assumption in the clinical literature, not a steelman.

### Authors who already resist or bound the gatekeeping model

These belong in the paper as evidence that the critique is already under way, or as limits the steelman must concede.

### 15. Chiou & Lee (2021): Lee revises calibration
Chiou, E. K., & Lee, J. D. (2021). Trusting Automation: Designing for Responsivity and Resilience. *Human Factors*. DOI: 10.1177/00187208211009995. **ABSTRACT ONLY**.
- Quote: "This relational framework stresses that the goal is not to maximize trust, or to even calibrate trust, but to support a process of trusting through automation responsivity." (Abstract, Results)
- Note: a co-author of the 2004 canonical source moves away from calibration as the goal and toward relational, interdependent trusting.

### 16. Ferrario, Facchini & Cabitza (2026)
Ferrario, A., Facchini, A., & Cabitza, F. (2026). Complementarity without ground truth? arXiv:2611.10893. **ABSTRACT ONLY** (Semantic Scholar record; it was a citing paper of Schemmer 2023).
- Quote: "Many human-AI interactions, including those where medical AI provides treatment recommendations, however, concern tasks other than predicting what obtains. Their relevant output concerns adequacy relative to a practical goal and depends on several evaluative dimensions." (Abstract)
- Note: replaces ground-truth labels with "context-dependent adequacy labels". This directly attacks P1.3 and C1 for non-predictive tasks. It is a preprint.

### 17. Vardi & Sedoc (2026)
Vardi, S., & Sedoc, J. (2026). Epistemic Warrant for LLM Recommendations: Characterizing the Basis for Reliance When Ground Truth Is Unavailable. arXiv:2609.04127. **ABSTRACT ONLY**.
- Proposes "epistemic warrant" and a "reliance certificate" for "assessing the scope of support for a particular LLM recommendation when ground truth is unavailable" (Abstract). It replaces truth-checking with warrant-checking. Preprint.

### 18. Haltaufderheide & Ranisch (2024): medicine
Haltaufderheide, J., & Ranisch, R. (2024). The ethics of ChatGPT in medicine and healthcare: a systematic review on Large Language Models (LLMs). *npj Digital Medicine*. DOI: 10.1038/s41746-024-01157-x. **ABSTRACT ONLY**.
- Quote: "Calls for ethical guidance and human oversight are recurrent. We suggest that the ethical guidance debate should be reframed to focus on defining what constitutes acceptable human oversight across the spectrum of applications." (Abstract)
- Note: documents the prevalence of the oversight demand (evidence for C1 as a working assumption) while calling the content of "oversight" undefined.

### 19. Müller, Plass & Holzinger (2027, in press)
Müller, H., Plass, M., & Holzinger, A. Beyond true/false in generative AI: Contextual agreement states for reliable statements in human–AI software work. *Information and Software Technology*. DOI: 10.1016/j.infsof.2026.108387. **RECORD ONLY** (no abstract in the Semantic Scholar record). The title signals an explicit move away from the binary true/false gate; read it before citing.

## Snowball notes

- **Schemmer et al. 2023 (forward):** Semantic Scholar `/citations` returned the 100 most recent citing papers. Three of them question the ground-truth premise directly: Ferrario et al. 2026, Vardi & Sedoc 2026 and Müller et al. 2027 (entries 16, 17, 19). Others are relevant to over-reliance but not to the premises (e.g., "The dependency trap", *HSSC* 2026, 10.1057/s41599-026-08959-2; "Limits of Interventions in AI-Assisted Decision Making", AIES 2026, 10.1609/aies.v9i4.43309), and I did not screen them further.
- **Vasconcelos et al. 2023 (forward):** 100 citing papers returned, filtered by title keywords (verif|truth|fact|oversight|literacy). Hits worth a second pass: "Is a human in the loop all you need? A systematic review of trust, oversight, and accountability in AI-assisted decision" (*Acta Psychologica* 2026, 10.1016/j.actpsy.2026.108146); "Ground Truth Bias in AI-Assisted Medical Annotation" (arXiv 2611.25924); "Epistemic Transfer in AI-Assisted Verification" (arXiv 2608.08882); "Trust and Fatigue Diverge in Predicting Verification Behavior…" (10.1145/3841580.3845716). Titles only; not read.
- **Fok & Weld 2024 (backward, from the text read):** Table 1 names the studies where explanations enabled verification (Feng & Boyd-Graber; González et al.; Vasconcelos et al.; Lee et al.; Bowman et al.). §6.4 rests on Laughlin & Ellis (1986), "Demonstrability and social combination processes on mathematical intellective tasks", *J. Exp. Soc. Psych.*, 10.1016/0022-1031(86)90022-3 (Crossref record confirmed). That paper's intellective/judgmental distinction could serve the paper as a boundary for Argument I. The forward snowball on Fok & Weld failed: Semantic Scholar did not resolve the DOI and the title search hit 429 three times.
- **Schoeffer et al. 2025 (backward):** the "last line of defense against AI failures" phrase is attributed to Passi & Vorvoreanu (2022). Crossref finds only the later handbook chapter: Passi, S., Dhanorkar, S., & Vorvoreanu, M., "Addressing Overreliance on AI", *Handbook of Human-Centered AI* (10.1007/978-981-97-8440-0_98-1, 2025; 10.1007/978-981-95-3658-0_98, 2026). Neither was read.
- **Other database records found but not entered:** Bansal et al. 2021 CHI, "Does the Whole Exceed its Parts?" (10.1145/3411764.3445717), the origin of "complementary performance"; Buçinca, Malaya & Gajos 2021, "To Trust or to Think" (10.1145/3449287); Parasuraman & Riley 1997 (10.1518/001872097778543886); Benda et al. 2021 *JAMIA*, "Trust in AI: why we should be designing for APPROPRIATE reliance" (10.1093/jamia/ocab238); Ibrahim et al. 2026 AIES, "Measuring and Mitigating (Over)reliance…" (10.1609/aies.v9i2.43225); Jain et al. 2026 FAccT, "Human-AI Complementarity: A Goal for Amplified Oversight" (10.1145/3805689.3812308). The last one frames "fact-verification of AI outputs" as the oversight problem and is a good candidate for an extra entry once read. Fisher 2024, "Large language models and their big bullshit potential" (10.1007/s10676-024-09802-5), argues LLMs "need not bullshit, given appropriate guardrails" (abstract) and counters Hicks et al. on P1.1.

## Unverified leads

- Passi & Vorvoreanu (2022), the Microsoft "Overreliance on AI: Literature review" report quoted by Schoeffer et al.: no database record found (Crossref returns only the later handbook chapter).
- Volume, issue and page details are omitted where no record was retrieved (entries 4, 6, 7, 8, 10, 12), and the full author lists are missing for entries 10 and 12. Pull them from Crossref before they enter a bibliography.
- Lee & See 2004 body text: the claim that their "appropriate reliance" is calibration across contexts rather than case-level truth-checking is my reading, supported only by the abstract and by Schemmer's secondary quotation. Read the source before relying on it.
- Professional guidance (ABA Formal Opinion 512 on generative AI; the ICMJE and COPE statements on AI) probably states C1 in its strongest institutional form ("lawyers must verify"). I did not search for or retrieve any of it, so all of it is unverified.
- Passi/Vorvoreanu-style industry guidance (Microsoft, Google "double-check" features): Wachter et al. Table 1 quotes Gemini's "double-check its responses" and Bing's "Use your own judgement and double check the facts before making decisions" from provider pages. These are provider disclaimers quoted secondhand in Wachter et al.; I did not verify them against the provider pages.
