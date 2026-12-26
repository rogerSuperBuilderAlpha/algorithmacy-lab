# Stage 5 Audit and Red Team: academia-workflow-paper

Verdict: REVISE

Mode: paper. Effort: short. Stage: 5, Manuscript Auditor. Written Friday, December 25, 2026 (ET).

Findings: 0 CRITICAL, 12 MAJOR, 15 MINOR.

The references are real, the ten quotations are verbatim, and the C04 correction is accurate. The manuscript needs revision because its boundary argument uses lab evidence selectively, some claims are firmer than their evidence, and several citations cannot be followed. No finding requires new research, so BLOCK is not warranted.

Line numbers refer to 04_MANUSCRIPT.md (SHA-256 beginning 561414829b51), unless another file is named. Quotations are pinned by line because the inputs have no pages. source/ is empty, so checks were made against the live inputs. The auditor is part of the pipeline that the paper describes, so this audit is not an outside review.

## 1. Findings that need a fix

No CRITICAL findings.

### M1. MAJOR. The lab evidence for the instrument reading is selective

Location: section 6, line 92.

Original text:

> Several documented features point to an instrument structure. The stages form a sequence (Academic Coordinator, 2026, line 179). In the lab's small Boolean models, a pure feedforward relay factors, and a store that holds inputs for a human to decide also factors (Hunt, n.d.-c).

Problem: The paragraph uses a feedforward relay as its comparison. The pipeline has return paths: a failed gate goes back to the same bot, and an audit goes back to the writer. The cited findings file also reports a chain of mediators that stays triadic, in the same list as the substitutability result that the paragraph does cite. Stage 3 recorded both cautions in section 4.1, item 1, and the manuscript dropped them. The section's main conclusion rests on this analogy.

Revision:

> Several documented features point to an instrument structure, and one is unresolved. The stages form a sequence (Academic Coordinator, 2026, line 179). In the lab's small Boolean models, a pure feedforward relay factors, and a store that holds inputs for a human to decide also factors (Hunt, 2026c). The pipeline is not purely feedforward, because failed gates and audit findings return work to an earlier bot (Academic Coordinator, 2026, lines 319, 360). The same models include a chain of mediators that stays triadic at every length computed (Hunt, 2026f). Which case the pipeline resembles has not been modeled.

Evidence: ARCHITECTURE.md lines 319 and 360, read. mediated_or_irreducible.md lines 51 to 54: the relay result applies when a signal "passes down a chain and never returns." STRUCTURAL_FINDINGS.md lines 39 to 44: the chain "stays triadic with Φ = 2.0 at every length" (n = 3 to 6). org_frontier/multiparty/chains.py shows that each mediator in that chain commits jointly from both neighbors, so the pipeline need not match it.

### M2. MAJOR. The candidate third party named in Stage 3 is missing

Location: section 6, line 96, insert before this sentence.

Original text:

> The bots do not supply the other human in the essay's definition.

Problem: Stage 3, section 4.1, names the candidate third party as "the chain of bots, or the platform that runs them." The manuscript never mentions the platform that runs the bots. That platform is the most obvious candidate for an opaque mediator, and the essay cited in line 96 describes a worker alone with an app as possibly triadic. A reviewer will see the gap at once.

Revision:

> The candidate third party in the production run is the chain of bots, or the platform that runs them. On the documents read, it determines the content and gate status of the files, and the documents do not show it binding the author to another person.

Evidence: 03_ALGORITHMACY_ANALYSIS.md section 4.1. literacy_or_algorithmacy.md lines 188 to 193. The proposed sentences keep Stage 3's limit, "on the documents read."

### M3. MAJOR. The test for error independence is weaker than the cited sources require

Location: abstract, line 7; section 4, lines 49 and 51.

Original text:

> The design record does not document the third, because the model behind each bot is not recorded.
>
> Nothing in the files read records the model behind each bot, so error independence is undocumented.
>
> A separate auditor bot may therefore repeat the writer's errors if both run on similar models.

Problem: The text implies that a record of different models would settle error independence. Two cited sources point the other way. E. Kim et al. find highly correlated errors among larger and more accurate models even with distinct architectures and providers. Wei et al. test panels drawn from different model families and still find shared errors. Line 51 reports the provider and architecture effect and leaves out this finding.

Revision:

> The design record does not document the third. It does not record the model behind each bot, and a different model would not by itself show that errors are independent.
>
> Nothing in the files read records the model behind each bot, so error independence is undocumented. A record of different models would not settle the question, because larger and more accurate models have highly correlated errors even across distinct architectures and providers (E. Kim et al., 2025).
>
> A separate auditor bot may therefore repeat the writer's errors, even when the two run on different models.

Evidence: arXiv:2506.07962 abstract and full text; arXiv:2612.05742 abstract. The modal "may" is unchanged.

### M4. MAJOR. The boundary claim is stated more strongly in two places than in the analysis

Location: abstract, line 7; section 6, line 98.

Original text:

> It argues that the production workflow is an instrumented literate practice, because the stage files are texts a person can read and contest, and no committing mediator binds the author to a counterpart.
>
> The boundary keeps the construct specific, because algorithmacy names an opaque, cooptive, irreducible triadic environment, and this workflow does not meet that description on the documents read.

Problem: Stage 3 and Table 1 say that algorithmacy is "Not established" for this workflow, and line 92 says no model has been specified. The abstract says flatly that no committing mediator binds the author. Line 98 says that the workflow does not meet the description. Absence from the documents is reported as absence in the workflow.

Revision:

> It argues that the production workflow is an instrumented literate practice, because the stage files are texts a person can read and contest, and the documents read show no committing mediator that binds the author to a counterpart.
>
> The boundary keeps the construct specific, because algorithmacy names an opaque, cooptive, irreducible triadic environment, and the documents read do not establish that this workflow meets that description.

Evidence: Table 1, line 82; 03_ALGORITHMACY_ANALYSIS.md section 6. These revisions restore the upstream strength and do not weaken a supported claim.

### M5. MAJOR. Three parts of the governing position are absent, and one is used without introduction

Location: section 6, line 70, insert after the algorithmacy definition; the undefined term is in line 94.

Original text:

> an opaque tool used by one author remains a tool unless the coordinative condition of cooptation in an irreducible triad holds.

Problem: The brief says that the three parallel conditions, the numeracy model, and the Möbius form govern the theory. None is stated. Line 94 then relies on "the coordinative condition," which the reader has not met. Nothing in the text follows Ong, so this is an omission and not a contradiction.

Revision:

> The three modes run across phenomenological, cognitive, and coordinative conditions (Algorithmacy Theorist, 2026, profile line 7). The position models the move from literacy to algorithmacy on numeracy (Algorithmacy Theorist, 2026, profile line 8; Peters et al., 2006; Reyna & Brainerd, 2023). It gives platform coordination a Möbius form, with cooptation as its basic operation (Algorithmacy Theorist, 2026, profile line 9; Stark & Vanden Broeck, 2024).
>
> Add to References: Peters, E., Västfjäll, D., Slovic, P., Mertz, C. K., Mazzocco, K., & Dickert, S. (2006). Numeracy and decision making. *Psychological Science, 17*(5), 407-413. https://doi.org/10.1111/j.1467-9280.2006.01720.x
>
> Add to References: Reyna, V. F., & Brainerd, C. J. (2023). Numeracy, gist, literal thinking and the value of nothing in decision making. *Nature Reviews Psychology, 2*(7), 421-439. https://doi.org/10.1038/s44159-023-00188-7
>
> Add to References: Stark, D., & Vanden Broeck, P. (2024). Principles of algorithmic management. *Organization Theory, 5*(2), Article 26317877241257213. https://doi.org/10.1177/26317877241257213

Evidence: Algorithmacy Theorist profile, decoded lines 7 to 9; 00_BRIEF.md constraints. All three records matched in Crossref. Access: metadata only for Peters et al. and Reyna and Brainerd; abstract and a search excerpt on the "Möbius topology" for Stark and Vanden Broeck. The two numeracy papers are cited as the model Roger names. They do not discuss algorithmacy.

### M6. MAJOR. The three modes are called competences

Location: section 6, line 70.

Original text:

> The author's theoretical position of December 19, 2026 defines three competences by the environments people navigate.

Problem: The December 19 position calls oracy, literacy, and algorithmacy modes, and it assigns competencies to each one, such as reading and writing. Line 72 then contrasts this position with an essay that "defines algorithmacy as a competence." The contrast fails if line 70 has already called all three competences.

Revision:

> The author's theoretical position of December 19, 2026 defines three modes by the environments people navigate.

Evidence: Algorithmacy Theorist profile, decoded lines 4 to 7. Line 7 begins "The three modes run across three parallel conditions."

### M7. MAJOR. The deployment chronology is firmer than the evidence

Location: section 1, line 15.

Original text:

> The blueprint was prepared before deployment and says that nothing in it had been deployed (Academic Coordinator, 2026, line 4). The seven profiles carry file times from 7:00 to 7:01 a.m. Eastern Time on the same day, so the paper describes the workflow as built and dates the blueprint to its preparation.

Problem: The saved blueprint postdates all seven profiles. It also already contains the ids of the new bots (lines 343 to 347), beside a statement that no bot had been created. Stage 2 marked C01 partly supported and offered prior drafting only as an inference. The manuscript states it as fact and does not disclose the conflict.

Revision:

> The blueprint says that nothing in it had been deployed (Academic Coordinator, 2026, line 4). The seven profiles carry file times from 7:00 to 7:01 a.m. Eastern Time on December 25, and the blueprint was last saved at 7:01 a.m., after all seven. The paper therefore describes the workflow as built.

Evidence: File times read on December 25: profiles 7:00:40 to 7:01:20 a.m. ET, ARCHITECTURE.md 7:01:29 a.m. ET.

### M8. MAJOR. A line pin does not support its sentence

Location: section 3, line 43.

Original text:

> A company report on a multi-agent research system found that such runs used about 15 times the tokens of chat. The pipeline answers that cost with sequential stages and one revision loop (Academic Coordinator, 2026, line 118; Anthropic, 2025).

Problem: Blueprint line 118 lists "File-backed handoffs, a fixed brief per stage, mode-based effort levels, and a rubric audit" as the design response. It does not mention sequential stages or a revision loop. Line 511 says that the single loop "bounds usage." Nothing cited gives cost as the reason for sequential stages. Pin status: WRONG.

Revision:

> A company report on a multi-agent research system found that such runs used about 15 times the tokens of chat (Anthropic, 2025). The blueprint cites that report for file handoffs, a fixed brief, effort levels, and a rubric audit, and it says that one revision loop bounds usage (Academic Coordinator, 2026, lines 118, 511).

Evidence: ARCHITECTURE.md lines 118, 179, and 511, read. The Anthropic page states about 15 times and is dated June 13, 2025.

### M9. MAJOR. The quotation counts have no source and no counting rule

Location: section 2, line 25; the related episode is in section 4, line 55.

Original text:

> A check of the four reviews counted 103 straight quoted strings, of which 90 appear in the extracted source texts, and 12 of those matched strings are six words or longer.

Problem: Section 4 says that a count needs a stated definition, and this count has none. It also has no citation, so a reader cannot check the evidence behind the C04 correction. My separate count of the same files gave 104, 89, and 13. One gap comes from how hyphenated words are counted. I did not trace the other two. None of them affects the conclusion.

Revision:

> A check of the four reviews counted 103 straight quoted strings, of which 90 appear in the extracted source texts once case and punctuation are normalized, and 12 of those matched strings are six words or longer (rogerSuperBuilderAlpha, 2026).
>
> Add to References: rogerSuperBuilderAlpha. (2026). *Add 2026-12-24 articles and reviews (intelligence, algorithmacy, Papineau causation)* (Pull Request No. 1892) [Source code]. GitHub. https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/pull/1892
>
> In line 55, state the source of the episode in the text: "The stage files for this paper record the episode."

Evidence: 02_RESEARCH_SYNTHESIS.md section 4.1 states the normalization rule. PR #1892 is open and unmerged at head 1f6a7074. All four local reviews match the PR copies.

### M10. MAJOR. One reference has the wrong year for the version cited

Location: section 5, line 66; References, line 146.

Original text:

> (Kim, Gu, et al., 2025)
>
> Kim, Y., Gu, K., Park, C., Park, C., Schmidgall, S., Heydari, A. A., Yan, Y., Zhang, Z., Zhuang, Y., Liu, Y., Malhotra, M., Liang, P. P., Park, H. W., Yang, Y., Xu, X., Du, Y., Patel, S., Althoff, T., McDuff, D., & Liu, X. (2025).

Problem: The cited figure of 260 configurations appears only in version 3, dated April 8, 2026. Versions 1 and 2, from December 2025, report 180 configurations. APA uses the year of the version read. The two Kim papers also have different first authors, so APA separates them by initials.

Revision:

> A study of 260 configurations found changes from 80.8 percent better on decomposable financial reasoning to 70.0 percent worse on sequential planning, relative to one agent (Y. Kim et al., 2026).
>
> Kim, Y., Gu, K., Park, C., Park, C., Schmidgall, S., Heydari, A. A., Yan, Y., Zhang, Z., Zhuang, Y., Liu, Y., Malhotra, M., Liang, P. P., Park, H. W., Yang, Y., Xu, X., Du, Y., Patel, S., Althoff, T., McDuff, D., & Liu, X. (2026). *Towards a science of scaling agent systems* (Version 3). arXiv. https://doi.org/10.48550/arXiv.2512.08296
>
> At lines 51 and 104, change "Kim, Garg, et al., 2025" to "E. Kim et al., 2025".

Evidence: arXiv version history and the abstracts of versions 1, 2, and 3.

### M11. MAJOR. Seven lab references do not locate or date their files

Location: References, lines 126 to 138; quotations in lines 37, 72, and 74.

Original text:

> Hunt, R. (n.d.-a) through Hunt, R. (n.d.-g), each linked to https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab

Problem: Every entry links to the repository front page, and no commit is given. The files can change, so the quotations cannot be checked. The dates are available from the commit history, so "n.d." is wrong. The three lab quotations also lack locators.

Revision:

> Hunt, R. (2026a, December 22). *llms.txt* (Commit d2502814) [Repository file]. In *algorithmacy-lab*. GitHub. https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/d2502814b284c91917827c0d5ecfccca35756116/llms.txt
>
> Hunt, R. (2026b, June 3). *org_frontier/essays/literacy_or_algorithmacy.md* (Commit d2502814) [Repository file]. In *algorithmacy-lab*. GitHub. https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/d2502814b284c91917827c0d5ecfccca35756116/org_frontier/essays/literacy_or_algorithmacy.md
>
> Hunt, R. (2026c, June 22). *org_frontier/essays/mediated_or_irreducible.md* (Commit d2502814) [Repository file]. In *algorithmacy-lab*. GitHub. https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/d2502814b284c91917827c0d5ecfccca35756116/org_frontier/essays/mediated_or_irreducible.md
>
> Hunt, R. (2026d, June 5). *org_frontier/essays/studying_algorithmacy.md* (Commit d2502814) [Repository file]. In *algorithmacy-lab*. GitHub. https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/d2502814b284c91917827c0d5ecfccca35756116/org_frontier/essays/studying_algorithmacy.md
>
> Hunt, R. (2026e, October 28). *org_frontier/protocol/RESEARCH_PROTOCOL.md* (Commit d2502814) [Repository file]. In *algorithmacy-lab*. GitHub. https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/d2502814b284c91917827c0d5ecfccca35756116/org_frontier/protocol/RESEARCH_PROTOCOL.md
>
> Hunt, R. (2026f, September 15). *org_frontier/STRUCTURAL_FINDINGS.md* (Commit d2502814) [Repository file]. In *algorithmacy-lab*. GitHub. https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/d2502814b284c91917827c0d5ecfccca35756116/org_frontier/STRUCTURAL_FINDINGS.md
>
> Hunt, R. (2026g, August 21). *sentence-by-sentence/STAGES.md* (Commit d2502814) [Repository file]. In *algorithmacy-lab*. GitHub. https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/d2502814b284c91917827c0d5ecfccca35756116/sentence-by-sentence/STAGES.md
>
> In the text, change n.d.-a to 2026a, and so on through g, and add locators to the quotations: line 37, (Hunt, 2026g, lines 4 to 5); line 72, (Hunt, 2026b, lines 162 to 164); line 74, (Hunt, 2026b, line 182).

Evidence: Each date is the last commit to the file at contrib d2502814, read through the GitHub connector. All seven links returned status 200. The commits carry the names Roger Hunt, Ludwitt, and Cursor Agent. Roger should confirm that he is the author to list.

### M12. MAJOR. The role of the bots in writing the paper is not disclosed plainly

Location: section 7, line 102, add after this sentence; byline, line 3.

Original text:

> The paper describes the pipeline that produces it, and a stage of that pipeline judging the pipeline is not an independent test.

Problem: A reader learns only that the pipeline "produces" the paper. The byline names Roger alone, and the text says "I separate three layers." The upstream files show that Stage 2 proposed the three layers and Stage 3 drafted the propositions and the table. The blueprint and the December 19 position are also credited to bots as authors. A reviewer or editor will treat this as an authorship question.

Revision:

> Bots in this pipeline drafted the text, the three layers of independence, and the propositions, and [Roger to state his own review and changes].

Evidence: 02_RESEARCH_SYNTHESIS.md section 6.1, item 2; 03_ALGORITHMACY_ANALYSIS.md sections 6 and 7. The placeholder is deliberate, because no file records Roger's own review. Roger should also decide whether the December 19 position can be cited to a document of his own. I found no such document in the inputs.

### Length after the fixes

Body prose is 2,899 words. The body revisions above add about 245 words, before the locators and small MINOR changes. The target is under about 3,000. These sentences repeat other passages, and cutting them removes 116 words, which leaves about 3028:

1. line 19 (41 words): "Section 2 reviews the baseline audit of earlier pieces. Section 3 describes the design. Section 4 separates the three layers of independence. Section 5 compares neighboring systems. Section 6 examines the boundary with algorithmacy. Section 7 states the limitations and concludes."
2. line 57 (22 words): "The distinction among the three layers concerns how checking is arranged, and Section 6 explains why it does not depend on algorithmacy."
3. line 98 (13 words): "Additional bots do not supply the other human in the essay's competence definition."
4. line 106 (40 words): "The paper describes a staged, file-backed workflow for conceptual scholarship and separates role, context, and error independence. The pipeline documents a separate role for the auditor and supports separate context through its files. It documents no separate source of error."

The line 98 cut removes one of the four listed propositions, which line 96 already states, so "four untested conceptual propositions" must become "three." The writer needs a few more small cuts to finish under 3,000. The table adds roughly 200 words if a venue counts it.

## 2. MINOR findings

| id | location | original text or problem | revision |
|---|---|---|---|
| m1 | Line 13 | "seven bot profiles show the design as deployed that morning (Academic Coordinator, 2026)". The blueprint cannot support this, and four of the seven profiles are not in the References. | Move the citation to follow "set out in an architecture blueprint," as its own sentence, and add entries for the Academic Coordinator, Deep Reader, Research, and Research Writer profiles, or say that three are cited. |
| m2 | Line 144 | *Correlated errors in large language models*. arXiv. | Cite the published version: Kim, E. M., Garg, A., Peng, K., & Garg, N. (2025). Correlated errors in large language models. *Proceedings of Machine Learning Research, 267*, 30038-30066. https://proceedings.mlr.press/v267/kim25e.html |
| m3 | Line 74 | "treat mediation as necessary" and "The same essay warns". The source says strict mediation. "The same essay" follows a citation to n.d.-d, but the quotation is from n.d.-b. | "treat strict mediation as necessary"; "The earlier essay warns". |
| m4 | Line 39 | "removing the outline stage lowered article scores". In Table 2, organization rose from 4.82 to 4.87, although the authors' text says all metrics fell. | "removing the outline stage lowered most article scores". |
| m5 | Line 57 | "and when the verifier supplied the correct values, the agent fixed 33". Stage 2 also recorded that values with diagnoses fixed all 35, which is closest to this auditor's contract. | Add: "With both, it fixed all 35 (Zhang et al., 2026)." |
| m6 | Line 92 | "substitutability of any role collapses the triad". The model result concerns alternatives where either one suffices. | "substitutability of any role, where either alternative suffices, collapses the triad". |
| m7 | Line 23 | "written on December 24, 2026" is pinned to lines 33 to 54, which give no date. | Pin the date to line 97, which names the December 24 reviews and articles. |
| m8 | Line 25 | The contested conclusion is never quoted. | After the first quotation, add: "The same item is headed 'No verbatim quotations'" with line 50. |
| m9 | Lines 7 and 47 | The abstract says context independence means "each stage works from files". Line 47 says the checker works "apart from the writer's conversation". | Use the line 47 definition in both places. |
| m10 | Lines 92 and 96 | The authorization rule and the statement about coauthors have no citation. | Cite Academic Coordinator (2026, line 376) for the first. Attribute the second to the project brief in the text. |
| m11 | Lines 61, 62, and 66 | Trailing spaces and a missing blank line join two paragraphs. Line 66 stands alone after the contribution statement and does not say why it matters. | Remove the spaces, add the blank line, and move line 66 before line 64. |
| m12 | Line 53 | "Self preference" and "self-preference" in one sentence. | Use "self-preference". |
| m13 | Lines 17 and 64 | "The contribution is narrow" and "The contribution is therefore narrow". | Keep the second. |
| m14 | Lines 25, 41, 90, 92, and 102 | Repeated denials, for example "The table compares framings. It is not a measured classification." Many carry needed limits, so only the duplicates need to go. | Line 90: "The table compares framings and measures nothing." Leave the limits in lines 25 and 102. |
| m15 | Lines 13, 37, 70, and 72 | The text uses both "I" and "the author" for Roger. | Use "my" where the author means Roger, for example "my repository". |

## 3. Citation audit

Parity: 28 works are cited in the text and 28 entries are in the References. There are no uncited entries and no missing entries. I found no spelling mismatches. The one year problem is M10.

### 3.1 DOI and URL resolution

All 13 DOIs are registered in the doi.org handle service. The six DOIs that Stage 2 left open all resolve to the correct arXiv records.

| DOI or URL | work | result |
|---|---|---|
| S19, 10.48550/arXiv.2512.08296 | Kim, Y., et al. | resolves; title and 20 authors match; year of cited version is 2026 |
| S21, 10.48550/arXiv.2506.07962 | Kim, E., et al. | resolves; title and 4 authors match |
| S22, 10.48550/arXiv.2612.05742 | Wei et al. | resolves; title and 5 authors match; version 2, December 5, 2026 |
| S24, 10.48550/arXiv.2608.28596 | Jha et al. | resolves; title and 3 authors match; submission history says June 17, 2026 |
| S25, 10.48550/arXiv.2608.28631 | Dong & Chen | resolves; title and 2 authors match; August 5, 2026 |
| S26, 10.48550/arXiv.2612.40515 | Zhang et al. | resolves; title and 7 authors match; December 24, 2026 |
| 10.48550/arXiv.2504.03846 | Chen et al. | resolves; match |
| 10.48550/arXiv.2408.06292 | Lu et al. | resolves; match |
| 10.48550/arXiv.2604.02460 | Tran & Kiela | resolves; match |
| 10.1162/tacl_a_00713 | Kamoi et al. | registered; Crossref matches volume 12, pp. 1417-1440; publisher page returned 403 to this fetch |
| 10.1162/tacl_a_00638 | Liu et al. | registered; Crossref matches volume 12, pp. 157-173; publisher page returned 403 to this fetch |
| 10.18653/v1/2025.findings-emnlp.320 | Schmidgall et al. | resolves; Crossref matches pp. 5977-6043 |
| 10.18653/v1/2024.naacl-long.347 | Shao et al. | resolves; Crossref matches pp. 6252-6278 |
| https://arxiv.org/abs/2310.01798 | Huang et al. | 200; match |
| https://arxiv.org/abs/2505.06120 | Laban et al. | 200; match |
| https://www.anthropic.com/engineering/multi-agent-research-system | Anthropic | 200; redirects to /research/; match |
| https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab | Hunt, seven entries | 200; front page only (M11) |

### 3.2 Reference status and support

| reference | status | access in this audit | cited at line | support |
|---|---|---|---|---|
| Academia Pipeline Coordinator (2026) | VERIFIED AS CITED | local profile, read | 37 | SUPPORTS |
| Academic Coordinator (2026) | VERIFIED AS CITED (unpublished local file) | local file, read | 13 to 102, 22 citations | SUPPORTS, except line 43 (WRONG pin, M8). Line 13 is WEAK: the blueprint cannot show the design as deployed (m1) |
| Adler & Van Doren (1972) | VERIFIED AS CITED | scan text at archive.org, pp. 163-164 read | 39 | SUPPORTS. Rule 9 is on p. 164 |
| Algorithmacy Theorist (2026) | VERIFIED AS CITED | local profile, read | 70, 94 | SUPPORTS |
| Anthropic (2025, June 13) | VERIFIED AS CITED | web page, date and token passage read | 43 | SUPPORTS. The URL redirects to /research/ on the same site |
| Chen et al. (2025) | VERIFIED AS CITED | arXiv abstract | 53 | SUPPORTS |
| Dong & Chen (2026), S25 | VERIFIED AS CITED | arXiv abstract | 17, 62, 64 | SUPPORTS |
| Huang et al. (2024) | VERIFIED AS CITED | arXiv abstract; ICLR 2024 in the record | 53 | SUPPORTS |
| Hunt (n.d.-a) to (n.d.-g) | REAL WORK WITH WRONG DETAILS (M11) | all seven files read at commit d2502814, cited passages | 37, 72, 74, 92, 96 | SUPPORTS for the cited facts. Line 74 drops "strict" (m3). Line 92 is selective (M1) |
| Jha et al. (2026), S24 | VERIFIED AS CITED | arXiv abstract; keyword passages in full text | 17, 62, 64 | SUPPORTS |
| Kamoi et al. (2024) | VERIFIED AS CITED | Crossref record; keyword passages in arXiv full text | 53, 104 | SUPPORTS |
| Kim, E., et al. (2025), S21 | VERIFIED AS CITED; a published version exists (m2) | arXiv abstract; keyword passages in full text; PMLR record | 51, 104 | SUPPORTS, but line 51 leaves out the cross-provider finding (M3) |
| Kim, Y., et al. (2025), S19 | REAL WORK WITH WRONG DETAILS: year should be 2026 (M10) | arXiv abstracts of versions 1 to 3 | 66 | SUPPORTS, from version 3 only |
| Laban et al. (2026) | VERIFIED AS CITED | arXiv abstract; ICLR 2026 confirmed on the Microsoft Research page | 35 | SUPPORTS |
| Liu et al. (2024) | VERIFIED AS CITED | Crossref record; keyword passages in arXiv full text | 43 | SUPPORTS |
| Lu et al. (2024) | VERIFIED AS CITED | arXiv abstract; reviewer passage in full text | 61, 64 | SUPPORTS |
| Manuscript Auditor (2026) | VERIFIED AS CITED | local profile, read | 49 | SUPPORTS |
| Schmidgall et al. (2025) | VERIFIED AS CITED | Crossref record; keyword passages in arXiv full text | 61, 64, 104 | SUPPORTS |
| Shao et al. (2024) | VERIFIED AS CITED | Crossref record; Table 2 in arXiv full text | 39 | SUPPORTS for six of seven metrics (m4) |
| Tran & Kiela (2026) | VERIFIED AS CITED | arXiv abstract | 66, 104 | SUPPORTS |
| Wei et al. (2026), S22 | VERIFIED AS CITED | arXiv abstract | 51, 104 | SUPPORTS |
| Zhang et al. (2026), S26 | VERIFIED AS CITED | arXiv abstract | 57 | SUPPORTS, with an omission (m5) |

### 3.3 Factual claims without a citation

1. Line 25, the quotation counts and the later check of PR #1892. See M9.
2. Line 15, the profile file times. See M7. A file time has no published source, so stating how it was read is enough.
3. Line 27, "No run log was found." This reports the project's own search. I did not repeat that search.
4. Line 55, the episode about Stages 1 and 2. The stage files confirm it. See M9.
5. Lines 92 and 96, authorization and coauthors. See m10.

## 4. Quotations, pins, and facts

Every quotation was matched by script against the source text after line breaks and bold markers were removed.

| line | quotation or fact | source checked | status |
|---|---|---|---|
| 25 | "The four reviews contain zero curly-quoted passages" | ARCHITECTURE.md line 50 | VERIFIED |
| 33 | "Stages run one at a time. No parallel fan-out" | ARCHITECTURE.md line 179 | VERIFIED |
| 37 | "done means the page shows it, not that the session says so" | STAGES.md lines 4 to 5 | VERIFIED, no locator in the text (M11) |
| 41 | "The auditor must be a different bot from the writer..." | ARCHITECTURE.md line 121 | VERIFIED |
| 70 | Oracy, literacy, and algorithmacy definitions | Theorist profile, decoded lines 4, 5, and 6 | VERIFIED |
| 70 | "Algorithmacy is not legibility..." | Theorist profile, decoded line 10 | VERIFIED |
| 72 | The essay's competence definition | literacy_or_algorithmacy.md lines 162 to 164 | VERIFIED, no locator in the text (M11) |
| 74 | "The surface lies" | literacy_or_algorithmacy.md line 182 | VERIFIED, no locator in the text (M11) |
| 15 | Blueprint line 4; modes at lines 6 to 13 | ARCHITECTURE.md | VERIFIED |
| 15 | Profile file times, 7:00 to 7:01 a.m. ET | file times on the box | VERIFIED; the chronology drawn from them is not (M7) |
| 23 | None of the five pieces mentions the repository | five local files searched; four reviews match the PR | VERIFIED |
| 23 | "written on December 24, 2026" | ARCHITECTURE.md line 97; file times | VERIFIED fact, WRONG pin (m7) |
| 25 | 103, 90, and 12 quoted strings | my recount: 104, 89, and 13 | SOFTENED to approximately confirmed; the rule is unstated (M9) |
| 27 | Single pass; three of four reviews share an arc | ARCHITECTURE.md lines 51 and 52 | VERIFIED as reports of the blueprint. The review arc itself was not compared again |
| 29 | Debate log caught errors | ARCHITECTURE.md line 67; hart-fuller-verification.md line 46 | VERIFIED. The manuscript says "a misquotation" and the blueprint uses the plural, which is a fair softening |
| 33, 35, 41 | Roster, reading rule, one revision, mode field | ARCHITECTURE.md lines 166 to 179, 227, 296 to 315, 319, 508 | VERIFIED |
| 37 | Coordinator opens the file at each gate | coordinator profile, decoded line 22 | VERIFIED |
| 37 | No stage starts until the earlier gate passes | RESEARCH_PROTOCOL.md lines 22 to 23 | VERIFIED |
| 39 | Reading stops before criticism | ARCHITECTURE.md line 115 | VERIFIED |
| 43 | Cost answered by sequence and one loop | ARCHITECTURE.md line 118 | WRONG pin (M8) |
| 49 | Auditor did not write earlier stages | auditor profile, decoded line 3 | VERIFIED |
| 49 | No model recorded | all seven profile.json and settings.json files | VERIFIED. No field names a model |
| 92 | Relay and store factor | mediated_or_irreducible.md lines 51 to 54 and 117 to 120 | VERIFIED |
| 92 | Substitutability | STRUCTURAL_FINDINGS.md lines 32 to 37 | SOFTENED (m6) |
| 92 | Validation gap | llms.txt lines 51 to 53 | VERIFIED |
| 94 | Records of thought | Theorist profile, decoded lines 5 to 6 | VERIFIED |
| 96 | One visible human can be in a triad | literacy_or_algorithmacy.md lines 188 to 193 | VERIFIED |

The manuscript prints no bot ids or box paths, so there were none to check in its text.

C04: PASS. The four reviews contain no curly quotation marks and do contain straight-quoted passages from their sources. The manuscript reports the blueprint's count as correct, contests the conclusion, and says that the reviews did not lack quotations. The remaining problem is traceability (M9).

## 5. Coverage and upstream fidelity

| input or finding | in the manuscript | assessment |
|---|---|---|
| ARCHITECTURE.md baseline, design, contracts, modes | sections 2 and 3 | covered |
| Seven live profiles | three cited, seven mentioned | partial (m1) |
| External literature from the blueprint | sections 3 to 5 | covered. Ahrens, Toulmin, Wataoka et al., and Du et al. are left out, with reasons recorded for the first two. Stage 2 contested the general claim from Du et al. |
| Brief: three conditions, numeracy, Möbius form | absent | gap (M5) |
| Stage 2: independence is not shown in the error sense | section 4 | covered, but the test is too weak (M3) |
| Stage 2: C01 partly supported | line 15 | changed in strength (M7) |
| Stage 2: contribution gap and seven rival explanations | sections 5 and 7 | covered |
| Stage 3: propositions P1 to P4 | line 98 | covered. P5, on the dissertation, is reasonably left out |
| Stage 3: relay caution, depth result, and platform as third party | absent | dropped (M1, M2) |
| Stage 3: "Not established" | Table 1, abstract, line 98 | changed in strength (M4) |
| APA rule not attributed to CLAUDE.md | not mentioned | correct. CLAUDE.md has no APA or parity rule |

I found no invented results.

## 6. Lab grounding

PASS with fixes. The manuscript uses seven of the thirteen lab files recorded in Stage 3. All seven exist at contrib commit d2502814, and each named path is exact:

1. llms.txt
2. org_frontier/essays/literacy_or_algorithmacy.md
3. org_frontier/essays/mediated_or_irreducible.md
4. org_frontier/essays/studying_algorithmacy.md
5. org_frontier/protocol/RESEARCH_PROTOCOL.md
6. org_frontier/STRUCTURAL_FINDINGS.md
7. sentence-by-sentence/STAGES.md

The connector copies match the local copies at that commit. The unused files are the transparency audit, the explainability audit, the cooption phase diagram, two draft arguments, and CLAUDE.md. Leaving them out is reasonable at this length. STRUCTURAL_FINDINGS.md is used selectively (M1), and the references need stable links (M11).

## 7. Theory fidelity

| check | result |
|---|---|
| December 19 definitions | PASS. All three are verbatim. |
| Modes and competencies | FIX. The modes are called competences (M6). The competency pairs in Table 1 match the profile for literacy and algorithmacy. |
| Three parallel conditions | FIX. Not stated (M5). |
| Numeracy model, not Ong | FIX for the omission (M5). No claim follows Ong. |
| Algorithmacy is not legibility | PASS. Quoted in line 70 and applied in line 94. |
| Möbius form | FIX. Not stated (M5). |
| No consciousness claims | PASS. None appears. |
| Scope of model results | PASS. Line 92 states the validation gap and that nothing was computed. |

The dispatch for this audit wrote "idempotent interaction." The profile, the blueprint, and Table 1 all say "idempotent interpretation." The manuscript is right.

## 8. Strongest objections, ranked by damage

1. The boundary verdict comes from an analogy that leaves out contrary evidence. Why it hurts: It undercuts the paper's only theoretical conclusion. The pipeline has loops, and the cited lab file has a chain that stays triadic. What would answer it: M1 and M4. A full answer would specify a model of the workflow and compute it.
2. The paper looks for a second human and overlooks the platform. Why it hurts: The author depends on an opaque system run by a company with its own interests. That is close to the essay's own example of a hidden triad. What would answer it: M2. A full answer needs evidence on what the platform reads, decides, and commits for other parties.
3. The three layers of independence are not three. Why it hurts: The cited studies suggest that model errors correlate across vendors. The auditor also reads every upstream file, including the outline, so it inherits the writer's framing. What would answer it: M3 and m9. A seeded-error test with same-model, different-model, and human auditors would answer it.
4. The paper's authorship and its theory come from the bots it studies. Why it hurts: Editors will ask who formed the argument. The byline and first person say Roger, and the stage files say Stages 2 and 3. What would answer it: M12, plus Roger's own statement of what he reviewed and changed.
5. The paper reports no evidence that the design works. Why it hurts: The admission is honest, but it leaves a system description with one anecdote, and that anecdote comes from the pipeline's own record. What would answer it: The matched comparison in line 104, or a run log for this paper with defects found and fixed at each stage.
6. The contribution is thin beside Paper Pilot and CrossAudit. Why it hurts: Both have stronger controls, human gates or separate vendors, and both report trials. What would answer it: A feature table against both systems, with search terms and dates that support the gap claim.
7. The design answers a problem that was not established. Why it hurts: Section 2 says that the single-pass history is unverified and that one of the audit's main complaints was wrong. What would answer it: Add the run history for the five pieces if it exists, or present the baseline as motivation only.
8. Readers cannot check the primary sources. Why it hurts: The blueprint, profiles, and stage files are unpublished, so the line pins lead nowhere for a reader. What would answer it: Deposit the blueprint, profiles, and stage files with the paper, after Roger approves what may be public.

## 9. Prose, hygiene, and paper mode

| check | result |
|---|---|
| Hidden Unicode | PASS. clean_prose.py --inspect reported total_flagged 0 on 26,690 characters. |
| Dashes in body prose | PASS. None. The only match was the table rule on line 81. |
| Bold in body prose | PASS. None. |
| AI tells | MINOR. Repeated denials, a section roadmap, and a repeated contribution line (m13, m14). No sales language, stock AI words, or sayings. Section shapes vary. |
| Claim strength | FIX. M3, M4, and M7. |
| Title | PASS. "A Staged, File-Backed Workflow for Conceptual Scholarship" has no subtitle. |
| Citation placement | PASS. All 61 parenthetical citation groups end their sentences. |
| APA 7 | FIX. Initials for the two Kim papers (M10), dates and links (M11), and three quotation locators (M11). |
| Length | PASS now, at 2,899 words of body prose. See the length note in section 1. |
| Abstract | 224 words. The brief sets no limit. |
| Anonymization | Not applicable. No venue is named, and the byline is present. A blind venue would need the byline, the repository links, and the first person removed. |
| Coauthor and reviewer comments | Not applicable. The brief lists none. |

## 10. Unverified items

1. That one agent did every stage of the five earlier pieces. No run log was examined. Access: none.
2. The model behind each bot. The profiles and settings files name none. Access: full files.
3. Any effect of the pipeline on quality, speed, or cost. No comparison exists.
4. The exact 103, 90, and 12 counts. My recount was close, and Stage 2's script was not available to me.
5. The publisher's own pages for Kamoi et al. and Liu et al. Both returned 403 to this fetch. Crossref confirms the records, and I used the arXiv texts.
6. Support was checked against abstracts only for Chen, Dong and Chen, Huang, Laban, Tran and Kiela, Wei, Zhang, and Y. Kim. No external source was read in full.
7. The content of Peters et al. and Reyna and Brainerd, proposed in M5. Access: metadata only. The full text of Stark and Vanden Broeck was not read.
8. That Roger is the author to list for the seven lab files. The commits carry three names.
9. Roger's own review of the manuscript, left as a placeholder in M12.
10. The claim that no other system combines these features. No new literature search was run.
