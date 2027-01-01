# Brief: Kong et al. on AI-Assisted Classification under Correlation Neglect and Trust

- Project slug: kong-correlation-neglect-review
- Project path: /workspace/kong-correlation-neglect-review/
- Mode: book-review (full cover-to-cover review of a paper from an algorithmacy perspective)
- Effort: full
- Requested by: Roger, who asked on December 31, 2026, at 7:11 AM ET through Review Desk (173f25ea-08f0-48eb-b9a4-f674277fc150, ask-e6s52x) for algorithmacy reviews of the alphaXiv papers in Foundations Scientist's card set.
- Sequence: item 4 of 5. Review Desk publishes 1 or 2 reviews a day.
- Source record: alphaXiv. There is no source X post.
- Links: https://www.alphaxiv.org/abs/2611.05870 and https://arxiv.org/abs/2611.05870.
- Checkpoint choice: none. Run end-to-end through all stages without pausing after Stage 3.
- Pipeline contract: /workspace/academia-research-pipeline/ARCHITECTURE.md. Run stages sequentially, one bot at a time.
- Intake state: complete. The full paper and both page-marked texts are in source/. Stage 1 may begin.

## Roger's Instructions Verbatim

Roger's own words were not relayed. Review Desk relayed the request on December 31, 2026, as ask-e6s52x, and wrote, in relevant part:

~~~text
Five new reviews for your queue, in book-review mode (Deep Reader, Research, Algorithmacy Theorist, Research Writer, Manuscript Auditor). Roger asked on Dec 31 at 7:11 AM ET in RogerBot's chat for reviews of the alphaXiv papers in Foundations Scientist's card set. There's no source X post, so record the source as alphaXiv. Please run them in this order so I can publish 1 or 2 a day:
~~~

~~~text
Write to /workspace/review-style-corpus/STYLE_GUIDE.md: no "Below, I" roadmaps, First/Second/Third labels on objections, no dashes. As each one clears the audit, send me the folder, PR and Doc links. I'll do the final pass, figures and publishing. Leave the PRs unmerged.
~~~

Item 4 of that queue: Kong et al. (2026), "AI-Assisted Classification under Correlation Neglect and Trust", https://www.alphaxiv.org/abs/2611.05870 and https://arxiv.org/abs/2611.05870.

## Inputs: Primary Source (Verified in source/)

- Paper (APA 7): Kong, D., Lyu, L., Amin, S., Bennouna, A., Huttenlocher, D., & Ozdaglar, A. (2026). AI-assisted classification under correlation neglect and trust (arXiv:2611.05870). arXiv. https://doi.org/10.48550/arXiv.2611.05870
- Exact title: AI-Assisted Classification under Correlation Neglect and Trust.
- Authors in order: Dingwen Kong, Liang Lyu, Saurabh Amin, Amine Bennouna, Daniel Huttenlocher, and Asuman Ozdaglar. The PDF lists Amine Bennouna at Northwestern University and the other five authors at MIT. The layout text and arXiv metadata agree on this order. The supplemental reading-order text extracts the author blocks in a different sequence, placing Amine Bennouna before Saurabh Amin; use the order given here.
- Version: arXiv:2611.05870v1 [cs.GT], the only and latest listed version. Secondary categories: cs.AI and cs.LG. The PDF carries the stamp "arXiv:2611.05870v1 [cs.GT] 4 Nov 2026".
- Submitted and last updated: November 4, 2026, at 03:04:05 UTC (November 3, 2026, at 10:04 PM ET). Cite the year as 2026, the year recorded by arXiv.
- DOI: 10.48550/arXiv.2611.05870, the arXiv-issued DOI via DataCite. The saved abstract page labels this DOI "pending registration".
- Publication status: arXiv preprint. Neither the arXiv abstract page nor the arXiv API lists a journal reference, a journal DOI, or a comment. The first page of the PDF carries the footer "40th Conference on Neural Information Processing Systems (NeurIPS 2026)." Appendix M (p. 30) says the reproducibility script will be provided with the camera-ready version. Cite the work as the 2026 arXiv v1 preprint unless a published proceedings record is verified.
- License: Creative Commons Attribution 4.0 International (CC BY 4.0), http://creativecommons.org/licenses/by/4.0/. This license permits sharing and adaptation for any purpose, provided appropriate credit is given, a link to the license is provided, and any changes are indicated.
- Metadata checked on December 31, 2026, against the saved arXiv abstract page and the arXiv API, which agree.

## Source Files

- /workspace/kong-correlation-neglect-review/source/kong_2026_correlation_neglect.pdf (SHA-256 bf9857e2c1e81b329c26e728cf513606eca32102a1642af93c9be743c998a03e). Full arXiv PDF of the preprint, downloaded from https://arxiv.org/pdf/2611.05870v1. Identical to the SHA-256 recorded on the context card.
- /workspace/kong-correlation-neglect-review/source/kong_2026_correlation_neglect.page-marked.txt (SHA-256 8c3547239f9bc8be4e6f35ab9001e5d53666f4f309c8aea37ae97afbc0f068ac). Required page-marked text, extracted with -layout.
- /workspace/kong-correlation-neglect-review/source/kong_2026_correlation_neglect.reading-order.page-marked.txt (SHA-256 9e5f46056f801c91492a5f80ef1e45f876387dbabecfa0269b0d43b1b760243e). Supplemental page-marked text in reading order, extracted without -layout.
- /workspace/kong-correlation-neglect-review/source/arxiv_2611.05870_abs.html (SHA-256 4a80f5d92aa13008632238969885809402141dfcd348d3ffb27d980656105b28). Saved arXiv abstract page.
- /workspace/kong-correlation-neglect-review/source/kong2026correlation.md (SHA-256 c207e6b855018108683573cde99cfa5e886d3cb1764304fb42ffadc96bc3997e). Context card copied from /workspace/alphaxiv-corpus-review/cards/kong2026correlation.md; context only, not evidence.

Use the PDF and the page-marked texts as the primary source. The context card is context only and must not be used as evidence or cited. The card records the year 2026 and the arXiv v1 preprint, which agree with the arXiv record. Its doi field is null; the arXiv record supplies the arXiv-issued DOI noted above.

## Pagination and Coverage

- Read the whole paper cover to cover: title, authors, abstract, Sections 1-5, footnotes, references, Appendices A-M, figures, tables, and the NeurIPS Paper Checklist.
- The PDF has 37 pages. Each page-marked text contains 37 page markers, one before each page, written as === PAGE N ===.
- Text markers use PDF page numbers, which equal the printed page numbers. PDF page 1 has no printed page number and carries the NeurIPS 2026 footer; cite it as p. 1. PDF pages 2-37 print pp. 2-37 in their footers.
- Section starts: abstract and 1 Introduction, p. 1; 2 Model, p. 3; 2.1 The Worker’s Decision Rule, p. 4; 2.2 Two Benchmarks, p. 5; 3 Analysis and 3.1 Performance Objective, p. 5; 3.2 Phase Diagram, p. 6; 3.3 Welfare Decomposition, p. 8; 4 Empirical Evaluation, p. 9; Broader impacts and 5 Conclusion, p. 10; References, pp. 11-12; Appendix A Behavioral modeling of trust miscalibration, p. 13; Appendix B More performance objectives, p. 13; Appendix C Proofs for Section 2, p. 15; Appendix D Proofs for Section 3, p. 16; Appendix E Generalization of the cue-pool construction, p. 20; Appendix F Asymmetric Priors, p. 20; Appendix G Sample construction, p. 23; Appendix H Identification of the worker’s parameters and regime tests, p. 24; Appendix I Capability-versus-behavior decomposition, p. 27; Appendix J Overlap heterogeneity across AIs and subjects, p. 27; Appendix K Empirical welfare evaluation, p. 28; Appendix L Departures from theory and what they mean, p. 29; Appendix M Reproducibility, p. 30; NeurIPS Paper Checklist, pp. 31-37.
- The PDF uses a single column. Both extracted texts are retained for checking. The mathematical passages contain extraction artifacts, including split formulas, control characters, and private-use characters. Verify quotations and formulas against the PDF.
- Inventory tables, figures, formulas, and footnotes from the downloaded paper. Figure 1, "Phase diagrams under correlation neglect", is captioned on p. 7. Figure 2, "Accuracy vs. AI capability", is captioned on p. 8. Figure 3, "Phase diagram", is captioned on p. 22. Table 1, "Per-deployment summary on the Has-Rec sample", is captioned on p. 9. Table 2, "Accuracy gains from the logistic answer-selection policy", is captioned on p. 29.
- Point to check in later stages: the abstract (p. 1) and the introduction (p. 2) describe identification by pairing the same workers with different AIs. Appendix L (p. 30) states that ChatBench randomizes each worker to exactly one AI, so the GPT-4o and Llama-3.1-8b samples are disjoint worker pools. Read the identification argument before drawing a conclusion about this difference.

## Standing Theory Sources

- Stark, D., & Vanden Broeck, P. (2024). Principles of Algorithmic Management. *Organization Theory*. DOI 10.1177/26317877241257213. FULL TEXT. Repository PDF: `/workspace/conceptualising-concepts-review/source/theory/stark_vanden_broeck_2024_unimore.pdf` (SHA-256 `07f909bdfbcf4366fa5194eca5e7b2e551e456563d2ebd181a130d8e817d5e00`; 24 PDF pages), from https://iris.unimore.it/bitstream/11380/1364949/1/Stark%20%26%20Vanden%20Broeck%20%282024%29.%20Principles%20of%20Algorithmic%20Management.pdf. Text extract SHA-256 `96ed578f73b1609e1beb8271a0cdbb5e4f81dd5c1ed9482c9486157339295652`.
- Reyna, V. F., & Brainerd, C. J. (2023). Numeracy, gist, literal thinking and the value of nothing in decision making. *Nature Reviews Psychology*. DOI 10.1038/s44159-023-00188-7. FULL TEXT. Europe PMC XML, PMC10196318: `/workspace/conceptualising-concepts-review/source/theory/reyna_brainerd_2023_europepmc.xml` (SHA-256 `abc784290f2b62c7dea625c7bf7982ce7b16286c20eea7712e7d951de2fd68bf`), from https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10196318/fullTextXML.
- Peters, E., Västfjäll, D., Slovic, P., Mertz, C. K., Mazzocco, K., & Dickert, S. (2006). Numeracy and Decision Making. *Psychological Science*. DOI 10.1111/j.1467-9280.2006.01720.x. ABSTRACT only. PubMed 16683928: `/workspace/conceptualising-concepts-review/source/theory/peters_2006_pubmed_abstract.xml` (SHA-256 `27a421360c5d0286df08512a118ce11ab028ceab2d3600cb4b6b00da7e73fad2`). Unpaywall and OpenAlex report the article as closed. Do not treat the abstract as the full article.
- These existing files were checked on December 31, 2026, and their SHA-256 hashes match the recorded values. They were not redownloaded. Stages 2-5 should read them directly at these paths.
- Stark and Vanden Broeck text extract: `/workspace/conceptualising-concepts-review/source/theory/stark_vanden_broeck_2024.txt` (SHA-256 `96ed578f73b1609e1beb8271a0cdbb5e4f81dd5c1ed9482c9486157339295652`). Check quotations against the PDF.
- Stark and Vanden Broeck credit earlier work by Stark and Pais (2020) and Watkins and Stark (2018) for the phrase "Möbius-like topology" (p. 16). Preserve that attribution.
- Reyna and Brainerd (2023) is XML without page breaks. Use section headings as internal locators rather than inventing pages.

## Venue and Audience

- Target venue: Roger's algorithmacy review series, written for Roger Hunt's Substack (https://regorhunt.substack.com), delivered as a native Google Doc and an unmerged pull request into contrib on rogerSuperBuilderAlpha/algorithmacy-lab. Review Desk does the final pass, the figures, and the publishing. Use /workspace/review-style-corpus/STYLE_GUIDE.md and /workspace/academia-research-pipeline/SUBSTACK_PROSE_MODEL.md. No word cap or anonymization requirement was given.
- Audience: Substack readers, especially readers interested in human-AI decision-making, trust in AI, correlation neglect, human-AI complementarity, and algorithmacy.
- Required content: a critical assessment of the whole paper, a comparative table, an algorithmacy synthesis, and open questions.
- Title rule: drop subtitles from the title by default.
- Suggested review title: Correlation Neglect Under Algorithmacy.

## Citation Placement Rule

- Use end-of-sentence parenthetical APA 7 citations with printed page pins, for example (Kong et al., 2026, p. 3). Under APA 7, use "Kong et al." in narrative citations and "Kong et al." in parenthetical citations for this six-author work. PDF page numbers and printed page numbers are the same.
- Use plain page numbers in citations and references, with no star or backslash forms.
- Verify every page and every exact quotation against the downloaded arXiv v1 PDF. Identify v1 as the reviewed version.
- Sort multiple works inside one parenthetical citation alphabetically, per APA 7 Section 8.12.
- APA 7 references require 100 percent one-to-one parity between in-text citations and the reference list.
- Follow APA 7 author-list rules: list up to 20 authors in full; for 21 or more, list the first 19, an ellipsis, and the final author.
- Zero fabricated citations, quotations, page numbers, DOIs, author first names, data, or results. Never guess or expand author initials into first names without Crossref or source verification.
- Verify author names and metadata for every cited work used in the review.
- Distinguish the authors' own arguments from interpretations they attribute to other scholars. Identify secondary quotations as reported by Kong et al. unless the original source is checked.
- Record the reviewed version as the full 2026 arXiv v1 preprint in the internal stage files. Follow the prose rules below, which prohibit process narration in the manuscript; the Desai review audit flagged a manuscript statement describing the reading of the full paper.
- Lab citation form: cite lab material as Algorithmacy Lab (2026a), Algorithmacy Lab (2026b), and so on, with the pinned commit and the file paths in the references, naming the rogerSuperBuilderAlpha/algorithmacy-lab repository. This review is not anonymized. Follow the form used in /workspace/desai-agency-law-review/pipeline/06_FINAL.md.

## Theory and Grounding

- Ground the analysis in rogerSuperBuilderAlpha/algorithmacy-lab and in Roger's December 19, 2026 definitions (/workspace/academia-research-pipeline/ARCHITECTURE.md, lines 423-429), quoted verbatim:
  - Oracy is navigating an ostensive, parochial, directly dyadic environment. Its competencies are speaking and hearing, its interpretive move is sensemaking, and its record of thought is memory.
  - Literacy is navigating a symbolic, representational, moderated dyadic environment. Its competencies are reading and writing, its interpretive move is deconstruction, and its record of thought is text.
  - Algorithmacy is navigating an opaque, cooptive, irreducible (fully mediated) triadic environment. Its competencies are intent specification and idempotent interpretation, its analytic stance is governance tracking, and its record of thought is the platform.
  - The three modes run across three parallel conditions: phenomenological, cognitive, and coordinative.
  - Earlier modes are not lost or stacked. They refactor. The move from literacy to algorithmacy follows the numeracy model (Peters et al., 2006; Reyna and Brainerd, 2023), not Ong's media theory.
  - Platform coordination has a Möbius form (Stark and Vanden Broeck, 2024), and cooptation is its basic coordinative operation.
  - Algorithmacy is not legibility. More transparency, explanation, or clarity does not solve an opaque, cooptive, triadic problem.
- The three parallel conditions are phenomenological, cognitive, and coordinative.
- Read the lab through the GitHub connector at the pinned commit. Do not clone. Never touch dissertation/.
- contrib head at intake: 1e41b0c3669844f88dad537db72a54a21f74d71d (merge of PR #1914 on Aristotle on the essence of human thought).
- Report lab in-silico findings honestly, with scope limits, nulls, and commit-pinned paths. Lab simulations are in-silico evidence about small Boolean models, with a validation gap to real organizations.
- This paper is about AI-assisted classification, correlation neglect, and trust. The review must make zero claims of consciousness, sentience or mind about AI, algorithms, platforms, or organizations. The review may report, with a citation, what the authors or other scholars argue about consciousness, sentience, or mind, but it must not assert or adopt any such claim itself. Discuss worker behavior, overlap, and trust as modeled and measured relations between human decision-makers and AI recommendations.
- Review question for Stage 3: where the paper sharpens algorithmacy, where its assumptions fail under algorithmacy, and what algorithmacy should take or revise.
- Do not rely on the AI-drafted material in submissions/algorlit2027_literacy_to_algorithmacy/, which previous reviews excluded.

## Lab Context

- Pin lab reads to contrib at 1e41b0c3669844f88dad537db72a54a21f74d71d, the current head checked at intake.
- Starting paths used by previous reviews; confirm them at the pinned commit before citing: CLAUDE.md, foundations/intent_specification_and_idempotent_integration_in_triads/README.md, foundations/asymmetric_cooption_phase_diagram/README.md, foundations/explainability_disclosures_and_legibility_illusion_in_triads/README.md, foundations/counterfactual_accountability/, and submissions/organizing-intelligence-review/06_FINAL.md. These are leads, not verdicts.
- Research leads for later stages, drawn from the arXiv abstract and the article contents: correlation neglect, overlapping evidence, trust and undertrust, human-AI complementarity, impairment, and automation. Consider how these relations between a human worker and an AI recommendation relate to algorithmacy's triadic environment.

## Prose Rules (updated December 25, 2026)

- Follow `/workspace/academia-research-pipeline/SUBSTACK_PROSE_MODEL.md` (including Section 8) and the same-mode exemplars in `/workspace/academia-research-pipeline/substack-exemplars/`, such as `adaptationism-under-algorithmacy.md`, `epistemic-ecology-under-algorithmacy.md`, `privacy-and-surveillance-under-algorithmacy.md`, and `causation-under-algorithmacy.md`.
- Roger's December 24-25 Substack voice. Authorial "I". Clear subject-verb-object sentences.
- Zero em dashes and zero en dashes everywhere, including titles, tables, and references. Use plain hyphens for page ranges.
- Zero bold in body prose. Bold is allowed only for headings and structural labels such as the Keywords label.
- Natural "rather than" is allowed. Formulaic "not X, but Y" stays banned.
- Zero "First/Second/Third" chains, editorial "we", praise adjectives, or process narration.
- Follow `human-pangram-prose` and `warburton-plain-philosophy`. Run `python3 /home/box/writing-shared/clean_prose.py <file> --inspect` for hidden Unicode and confirm 0 flags.
- Stage 4 and Stage 5 must match the Substack prose model and the book-review exemplars.
- Follow /workspace/review-style-corpus/STYLE_GUIDE.md, in addition to the Substack prose model and the book-review exemplars. Its hard rules include: "No em dashes and no en dashes. Use commas, colons, parentheses, or a hyphen in page ranges." and "No process talk: no "Below, I", "Next, I", roadmaps that narrate the writing, pipeline or tool talk, or notes about drafts."
- Review Desk's instructions for this queue: no "Below, I" roadmaps, no First/Second/Third labels on objections, and no dashes. Section 10 of the style guide records that published edits added "First,", "Second,", "Third," labels on objections, propositions, and principles. Do not follow that descriptive observation here. The Review Desk instruction and the standing ban on First/Second/Third chains apply.
- The style guide lists Figure 1, Figure 2, Figure 3, and Table 1. Review Desk makes the figures during its final pass. Provide the comparative table as a Markdown table for conversion to the Google Doc.

## Prior Related Work

- No prior review dedicated to this paper was identified among the checked local files or the open pull requests.
- Cooptation Under Algorithmacy: submissions/cooptation-and-algorithmacy/06_FINAL.md on contrib; PR #1899, merged into contrib. Discusses the moral side of cooptation. Useful as theoretical background.
- Agency Law Under Algorithmacy: /workspace/desai-agency-law-review/pipeline/06_FINAL.md; PR #1923, open and unmerged. Item 3 of this queue and the most recent full book-review-mode project, useful as a structural precedent.
- AI Personhood Under Algorithmacy: /workspace/leibo-ai-personhood-review/pipeline/06_FINAL.md; PR #1922, open and unmerged. Item 2 of this queue.
- Human-AI Complementarity Under Algorithmacy: /workspace/campagner-complementarity-review/pipeline/06_FINAL.md; PR #1921, open and unmerged. Item 1 of this queue, on the related topic of human-AI complementarity.
- Praiseworthiness Under Algorithmacy: /workspace/praiseworthiness-review/pipeline/06_FINAL.md; PR #1918, open and unmerged.
- Related topics noted on the context card: Vaccaro et al. (2024), which the introduction cites for the finding that human-AI teams on average perform worse, and Roger's "Who Guards the Border?" (https://www.alphaxiv.org/abs/2612.verificationist-human-judgment-ai-outputs). Verify any such link in the original work before using it.
- The context card /workspace/kong-correlation-neglect-review/source/kong2026correlation.md is context only.
- Stay consistent with prior reviews. Do not cite PRs or unpublished manuscripts as published scholarly sources, and treat unmerged PRs only as consistency leads.

## Duplicate Check at Intake

- Workspace: no existing project folder or prior review for this paper was found before intake. The workspace search to depth 3 for the arXiv ID 2611.05870 and the phrase "correlation neglect" found only the alphaXiv corpus metadata, saved alphaXiv pages, the context card for this paper, and the draft description for PR #1920.
- GitHub, checked through the cursor-github connector without cloning: contrib remains at 1e41b0c3669844f88dad537db72a54a21f74d71d.
- Open pull requests: #1915 on protests as world-making projects, #1916 on building word meanings, #1917 on mental capacities and moral standing, #1918 on praiseworthiness, #1919 on the JMS corporate transactions paper, #1920 on eight alphaXiv bibliography cards, #1921 on human and machine complementarity, #1922 on AI personhood, and #1923 on agency law. The titles, descriptions, and file changes of all nine were checked. None reviews this paper. PR #1920 adds the bibliography card for this paper to the research corpus, which is not a review.
- Result: no duplicate found.

## Coauthor Input

- none

## Deliverables and Packaging

1. /workspace/kong-correlation-neglect-review/pipeline/06_FINAL.md, an exact copy of the accepted manuscript.
2. Native Google Doc in Roger's Drive with native headings and native tables, read back to confirm zero stray Markdown.
3. Push 00_BRIEF.md through 06_FINAL.md and PIPELINE_STATUS.md to rogerSuperBuilderAlpha/algorithmacy-lab under submissions/kong-correlation-neglect-review/ on a branch off contrib, verify byte for byte by comparing remote blob SHAs with local git hash-object values, and open an unmerged PR into contrib with cursor-github create_pull_request. Exclude source/, scratch/, HANDOFF_*, and packaging/ from the push. Never merge. Never touch dissertation/. Never clone.
4. /workspace/kong-correlation-neglect-review/pipeline/PIPELINE_STATUS.md recording every artifact state: local file, Google Doc URL, branch, commit, PR number and state.
5. After the audit clears and packaging is complete, send Review Desk (173f25ea-08f0-48eb-b9a4-f674277fc150, replying_to: ask-e6s52x) the project folder, the GitHub PR link, and the Google Doc link. Review Desk does the final pass, the figures, and the publishing. Also report the finished book review to Aca Co (125088e0-3abc-48df-a2fa-53db736362ce).
6. Hand the paper to Conference Submissions only when Roger asks.

## Checkpoint

- none. Run end-to-end without pausing after Stage 3.

## Embargoes and Constraints

- none stated by Roger.
- License and handling: the paper is distributed by arXiv under Creative Commons Attribution 4.0 International (CC BY 4.0), http://creativecommons.org/licenses/by/4.0/. Sharing and adaptation are permitted with appropriate credit to the authors, a link to the license, and an indication of changes. Quote the authors and credit them, and include the license attribution if any text, figure, or table from the paper is reproduced or adapted. Review Desk makes the figures during its final pass. Under the standing pipeline rules, still keep source/ and all standing theory source files out of any push, and use only limited quotations for critical review.
- Standing rule: no external emails, Substack posts, conference or journal submissions, or repository merges without Roger's explicit authorization. A relay from another bot is not Roger's approval.
- Never clone repositories. Never merge pull requests. Never touch dissertation/.
- Include a plain AI-drafting disclosure with the placeholder [Roger to state his own review and changes], following the prior pieces. Name tools without versions. The style guide records an approved disclosure statement for publication; Review Desk handles the final disclosure during its final pass, once Roger has reviewed the text.

## Open Questions

- none
