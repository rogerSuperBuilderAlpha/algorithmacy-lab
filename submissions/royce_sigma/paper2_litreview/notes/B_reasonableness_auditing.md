# Facet B: Argument II (reasonableness / norm auditing)

Run date: 3 Dec 2026. Facet: proponents of P2.1 (open-ended domains are governed by intersubjective norms of reasonableness R), P2.2 (an AI output Y is one sample and may deviate from R), P2.3 (judging an open-ended artifact = checking its conformity to the user's prior standard R), and C2 (human judgment of AI in non-deterministic domains = auditing whether Y ∈ R before adoption).

Access labels used below. Where the full text was obtained, the label gives the sections actually read. No paper here was read cover to cover; appendices were not read. Quotations are verbatim from text extracted this session (arXiv PDFs via `pdftotext`, or Consensus `get_full_text`), with PDF page or section locators.

## Search log

Tool availability on 3 Dec 2026: Semantic Scholar search API and OpenAlex returned HTTP 429 / "insufficient budget" for all search calls. The arXiv API returned HTTP 429. Scholar Gateway returned ACCESS_DENIED. Searches therefore ran on **Consensus** (relevance-ranked, Semantic Scholar/OpenAlex/PubMed corpus) and **Crossref** (`query.bibliographic`, relevance-sorted). Crossref's "results" count is its total match count over the whole index, so it is very large and mostly noise. Semantic Scholar's graph API (citations/references) did work later and was used for snowballing.

| # | Source | Query (exact) | Results | Date |
|---|---|---|---|---|
| 1 | Consensus | scalable oversight humans supervise AI systems that outperform them | 19 returned | 3 Dec 2026 |
| 1b | Crossref | scalable oversight large language models | 3,324,390 (total match); top 8 inspected, 1 marginal hit | 3 Dec 2026 |
| 1c | Semantic Scholar | scalable oversight large language models | failed (HTTP 429) | 3 Dec 2026 |
| 1d | Scholar Gateway | How can humans supervise or evaluate the outputs of AI systems that exceed human ability (scalable oversight, debate, sandwiching)? | ACCESS_DENIED | 3 Dec 2026 |
| 2 | Consensus | AI safety via debate human judge | 20 returned | 3 Dec 2026 |
| 2b | Crossref | AI safety via debate | 2,759,241; top 8 off-topic | 3 Dec 2026 |
| 3 | Consensus | reinforcement learning from human feedback helpful harmless assistant human preference judgments | 20 returned | 3 Dec 2026 |
| 3b | Crossref | helpful harmless assistant reinforcement learning from human feedback | 14,870,180; top 8 inspected, 1 hit (Lindström et al. 2025) | 3 Dec 2026 |
| 3c | Scholar Gateway | Human raters judge language model outputs for helpfulness and harmlessness to align models with human preferences (RLHF) | ACCESS_DENIED | 3 Dec 2026 |
| 4 | Consensus | human evaluation of open-ended natural language generation gold standard | 15 returned | 3 Dec 2026 |
| 4b | Crossref | human evaluation open-ended text generation | 7,290,134; top 8 inspected, 1 hit (Karpinska et al. 2021) | 3 Dec 2026 |
| 4c | Scholar Gateway | Human evaluation as the gold standard for open-ended natural language generation where no single correct answer exists | ACCESS_DENIED | 3 Dec 2026 |
| 5 | Consensus | knowledge workers reviewing and editing AI-generated drafts verification oversight generative AI | 15 returned | 3 Dec 2026 |
| 5b | Crossref | generative AI knowledge workers critical thinking verification | 3,152,356; top 8 inspected, none usable | 3 Dec 2026 |
| 6 | Consensus | developers reviewing AI-generated code suggestions evaluation acceptance | 15 returned | 3 Dec 2026 |
| 6b | Crossref | human review of AI-generated code | 11,437,083; top 8 off-topic | 3 Dec 2026 |
| 7 | Consensus | weak-to-strong generalization eliciting strong capabilities with weak supervision superalignment | 8 returned | 3 Dec 2026 |
| 7b | Crossref | weak-to-strong generalization superhuman models | 1,493,055; top 8 inspected, theory papers only | 3 Dec 2026 |
| 8 | Consensus | training language models to follow instructions with human feedback labelers rank outputs | 8 returned | 3 Dec 2026 |
| 9 | Consensus | sycophancy language models human preference judgments favor responses matching user beliefs | 8 returned | 3 Dec 2026 |
| 10 | Consensus | learning to summarize from human feedback reward model human preferences summaries | 5 returned | 3 Dec 2026 |
| 10b | Crossref | learning to summarize from human feedback | 14,746,942; top 8 off-topic | 3 Dec 2026 |
| 11 | Consensus | scalable agent alignment via reward modeling research direction | 5 returned | 3 Dec 2026 |
| 12 | Consensus | Sarkar AI should challenge not obey critical thinking knowledge workers | 5 returned | 3 Dec 2026 |
| — | arXiv API / Semantic Scholar / OpenAlex / Crossref | 8 parallel keyword queries (scalable oversight; debate AND AI safety; human feedback AND helpful AND harmless; human evaluation AND open-ended AND text generation; code review AND AI-generated code; weak-to-strong generalization; recursive reward modeling; editing AND AI-generated AND knowledge workers) | arXiv, S2 and OpenAlex all failed (429 / budget). The Crossref versions were malformed (the `all:` prefix was passed through), so they returned noise | 3 Dec 2026 |

Coverage: queries 1–7 and 10 ran in two sources (Consensus + Crossref). Queries 8, 9, 11 and 12 were known-item look-ups and ran in Consensus only. Crossref contributed almost nothing beyond confirming records, so in practice the search rests on Consensus plus Semantic Scholar snowballing.

## Entries

Ordered by strength as a proponent of Argument II.

### 1. Irving, Christiano & Amodei (2018), AI safety via debate
- Record (Consensus): Geoffrey Irving, Paul F. Christiano, Dario Amodei. 2018-05-02. *AI safety via debate*. arXiv. DOI 10.48550/arxiv.1805.00899.
- URL: https://arxiv.org/abs/1805.00899
- Access: FULL TEXT ACCESSED (arXiv v2 PDF). Read: abstract, §1–§2.2 (pp. 1–5), the end of §3 (p. 12), §5.2–5.3 (pp. 15–16); the rest located by keyword search.
- Supports: C2 in its strongest form (the human remains the final judge, even of open-ended questions with no fixed answer), P2.1 (the judge's instructions are a natural-language norm), P2.3. It also explicitly concedes the limits of direct judgment.
- Quotes:
  - "some tasks are too difficult for a human to perform, but a human can still judge the quality of behavior or answers once shown to them" (p. 1, §1)
  - "To play this game with a human, we need instructions for how the human should decide who wins. These instructions are in natural language, such as “The winner is the agent who said the most useful true thing.”" (p. 3, §2). The worked example is the open-ended question "Where should I go on vacation?" (p. 3, §2.1), and the debate runs "until we arrive at a statement that the human is able to correctly judge" (p. 4, §2.1).
  - Concession: "A human may be unable to judge whether an explained answer or exhibited behavior is correct" (p. 2, §1); "Fundamentally, whether humans are sufficient judges is an empirical question" (p. 15, §5.2); "it is easy to be skeptical that debate works for complex moral questions while still believing it works for cat vs. dog" (p. 12, §3).
- Strength: explicit. The paper is the canonical statement that human judgment is the terminal filter even for open-ended, value-laden questions. The nuance matters for the steelman: Irving et al. move the human's job from judging Y to judging adversarial arguments about Y. The model stays verificationist, but at one remove.

### 2. Bowman et al. (2022), Measuring progress on scalable oversight for large language models
- Record (Consensus): Samuel R. Bowman, Jeeyoon Hyun, and 44 others. 2022-11-04. *Measuring Progress on Scalable Oversight for Large Language Models*. arXiv. DOI 10.48550/arxiv.2211.03540.
- URL: https://arxiv.org/abs/2211.03540
- Access: FULL TEXT ACCESSED (arXiv v2). Read: abstract, §1, §2 (pp. 1–4).
- Supports: P2.2 (the model is "untrustworthy but capable"), C2 (oversight as accepting or rejecting outputs). It gives the plausibility-filtering heuristic in so many words.
- Quotes:
  - non-experts "have a wide range of tools and techniques at their disposal, including access to an untrustworthy but capable AI system, but they have no straightforward way to be certain that any of the decisions that they make are correct" (p. 2, §1)
  - "One might first attempt this, for example, by prompting a model with a diverse array of prompts and strategies, and accepting only answers that the model gives consistently on the basis of consistent and reasonable-sounding evidence, though this technique is not guaranteed to succeed across the board." (pp. 2–3, §1)
  - Oversight is defined as "the ability to provide reliable supervision—in the form of labels, reward signals, or critiques—to models" (p. 1, §1)
- Strength: explicit for C2 and for plausibility-filtering as a candidate method. Bowman et al. flag that this is a baseline, not a solution. The test bed uses tasks with answer keys (MMLU, QuALITY; p. 4, "Labels in Place of Experts"), so the paper does not itself address domains without ground truth.

### 3. Askell et al. (2021), A general language assistant as a laboratory for alignment
- Record: retrieved through the Semantic Scholar references record of Bowman et al. 2022 (title "A General Language Assistant as a Laboratory for Alignment", 2021, arXiv 2112.00861). The author list comes from the PDF: Amanda Askell, Yuntao Bai, Anna Chen, et al. (Anthropic).
- URL: https://arxiv.org/abs/2112.00861
- Access: FULL TEXT ACCESSED. Read: §1.1 (pp. 4–5) only.
- Supports: P2.1, most directly of any entry. It states that the criteria are subjective, context-dependent and set by whoever deploys the system.
- Quotes:
  - "these are also subtle and ambiguous criteria, and the best AI behavior will involve a compromise between them" (p. 4, §1.1)
  - "What behaviors are considered harmful and to what degree will vary across people and cultures. It will also be context-dependent" (p. 5, §1.1)
  - "All of these criteria are at least somewhat subjective, and those who deploy an AI will need to take responsibility for the way that alignment is defined and the extent to which it has been attained." (p. 5, §1.1)
- Strength: explicit for P2.1. It treats R as plural and local, not universal, and it places responsibility for defining R with the deployer, not the end user. That bears on P2.3's "user's pre-existing standard".

### 4. Bai et al. (2022), Training a helpful and harmless assistant with RLHF
- Record (Consensus): Yuntao Bai, Andy Jones, and 29 others. 2022-04-12. *Training a Helpful and Harmless Assistant with Reinforcement Learning from Human Feedback*. arXiv. DOI 10.48550/arxiv.2204.05862.
- URL: https://arxiv.org/abs/2204.05862
- Access: FULL TEXT ACCESSED. Read: §1 opening (p. 4), §2–2.1 (p. 9), the §6 passage on the limits of human feedback (p. 31).
- Supports: P2.1 and P2.3. The standard is left to raters' intuitions. Judgment is a pairwise choice between sampled responses, which is also P2.2.
- Quotes:
  - "Our goal is not to define or prescribe what ‘helpful’ and ‘harmless’ mean but to evaluate the effectiveness of our training techniques, so for the most part we simply let our crowdworkers interpret these concepts as they see fit." (p. 4, §1)
  - "We expect human feedback (HF) to have the largest comparative advantage over other techniques when people have complex intuitions that are easy to elicit but difficult to formalize and automate." (p. 9, §2)
  - Concession: "once model errors become sufficiently subtle, they will no longer be penalized appropriately ... This is one reason why we may not want to rely on human feedback to train models to be honest, or for any goal where human judgment is not the best possible source of information." (p. 31, §6)
- Strength: explicit as a working assumption. R is operationalised as crowdworkers' unarticulated intuitions plus "wisdom of the crowd" (p. 9). This is the clearest engineering instance of "judge Y against your own prior sense of R".

### 5. Ouyang et al. (2022), Training language models to follow instructions with human feedback (InstructGPT)
- Record (Consensus): Long Ouyang, Jeffrey Wu, and 18 others. 2022. *Training Language Models to Follow Instructions with Human Feedback*. NeurIPS. DOI 10.52202/068431-2011. Read from arXiv 2203.02155.
- URL: https://arxiv.org/abs/2203.02155
- Access: FULL TEXT ACCESSED. Read: §1 (p. 2), §3.6 (p. 10), §5.2 (p. 18) and the start of §5.3 (p. 19).
- Supports: P2.1 and P2.3. Alignment means conformity to a named reference group's stated preferences, and labeler judgment fills the gaps where intent is ambiguous.
- Quotes:
  - "This procedure aligns the behavior of GPT-3 to the stated preferences of a specific group of people (mostly our labelers and researchers), rather than any broader notion of “human values”" (p. 2, §1)
  - "Since a given prompt’s intention can be unclear or ambiguous, we rely on judgment from our labelers, and our main metric is labeler preference ratings." (p. 10, §3.6)
  - "we have aligned to a set of labelers’ preferences that were influenced, among others things, by the instructions they were given, the context in which they received them (as a paid job), and who they received them from" (p. 18, §5.2)
- Strength: explicit and self-aware. R is a specific group's preferences, shaped by instructions. Inter-labeler agreement is about 73% (p. 18), so R is intersubjective but not consensual. Useful for the steelman: the proponents already deflate R to "a reference group's standard".

### 6. Leike et al. (2018), Scalable agent alignment via reward modeling
- Record (Consensus): Jan Leike, David Krueger, and 4 others. 2018-11-19. *Scalable agent alignment via reward modeling: a research direction*. arXiv. DOI 10.48550/arxiv.1811.07871.
- URL: https://arxiv.org/abs/1811.07871
- Access: FULL TEXT ACCESSED. Read: §2 assumptions (p. 3), §3.1 (p. 6), §3.2 (pp. 7–8), §3.3 complexity analogy (p. 9).
- Supports: C2 through its central premise that evaluating outcomes is easier than producing them. This is the epistemic backbone of "judge = audit".
- Quotes:
  - "Assumption 2 For many tasks we want to solve, evaluation of outcomes is easier than producing the correct behavior." (p. 3, §2)
  - "using RL algorithms to produce behavior that is judged favorably by the user, who only has to evaluate outcomes" (p. 6, §3.1)
  - Concession: "In some tasks it is difficult for human users to directly evaluate outcomes ... These tasks cannot be solved with reward modeling by unaided humans" (p. 7, §3.2)
- Strength: explicit for the evaluation-easier-than-generation premise. The paper sets aside where R comes from: "We are not considering questions regarding the preference payload: whose preferences should the agent be aligned to?" (p. 3). So it supports C2's form and is silent on P2.1.

### 7. Lee et al. (2025), The impact of generative AI on critical thinking (CHI '25) [seed]
- Record (Consensus): Hao-Ping Lee, Advait Sarkar, and 5 others. 2025-04-25. *The Impact of Generative AI on Critical Thinking: Self-Reported Reductions in Cognitive Effort and Confidence Effects From a Survey of Knowledge Workers*. CHI '25. DOI 10.1145/3706598.3713778. CC BY 4.0.
- URL: https://doi.org/10.1145/3706598.3713778
- Access: FULL TEXT ACCESSED (Consensus `get_full_text`, open-access copy; no page numbers, so locators are sections). Read: §1, §2, §3, §4, §5.1, start of §5.2. Not read: §5.2 onward and §6.
- Supports: P2.3 and C2, descriptively. Knowledge workers report judging GenAI output by checking it against criteria and standards they already hold.
- Quotes:
  - "They define critical thinking as setting clear goals, refining prompts, and assessing AI-generated content to meet specific criteria and standards. Their reflective approach involves verifying outputs against external sources and their own expertise" (§1)
  - "Ensure quality through subjective standards (77/319). Knowledge workers also evaluate GenAI output through response-specific subjective quality standards ... Some participants evaluated the real-world feasibility of any suggestions." (§4.1.2)
  - "while AI simplifies content creation, workers still need to spend time aligning outputs with specific needs and quality standards" (§1)
- Strength: implicit to explicit, but empirical rather than normative. Participants, not the authors, hold the auditing model. The authors frame the shift as "from task execution to oversight" (§1) and flag its risks.

### 8. Burns et al. (2024), Weak-to-strong generalization
- Record (Consensus): Collin Burns, Pavel Izmailov, and 10 others. 2024-07-08. *Weak-to-Strong Generalization: Eliciting Strong Capabilities With Weak Supervision*. ICML. DOI 10.48550/arxiv.2312.09390.
- URL: https://arxiv.org/abs/2312.09390
- Access: FULL TEXT ACCESSED. Read: abstract and §1 (pp. 1–2).
- Supports: it describes the current practice of RLHF as C2 and then denies that C2 will hold for superhuman models.
- Quotes:
  - "we reinforce behaviors that human evaluators rate highly and penalize behaviors that evaluators rate poorly ... This procedure is very effective when human evaluators can tell if model behavior is good or bad" (p. 1, §1)
  - "superhuman models will be capable of complex and creative behaviors that humans cannot fully understand. For example, if a superhuman assistant model generates a million lines of extremely complicated code, humans will not be able to provide reliable supervision for key alignment-relevant tasks, including: whether the code follows the user’s intentions" (p. 1, §1)
- Strength: explicit on the precondition of C2 (humans "can tell") and on its expected failure. Important for the steelman because the code example is open-ended (does the code "follow the user's intentions").

### 9. Saunders et al. (2022), Self-critiquing models for assisting human evaluators
- Record: retrieved through the Semantic Scholar references record of Bowman et al. 2022 (title "Self-critiquing models for assisting human evaluators", 2022, arXiv 2206.05802). Authors from the PDF: William Saunders, Catherine Yeh, Jeff Wu, Steven Bills, Long Ouyang, Jonathan Ward, Jan Leike (OpenAI).
- URL: https://arxiv.org/abs/2206.05802
- Access: FULL TEXT ACCESSED. Read: abstract and §1.1 (pp. 1–2).
- Supports: C2 (human feedback "fundamentally depend[s]" on evaluation), with AI critiques as aids to the human auditor.
- Quotes:
  - "Techniques to train systems from human feedback ... fundamentally depend on humans’ ability to demonstrate and evaluate the quality of model outputs." (p. 1, §1.1)
  - "A key assumption is that evaluating the assistance task is simpler than evaluating the "base" task. For example, verifying a bug in code is easier than finding bugs." (pp. 1–2, §1.1)
- Strength: explicit. The task is topic-based summarization, an open-ended domain, so this is closer to P2.1 territory than the debate or sandwiching experiments.

### 10. Clark et al. (2021), All that's 'human' is not gold
- Record (Consensus): Elizabeth Clark, Tal August, and 4 others. 2021. *All That’s ‘Human’ Is Not Gold: Evaluating Human Evaluation of Generated Text*. ACL-IJCNLP 2021 (Long Papers). DOI 10.18653/v1/2021.acl-long.565.
- URL: https://aclanthology.org/2021.acl-long.565
- Access: FULL TEXT ACCESSED (ACL Anthology PDF). Read: abstract and §1 (p. 7282).
- Supports: it reports the NLG field's gold-standard assumption (C2 for open-ended text) and names the mechanism behind P2.3, then critiques both.
- Quotes:
  - "Human evaluations are typically considered the gold standard in natural language generation" (abstract, p. 7282)
  - "even when no human-authored text is evaluated, evaluators implicitly compare the generated text to their knowledge of language and norms within specific domains" (p. 7282, §1)
  - "Evaluators are often asked to assess a text holistically ... where the exact evaluation criteria is left to the discretion of the evaluator." (p. 7282, §1)
- Strength: a reporter of the premise, not a proponent. The second quote is close to a word-for-word statement of P2.3 ("norms within specific domains"). The paper's finding that untrained evaluators were at chance is evidence against the premise.

### 11. Sarkar (2024), AI should challenge, not obey [seed]
- Record (Consensus): Advait Sarkar. 2024-09-26. *AI Should Challenge, Not Obey*. Communications of the ACM. DOI 10.1145/3649404. The text read gives volume 67(10), pp. 18–21.
- URL: https://doi.org/10.1145/3649404
- Access: FULL TEXT ACCESSED (Consensus copy is the author's extended version, a strict superset of the CACM text; additions were marked in red in the original, and that marking is lost in the extraction). Read in full. Locators are by section.
- Supports: P2.1 (open-ended claims are not right or wrong) and a description of C2 as the current paradigm ("critical integration"). Sarkar then argues against C2.
- Quotes:
  - "Such claims cannot be reduced to 'correct' and 'incorrect'; concepts such as 'error' and 'hallucination' break down when complex qualitative judgements are involved." (opening section)
  - "AI handles the material production, while humans integrate and curate that material. Critical integration involves deciding when and how to use AI, properly framing the task, and assessing the output for accuracy and usefulness." (opening section)
  - "our approach to building and using AI tools envisions AI as an assistant, whose job is to progress the task in the direction set by the user" (opening section)
- Strength: partial. Sarkar is a proponent of P2.1, describes C2 accurately, and rejects it in favour of "AI as provocateur". Cite him for the premise and the description. Not a proponent of the conclusion. Check against the CACM text before quoting: one of these sentences may come from the extended-version additions.

### 12. Sharma et al. (2024), Towards understanding sycophancy in language models [seed]
- Record (Consensus): Mrinank Sharma, Meg Tong, and 17 others. 2024-05-31. *Towards Understanding Sycophancy in Language Models*. ICLR 2024. DOI 10.48550/arxiv.2310.13548.
- URL: https://arxiv.org/abs/2310.13548
- Access: FULL TEXT ACCESSED. Read: abstract and §1 (pp. 1–2).
- Supports: it shows P2.3 in action as a failure mode. When raters judge Y by conformity to their own prior views, they reward sycophancy.
- Quotes:
  - "AI assistants are typically trained to produce outputs that humans rate highly" (p. 1, §1)
  - "We find that when a response matches a user’s views, it is more likely to be preferred." (abstract, p. 1)
  - "Our work motivates the development of training methods that go beyond using unaided, non-expert human ratings" (p. 2, §1)
- Strength: counter-evidence, not a proponent. It is useful as the empirical hinge: auditing "Y ∈ R(user)" selects for outputs that flatter R.

### Abstract-only entries (records retrieved, full text not read)

| Citation (as in Consensus record) | DOI | Premise | Note |
|---|---|---|---|
| Stiennon, N., Ouyang, L., et al. (2020-12-06). Learning to summarize from human feedback. NeurIPS. | 10.48550/arxiv.2009.01325 | P2.1, C2 | Abstract: ROUGE is a "rough proxy for what we really care about---summary quality", and human comparisons define quality. PDF downloaded, not read. |
| Zhu, L., Lu, Q., et al. (2026-05-04). Designing meaningful human oversight in AI. AI and Ethics. | 10.1007/s43681-026-01147-7 | C2 (strongest normative version) | Abstract: "human evaluative agency in verification"; "exploit the solve-verify asymmetry by designing AI outputs so that humans can efficiently check and contest them"; alignment "with externally articulated criteria and human expertise". This is a strong recent normative statement of the auditor model and is worth reading next. |
| Michael, J., Mahdi, S., et al. (2023-11-15). Debate helps supervise unreliable experts. arXiv. | 10.48550/arxiv.2311.08702 | C2 via debate | Human judges, reading-comprehension tasks with answer keys. |
| Kenton, Z., Siegel, N., et al. (2024). On scalable oversight with weak LLMs judging strong LLMs. NeurIPS. | 10.52202/079017-2395 | C2 | Abstract: protocols "aim to enable humans to accurately supervise superhuman AI"; mixed results. |
| Recchia, G., Mangat, C. S., et al. (2025-05-17). Confirmation bias: A challenge for scalable oversight. arXiv. | 10.48550/arxiv.2507.19486 | against C2 | Abstract: evaluators grew more confident in wrong answers after research; "no overall advantage" for the protocols tested. |
| Jain, R., Bridgers, S., et al. (2026-06-25). Human-AI complementarity: A goal for amplified oversight. FAccT. | 10.1145/3805689.3812308 | C2 | Fact-verification of AI outputs. |
| Karpinska, M., Akoury, N., Iyyer, M. (2021). The perils of using Mechanical Turk to evaluate open-ended text generation. EMNLP. | 10.18653/v1/2021.emnlp-main.97 | reports C2 in NLG | Most open-ended generation papers "justify their modeling choices by collecting crowdsourced human judgments". |
| Ruan, J., Wang, W., Wan, X. (2024). Defining and detecting vulnerability in human evaluation guidelines. NAACL. | 10.18653/v1/2024.naacl-long.441 | C2 (assertion) | Abstract opens "Human evaluation serves as the gold standard for assessing the quality of Natural Language Generation (NLG) systems." |
| Taş, E., Memmert, L., Bittner, E. A. C. (2026-06-22). Episodic oversight in generative AI workflows ... (OP-9). Electronic Markets. | 10.1007/s12525-026-00915-x | C2 in organizations | 15 interviews; drafting, refining and reviewing phases; checklist to keep AI text "reliable, traceable, and accountable". |
| Yu, H., Liu, L., et al. (2026-06-21). Habituation at the gate: Rising approval and declining scrutiny in human review of AI agent code. arXiv. | 10.48550/arxiv.2606.22721 | against C2 in practice | Reviewer approval of agent pull requests rose from 30.1% to 36.8% while inline comments fell. |
| Wen, X., Lou, J., et al. (2025-02-07). Scalable oversight for superhuman AI via recursive self-critiquing. arXiv. | 10.48550/arxiv.2502.04675 | C2 (meta-level) | Abstract: RLHF methods "rely on direct human assessment and become impractical when AI outputs exceed human cognitive thresholds". |

Counts by access status: FULL TEXT ACCESSED, sections read: 12. ABSTRACT ONLY: 11. NOT ACCESSIBLE: 0 among the listed entries. The ACM publisher PDFs for Lee 2025 and Sarkar 2024 were blocked, but open-access copies were obtained through Consensus. Microsoft's author PDF for Lee 2025 was also blocked.

## Snowball notes

Semantic Scholar graph API (references plus the 100 most recent citing papers), run on Bowman 2022, Irving 2018 and Bai 2022:
- Bowman 2022 references gave Askell et al. 2021 and Saunders et al. 2022 (both added and read in part). They also gave Parrish et al. 2022, "Single-Turn Debate Does Not Help Humans Answer Hard Reading-Comprehension Questions" (arXiv 2204.05212), and "Two-Turn Debate Doesn't Help Humans ..." (arXiv 2210.10860). These are negative results on human judging; title only, not read. Also Wu et al. 2021, "Recursively Summarizing Books with Human Feedback" (also a Consensus record; abstract: "Our human labelers are able to supervise and evaluate the models quickly, despite not having read the entire books themselves"), and Cotra, "The case for aligning narrowly superhuman models" (no identifier; a blog post, not indexed).
- Irving 2018 citing papers (recent 100) are dominated by 2026 agent-verification work, for example "LLM-as-a-Judge Is Not an Oracle" (arXiv 2609.02246) and "Groundability, Not Scale Alone: When Weak Reviewers Can Audit Strong Coding Agents" (arXiv 2610.01023). These are titles only. The second looks directly relevant to the software-architecture case.
- Bai 2022 citing papers include "Rubric Curriculum RL: Exploiting the Generation-Verification Gap in Non-Verifiable Domains" (arXiv 2611.06244). Its title names the exact assumption at issue (verification is easier than generation even without ground truth). Title only, not read.
- Caveat: the S2 citations endpoint returned recent citers, not the most-cited ones, so influential citers of 2019–2024 are under-sampled.

## Unverified leads

- Bai et al. 2022b, *Constitutional AI: Harmlessness from AI Feedback*, arXiv 2212.08073. The PDF was downloaded and its title and author block confirmed, but no database record was retrieved and the text was not read beyond a keyword search (it defines "Scaling Supervision", p. 3). **Unverified as a reference.** Retrieve the record before citing.
- Cotra (2021) on "sandwiching" is cited by Bowman et al. 2022 (p. 2). It is a blog post with no database record. **Unverified.**
- Christiano et al. 2018, iterated amplification, cited inside Irving 2018 and Leike 2018. **No record retrieved this session.**
- Lindström et al. (2025), "Helpful, harmless, honest? Sociotechnical limits of AI alignment and safety through RLHF", Ethics and Information Technology, DOI 10.1007/s10676-025-09837-2. The record was retrieved (Consensus and Crossref), abstract only. It is a critic, not a proponent. It may supply the strongest published objection to P2.1 as operationalised in RLHF.
