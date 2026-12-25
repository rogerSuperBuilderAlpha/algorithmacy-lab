# Stage 2 Research Synthesis: academia-workflow-paper

Mode: paper. Effort: short. Stage: 2, Research. Written Friday, December 25, 2026 (ET).

Label key: QUOTE is verbatim text with a pin. SOURCE is a paraphrase of a source with a pin or DOI. LAB is a repository path with a ref. INFERENCE is this stage's reading. PROPOSAL is a suggestion for later stages. UNVERIFIED marks what was not confirmed.

Pin key: L is a physical line in ARCHITECTURE.md, 00_BRIEF.md, or a named lab file. d is a line of the decoded description field in a live profile. S01 to S30 are the external sources in section 9. Page ranges in references use plain hyphens here.

Access key: FT means the full text was opened and the passages used here were read; it does not mean a cover-to-cover reading. ABS means the abstract was read. WEB means the whole web page was opened and the passages used were read. META means only the bibliographic record was confirmed.

## 1. Main results

1. SOURCE. Of the 22 Stage 1 claims, 16 are supported, 5 are partly supported, 1 is contested, and 0 are not checked.
2. LAB. PR #1892 is accessible. Its files contradict the baseline statement that the four reviews have no verbatim quotations (C04).
3. LAB. The APA 7 and citation parity rule is not in repo CLAUDE.md, in any of its 13 committed versions. The rule is written in two live bot profiles and in ARCHITECTURE.md (section 4.2).
4. INFERENCE. The design parts are not new one by one. Paper Pilot (S24) has approval gates and evidence tracing for manuscripts. CrossAudit (S25) has independent audits, a versioned record, and bounded revision. The paper needs a narrower contribution than "a gated, audited writing pipeline."
5. INFERENCE. The auditor is a separate bot. The files do not show that it runs on a separate model. The paper may claim role independence, and it may not claim independent error.

## 2. Claim checks, C01 to C22

"Supported" means that the source read bears out the claim as Stage 1 recorded it. For design claims, it means that the rule exists as stated. It does not mean that the rule has been shown to work.

| id | mark | source read | finding |
|---|---|---|---|
| C01 | partly supported | ARCHITECTURE L4; file times of ARCHITECTURE.md and seven profile.json files | SOURCE: the seven profiles carry times from 07:00:40 to 07:01:20 ET. ARCHITECTURE.md was last saved at 07:01:29 ET. The sentence "Nothing in this file has been deployed" was therefore out of date in the saved file. INFERENCE: it was probably true when drafted. |
| C02 | supported | ARCHITECTURE L6 to L13; coordinator profile d3 | SOURCE: both list paper, book-review, debate, and essay. |
| C03 | supported | Five pieces on PR #1892 at head 1f6a7074; local copies | LAB: a search of the five pieces for `algorithmacy-lab`, `org_frontier`, `submissions/`, and Φ returned zero matches. The same holds for all 12 files on the PR. The local and PR copies of the five pieces match. |
| C04 | contested | Four reviews on PR #1892; extracted source texts in the four local source/ folders | LAB: the literal count holds, because the reviews contain zero curly-quoted passages. The conclusion drawn from it does not hold. The reviews use straight quotation marks. See section 4.1. |
| C05 | partly supported | ARCHITECTURE L51; S08, S11, S15, S21 | SOURCE: work on self-correction supports the general worry. UNVERIFIED: no run log was found that shows one agent did every stage. INFERENCE: a new bot removes the shared conversation, and it may keep the shared model errors (S21). |
| C06 | supported | Headings of four reviews on PR #1892 | LAB: the Orzack, Elgin, and Sorell reviews share the arc of reconstruction, "Sharpens Algorithmacy," "Break Down," and synthesis. The Papineau review uses different headings for a similar movement. |
| C07 | supported | /workspace/debate-series/, 12 verification logs searched, relevant rows read | SOURCE: hart-fuller-verification.md L46 records "Misquote fixed." bloor-latour-verification.md L5 records page numbers that previews hid. Caution: the three misquotations in the Bloor and Latour log are Latour's misquotations of Bloor, not errors in the draft. |
| C08 | supported | GitHub commit and recursive tree for f18dd5f0 | LAB: the shared root tree returns 23,433 entries and is not truncated. T04 stands: 7d7da268 and d2502814 are commits, not trees. |
| C09 | supported | ARCHITECTURE L115; S01, p. 164 | SOURCE: Rule 9 delays criticism until outline and interpretation are complete. INFERENCE: the rule orders one reader's work. Splitting it across bots is an extension, not a finding of the book. |
| C10 | supported | ARCHITECTURE L170, L179; coordinator profile d21 | SOURCE: both require sequential stages. S04 reports gains for parallel search, so those gains do not transfer to this design. |
| C11 | partly supported | ARCHITECTURE L229, L270; 01_DECONSTRUCTION.md page note | SOURCE: the rule exists. Stage 1 met it with line pins because the inputs have no pages. The rule needs a clause for unpaginated sources. |
| C12 | supported | ARCHITECTURE L197 to L199; brief L5 | SOURCE: the text is as quoted. T07 stands: short effort is not defined for paper mode. This stage used the 15 to 30 source target in the paper column (L187) and kept the prose compact. |
| C13 | supported | ARCHITECTURE L319; coordinator profile d25 | SOURCE: one revision and one recheck, then a stop. |
| C14 | supported | Coordinator profile d24; ARCHITECTURE L361; brief L31 | SOURCE: runs proceed end to end by default. S05 gives evidence relevant to the cost of this choice. See rival 5. |
| C15 | partly supported | Deep Reader profile d22; Stage 1 folder listing; dispatch | SOURCE: the profile says HANDOFF_1.md. The file on disk is HANDOFF_01.md. The dispatch overrides the profile. This stage follows the dispatch with HANDOFF_02.md. |
| C16 | supported | Research profile d3 | SOURCE: the sentence is present as quoted. |
| C17 | supported | Academic Coordinator profile d20 | SOURCE: the routing text and the added end-to-end clause are both present (T02). |
| C18 | partly supported | Manuscript Auditor profile, all 22 lines; S21, S22, S25 | SOURCE: the role is separate, and the auditor checks against sources. UNVERIFIED: the model behind each bot. The profile fields read here name no model. |
| C19 | supported | ARCHITECTURE L371; coordinator and Deep Reader profiles; brief L34 | SOURCE: the rule appears in all of these. This confirms a standing rule. It does not test the theory. |
| C20 | supported | Theorist profile d12; llms.txt at contrib, L51 to L55 | LAB: llms.txt states the same in-silico scope and validation gap. |
| C21 | supported | Brief L5, L18, L25 | SOURCE: solo author, short effort, under about 3,000 words. |
| C22 | supported | PR #1892 metadata, read December 25, 2026 | LAB: open, unmerged, 12 files, base contrib, head 1f6a7074. |

Count: 16 supported (C02, C03, C06, C07, C08, C09, C10, C12, C13, C14, C16, C17, C19, C20, C21, C22); 5 partly supported (C01, C05, C11, C15, C18); 1 contested (C04); 0 not checked.

## 3. Checks on the external claims in ARCHITECTURE.md sections 2 and 7

| ARCHITECTURE claim | mark | documented finding | what the paper may say |
|---|---|---|---|
| Adler and Van Doren, L115 | supported | SOURCE: the rules summary at pp. 163-164 lists three stages and Rule 9 (S01). | The Reader stage follows the first two stages of analytical reading. |
| Ahrens, L116 | partly supported | SOURCE: the cited web page describes a literature note as a source reference with optional attached notes, and as a kind of permanent note (S02). It does not say that the note records the source "in its own terms." | Say that the pipeline separates source notes from synthesis notes. Do not credit Ahrens with "in its own terms." |
| Toulmin, L117 | supported | SOURCE: the cited page describes claim, data, warrant, backing, qualifier, and rebuttal (S03). | Stage 1 uses a reduced Toulmin table. It has no backing or rebuttal column. |
| Anthropic, L118 | supported | SOURCE: task objective, output format, source guidance, and boundaries; about 15 times chat tokens; filesystem outputs; rubric judge (S04). | Cite for delegation and file outputs. Do not transfer the performance gain, which concerns parallel search. |
| Agent Laboratory, L119 | supported | SOURCE: three phases, with a checkpoint after each subtask in co-pilot mode (S05). | The pipeline's single optional checkpoint is a weaker form of this. |
| The AI Scientist, L120 | supported | SOURCE: an automated reviewer follows NeurIPS guidelines (S06). Its false positive rate was higher than the human baseline, 0.31 against 0.17. | A reviewer after drafting is precedent. It is not proof of quality. |
| Huang et al., L121 | supported | SOURCE: models struggle to correct reasoning without external feedback (S08). The tests are reasoning benchmarks. | Use "reasoning tasks." The step to manuscript audit is INFERENCE. |
| Self-preference, L122 | partly supported | SOURCE: S09 and S10 report self-preference. S11 finds that much of it tracks better answers, while harmful self-preference persists when the evaluator itself errs. | Say that self-preference is documented and that its harm depends on the case. |
| Du et al., L123 | contested as a general claim | SOURCE: debate improved factuality and reasoning on tested tasks (S12). S08 reports 83.0 for debate and 88.2 for self-consistency on GSM8K at nine responses. | Do not cite debate as proof that an adversarial read improves papers. |
| Laban et al., L124 | supported | SOURCE: a mean drop of 39 percent across six generation tasks (S13). The setting is a user instruction revealed over several turns. | Cite for giving a full written brief. The step to handoffs between bots is INFERENCE. |
| STORM, L125 | partly supported | SOURCE: removing the outline stage lowered the article scores (S14). The passages read do not show that outline quality predicts article quality. | Say that an outline stage helped in one ablation on Wikipedia-like articles. |
| Lab protocol, L126 | supported | LAB: RESEARCH_PROTOCOL.md L22 to L23; STAGES.md L3 to L7. | Cite repo paths as the design's local ancestors. |

SOURCE. ARCHITECTURE L523 lists the /research/ address for the Anthropic post. That address opens, and the page also resolves at /engineering/. ARCHITECTURE cites two papers as preprints that now have published versions: S05 (Findings of EMNLP 2025) and S12 (ICML 2024). S06 has a later Nature article with a larger author list (S07).

## 4. Stage 1 leads

### 4.1 Baseline claims against PR #1892

LAB. The check read all 12 files at head 1f6a7074200f5d65a68a029285cdc22717a5f560. The reviews count is below. "Found in source" means that the quoted string, after case and punctuation were normalized, appears in the extracted source text on the box.

| review | straight-quoted strings | found in source | found, six or more words | curly-quoted |
|---|---|---|---|---|
| Orzack, *Adaptationism* | 42 | 38 | 5 | 0 |
| Sorell, *Privacy and Surveillance* | 34 | 32 | 5 | 0 |
| Elgin, *Epistemic Ecology* | 23 | 17 | 1 | 0 |
| Papineau, *Causation* | 4 | 3 | 1 | 0 |
| total | 103 | 90 | 12 | 0 |

LAB. One matched passage in the Sorell review is "thoughtful, clearheaded adults who also have the benefit of formal education meeting international standards and ongoing access to reliable sources of general information," cited there to Sorell (2026, p. 21).

LAB. The strings include single terms and one article title, so 90 is a count of matched strings, not of substantial quotations. The 13 unmatched strings may be scare quotes, words from other works, or extraction faults. They were not resolved one by one.

INFERENCE. The defensible baseline claim is that long verbatim quotation was sparse and uneven. The Papineau review had almost none. The reviews did not lack quotation.

| baseline line | result |
|---|---|
| L49, no lab grounding | supported, zero matches in five pieces |
| L50, no verbatim quotations | contested, see the table above |
| L51, one agent did every stage | UNVERIFIED as process history; the finished files cannot show it |
| L52, repeated arc | supported for three of four |
| L53, "The reviews cite Hunt only in the byline" | supported for the four reviews; one match each, in the byline. In the intelligence article the other two matches are John Hunter, not Roger Hunt |
| L54, author-leading citations from 6 to 67 | approximately supported; this stage's pattern counted 6 for Papineau and 69 for the intelligence article, and the counting rule behind 67 is not stated |

### 4.2 Written source of the APA 7 and parity rule

1. LAB. CLAUDE.md at contrib contains no use of "APA," "parity," or "one-to-one." The same is true of all 13 committed versions, from 7b1dd489 (June 2, 2026) to c8552dfe (November 27, 2026).
2. LAB. CLAUDE.md at contrib does say, at L39, "Every citation is verified against its source." That is a support rule, not a style or parity rule.
3. SOURCE. The full rule is written in the Academia Pipeline Coordinator profile at d36: "APA 7 references with 100 percent one-to-one parity between in-text citations and the reference list." ARCHITECTURE L373 holds the same text. The Research Writer profile (d19) and ARCHITECTURE L492 hold a shorter form.
4. SOURCE. The citation-audit skill gives the matching procedure at step 1: "cross-check both directions (uncited references, citations with no entry)." It does not name APA.
5. LAB. submissions/debate_series/TEMPLATE.md L39 and L50 require APA 7 for debate posts only.
6. LAB. T05 has a second part. TEMPLATE.md L46 says that CLAUDE.md keeps citations off the ends of sentences. That rule was in CLAUDE.md from a1fc4015 (August 9, 2026) and was removed by c8552dfe on November 27, 2026. TEMPLATE.md was committed on November 28, 2026. Its note was out of date by one day.

INFERENCE. The earliest written source of the full parity rule found here is the December 25, 2026 pipeline text. Searches covered the committed CLAUDE.md history, code search on the repository's default branch, writing skills, bot profiles, and local Markdown. UNVERIFIED: whether Roger stated it earlier in a chat that was not searched.

PROPOSAL. The brief should cite the coordinator profile, not CLAUDE.md, for APA 7 and parity. It also needs a placement rule, because CLAUDE.md no longer has one. Research holds a recorded instruction from Roger, dated December 5, 2026, that academic prose should put APA 7 citations at the end of the sentence and avoid author-leading citations. The coordinator should confirm that this applies here before Stage 4.

### 4.3 Remaining leads

1. SOURCE. The twelve rows in ARCHITECTURE section 2 are checked in section 3 above.
2. The contribution gap and rivals are in section 7.
3. LAB. PR #1893 is open and unmerged at head ec852bfa, with 30 files that pin PyPhi. INFERENCE: it does not bear on this paper.

## 5. Extensions from neighboring literatures

### 5.1 Multi-agent research and writing systems

1. SOURCE. PaperOrchestra turns unstructured research material into LaTeX manuscripts and reports gains over autonomous baselines (S23).
2. SOURCE. Paper Pilot sets eight owner approval gates, claim classes, audit logs, and evidence-locked revision (S24). In its benchmark, ungated drafters fabricated up to 25 percent of citations. The same models fabricated none under its evidence-locked rules. The authors call the wider evaluation preliminary.
3. SOURCE. CrossAudit has a different vendor's agent audit each increment against a rulebook written by a person, and it stores verdicts as git commits (S25). Its authors state that their trial does not show either vendor to be better.
4. SOURCE. The Nature version of The AI Scientist is confirmed as a record (S07). The developer's own summary lists weak rigor and inaccurate citations among current limits: https://sakana.ai/ai-scientist-nature/.

### 5.2 Coordination cost and failure

1. SOURCE. A study of 260 configurations found changes from +80.8 percent on decomposable financial reasoning to -70.0 percent on sequential planning, relative to one agent (S19).
2. SOURCE. The same study found that independent agents amplified errors 17.2 times, against 4.4 times under centralized coordination (S19).
3. SOURCE. A failure taxonomy for multi-agent systems has three groups: system design, misalignment between agents, and task verification (S18). It warns that a verifier can perform only superficial checks.
4. SOURCE. Single agents matched or beat multi-agent systems on multi-hop reasoning when thinking tokens were held equal (S20). The authors expect multi-agent systems to compete when one agent uses its context poorly.

### 5.3 Self-correction and context

1. SOURCE. A critical survey finds that self-correction works well when reliable external feedback is available (S15).
2. SOURCE. When a verifier only located and diagnosed 35 numerical errors, a writing agent fixed none. When it supplied the correct values, the agent fixed 33. With both, it fixed all 35 (S26).
3. SOURCE. Models use information less well when it sits in the middle of a long input (S17).
4. SOURCE. CRITIC lets a model check its output with external tools and then revise. It improved question answering, mathematical programs, and toxicity reduction (S16).

### 5.4 Independent evaluation

1. SOURCE. When two models both err, they agree 60 percent of the time on one leaderboard dataset. Shared provider and architecture raise the correlation, and more accurate models correlate more (S21).
2. SOURCE. Panels of up to eight models missed 33 to 47 percent of weaknesses that human reviewers raised. Their scoring errors were two to four times as correlated as those of human reviewers (S22).
3. SOURCE. In Agent Laboratory, automated reviewers scored papers at 6.1 of 10 and human reviewers at 3.8 (S05).

### 5.5 Structured reading, citation, and knowledge

1. SOURCE. ChatGPT-generated literature reviews contained fabricated citations at rates of 55 percent for GPT-3.5 and 18 percent for GPT-4 (S27). These are 2023 models, and the rates should not be read as current.
2. SOURCE. AI tools in research can create illusions of understanding, in which researchers believe they understand more than they do (S28).
3. SOURCE. Boundary objects adapt to different viewpoints and keep a common identity across them (S29).
4. SOURCE. Design science separates kinds of knowledge contribution by the maturity of the problem and of the solution (S30).

## 6. New connections and synthesis notes

### 6.1 New connections

All items here are INFERENCE and are tied to the evidence named.

1. Fidelity and truth are separate checks. Stage 1 reported that 91 quoted strings matched their sources, and it recorded C04 accurately. Its rules also told it to withhold criticism. The false generalization in C04 passed through that check because the quotation was exact. A second stage that opened the underlying files found the problem. This is one case, recorded in HANDOFF_01.md and section 4.1. It illustrates the logic of the design. It does not measure its performance.
2. Independence has three layers: a separate role, a separate context, and a separate source of error. The pipeline documents the first. Its file rule supports the second. Nothing read here documents the third (S21, S22, S25).
3. A file removes one kind of loss and may add another. Files avoid a chain of chat paraphrase (S04, S13). Each stage must also read every earlier file, so the input grows with each stage. Evidence on long inputs makes this a real cost to watch (S17).
4. The strongest external check is contact with something outside the model. DOIs, page scans, commit records, and counts supply that contact. This fits S15 and S16 better than a general appeal to more agents.
5. The gate is only as good as its measure. The curly-quote count was precise and measured the wrong thing. STAGES.md asks for counts, and C04 shows that a count needs a stated definition.
6. Auditor findings should carry the correction itself. ARCHITECTURE section 4.6 already requires a concrete revision. S26 gives that rule outside support, in the narrow setting of numerical errors.

### 6.2 Synthesis notes in Roger's research terms

1. SOURCE. Roger's December 19, 2026 formulation defines algorithmacy as "navigating an opaque, cooptive, irreducible (fully mediated) triadic environment" (ARCHITECTURE L371).
2. INFERENCE. The stage files are symbolic, representational records that a person can read and contest. In that respect they belong to literate practice. The model calls between the files remain opaque. The workflow may therefore be a literate frame placed around an opaque process.
3. INFERENCE. This does not make the workflow an instance of algorithmacy. A chain of bots that serves one author may have an instrument structure, not a triadic one. Stage 3 should name the third party, state what it determines, and say what makes the relation irreducible, or reject the application.
4. INFERENCE. The files can be inspected, and inspection is not the same as algorithmacy. Treating auditable files as proof of algorithmacy would collapse algorithmacy into legibility, which the standing rules forbid.
5. LAB. The essay org_frontier/essays/literacy_or_algorithmacy.md L162 to L164 requires a worker who coordinates with another human through the algorithmic party. INFERENCE: a solo author and his bots do not obviously meet that condition. Future readers, reviewers, and coauthors might. That is a question for Stage 3.

### 6.3 Neighbor constructs

INFERENCE. This table sorts constructs for the paper. The sources do not draw these comparisons with the pipeline themselves.

| construct | overlap with the pipeline | difference to keep |
|---|---|---|
| Multi-agent orchestration (S04, S19) | A coordinator delegates bounded tasks | This pipeline is sequential and has no parallel search |
| Human approval gates (S24) | Gates, tracing, revision limits | Here a bot checks routine gates, and Roger's checkpoint is optional |
| Cross-vendor audit (S25) | A separate auditor and a versioned record | No separate vendor is documented here |
| Self-correction (S08, S15) | Revision after critique | The critique here must come from sources and another role |
| Analytical reading (S01) | Reading before criticism | The book addresses one reader, not a division of labor |
| Boundary object (S29) | One file serves several roles | A shared file is not automatically a boundary object |

## 7. Paper mode: contribution gap and rival explanations

### 7.1 Contribution gap

SOURCE. The neighboring systems read here concern experimental machine learning (S05, S06), conversion of research material into AI papers (S23), applied science manuscripts (S24), and supervision of research pipelines, with a deployment in computational chemistry (S25).

INFERENCE. The gap is narrow. In the works read, some only by abstract, none specifies a pipeline for interpretive and conceptual scholarship that delays criticism during reading, separates research from theory, grounds theory in the author's own versioned corpus, and routes four scholarly genres through one contract. This is a gap in a compact search, not a claim to be first.

PROPOSAL. A safe contribution statement: "This paper describes a staged, file-backed workflow for conceptual scholarship and derives from it a distinction among role, context, and error independence. It reports one early use and does not test effectiveness."

PROPOSAL. Present the paper as an artifact description with design propositions, in the manner of design science (S30). Do not present it as an evaluation.

### 7.2 Rival explanations

If a manuscript from the pipeline looks better than an earlier one, these rivals could explain it. All are INFERENCE from the evidence cited.

1. More computation. Several stages spend more tokens than one pass. S20 finds that matched budgets remove much of the reported advantage on multi-hop reasoning. Test: give one agent the same budget and the same inputs.
2. Better instructions. The contract, checklists, and source rules may do the work, with no need for several bots. Test: give one agent the full contract.
3. External sources, not separate roles. DOI checks and page checks may explain the gain (S15). Test: compare one agent with source tools against several bots without them.
4. Better models or easier texts. The reviews from December 24 and later work differ in topic, length, and perhaps model. Test: use the same task, model, and date.
5. Author involvement. In Agent Laboratory, co-pilot papers scored 0.58 higher overall with external evaluators, but contribution rose only 0.03 (S05). Test: vary Roger's checkpoint and record his edits.
6. Shared approval. A manuscript may pass because writer and auditor share the same blind spots (S21, S22). Test: seed known errors and compare a same-model auditor, a different-model auditor, and a human reader.
7. A measurement effect. The new process produces more counts and logs, so it may look more rigorous without better scholarship. Test: ask readers who do not see the stage files to judge the final text.

## 8. New questions and avenues

1. Which errors does each independence layer catch? A seeded-error trial could place false counts, altered quotations, wrong DOIs, and overclaims at each stage.
2. How far does an error travel? Later work could record where an error enters, which stages repeat it, and where it is caught. C04 is the first entry.
3. When is a gate better than a critic? A script can check existence, counts, and exact strings. Judgment is needed for warrant and interpretation.
4. Does separating theory from research protect theory, or does it encourage theory that ignores contrary evidence?
5. Does a personal corpus improve grounding, or does it make the author's own framework harder to challenge? S28 makes this question pressing.
6. How much must Roger read for the paper to remain his understanding and not only his approved output?
7. What belongs in the public record? Stage files show decisions, but they may also expose private notes. The pull request needs a selection rule.
8. PROPOSAL. A small first study could compare three conditions on the same source: one agent, one agent with the full contract, and the pipeline. Match the token budget. Fix the outcome measures before the runs: unsupported claims, quotation errors, citation errors, and blind ratings of the argument.

## 9. Reference candidates and verification status

All 30 records below were confirmed on December 25, 2026 through the publisher page, Crossref, arXiv, or the page itself, except where the status says otherwise. The access level states how much text was read.

| id | APA 7 reference candidate | status and access |
|---|---|---|
| S01 | Adler, M. J., & Van Doren, C. (1972). *How to read a book* (Rev. ed.). Simon & Schuster. No DOI found. | Verified for pp. 163-164, passages read in a scan; FT. Publisher confirmed on the copyright page |
| S02 | Ahrens, S. (2017). *How to take smart notes*. No DOI found. | Book UNVERIFIED and not read. Secondary page verified; WEB: https://zettelkasten.de/posts/concepts-sohnke-ahrens-explained/ |
| S03 | Toulmin, S. E. (2003). *The uses of argument* (Updated ed.). Cambridge University Press. (Original work published 1958) https://doi.org/10.1017/CBO9780511840005 | Record verified; META. Content read through a secondary page; WEB: https://icar.cnrs.fr/dicoplantin/layout-of-argument-toulmin-e/ |
| S04 | Anthropic. (2025, June 13). *How we built our multi-agent research system*. https://www.anthropic.com/engineering/multi-agent-research-system | Verified; WEB. Company report on its own product |
| S05 | Schmidgall, S., Su, Y., Wang, Z., Sun, X., Wu, J., Yu, X., Liu, J., Moor, M., Liu, Z., & Barsoum, E. (2025). Agent Laboratory: Using LLM agents as research assistants. In *Findings of the Association for Computational Linguistics: EMNLP 2025* (pp. 5977-6043). https://doi.org/10.18653/v1/2025.findings-emnlp.320 | Verified; FT of arXiv:2501.04227 |
| S06 | Lu, C., Lu, C., Lange, R. T., Foerster, J., Clune, J., & Ha, D. (2024). *The AI Scientist: Towards fully automated open-ended scientific discovery*. arXiv. https://doi.org/10.48550/arXiv.2408.06292 | Verified; FT. Preprint |
| S07 | Lu, C., Lu, C., Lange, R. T., Yamada, Y., Hu, S., Foerster, J., Ha, D., & Clune, J. (2026). Towards end-to-end automation of AI research. *Nature*, *651*(8107), 914-919. https://doi.org/10.1038/s41586-026-10265-5 | Record verified; META. The article fetch returned status 503 |
| S08 | Huang, J., Chen, X., Mishra, S., Zheng, H. S., Yu, A. W., Song, X., & Zhou, D. (2024). Large language models cannot self-correct reasoning yet. In *International Conference on Learning Representations*. https://arxiv.org/abs/2310.01798 | Verified; FT. Venue from the arXiv record |
| S09 | Wataoka, K., Takahashi, T., & Ri, R. (2024). *Self-preference bias in LLM-as-a-judge*. arXiv. https://doi.org/10.48550/arXiv.2410.21819 | Verified; ABS. NeurIPS 2024 workshop paper per arXiv |
| S10 | Panickssery, A., Bowman, S. R., & Feng, S. (2024). LLM evaluators recognize and favor their own generations. *Advances in Neural Information Processing Systems*, *37*, 68772-68802. https://doi.org/10.52202/079017-2197 | Verified; ABS |
| S11 | Chen, W.-L., Wei, Z., Zhu, X., Feng, S., & Meng, Y. (2025). *Do LLM evaluators prefer themselves for a reason?* arXiv. https://doi.org/10.48550/arXiv.2504.03846 | Verified; FT. Preprint |
| S12 | Du, Y., Li, S., Torralba, A., Tenenbaum, J. B., & Mordatch, I. (2024). Improving factuality and reasoning in language models through multiagent debate. *Proceedings of Machine Learning Research*, *235*, 11733-11763. https://proceedings.mlr.press/v235/du24e.html | Verified; ABS |
| S13 | Laban, P., Hayashi, H., Zhou, Y., & Neville, J. (2026). LLMs get lost in multi-turn conversation. In *International Conference on Learning Representations*. https://arxiv.org/abs/2505.06120 | Verified; FT of the 2025 preprint. Venue from the Microsoft Research page |
| S14 | Shao, Y., Jiang, Y., Kanell, T. A., Xu, P., Khattab, O., & Lam, M. S. (2024). Assisting in writing Wikipedia-like articles from scratch with large language models. In *Proceedings of NAACL-HLT 2024* (Vol. 1, pp. 6252-6278). https://doi.org/10.18653/v1/2024.naacl-long.347 | Verified; FT |
| S15 | Kamoi, R., Zhang, Y., Zhang, N., Han, J., & Zhang, R. (2024). When can LLMs actually correct their own mistakes? A critical survey of self-correction of LLMs. *Transactions of the Association for Computational Linguistics*, *12*, 1417-1440. https://doi.org/10.1162/tacl_a_00713 | Verified; ABS |
| S16 | Gou, Z., Shao, Z., Gong, Y., Shen, Y., Yang, Y., Duan, N., & Chen, W. (2024). CRITIC: Large language models can self-correct with tool-interactive critiquing. In *International Conference on Learning Representations*. https://arxiv.org/abs/2305.11738 | Verified; ABS. Used in sections 5.3 and 6.1 |
| S17 | Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., & Liang, P. (2024). Lost in the middle: How language models use long contexts. *Transactions of the Association for Computational Linguistics*, *12*, 157-173. https://doi.org/10.1162/tacl_a_00638 | Verified; FT |
| S18 | Cemri, M., Pan, M. Z., Yang, S., Agrawal, L. A., Chopra, B., Tiwari, R., Keutzer, K., Parameswaran, A., Klein, D., Ramchandran, K., Zaharia, M., Gonzalez, J. E., & Stoica, I. (2025). *Why do multi-agent LLM systems fail?* arXiv. https://doi.org/10.48550/arXiv.2503.13657 | Verified; FT |
| S19 | Kim, Y., Gu, K., Park, C., Park, C., Schmidgall, S., Heydari, A. A., Yan, Y., Zhang, Z., Zhuang, Y., Liu, Y., Malhotra, M., Liang, P. P., Park, H. W., Yang, Y., Xu, X., Du, Y., Patel, S., Althoff, T., McDuff, D., & Liu, X. (2025). *Towards a science of scaling agent systems*. arXiv. https://doi.org/10.48550/arXiv.2512.08296 | Verified; FT. Preprint |
| S20 | Tran, D., & Kiela, D. (2026). *Single-agent LLMs outperform multi-agent systems on multi-hop reasoning under equal thinking token budgets*. arXiv. https://doi.org/10.48550/arXiv.2604.02460 | Verified; ABS. Preprint |
| S21 | Kim, E., Garg, A., Peng, K., & Garg, N. (2025). *Correlated errors in large language models*. arXiv. https://doi.org/10.48550/arXiv.2506.07962 | Verified; FT. Accepted to ICML 2025 per arXiv |
| S22 | Wei, Y., Ruan, S., Jiang, L., Lan, Q., & Mueller, J. (2026). *Second opinions or echoes? Measuring shared errors across LLM peer review stages*. arXiv. https://doi.org/10.48550/arXiv.2612.05742 | Verified; ABS. Preprint, December 2026 |
| S23 | Song, Y., Song, Y., Pfister, T., & Yoon, J. (2026). *PaperOrchestra: A multi-agent framework for automated AI research paper writing*. arXiv. https://doi.org/10.48550/arXiv.2604.05018 | Verified; ABS. COLM 2026 per arXiv |
| S24 | Jha, N., Chaudhary, S., & Kulkarni, A. (2026). *Paper Pilot: A human-in-the-loop expert system for evidence-traceable scientific manuscript generation in applied sciences*. arXiv. https://doi.org/10.48550/arXiv.2608.28596 | Verified; FT. Preprint |
| S25 | Dong, Z., & Chen, Y. (2026). *CrossAudit: A git-native, cross-vendor audit loop for agentic science*. arXiv. https://doi.org/10.48550/arXiv.2608.28631 | Verified; FT. Preprint |
| S26 | Zhang, X., Wang, G., Cui, Y., Li, Z., Qiu, W., Zhu, B., & He, P. (2026). *From flags to fixes: What should verifiers tell LLM writing agents?* arXiv. https://doi.org/10.48550/arXiv.2612.40515 | Verified; ABS. Preprint dated December 24, 2026 |
| S27 | Walters, W. H., & Wilder, E. I. (2023). Fabrication and errors in the bibliographic citations generated by ChatGPT. *Scientific Reports*, *13*(1), Article 14045. https://doi.org/10.1038/s41598-023-41032-5 | Verified; ABS |
| S28 | Messeri, L., & Crockett, M. J. (2024). Artificial intelligence and illusions of understanding in scientific research. *Nature*, *627*(8002), 49-58. https://doi.org/10.1038/s41586-024-07146-0 | Verified; ABS |
| S29 | Star, S. L., & Griesemer, J. R. (1989). Institutional ecology, "translations" and boundary objects: Amateurs and professionals in Berkeley's Museum of Vertebrate Zoology, 1907-39. *Social Studies of Science*, *19*(3), 387-420. https://doi.org/10.1177/030631289019003001 | Verified; ABS |
| S30 | Gregor, S., & Hevner, A. R. (2013). Positioning and presenting design science research for maximum impact. *MIS Quarterly*, *37*(2), 337-355. https://doi.org/10.25300/MISQ/2013/37.2.01 | Verified; ABS |

Status count: 29 of 30 works have a verified record. S02 is the one UNVERIFIED work. Access to the work itself: 13 FT, 1 WEB, 13 ABS, 2 META, and 1 not read.

SOURCE. DOI checks on December 25, 2026: ten DOIs, including three arXiv DOIs, were confirmed in the doi.org handle service. The other journal and book DOIs in this file returned matching Crossref records. UNVERIFIED: nine arXiv DOIs were not resolved, because this run reached its web request limit. They follow arXiv's standard pattern, and each arXiv page was opened. They belong to S18, S19, S20, S21, S22, S23, S24, S25, and S26. Stage 5 should resolve them.

## 10. Unverified items and limits

1. UNVERIFIED: Ahrens (2017), as a book. Stage 4 should drop it, or Roger should supply the page.
2. UNVERIFIED: DOI resolution for S18 to S26. The records themselves are verified on arXiv.
3. UNVERIFIED: that one agent did every stage of the earlier reviews (ARCHITECTURE L51).
4. UNVERIFIED: the model behind each pipeline bot, and therefore any claim of model independence.
5. UNVERIFIED: any effect of the pipeline on quality, speed, or cost. No comparison has been run.
6. UNVERIFIED: whether Roger stated the parity rule before December 25, 2026.
7. Not read in full: S07 and S03 are known here only by record and secondary pages. ABS sources should support only what their abstracts say.
8. Search limit: this was a compact search. "None in the works read" must not become "none exists."
9. Timing: S22 and S26 were posted in December 2026 and have little outside scrutiny.
10. Leads not counted as sources: Cwik (2026), on documenting generative AI use, https://doi.org/10.1186/s41073-026-00245-8, record verified and article not read. Yan (2025), "Don't Build Multi-Agents," https://cognition.ai/blog/dont-build-multi-agents, page opened; it argues for one continuous context.
