# A Staged, File-Backed Workflow for Conceptual Scholarship

Roger Hunt

## Abstract

On December 25, 2026, a pipeline of language model bots was built to turn one author's requests for academic writing into checked manuscripts. This paper describes that pipeline as a design. Five stages run in sequence: reading, research, theory, writing, and audit. Each stage reads the brief and every earlier stage file, writes its own file, and passes a gate that the coordinator checks by opening the file. A separate auditor checks the manuscript against sources. The paper separates three layers of independence. Role independence means that a different bot checks the work, context independence means that the checker works from files and sources apart from the writer's conversation, and error independence means that the checker does not share the writer's sources of error. The pipeline documents the first layer and supports the second through its file rule. The design record does not document the third. It does not record the model behind each bot, and a different model would not by itself show that errors are independent. The paper also asks whether a solo author's chain of bots bears on algorithmacy, defined here as navigating an opaque, cooptive, irreducible triadic environment. It argues that the production workflow is an instrumented literate practice, because the stage files are texts a person can read and contest, and the documents read show no committing mediator that binds the author to a counterpart. No evaluation of the pipeline has been run, so the paper makes no claim about its effect on quality.

Keywords: research workflow, multi-agent systems, scholarly writing, audit, algorithmacy, literacy

## 1. Introduction

On the morning of December 25, 2026, I asked for a short paper on an academic workflow that had just been created. A coordinator receives a request, and five stages then read, research, theorize, write, and audit, each writing a file for the next. The design is set out in an architecture blueprint (Academic Coordinator, 2026). Seven bot profiles show the deployed design, and three are cited below.

The blueprint says that nothing in it had been deployed (Academic Coordinator, 2026, line 4). The seven profiles carry file times from 7:00 to 7:01 a.m. Eastern Time on December 25, and the blueprint was last saved at 7:01 a.m., after all seven. The paper therefore describes the workflow as built. The pipeline serves papers, book reviews, debate pieces, and essays (Academic Coordinator, 2026, lines 6 to 13).

This paper does not evaluate the pipeline, because no comparison with earlier practice has been run. Neighboring systems already use approval gates, evidence tracing, separate auditors, and bounded revision (Dong & Chen, 2026; Jha et al., 2026). The paper therefore offers a description of one design, a distinction among three layers of independence, and a boundary between this workflow and algorithmacy.

Three questions organize the paper. First, how does the pipeline divide and check the work of producing a scholarly manuscript? Second, what kind of independence does that division provide? Third, does the workflow bear on algorithmacy?

## 2. The Baseline: How Earlier Pieces Were Made

The blueprint begins with an audit of five pieces written on December 24, 2026: four book reviews and one article (Academic Coordinator, 2026, line 97). The audit found that none of the five mentions my research repository or a repository path (Academic Coordinator, 2026, line 49). A later check of the five pieces, on the open pull request #1892, found no mention of the repository.

The audit also says that "The four reviews contain zero curly-quoted passages" (Academic Coordinator, 2026, line 50). The same item is headed "No verbatim quotations" (Academic Coordinator, 2026, line 50). The count is correct, and the conclusion drawn from it is contested. The reviews quote in straight quotation marks. A check of the four reviews counted 103 straight quoted strings, of which 90 appear in the extracted source texts once case and punctuation are normalized, and 12 of those matched strings are six words or longer (rogerSuperBuilderAlpha, 2026). Long verbatim quotation was sparse and uneven, with almost none in one review. The reviews did not lack quotations.

The audit reports that reading, research, theory, writing, and checking ran in one pass, so that the checker shared the writer's blind spots (Academic Coordinator, 2026, line 51). No run log was found that shows one agent did every stage, so this part of the process history remains unverified. Three of the four reviews share the same top-level arc of reconstruction, sharpening, breakdown, and synthesis (Academic Coordinator, 2026, line 52).

A debate series offered a separate lesson, because its verification log caught errors, including a misquotation and page numbers that previews had hidden (Academic Coordinator, 2026, line 67). The baseline points to weak grounding in my own corpus, checking that may share the writer's blind spots, repeated structure, and verification without its own record.

## 3. The Design of the Pipeline

The Deep Reader deconstructs the inputs, Research checks claims and reviews the literature, and the Algorithmacy Theorist applies my theoretical position. The Research Writer drafts an outline tied to upstream claims and then the manuscript, and the Manuscript Auditor checks the manuscript without editing it (Academic Coordinator, 2026, lines 166 to 179, 296 to 315). "Stages run one at a time. No parallel fan-out" (Academic Coordinator, 2026, line 179).

Every stage reads the brief and every earlier numbered file, and it does not rely on the chat message for content (Academic Coordinator, 2026, line 227). The brief gives each stage the task, the mode, and the constraints at the start. This fits evidence that language models lose performance when a user reveals an instruction over several turns. In that study, performance dropped by a mean of 39 percent across six generation tasks (Laban et al., 2026).

The coordinator checks each gate by opening the stage file and counting coverage, quotations with pages, and verification statuses, because a bot's claim of completion is not evidence (Academia Pipeline Coordinator, 2026, profile line 22). My repository holds earlier versions of this rule, and its research protocol says that a stage may not start until the previous stage's gate passes (Hunt, 2026e). Its staged writing procedure says that "done means the page shows it, not that the session says so" (Hunt, 2026g, lines 4 to 5).

The reading stage follows the first two stages of analytical reading and stops before criticism, which belongs to Research and the theory stage (Academic Coordinator, 2026, line 115). Analytical reading delays criticism until the outline and the interpretation are complete (Adler & Van Doren, 1972, pp. 163-164). That rule orders the work of one reader, so dividing it across bots is an extension of the book. The writer also drafts an outline before the prose, and in one ablation on Wikipedia-like articles, removing the outline stage lowered most article scores (Shao et al., 2024).

The audit and revision are bounded. "The auditor must be a different bot from the writer, and it checks against sources, not against the writer's own summary" (Academic Coordinator, 2026, line 121). The writer then revises once, the auditor rechecks once, and no further loops run without the author (Academic Coordinator, 2026, line 319). The mode is a field in the brief, and each stage contract carries rules for papers, book reviews, debate pieces, and essays (Academic Coordinator, 2026, line 508).

A company report on a multi-agent research system found that such runs used about 15 times the tokens of chat (Anthropic, 2025). The blueprint cites that report for file handoffs, a fixed brief, effort levels, and a rubric audit, and it says that one revision loop bounds usage (Academic Coordinator, 2026, lines 118, 511). The file rule also makes each stage read every earlier file, so the input grows with each stage. Models use information less well when it sits in the middle of a long input, which makes this growth a cost to watch (Liu et al., 2024).

## 4. Three Layers of Independence

The baseline asked whether the checker shared the writer's blind spots (Academic Coordinator, 2026, line 51). I separate three layers to answer that question. Role independence means that a different bot checks the work. Context independence means that the checker works from files and sources, apart from the writer's conversation. Error independence means that the checker's mistakes come from a different source than the writer's mistakes.

The auditor profile states that the auditor did not write the manuscript or the upstream stages (Manuscript Auditor, 2026, profile line 3). The file rule supports context independence, because each stage reads the brief and the earlier files (Academic Coordinator, 2026, line 227). Nothing in the files read records the model behind each bot, so error independence is undocumented. A record of different models would not settle the question, because larger and more accurate models have highly correlated errors even across distinct architectures and providers (E. Kim et al., 2025).

A separate role can still share a context, and a separate context can still share errors. Models that both err agreed 60 percent of the time on one leaderboard dataset, and shared provider and architecture raised the correlation (E. Kim et al., 2025). Panels of up to eight models missed 33 to 47 percent of the weaknesses that human reviewers raised, and their scoring errors were two to four times as correlated as those of human reviewers (Wei et al., 2026). A separate auditor bot may therefore repeat the writer's errors, even when the two run on different models.

Language models struggle to correct their own reasoning without external feedback, in tests on reasoning benchmarks (Huang et al., 2024). A critical survey finds that self-correction works well when reliable external feedback is available (Kamoi et al., 2024). Self-preference in model judges is documented, and much of it tracks better answers, while harmful self-preference persists when the evaluator itself errs (Chen et al., 2025). These findings support the worry behind a separate auditor, although the step from reasoning tasks to manuscript audit is an inference.

The stage files for this paper record one episode that shows the difference between fidelity and truth. The reading stage reported that its quoted strings matched their sources, and it recorded the baseline statement about quotations accurately. Its rules also told it to withhold criticism. The false generalization that the reviews lacked quotations passed through that check because the quotation was exact. The research stage, which opened the underlying files, found the problem. This one case illustrates the logic of a second stage that checks sources, and it does not measure the pipeline's performance. It also shows that a count needs a stated definition, because the curly quote count was precise and measured the wrong thing.

When a verifier only located and diagnosed 35 numerical errors, a writing agent fixed none, and when the verifier supplied the correct values, the agent fixed 33. With both, it fixed all 35 (Zhang et al., 2026). The auditor contract already requires a concrete revision for each serious finding (Academic Coordinator, 2026, lines 302 to 315).

## 5. Neighboring Systems and the Contribution

Agent Laboratory uses language model agents as research assistants across three phases, with a checkpoint after each subtask in its co-pilot mode (Schmidgall et al., 2025). The AI Scientist adds an automated reviewer that follows conference review guidelines (Lu et al., 2024).

Paper Pilot sets eight owner approval gates, claim classes, audit logs, and evidence-locked revision for applied science manuscripts (Jha et al., 2026). In its benchmark, ungated drafters fabricated up to 25 percent of citations, and the same models fabricated none under its evidence-locked rules, while the authors call the wider evaluation preliminary (Jha et al., 2026). CrossAudit has an agent from a different vendor audit each increment against a rulebook written by a person, and it stores verdicts as git commits (Dong & Chen, 2026).

A study of 260 configurations found changes from 80.8 percent better on decomposable financial reasoning to 70.0 percent worse on sequential planning, relative to one agent (Y. Kim et al., 2026). Single agents matched or beat multi-agent systems on multi-hop reasoning when thinking tokens were held equal (Tran & Kiela, 2026).

The contribution is therefore narrow. The neighboring systems concern experimental machine learning, applied science manuscripts, and supervision of research pipelines (Dong & Chen, 2026; Jha et al., 2026; Lu et al., 2024; Schmidgall et al., 2025). In the works read, some only by abstract, none specifies a pipeline for interpretive and conceptual scholarship that delays criticism during reading, separates research from theory, grounds theory in my own versioned corpus, and routes four scholarly genres through one contract. This is a gap in a compact search.

## 6. A Boundary with Algorithmacy

My theoretical position of December 19, 2026 defines three modes by the environments people navigate. "Oracy is navigating an ostensive, parochial, directly dyadic environment" (Algorithmacy Theorist, 2026, profile line 4). "Literacy is navigating a symbolic, representational, moderated dyadic environment" (Algorithmacy Theorist, 2026, profile line 5). "Algorithmacy is navigating an opaque, cooptive, irreducible (fully mediated) triadic environment" (Algorithmacy Theorist, 2026, profile line 6). The same position states that "Algorithmacy is not legibility. More transparency, explanation, or clarity does not solve an opaque, cooptive, triadic problem" (Algorithmacy Theorist, 2026, profile line 10). The three modes run across phenomenological, cognitive, and coordinative conditions (Algorithmacy Theorist, 2026, profile line 7). The position models the move from literacy to algorithmacy on numeracy (Algorithmacy Theorist, 2026, profile line 8; Peters et al., 2006; Reyna & Brainerd, 2023). It gives platform coordination a Möbius form, with cooptation as its basic operation (Algorithmacy Theorist, 2026, profile line 9; Stark & Vanden Broeck, 2024).

An earlier essay in my repository defines algorithmacy as a competence: "Algorithmacy is the integrated competence through which a worker coordinates with another human through an algorithmic third party that interprets both sides and commits determinations neither side controls" (Hunt, 2026b, lines 162 to 164). The December 19 formulation governs here, and the essay supplies structural tests for when a form demands the competence.

Software mediates the work, so a chain of bots could look like a case of algorithmacy. The lab's tests treat strict mediation as necessary and insufficient for irreducibility (Hunt, 2026d). The earlier essay warns that "The surface lies," so a count of bots, stages, or files does not settle the structure (Hunt, 2026b, line 182). Table 1 compares a literacy framing and an algorithmacy framing of the workflow.

Table 1

Literacy and Algorithmacy Framings of the Workflow

| Dimension | Literacy framing of the workflow | Algorithmacy framing, and the verdict for this workflow |
|---|---|---|
| Environment | Symbolic, representational, moderated dyadic. The author and the text, with bots as instruments. | Opaque, cooptive, irreducible triadic. Not established for the production chain. |
| Parties | One author, and tools that write and check files. | A counterpart bound with the author through a committing third party. The bots are not that counterpart. |
| Competence | Reading and writing. Deconstruction of sources and drafts. | Intent specification and idempotent interpretation. Not shown as the competence this workflow demands. |
| Record of thought | Text. Stage files, handoffs, manuscript. | The platform. The files are not that record. |
| What checking does | Inspection compares texts with sources. | Governance tracking asks who commits determinations and who is bound. Inspection does not answer that question. |
| Independence | Role, context, and error can be separated as design layers. | These layers do not decide irreducibility. |
| Failure to avoid | Treating a clear file as the whole of scholarship. | Treating a clear file, or a set of bots, as algorithmacy. |

Note. Adapted from the comparative table drafted for this paper in the theory stage. The table compares framings and measures nothing.

Several documented features point to an instrument structure, and one is unresolved. The stages form a sequence (Academic Coordinator, 2026, line 179). In the lab's small Boolean models, a pure feedforward relay factors, and a store that holds inputs for a human to decide also factors (Hunt, 2026c). The pipeline is not purely feedforward, because failed gates and audit findings return work to an earlier bot (Academic Coordinator, 2026, lines 319, 360). The same models include a chain of mediators that stays triadic at every length computed (Hunt, 2026f). Which case the pipeline resembles has not been modeled. The stage files hold drafts, checks, and verdicts for the author, who remains the sole author and must authorize external sending, posting, and merging (Academic Coordinator, 2026, line 376). A different bot is a different role, and it is not a second human counterpart. In those models, substitutability of any role, where either alternative suffices, collapses the triad, and a bot that another bot or the author could replace is a candidate for that collapse (Hunt, 2026f). These are analogies to model results, computed on small Boolean systems, and a validation gap separates them from real organizations (Hunt, 2026a). No model of this workflow has been specified or computed.

The stage files can be read, compared, and contested, which is literate checking. In the December 19 formulation, literacy's record of thought is text, and algorithmacy's record of thought is the platform (Algorithmacy Theorist, 2026, profile lines 5 to 6). Because algorithmacy is not legibility, inspectable files do not establish it (Algorithmacy Theorist, 2026, profile line 10). The model calls between the files remain opaque, so the workflow may be a literate frame around an opaque process. Opacity is one condition, and an opaque tool used by one author remains a tool unless the coordinative condition of cooptation in an irreducible triad holds.

Solo authorship does not settle the question either way. The essay allows that one visible human can be in a triadic structure if the system interprets unseen parties and commits outcomes that bind them (Hunt, 2026b). The project brief records no coauthors and no reviewer comments. The candidate third party in the production run is the chain of bots, or the platform that runs them. On the documents read, it determines the content and gate status of the files, and the documents do not show it binding the author to another person. The bots do not supply the other human in the essay's definition. A later relation between the author and reviewers, editors, or readers might be mediated by a submission platform that commits decisions neither side controls. That relation is a different arrangement from the writing pipeline, and it remains an open question.

I therefore read the production workflow as an instrumented literate practice, and three untested conceptual propositions follow. A solo-author multi-bot writing chain is an instrumented literate workflow unless a mediator commits a joint determination that binds the author and a counterpart, and that determination does not factor into a relay or a store. Inspectable stage files are evidence of literate recording and checking. Role independence, context independence, and error independence can be distinguished without algorithmacy. The boundary keeps the construct specific, because algorithmacy names an opaque, cooptive, irreducible triadic environment, and the documents read do not establish that this workflow meets that description.

## 7. Limitations and Conclusion

No evaluation has been run, so nothing here shows that the pipeline improves quality, speed, or cost. The model behind each bot is undocumented, so error independence remains unknown. The paper describes the pipeline that produces it, and a stage of that pipeline judging the pipeline is not an independent test. Bots in this pipeline drafted the text, the three layers of independence, and the propositions, and [Roger to state his own review and changes]. The literature search was compact, so a gap in the works read is not a claim that no such system exists. The revision loop allows one revision and one recheck (Academic Coordinator, 2026, line 319).

If a later manuscript from the pipeline looks better than an earlier one, rival explanations could account for the difference. The stages may spend more computation, the written contract may do the work without several bots, and checks against external sources may explain the gain (Kamoi et al., 2024; Tran & Kiela, 2026). The texts, models, or dates may differ, and the author's involvement may change the result (Schmidgall et al., 2025). Writer and auditor may share blind spots (E. Kim et al., 2025; Wei et al., 2026). The new counts and logs may also make the process look more rigorous without better scholarship. A first study could compare one agent, one agent with the full contract, and the pipeline on the same source, with a matched token budget and outcome measures fixed before the runs.

On the documents read, the production workflow is an instrumented literate practice, and its inspectable files are a literate record. Whether the bots share a model, whether the pipeline improves manuscripts, and whether a later submission relation meets the committing mediator condition remain open questions.

## References

Academia Pipeline Coordinator. (2026). *Bot profile* [Unpublished bot profile].

Academic Coordinator. (2026). *Academia research and writing pipeline: Architecture blueprint and ready-to-deploy bot profiles* [Unpublished manuscript].

Adler, M. J., & Van Doren, C. (1972). *How to read a book* (Rev. ed.). Simon & Schuster.

Algorithmacy Theorist. (2026). *Bot profile* [Unpublished bot profile].

Anthropic. (2025, June 13). *How we built our multi-agent research system*. https://www.anthropic.com/engineering/multi-agent-research-system

Chen, W.-L., Wei, Z., Zhu, X., Feng, S., & Meng, Y. (2025). *Do LLM evaluators prefer themselves for a reason?* arXiv. https://doi.org/10.48550/arXiv.2504.03846

Dong, Z., & Chen, Y. (2026). *CrossAudit: A git-native, cross-vendor audit loop for agentic science*. arXiv. https://doi.org/10.48550/arXiv.2608.28631

Huang, J., Chen, X., Mishra, S., Zheng, H. S., Yu, A. W., Song, X., & Zhou, D. (2024). Large language models cannot self-correct reasoning yet. In *International Conference on Learning Representations*. https://arxiv.org/abs/2310.01798

Hunt, R. (2026a, December 22). *llms.txt* (Commit d2502814) [Repository file]. In *algorithmacy-lab*. GitHub. https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/d2502814b284c91917827c0d5ecfccca35756116/llms.txt

Hunt, R. (2026b, June 3). *org_frontier/essays/literacy_or_algorithmacy.md* (Commit d2502814) [Repository file]. In *algorithmacy-lab*. GitHub. https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/d2502814b284c91917827c0d5ecfccca35756116/org_frontier/essays/literacy_or_algorithmacy.md

Hunt, R. (2026c, June 22). *org_frontier/essays/mediated_or_irreducible.md* (Commit d2502814) [Repository file]. In *algorithmacy-lab*. GitHub. https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/d2502814b284c91917827c0d5ecfccca35756116/org_frontier/essays/mediated_or_irreducible.md

Hunt, R. (2026d, June 5). *org_frontier/essays/studying_algorithmacy.md* (Commit d2502814) [Repository file]. In *algorithmacy-lab*. GitHub. https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/d2502814b284c91917827c0d5ecfccca35756116/org_frontier/essays/studying_algorithmacy.md

Hunt, R. (2026e, October 28). *org_frontier/protocol/RESEARCH_PROTOCOL.md* (Commit d2502814) [Repository file]. In *algorithmacy-lab*. GitHub. https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/d2502814b284c91917827c0d5ecfccca35756116/org_frontier/protocol/RESEARCH_PROTOCOL.md

Hunt, R. (2026f, September 15). *org_frontier/STRUCTURAL_FINDINGS.md* (Commit d2502814) [Repository file]. In *algorithmacy-lab*. GitHub. https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/d2502814b284c91917827c0d5ecfccca35756116/org_frontier/STRUCTURAL_FINDINGS.md

Hunt, R. (2026g, August 21). *sentence-by-sentence/STAGES.md* (Commit d2502814) [Repository file]. In *algorithmacy-lab*. GitHub. https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/d2502814b284c91917827c0d5ecfccca35756116/sentence-by-sentence/STAGES.md

Jha, N., Chaudhary, S., & Kulkarni, A. (2026). *Paper Pilot: A human-in-the-loop expert system for evidence-traceable scientific manuscript generation in applied sciences*. arXiv. https://doi.org/10.48550/arXiv.2608.28596

Kamoi, R., Zhang, Y., Zhang, N., Han, J., & Zhang, R. (2024). When can LLMs actually correct their own mistakes? A critical survey of self-correction of LLMs. *Transactions of the Association for Computational Linguistics, 12*, 1417-1440. https://doi.org/10.1162/tacl_a_00713

Kim, E. M., Garg, A., Peng, K., & Garg, N. (2025). Correlated errors in large language models. *Proceedings of Machine Learning Research, 267*, 30038-30066. https://proceedings.mlr.press/v267/kim25e.html

Kim, Y., Gu, K., Park, C., Park, C., Schmidgall, S., Heydari, A. A., Yan, Y., Zhang, Z., Zhuang, Y., Liu, Y., Malhotra, M., Liang, P. P., Park, H. W., Yang, Y., Xu, X., Du, Y., Patel, S., Althoff, T., McDuff, D., & Liu, X. (2026). *Towards a science of scaling agent systems* (Version 3). arXiv. https://doi.org/10.48550/arXiv.2512.08296

Laban, P., Hayashi, H., Zhou, Y., & Neville, J. (2026). LLMs get lost in multi-turn conversation. In *International Conference on Learning Representations*. https://arxiv.org/abs/2505.06120

Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., & Liang, P. (2024). Lost in the middle: How language models use long contexts. *Transactions of the Association for Computational Linguistics, 12*, 157-173. https://doi.org/10.1162/tacl_a_00638

Lu, C., Lu, C., Lange, R. T., Foerster, J., Clune, J., & Ha, D. (2024). *The AI Scientist: Towards fully automated open-ended scientific discovery*. arXiv. https://doi.org/10.48550/arXiv.2408.06292

Manuscript Auditor. (2026). *Bot profile* [Unpublished bot profile].

Peters, E., Västfjäll, D., Slovic, P., Mertz, C. K., Mazzocco, K., & Dickert, S. (2006). Numeracy and decision making. *Psychological Science, 17*(5), 407-413. https://doi.org/10.1111/j.1467-9280.2006.01720.x

Reyna, V. F., & Brainerd, C. J. (2023). Numeracy, gist, literal thinking and the value of nothing in decision making. *Nature Reviews Psychology, 2*(7), 421-439. https://doi.org/10.1038/s44159-023-00188-7

rogerSuperBuilderAlpha. (2026). *Add 2026-12-24 articles and reviews (intelligence, algorithmacy, Papineau causation)* (Pull Request No. 1892) [Source code]. GitHub. https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/pull/1892

Schmidgall, S., Su, Y., Wang, Z., Sun, X., Wu, J., Yu, X., Liu, J., Moor, M., Liu, Z., & Barsoum, E. (2025). Agent Laboratory: Using LLM agents as research assistants. In *Findings of the Association for Computational Linguistics: EMNLP 2025* (pp. 5977-6043). https://doi.org/10.18653/v1/2025.findings-emnlp.320

Shao, Y., Jiang, Y., Kanell, T. A., Xu, P., Khattab, O., & Lam, M. S. (2024). Assisting in writing Wikipedia-like articles from scratch with large language models. In *Proceedings of NAACL-HLT 2024* (Vol. 1, pp. 6252-6278). https://doi.org/10.18653/v1/2024.naacl-long.347

Stark, D., & Vanden Broeck, P. (2024). Principles of algorithmic management. *Organization Theory, 5*(2), Article 26317877241257213. https://doi.org/10.1177/26317877241257213

Tran, D., & Kiela, D. (2026). *Single-agent LLMs outperform multi-agent systems on multi-hop reasoning under equal thinking token budgets*. arXiv. https://doi.org/10.48550/arXiv.2604.02460

Wei, Y., Ruan, S., Jiang, L., Lan, Q., & Mueller, J. (2026). *Second opinions or echoes? Measuring shared errors across LLM peer review stages*. arXiv. https://doi.org/10.48550/arXiv.2612.05742

Zhang, X., Wang, G., Cui, Y., Li, Z., Qiu, W., Zhu, B., & He, P. (2026). *From flags to fixes: What should verifiers tell LLM writing agents?* arXiv. https://doi.org/10.48550/arXiv.2612.40515
