# Brief for a Gemini Deep Research run: Royce Σ series, Paper 2

Written 3 Dec 2026 by Claude from SYNTHESIS.md §5–7 and SEARCH_LOG.md. Paste everything below the line
into Gemini. What Gemini returns counts as **leads only**. A lead enters the bibliography only after
it has been fetched, checked against a database record and hand-checked, as in the first run.

---

## Who this is for, and what I need

I am writing a philosophy-of-technology paper. Its working title is "Who Guards the Border? The
Verificationist Position, Steelmanned". It is the second paper in a series. The first paper, "Beyond the
Epistemic Customs Officer: Josiah Royce's System Σ and the Interpretive Architecture of Human-AI
Judgment" (arXiv), argued against what it called the verificationist account of human judgment over
AI outputs. That account has three arguments:

- **Argument I (truth gatekeeping).** The human checks the AI's output against the facts and accepts
  it only if it is correct.
- **Argument II (reasonableness auditing).** Where there is no single correct answer, the human checks
  the output against a norm of reasonableness.
- **Argument III (terminal ratification).** The AI compresses the options to one recommendation; the
  human, as principal, ratifies it or vetoes it and so keeps the decision.

The second paper states this position in its strongest form before arguing against it. My first
search found that all three arguments rest on one premise: that evaluating an output is easier than
producing it (Leike et al. 2018 state it as Assumption 2). It also found that the proponents limit
their own claims. They verify only where an answer can be shown to be correct, judge arguments where
it cannot, and require that the veto be meaningful.

I already hold the 39 works in the appendix; do not return them. Four databases were unreachable in
my first run: OpenAlex, Semantic Scholar, arXiv search and PhilPapers. **Search those first.**
Evidence that weakens my reading counts as much as evidence that supports it.

## Rules for this run (please follow all of them)

1. **No reference without a record.** Give a DOI, arXiv id, ISBN or stable URL for every work. If you
   cannot find one, write "no record found" and do not list the work as a source.
2. **Say what you read.** Mark each work *full text read*, *abstract only* or *metadata only*. Do not
   describe the findings of a work you did not open as if you had read it.
3. **Quote exactly, with a locator.** Each quotation is verbatim and carries a page number, or a
   section number where the source has no pages. Report each number (N, r, d, percentages, CIs, p)
   exactly as printed, with its table or page.
4. **Label your inferences.** Where you judge how a work bears on my argument, mark it "my reading".
5. **Report contrary results.** Give a null result, a reversal or a failed replication the same space
   as a positive one.
6. **Prefer primary sources to reviews.** Where a review is the only route to a claim, name the
   primary studies it rests on.
7. **Give the version.** Say whether you read the version of record, an author manuscript or a
   preprint, and name the venue if a preprint has since been published.
8. **Novelty statements** take the form "I found no work that … in [databases, date]". Never write
   "no one has".
9. **Date positions.** A position belongs to a dated text. Do not merge an author's statements from
   different years.

Do not reproduce long passages. I need records and locators so that I can read the sources myself.

## The questions

### Q1. Has anyone named this model of judgment and argued against it? (novelty check)

I found no work that names a "verificationist", "epistemic gatekeeper", "epistemic customs officer"
or "generate-then-verify" model of human judgment over AI outputs and critiques the model itself.
That check covered Consensus, Crossref, web search and OpenCitations on 3 Dec 2026. The nearest
works I found are Sarkar (2024, held), who criticises the produce-then-check workflow without naming
a model of judgment, and Razeghi (2026, arXiv 2609.00334), who uses hermeneutics yet still endorses
human verification.

- **Counts:** any work, in any field (philosophy, HCI, law, STS, education, organisation studies),
  that names this account of judgment and criticises it as an account. Work that criticises how well
  people perform oversight does not count: that critique is already held (Green, Laux, Elish).
- **Also search:** "verification paradigm", "human as verifier", "human-as-checker",
  "oversight as verification", "evaluative judgement" against AI, "judgment cannot be delegated".
- **Check specifically:** Torrecilla-Pinero (2026), "Judgment Cannot Be Delegated", *Philosophy &
  Technology*, doi:10.1007/s13347-026-01140-2; Stader (2024), "Algorithms Don't Have A Future",
  doi:10.1007/s13347-024-00705-3. I have titles only.

### Q2. Royce and AI

I found no use of Royce's System Σ (1905, "The Relations of the Principles of Logic to the Foundations
of Geometry", *Transactions of the American Mathematical Society* 6(3)) or his theory of interpretation and the community of interpretation (*The Problem of
Christianity*, 1913) applied to human oversight of AI outputs. I hold Graves (2017, 2021, 2022) and
Anderson (2023).

- **Counts:** any work applying Royce (System Σ, modes of action, interpretation, the community of
  interpretation, loyalty) to AI, automation, algorithms or computing. Include dissertations, book
  chapters, PhilPapers entries, the *Transactions of the Charles S. Peirce Society*, *The Pluralist*
  and *Journal of Speculative Philosophy*.
- **Also:** any work after 1910 that discusses System Σ formally (logic, Boolean algebra, Kempe's
  betweenness relations, or Sheffer's 1908 review). Give each record, even if it does not mention AI.

### Q3. Oversight as interpretation: Peirce, pragmatism, hermeneutics, semiotics

Omar & AlAhmad (2026, held) already argue, through Peirce, that oversight is interpretation within a
community of inquiry. Their target is explainable AI, and they keep a "verify claims" step.

- **Counts:** other work that recasts human oversight or judgment of AI outputs as interpretation
  rather than checking, through Peirce, Dewey, James, Gadamer, Ricoeur or semiotics. For each, say
  whether it keeps verification as the human's core task ("my reading").
- **Check specifically:** Razeghi (2026), arXiv 2609.00334; de Souza, Barbosa et al. (2026), "Thinking
  Through Signs: PEEL…", arXiv 2606.04152; Ferrario (2025), "Being Pragmatic About Reliance and Trust in
  AI", *Minds and Machines*, doi:10.1007/s11023-025-09754-9.

### Q4. The premise that evaluation is easier than generation

- **Counts for:** explicit statements of the premise in alignment, scalable oversight, HCI or
  complexity-inspired arguments (the NP analogy), with the exact wording and locator. Formal or
  empirical work on a "generation–verification gap", or on generator–discriminator and
  generator–validator gaps in language models.
- **Counts against:** studies in which human evaluation of AI output is as hard as producing the
  output, or harder. Studies of tasks where no verifiable answer exists. Studies showing that
  verification costs rise with output length, fluency or persuasiveness.
- Report each study's design, N and effect sizes exactly as printed.

### Q5. The strongest proponents of Arguments II and III

My proponents of Argument II come mostly from alignment work (debate, RLHF). Those of Argument III come
mostly from policy texts.

- **Argument II:** work in law, public administration or HCI that makes "reasonableness" or norm
  conformity the standard a human applies to an algorithmic output. One example is administrative-law
  reasonableness review of automated decisions.
- **Argument III:** principal–agent or delegation theory applied to AI recommendations: economics,
  organisation theory, management science. Look especially for work that defends the human veto, not
  only work that describes it.
- **Check specifically:** Crootof, Kaminski & Price, "Humans in the Loop" (I could not open it; find
  the record and read it); Langer, Baum & Schlicker (2024), "Effective Human Oversight of AI-Based
  Systems: A Signal Detection Perspective…", *Minds and Machines*.

### Q6. Sources for figures in Paper 1 that carry no citation

Paper 1 states these figures without a citation. Find the primary source of each. Give the record and
the exact figure with its locator, or write "not found". Do not match on topic alone: the number has
to appear in the source.

1. Among regular users of conversational AI, dispositional trust and verification behaviour show
   "$r = 0.01$, 95% CI $[-0.15, +0.17]$, $p = 0.90$"; verification described as "routine epistemic
   governance", with "36.6% of users checking even creative ideas and only 8.5% rarely verifying".
   **Lead:** Pyae, A. (2026), "Verification Without Distrust: Reframing User-Side Oversight as Routine
   Epistemic Governance in Everyday Human–Chatbot Interaction". I have only a Consensus record and
   have not read the abstract.
2. "Formal verifiability evaluations ($v_{\text{bal}}$)" showing that model scaling and RLHF make
   models more persuasive while error detectability stays flat or worsens.
3. "participants in related ChatGPT evaluations retained roughly 90% of the model's generated
   output". Paper 1 places this next to Dell'Acqua et al. (2023), the Boston Consulting Group field
   experiment, but does not attribute it to that paper.
4. A "satisfaction–control gap ($d = 0.72$)" in user-side human-in-the-loop oversight of chatbots.
5. Lee & See (2004, held) are credited with the assumption that "trust and verification sit at
   opposite ends of a single continuum". Does Lee & See, or a later paper, state this? Quote it with a
   page locator, or write "not stated".

### Q7. Current legal texts

- EU AI Act (Regulation (EU) 2024/1689), Art. 14: the current consolidated text on EUR-Lex, and any
  amending act adopted or proposed that changes the application dates for high-risk systems. One
  secondary site gives dates of 2027/2028. Give the amending act's number and status, or write "none
  found".
- GDPR Art. 22, and the Article 29 Working Party guidelines on automated decision-making (WP251 rev.01):
  give the official URLs and the paragraph numbers on "meaningful" human involvement.

## What to return

1. **One table per question**, with these columns:
   - full citation;
   - DOI or id;
   - version read;
   - read depth;
   - for empirical work, design and N;
   - key claim or result, with numbers and a page or table locator;
   - one verbatim quotation with its page;
   - bearing on my argument (supports, narrows or against; "my reading");
   - access (open, paywalled or not found).
2. **Nearest misses** for each question: works that look relevant but do not bear on the claim, with
   one line on why.
3. **Novelty statements** for Q1–Q3, in the form set out in rule 8.
4. **Q6 as a list:** for each figure, the source with its locator, or "not found", plus the searches tried.
5. **A search log**: databases and engines searched, the query strings, the date, and roughly how many
   results you screened per query.
6. **Works you could not verify** (no record, or a citation you could not trace to a source), kept apart
   from everything else.

Aim for depth over count. Eight to fifteen well-read works per question are better than forty abstracts.

## Appendix: works already held (do not return these)

First author, year, title, DOI. 39 works, plus Paper 1 itself.

- Schöffer (2025). AI Reliance and Decision Quality: Fundamentals, Interdependence, and the Effects of Interventions — doi:10.1613/jair.1.15873
- Schemmer (2023). Appropriate Reliance on AI Advice: Conceptualization and the Effect of Explanations — doi:10.1145/3581641.3584066
- Vasconcelos (2023). Explanations Can Reduce Overreliance on AI Systems During Decision-Making — doi:10.1145/3579605
- Fok (2024). In search of verifiability: Explanations rarely enable complementary performance in AI-advised decision making — doi:10.1002/aaai.12182
- Kim (2025). Fostering Appropriate Reliance on Large Language Models: The Role of Explanations, Sources, and Inconsistencies — doi:10.1145/3706598.3714020
- Hicks (2024). ChatGPT is bullshit — doi:10.1007/s10676-024-09775-5
- Wachter (2024). Do large language models have a legal duty to tell the truth? — doi:10.1098/rsos.240197
- Lee (2004). Trust in Automation: Designing for Appropriate Reliance — doi:10.1518/hfes.46.1.50_30392
- Chiou (2021). Trusting Automation: Designing for Responsivity and Resilience — doi:10.1177/00187208211009995
- Bearman (2024). Developing evaluative judgement for a time of generative artificial intelligence — doi:10.1080/02602938.2024.2335321
- Irving (2018). AI safety via debate — doi:10.48550/arXiv.1805.00899
- Bowman (2022). Measuring Progress on Scalable Oversight for Large Language Models — doi:10.48550/arXiv.2211.03540
- Askell (2021). A General Language Assistant as a Laboratory for Alignment — doi:10.48550/arXiv.2112.00861
- Bai (2022). Training a Helpful and Harmless Assistant with Reinforcement Learning from Human Feedback — doi:10.48550/arXiv.2204.05862
- Ouyang (2022). Training language models to follow instructions with human feedback — doi:10.48550/arXiv.2203.02155
- Leike (2018). Scalable agent alignment via reward modeling: a research direction — doi:10.48550/arXiv.1811.07871
- Burns (2023). Weak-to-Strong Generalization: Eliciting Strong Capabilities With Weak Supervision — doi:10.48550/arXiv.2312.09390
- Lee (2025). The Impact of Generative AI on Critical Thinking: Self-Reported Reductions in Cognitive Effort and Confidence Effects From a Survey of Knowledge Workers — doi:10.1145/3706598.3713778
- Clark (2021). All That's 'Human' Is Not Gold: Evaluating Human Evaluation of Generated Text — doi:10.18653/v1/2021.acl-long.565
- Sarkar (2024). AI Should Challenge, Not Obey — doi:10.1145/3649404
- Sharma (2023). Towards Understanding Sycophancy in Language Models — doi:10.48550/arXiv.2310.13548
- Zhu (2026). Designing meaningful human oversight in AI — doi:10.1007/s43681-026-01147-7
- Green (2022). The flaws of policies requiring human oversight of government algorithms — doi:10.1016/j.clsr.2022.105681
- Lai (2021). Towards a Science of Human-AI Decision Making: A Survey of Empirical Studies — doi:10.48550/arXiv.2112.11471
- Wang (2022). Will You Accept the AI Recommendation? Predicting Human Behavior in AI-Assisted Decision Making — doi:10.1145/3485447.3512240
- Parasuraman (2000). A model for types and levels of human interaction with automation — doi:10.1109/3468.844354
- Miller (2025). Lethal autonomous weapon systems (LAWS): meaningful human Control, collective moral responsibility and institutional design — doi:10.1007/s10676-025-09874-x
- Kolt (2025). Governing AI Agents — doi:10.48550/arXiv.2501.07913
- Santoni de Sio (2018). Meaningful Human Control over Autonomous Systems: A Philosophical Account — doi:10.3389/frobt.2018.00015
- Elish (2019). Moral Crumple Zones: Cautionary Tales in Human-Robot Interaction — doi:10.17351/ests2019.260
- Laux (2023). Institutionalised distrust and human oversight of artificial intelligence: towards a democratic design of AI governance under the European Union AI Act — doi:10.1007/s00146-023-01777-z
- Sterz (2024). On the Quest for Effectiveness in Human Oversight: Interdisciplinary Perspectives — doi:10.1145/3630106.3659051
- Omar (2026). A Peircean framework for explainable and human-centred artificial intelligence — doi:10.3389/frai.2026.1962744
- Graves (2022). Apprehending AI moral purpose in practical wisdom — doi:10.1007/s00146-022-01597-7
- Graves (2021). Emergent Models for Moral AI Spirituality — doi:10.9781/ijimai.2021.08.002
- Graves (2017). Shared Moral and Spiritual Development Among Human Persons and Artificially Intelligent Agents — doi:10.1080/14746700.2017.1335066
- Anderson (2023). How We Will Discover Sentience in AI — doi:10.23919/jsc.2023.0019
- Salloch (2024). What Are Humans Doing in the Loop? Co-Reasoning and Practical Judgment When Using Machine Learning-Driven Decision Aids — doi:10.1080/15265161.2024.2353800
- Chiodo (2025). Formalising Human-in-the-Loop: Computational Reductions, Failure Modes, and Legal-Moral Responsibility — doi:10.48550/arXiv.2505.10426
