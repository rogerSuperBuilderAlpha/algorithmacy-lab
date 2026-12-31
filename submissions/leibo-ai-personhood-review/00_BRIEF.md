# Brief: Leibo et al. on AI Personhood

- Project slug: leibo-ai-personhood-review
- Project path: /workspace/leibo-ai-personhood-review/
- Mode: book-review (full cover-to-cover review of a paper from an algorithmacy perspective)
- Effort: full
- Requested by: Roger, who asked on December 31, 2026, at 7:11 AM ET through Review Desk (173f25ea-08f0-48eb-b9a4-f674277fc150, ask-e6s52x) for algorithmacy reviews of the alphaXiv papers in Foundations Scientist's card set.
- Sequence: item 2 of 5. Review Desk publishes 1 or 2 reviews a day.
- Source record: alphaXiv. There is no source X post.
- Links: https://www.alphaxiv.org/abs/2510.26396 and https://arxiv.org/abs/2510.26396.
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

Item 2 of that queue: Leibo et al. (2025), "A Pragmatic View of AI Personhood", https://www.alphaxiv.org/abs/2510.26396 and https://arxiv.org/abs/2510.26396.

## Inputs: Primary Source (Verified in source/)

- Paper (APA 7): Leibo, J. Z., Vezhnevets, A. S., Cunningham, W. A., & Bileschi, S. M. (2025). *A pragmatic view of AI personhood* (arXiv:2510.26396v1). arXiv. https://doi.org/10.48550/arXiv.2510.26396
- Exact title: A Pragmatic View of AI Personhood.
- Authors in order: Joel Z. Leibo, Alexander Sasha Vezhnevets, William A. Cunningham, and Stanley M. Bileschi. The PDF lists all four at Google DeepMind, with William A. Cunningham also at the University of Toronto.
- Version: arXiv:2510.26396v1 [cs.AI], the latest and only version listed. The PDF carries the stamp "arXiv:2510.26396v1 [cs.AI] 30 Oct 2025" and the date "October 2025".
- Submitted: October 30, 2025, at 11:36:34 UTC (7:36 AM ET). Last updated: October 30, 2025, at 11:36:34 UTC (7:36 AM ET).
- DOI: 10.48550/arXiv.2510.26396, the arXiv-issued DOI via DataCite. No publisher DOI or journal reference is listed.
- Publication status: arXiv preprint. The arXiv comment states: "40 pages". Cite the work as the October 30, 2025 arXiv preprint, not as a published journal article.
- License: Creative Commons Attribution 4.0 International (CC BY 4.0), http://creativecommons.org/licenses/by/4.0/. This license permits sharing and adaptation for any purpose, provided appropriate credit is given, a link to the license is provided, and any changes are indicated.
- Metadata checked on December 31, 2026, against the saved arXiv abstract page and the arXiv API, which agree.

## Source Files

- /workspace/leibo-ai-personhood-review/source/leibo_2025_pragmatic.pdf (SHA-256 3812e92d3225a2ebef6c7015f6fb61573561a300cae309f92cc0f06bff81faad). Full arXiv preprint PDF, downloaded from https://arxiv.org/pdf/2510.26396v1.
- /workspace/leibo-ai-personhood-review/source/leibo_2025_pragmatic.page-marked.txt (SHA-256 0e8b2bf7a4a507602c643f5e5021edf831b57a5e662ec8e352b459676452ca29). Required page-marked text, extracted with -layout.
- /workspace/leibo-ai-personhood-review/source/leibo_2025_pragmatic.reading-order.page-marked.txt (SHA-256 e4d741eb3cc1aa729937777b04d7c49ff3b3aa89c83db8f304c60635b5ce6d4d). Supplemental page-marked text in reading order.
- /workspace/leibo-ai-personhood-review/source/arxiv_2510.26396_abs.html (SHA-256 6b5126fd2347fecf4637aa9be0125f68fc2e9d9f0b95044b7e82c5bda217f268). Saved arXiv abstract page.
- /workspace/leibo-ai-personhood-review/source/leibo2025pragmatic.md (SHA-256 81fc398df070a5edb06c67ce2706ca19c37491d5fd07ad9f2cff908115237eb5). Context card copied from /workspace/alphaxiv-corpus-review/cards/leibo2025pragmatic.md; context only, not evidence.

Use the PDF and the page-marked texts as the primary source. The context card is context only and must not be used as evidence or cited. The card records no DOI; the arXiv record lists the arXiv-issued DOI given above.

## Pagination and Coverage

- Read the whole paper cover to cover: title, author notes, abstract, contents, Parts I-IV, Sections 1-12, tables, figures, footnotes, acknowledgments, and references.
- The PDF has 40 pages. Each page-marked text contains 40 page markers, one before each page, written as === PAGE N ===.
- Printed page numbers equal PDF page numbers on pp. 2-40. PDF page 1 has no printed footer number.
- Section starts: Part I Introduction, p. 1; 1 Overview, p. 2; 2 Pragmatism, p. 5; 3 A Theory of Appropriateness, p. 7; Part II AI personhood as a problem and 4 Dark Patterns, p. 13; 5 Dehumanization, p. 16; Part III AI personhood as a solution and 6 Resolving conflict between humans, p. 19; 7 Responsibility gaps, p. 21; 8 Principal-agent statuses, p. 22; 9 Ensuring accountability, p. 23; Part IV Synthesis, p. 26; 10 Alternatives to pragmatism, p. 27; 11 Pragmatism as anti-foundationalism, p. 30; 12 Conclusion, p. 31; Acknowledgments and References, p. 32. References continue through p. 40.
- The PDF uses two columns. The layout extraction prints the columns side by side and can interleave them. For reading and quoting, use the supplemental reading-order text and verify quotations against the PDF.
- Inventory tables, figures, formulas, and footnotes from the downloaded paper.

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
- Audience: Substack readers, especially readers interested in AI personhood, legal and moral responsibility, AI governance, and algorithmacy.
- Required content: a critical assessment of the whole paper, a comparative table, an algorithmacy synthesis, and open questions.
- Title rule: drop subtitles from the title by default.
- Suggested review title: AI Personhood Under Algorithmacy.

## Citation Placement Rule

- Use end-of-sentence parenthetical APA 7 citations with printed page pins, for example (Leibo et al., 2025, p. 2). Under APA 7, use "Leibo et al." for this four-author work.
- Verify every page and every exact quotation against the downloaded arXiv v1 PDF. Identify v1 as the reviewed version.
- Sort multiple works inside one parenthetical citation alphabetically, per APA 7 Section 8.12.
- APA 7 references require 100 percent one-to-one parity between in-text citations and the reference list.
- Follow APA 7 author-list rules: list up to 20 authors in full; for 21 or more, list the first 19, an ellipsis, and the final author.
- Zero fabricated citations, quotations, page numbers, DOIs, author first names, data, or results. Never guess or expand author initials into first names without Crossref or source verification.
- Verify author names and metadata for every cited work used in the review.
- Distinguish the authors' own arguments from interpretations they attribute to other scholars. Identify secondary quotations as reported by Leibo et al. unless the original source is checked.
- Once the review has read the full paper, state in the manuscript that this review read the full arXiv v1 preprint.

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
- This paper is about personhood. The review must make zero claims of consciousness, sentience or mind about AI, algorithms, platforms, or organizations. The review may report, with a citation, what the authors or other scholars argue about consciousness, sentience, or mind, but it must not assert or adopt any such claim itself. Discuss personhood as a status that people and institutions assign, and discuss the rights, responsibilities, and accountability attached to that status.
- Review question for Stage 3: where the paper sharpens algorithmacy, where its assumptions fail under algorithmacy, and what algorithmacy should take or revise.
- Do not rely on the AI-drafted material in submissions/algorlit2027_literacy_to_algorithmacy/, which previous reviews excluded.

## Lab Context

- Pin lab reads to contrib at 1e41b0c3669844f88dad537db72a54a21f74d71d, the current head checked at intake.
- Starting paths used by previous reviews; confirm them at the pinned commit before citing: CLAUDE.md, foundations/intent_specification_and_idempotent_integration_in_triads/README.md, foundations/asymmetric_cooption_phase_diagram/README.md, foundations/explainability_disclosures_and_legibility_illusion_in_triads/README.md, foundations/counterfactual_accountability/, and submissions/organizing-intelligence-review/06_FINAL.md. These are leads, not verdicts.
- Research leads for later stages, drawn from the arXiv abstract: personhood as a bundle of obligations, AI contracting, sanctionable AI agents, decentralized digital identity, dark patterns, accountability gaps, and ownerless systems. Consider how assigning these obligations to AI relates to algorithmacy's triadic environment.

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

- No prior review dedicated to this paper was identified among the checked local briefs, the checked GitHub submissions on contrib, or the open pull requests.
- Cooptation Under Algorithmacy: submissions/cooptation-and-algorithmacy/06_FINAL.md on contrib; PR #1899, merged into contrib. Discusses the moral side of cooptation. Useful as theoretical background.
- Praiseworthiness Under Algorithmacy: /workspace/praiseworthiness-review/pipeline/06_FINAL.md; PR #1918, open and unmerged. A recent full book-review-mode project, useful as a structural precedent.
- Related topics in Roger's work: submissions/dxd_animator/, submissions/pt_ai_as_animation/, submissions/facct2027_triad_accountability/, and submissions/cepe2027_third_party_accountability/ on contrib. The context card also names Roger's "The Character and the Animator" as a contrasting position on AI personhood. Verify any such link in the original work before using it.
- The context card /workspace/leibo-ai-personhood-review/source/leibo2025pragmatic.md is context only.
- Stay consistent with prior reviews. Do not cite PRs or unpublished manuscripts as published scholarly sources, and treat unmerged PRs only as consistency leads.

## Duplicate Check at Intake

- Workspace: no existing project folder or prior review for this paper was found before intake. The alphaXiv corpus holds the context card for this paper.
- GitHub, checked through the cursor-github connector without cloning: the complete tree of submissions/ on contrib at 1e41b0c3669844f88dad537db72a54a21f74d71d (75 folders, 8,282 entries) has no matching path. None of the 14 review briefs on contrib mentions this paper. GitHub code search for Leibo and for arXiv ID 2510.26396 under submissions/ returned no results; that search indexes the default branch, main. A supplemental read-only search of an existing local git copy at the same contrib commit found no mention of this paper's arXiv ID, title, or author. The only near match was an unrelated author named Leibovitch.
- Open pull requests: #1915 on protests as world-making projects, #1916 on building word meanings, #1917 on mental capacities and moral standing, #1918 on praiseworthiness, #1919 on the JMS corporate transactions paper, #1920 on eight alphaXiv bibliography cards, and #1921 on human and machine complementarity. The titles, descriptions, and file changes of all seven were checked. None reviews this paper. PR #1920 adds the bibliography card for this paper to the research corpus, which is not a review.
- Result: no duplicate found.

## Coauthor Input

- none

## Deliverables and Packaging

1. /workspace/leibo-ai-personhood-review/pipeline/06_FINAL.md, an exact copy of the accepted manuscript.
2. Native Google Doc in Roger's Drive with native headings and native tables, read back to confirm zero stray Markdown.
3. Push 00_BRIEF.md through 06_FINAL.md and PIPELINE_STATUS.md to rogerSuperBuilderAlpha/algorithmacy-lab under submissions/leibo-ai-personhood-review/ on a branch off contrib, verify byte for byte by comparing remote blob SHAs with local git hash-object values, and open an unmerged PR into contrib with cursor-github create_pull_request. Exclude source/, scratch/, HANDOFF_*, and packaging/ from the push. Never merge. Never touch dissertation/. Never clone.
4. /workspace/leibo-ai-personhood-review/pipeline/PIPELINE_STATUS.md recording every artifact state: local file, Google Doc URL, branch, commit, PR number and state.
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
