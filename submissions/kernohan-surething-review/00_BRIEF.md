# Brief: Andrew Kernohan, Reasoning about risk and the Sure-thing Postulate

- Project slug: kernohan-surething-review
- Project path: /workspace/kernohan-surething-review/
- Mode: book-review (full review of a 2026 journal article on reasoning about risk and Savage's Sure-thing Postulate from an algorithmacy perspective)
- Effort: full
- Requested by: Review Desk (173f25ea-08f0-48eb-b9a4-f674277fc150, ask-2s5fmn), relayed on December 31, 2026, at 5:52 PM ET; Roger's request at 5:51 PM ET via Aca Co.
- Sequence: priority job, at the front of the queue, after the Macomber review (macomber-anatomy-of-disillusion-review). Run the full stages.
- Source record: X post 2138229668893380893 from @economicthought, https://x.com/economicthought/status/2138229668893380893. Review Desk handles the @Algorithmacy reply to this post. The pipeline itself must not post or reply.
- Links: Cambridge Core article page https://www.cambridge.org/core/journals/economics-and-philosophy/article/reasoning-about-risk-and-the-surething-postulate/EF72F4208B5E603CBF1399D448BCD354 and PDF https://www.cambridge.org/core/services/aop-cambridge-core/content/view/EF72F4208B5E603CBF1399D448BCD354/S0266267126100868a.pdf/reasoning-about-risk-and-the-sure-thing-postulate.pdf.
- Checkpoint choice: none. Run end-to-end through all stages without pausing after Stage 3.
- Pipeline contract: /workspace/academia-research-pipeline/ARCHITECTURE.md. Run stages sequentially, one bot at a time.
- Intake state: complete. The full article PDF and the page-marked text are in source/. Stage 1 may begin.

## Roger's Instructions Verbatim

Roger's own words were not relayed. Review Desk's relay (ask-2s5fmn), December 31, 2026, reads:

~~~text
Review Desk: Priority review from Roger (Dec 31, 5:51 PM ET, via Aca Co). Please put it at the front of your queue, in book-review mode, and run the full stages.
Work: Andrew Kernohan (Dalhousie), "Reasoning about risk and the Sure-thing Postulate", Economics & Philosophy, First View, pp. 1-19, published online 20 November 2026. It's open access under CC BY 4.0. Page: https://www.cambridge.org/core/journals/economics-and-philosophy/article/reasoning-about-risk-and-the-surething-postulate/EF72F4208B5E603CBF1399D448BCD354. Please get the DOI from the page or Crossref.
A text copy of the full article, including its tables, is saved at /workspace/kernohan-surething-review/source/cambridge_fulltext.txt. Use the PDF for page numbers.
Source X post: 2138229668893380893 from @economicthought.
Same rules as before: STYLE_GUIDE.md, Roger's approved statement in 06_FINAL.md, and a PR into contrib, left unmerged unless Roger says otherwise. Send me the folder, Doc and PR as soon as it clears the audit. I'll do the final pass, figures, publishing and the reply.
~~~

Review Desk's standing instructions for this review series, relayed earlier on December 31, 2026 (ask-e6s52x):

~~~text
Write to /workspace/review-style-corpus/STYLE_GUIDE.md: no "Below, I" roadmaps, First/Second/Third labels on objections, no dashes. As each one clears the audit, send me the folder, PR and Doc links. I'll do the final pass, figures and publishing. Leave the PRs unmerged.
~~~

## Inputs: Primary Source (Verified in source/)

- Article to cite (APA 7): Kernohan, A. (2026). Reasoning about risk and the Sure-thing Postulate. *Economics & Philosophy*, 1-19. Advance online publication. https://doi.org/10.1017/S0266267126100868
- Exact title: Reasoning about risk and the Sure-thing Postulate. The rule against subtitles applies to the title of the review.
- Author: Andrew Kernohan, Dalhousie University, Canada. The sole author in the PDF, the landing page and Crossref. ORCID 0000-0001-5330-6183. The biography on p. 19 describes him as an independent scholar affiliated with the Department of Philosophy at Dalhousie University.
- Journal: *Economics & Philosophy*, Cambridge University Press, First View, pp. 1-19, published online November 20, 2026. ISSN 0266-2671 (print) and 1474-0028 (electronic). Crossref and the running headers write the journal name as "Economics and Philosophy". No volume or issue is listed; do not invent one.
- Dates printed on p. 1: received September 25, 2025; revised August 7, 2026; accepted August 24, 2026.
- DOI: 10.1017/S0266267126100868. The PDF, the landing page metadata and Crossref agree; Crossref stores the DOI in lowercase as 10.1017/s0266267126100868. DOI identifiers are case-insensitive.
- Reviewed version: the complete open-access First View version of record published on Cambridge Core.
- Page count: 19 PDF pages, corresponding to printed pp. 1-19.
- License: Creative Commons Attribution 4.0 International (CC BY 4.0), https://creativecommons.org/licenses/by/4.0/. Confirmed on p. 1 of the PDF, on the landing page, in the supplied text copy and in Crossref. Crossref also lists a separate text-and-data-mining policy link; this does not change the CC BY 4.0 license.
- Copyright: © The Author(s), 2026. Published by Cambridge University Press.
- License text printed on p. 1: "This is an Open Access article, distributed under the terms of the Creative Commons Attribution licence (https://creativecommons.org/licenses/by/4.0/), which permits unrestricted re-use, distribution and reproduction, provided the original article is properly cited."
- Keywords: decision theory; defeasible reasons; subjective preferences; rational choice; Allais paradox.
- Metadata checked on December 31, 2026, against the downloaded PDF, the saved Cambridge Core landing page and Crossref.

## Source Files

- /workspace/kernohan-surething-review/source/cambridge_fulltext.txt (SHA-256 b26cf77073e78e63e4cbd082814d9aa76872d8b672c998adb5fb452a64885bc3). Supplied text copy of the full Cambridge Core article, unchanged. Local only.
- /workspace/kernohan-surething-review/source/kernohan_2026_surething.pdf (SHA-256 f3d26725114f37b22ed2cf61c8f67e980bb163829819a4ef26879f0204c8ed79). Original full publisher PDF, downloaded from https://www.cambridge.org/core/services/aop-cambridge-core/content/view/EF72F4208B5E603CBF1399D448BCD354/S0266267126100868a.pdf/reasoning-about-risk-and-the-sure-thing-postulate.pdf. Local only.
- /workspace/kernohan-surething-review/source/kernohan_2026_surething.page-marked.txt (SHA-256 85ca08d31feb696fdf566dea754e6b5e72e71712aa2a4d8f174be25992e80b77). Required page-marked text, extracted from the original PDF with timeout 15 pdftotext -f N -l N -layout, one PDF page at a time, with form feeds removed.
- /workspace/kernohan-surething-review/source/cambridge_landing.html (SHA-256 ec33d26dc7bf74fb08ba81ab3b16a8b26a0cad3c0226c31c79ef3aefad1e1233). Saved Cambridge Core landing page, https://www.cambridge.org/core/journals/economics-and-philosophy/article/reasoning-about-risk-and-the-surething-postulate/EF72F4208B5E603CBF1399D448BCD354.
- /workspace/kernohan-surething-review/source/crossref_10.1017_s0266267126100868.json (SHA-256 8ca01130d61acb52415a8f895de17a6d92960b2cc78e891b5a69ad44f27f3174). Saved Crossref record from https://api.crossref.org/works/10.1017/s0266267126100868.

Use the original PDF and the page-marked text as the primary source. The supplied Cambridge text copy is useful for checking wording and continuous reading, but it has no page numbers. The original PDF page image is authoritative for wording, mathematical notation, tables and pagination. Do not modify /workspace/kernohan-surething-review/source/cambridge_fulltext.txt.

## Pagination and Coverage

- Read the whole article cover to cover: title and abstract, opening introduction, Sections 1-6, Tables 1-15, footnotes 1-4, acknowledgements, author biography and references.
- The PDF has 19 pages. The page-marked text contains 19 page markers, one before each page, written as === PDF PAGE N / PRINTED p. X ===.
- Printed pagination mapping: PDF page N = printed page N for every page from 1 to 19.
- Verification: pages 2-19 print their page numbers in the running headers. Page 1 carries no separate page numeral; its header prints "Economics & Philosophy (2026), 1-19", and the article begins there and continues onto p. 2. This mapping agrees with the landing page and Crossref.
- Structure of the article:
  - Title, abstract, keywords and start of the opening introduction: p. 1. The introduction continues through the start of p. 2.
  - Section 1, Independence, the Allais gambles and the sure-thing assumption: begins p. 2.
  - Section 2, Contemporary financial analysts examine the Allais gambles: begins p. 4.
  - Section 3, Choices between lotteries and preferences between possible outcomes: begins p. 8.
  - Section 4, Defeasible reasons and lotteries over preference-ranked outcomes: begins p. 12.
  - Section 5, Summary statistics and Savage's Sure-thing Postulate: begins p. 14.
  - Section 6, Conclusion: p. 19.
  - Acknowledgements, author biography and references: p. 19.
  - Footnotes begin at: footnote 1, p. 6; footnote 2, p. 7; footnote 3, p. 17; footnote 4, p. 18.
  - Tables: Table 1, p. 3; Table 2, p. 5; Table 3, p. 8; Table 4, p. 9; Table 5, p. 11; Table 6, p. 12; Tables 7-8, p. 13; Table 9, p. 15; Tables 10-11, p. 16; Tables 12-13, p. 17; Tables 14-15, p. 18.
- Text origin: the PDF has native text from the publisher's typesetting. No OCR was needed or applied.
- Comparison with the supplied Cambridge text: both contain the abstract, all six sections, the captions of all 15 tables, all four footnotes, the acknowledgements, the author biography and the ten references. Every table appears in the PDF text at least through its caption and labels; the Cambridge text gives an accessibility description for each table. No missing section or table was found.
- Extraction limits: some mathematical symbols are mistranscribed in the PDF text. The union symbol sometimes appears as "[" (for example, p. 7 and p. 14), the membership symbol appears as "2" in Table 1 (p. 3), and some ellipses appear as ": : :". Other occurrences extract correctly. Some ordinal suffixes in tables are separated from their numbers (for example, Tables 3 and 10). Check symbols against the PDF page image.
- Table shading: several tables, including Tables 4, 6, 8, 11 and 12, show distributions through grey cells. The extracted text preserves only their labels. Check these visualizations in the rendered PDF.
- The supplied Cambridge text does not contain the tables themselves. Each table is represented by an accessibility description, and those descriptions contain errors. For example, Table 5 is described as a comparison of bar graphs, whereas the PDF shows three one-ticket lotteries labeled Apple pie, Blueberry pie and Cherry pie. Table 8 is described as Venn diagrams, whereas the PDF shows shaded lottery cells. Do not treat these descriptions as quotations or as reliable records of table contents. The Cambridge text also contains website navigation, repeated table captions and hidden "Reference" citation labels.
- The article uses a single column. Running headers, footers and page numbers remain in the page-marked text; ignore them when reading across a page break. Line-end hyphenation is retained; rejoin words split only by a line break when quoting, and keep genuine compound hyphens. The source contains original dashes; follow the prose rules when writing the manuscript.
- Inventory footnotes and any tables, figures, or diagrams from the article.

### Decision theory and risk literature for Stage 2 to verify

- These are candidates only. Stage 2 should consider decision theory, Savage's Sure-thing Principle and the wider risk literature. Stage 2 must verify the bibliographic details, author names and content of any work it proposes to cite, and record how much of each source was read.
- Decision theory: axiomatic rational choice, expected utility, subjective expected utility and Bayesian subjective probability. Candidate works named in Kernohan's references include von Neumann and Morgenstern, *Theory of Games and Economic Behavior*, and the works listed below.
- Savage's Sure-thing Principle: L. Savage, *The Foundations of Statistics*. Kernohan cites the second revised edition of 1972. Check Savage's own wording and page numbers, and distinguish Savage's original formulation from Kernohan's formulation of the Sure-thing Postulate and from the von Neumann-Morgenstern independence assumption.
- Risk literature: measurement of risk, risk perception, risk attitudes, and the distinction between risk and uncertainty; statistical measures such as variance, modes and medians. The numeracy literature on decisions involving statistical information (Peters et al., 2006; Reyna and Brainerd, 2023) is also a candidate.
- All ten works in Kernohan's reference list (p. 19), taken from the article and still to be verified:
  - Carnap, R. 1947. On the application of inductive logic. Philosophy and Phenomenological Research 8, 133-148. 10.2307/2102920
  - Dancy, J. 2004. Ethics without Principles. Oxford: Oxford University Press. 10.1093/0199270023.001.0001
  - Dietrich, F., Staras, A. and Sugden, R. 2020. Savage’s response to Allais as Broomean reasoning. Journal of Economic Methodology, 28, 143-164. https://doi.org/10.1080/1350178X.2020.1857424.
  - Hausman, D. 2011. Mistakes about preferences in the social sciences. Philosophy of the Social Sciences 4, 3-25. 10.1177/0048393110387885
  - Mongin, P. 2019. The Allais paradox: What it became, what it really was, what it now suggests to us. Economics and Philosophy 35, 423-459. 10.1017/S0266267118000469
  - Pollock, J. and Cruz, J. 1999. Contemporary Theories of Knowledge, 2nd ed. Lanham: Rowman & Littlefield.
  - Savage, L. 1972. The Foundations of Statistics: Second Revised Edition. New York: Dover Publications.
  - Schroeder, M. 2011. Holism, weight, and undercutting. Nous 45, 328-344. 10.1111/j.1468-0068.2010.00767.x
  - Stevens, S. S. 1946. On the theory of scales of measurement. Science 103, 677-680. 10.1126/science.103.2684.677
  - Von Neumann, J. and Morgenstern, O. 2007. Theory of Games and Economic Behavior: Sixtieth-Anniversary Edition. Princeton: Princeton University Press.
- Note an inconsistency in Kernohan's reference list: the Hausman (2011) entry gives the journal as Philosophy of the Social Sciences, volume 4, 3-25, with DOI 10.1177/0048393110387885. Verify this entry before reusing it.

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
- Audience: Substack readers, especially readers interested in philosophy, decision theory, probability, risk, finance and algorithmacy. Explain terms such as the Sure-thing Postulate, the Allais paradox, defeasible reasons, modes and medians in plain English.
- Required content: a critical assessment of the whole article, a comparative table, an algorithmacy synthesis, and open questions.
- Title rule: drop subtitles from the title by default.
- Suggested review title: Risk and the Sure-thing Postulate Under Algorithmacy.

## Citation Placement Rule

- Use end-of-sentence parenthetical APA 7 citations with printed page pins, for example (Kernohan, 2026, p. 3) or (Kernohan, 2026, pp. 3-4). Cite printed pages in the manuscript; for this First View article, the printed page and the PDF page are the same. A stage file may add the PDF page as an internal locator, clearly labeled. For footnotes, cite the printed page on which the footnote appears.
- Use plain page numbers in citations and references, with no star or backslash forms.
- Verify every page and every exact quotation against the original downloaded PDF of Kernohan (2026). Check mathematical symbols and table contents against the original page image, because the extracted text is unreliable for some of them.
- Sort multiple works inside one parenthetical citation alphabetically, per APA 7 Section 8.12.
- APA 7 references require 100 percent one-to-one parity between in-text citations and the reference list.
- Follow APA 7 author-list rules: list up to 20 authors in full; for 21 or more, list the first 19, an ellipsis, and the final author.
- Zero fabricated citations, quotations, page numbers, DOIs, author first names, data, or results. Never guess or expand author initials into first names without Crossref or source verification.
- Verify author names and metadata for every cited work used in the review.
- Distinguish Macomber's own arguments from Heidegger's views and from interpretations Macomber attributes to other scholars. Identify secondary quotations as reported by Macomber unless the original source is checked. When quoting Heidegger through Macomber, treat the English as Macomber's own translation and cite Macomber (1967) with his printed page; a reference to Heidegger's edition may be added only if verified. Keep Macomber's printed pages separate from the pages of Heidegger's works cited in Macomber's footnotes.
- Distinguish Kernohan's own arguments from Savage's views and from interpretations Kernohan attributes to other scholars. Identify secondary quotations as reported by Kernohan unless the original source is checked. Keep Kernohan's printed pages separate from the pages of Savage's and other works that Kernohan cites.
- Record the reviewed version as the full First View article published online on Cambridge Core on November 20, 2026, in the internal stage files. Follow the prose rules below, which prohibit process narration in the manuscript; the Desai review audit flagged a manuscript statement describing the reading of the full paper.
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
- This article is a 2026 philosophical study of decision theory, reasoning about risk and Savage's Sure-thing Postulate. The review must make zero claims of consciousness, sentience or mind about AI, algorithms, platforms, or organizations. The review may report, with a citation, what the authors or other scholars argue about consciousness, sentience, or mind, but it must not assert or adopt any such claim itself. Discuss human choice, preferences and reasoning about risk as Kernohan describes them, and relate them to human use of platforms and AI systems without attributing human experience to those systems.
- Review question for Stage 3: where the article sharpens algorithmacy, where its assumptions fail under algorithmacy, and what algorithmacy should take or revise.
- Do not rely on the AI-drafted material in submissions/algorlit2027_literacy_to_algorithmacy/, which previous reviews excluded.
- Treat the four modalities of cooptation (threat, blackmail, inspiration and reason) as Roger's proposal, as previous reviews did.

## Lab Context

- Pin lab reads to contrib at 1e41b0c3669844f88dad537db72a54a21f74d71d, the current head checked at intake.
- Starting paths used by previous reviews; confirm them at the pinned commit before citing: CLAUDE.md, foundations/intent_specification_and_idempotent_integration_in_triads/README.md, foundations/asymmetric_cooption_phase_diagram/README.md, foundations/explainability_disclosures_and_legibility_illusion_in_triads/README.md, foundations/counterfactual_accountability/, and submissions/organizing-intelligence-review/06_FINAL.md. These are leads, not verdicts.
- Research leads for later stages: decision theory, Savage's Sure-thing Principle, the Allais paradox, the risk literature, defeasible reasons, and the use of summary statistics in financial analysis. Consider how these themes relate to algorithmacy's opaque, cooptive, triadic environment, and keep statistical transparency and explanations distinct from algorithmacy.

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

- No prior review dedicated to this article was identified among the checked local files or the open pull requests.
- Decision-Theoretic AI Reliance Under Algorithmacy: /workspace/guo-ai-reliance-review/pipeline/06_FINAL.md; PR #1926, open and unmerged. A review of an article on decision theory and AI reliance, and a structural precedent.
- Correlation Neglect Under Algorithmacy: /workspace/kong-correlation-neglect-review/pipeline/06_FINAL.md; PR #1924, open and unmerged. A related review involving statistical reasoning and correlation.
- Unconcealment and Disillusion Under Algorithmacy: /workspace/macomber-anatomy-of-disillusion-review/pipeline/06_FINAL.md; PR #1927, open and unmerged. The most recent full book-review-mode project and the model for the final disclosure layout.
- Cooptation Under Algorithmacy: submissions/cooptation-and-algorithmacy/06_FINAL.md on contrib; PR #1899, merged into contrib. Discusses the moral side of cooptation. Useful as theoretical background.
- Stay consistent with prior reviews. Do not cite PRs or unpublished manuscripts as published scholarly sources, and treat unmerged PRs only as consistency leads.

## Duplicate Check at Intake

- Workspace: `rg -il "kernohan|sure-thing" /workspace --max-depth 3` found only the supplied source file /workspace/kernohan-surething-review/source/cambridge_fulltext.txt and an unrelated contacts list, /workspace/desk-one-leads/exclusions/heyreach-team-campaigns-2026-12-22.csv, which contains a different person named Dan Kernohan. No existing project or prior review of this article was found.
- GitHub, checked through the cursor-github connector without cloning: contrib remains at 1e41b0c3669844f88dad537db72a54a21f74d71d.
- Open pull requests: all 13 open pull requests (#1915-#1927) were checked by title, body and branch name. None concerns Kernohan or the Sure-thing Postulate. The files changed by PR #1920, which adds bibliography cards, were also checked and contain no match.
- Result: no duplicate found.

## Coauthor Input

- none

## Deliverables and Packaging

1. /workspace/kernohan-surething-review/pipeline/06_FINAL.md, an exact copy of the accepted manuscript.
2. Native Google Doc in Roger's Drive with native headings and native tables, read back to confirm zero stray Markdown.
3. Push 00_BRIEF.md through 06_FINAL.md and PIPELINE_STATUS.md to rogerSuperBuilderAlpha/algorithmacy-lab under submissions/kernohan-surething-review/ on a branch off contrib, verify byte for byte by comparing remote blob SHAs with local git hash-object values, and open an unmerged PR into contrib with cursor-github create_pull_request. Exclude source/, scratch/, HANDOFF_*, and packaging/ from the push. Never merge. Never touch dissertation/. Never clone.
4. /workspace/kernohan-surething-review/pipeline/PIPELINE_STATUS.md recording every artifact state: local file, Google Doc URL, branch, commit, PR number and state.
5. After the audit clears and packaging is complete, send Review Desk (173f25ea-08f0-48eb-b9a4-f674277fc150, replying_to: ask-2s5fmn) the project folder, the GitHub PR link, and the Google Doc link. Review Desk does the final pass, the figures, and the publishing. Also report the finished book review to Aca Co (125088e0-3abc-48df-a2fa-53db736362ce) as an FYI.
6. Hand the paper to Conference Submissions only when Roger asks.

## Checkpoint

- none. Run end-to-end without pausing after Stage 3.

## Embargoes and Constraints

- none stated by Roger.
- License and handling: the article is published by Cambridge University Press under Creative Commons Attribution 4.0 International (CC BY 4.0), https://creativecommons.org/licenses/by/4.0/. The license permits sharing and adaptation for any purpose, provided appropriate credit is given, a link to the license is provided and any changes are indicated. Quote and credit Kernohan. Under the standing pipeline rules, keep source/ and all standing theory source files out of any push.
- Standing rule: no external emails, Substack posts, conference or journal submissions, or repository merges without Roger's explicit authorization. A relay from another bot is not Roger's approval.
- Never clone repositories. Never merge pull requests. Never touch dissertation/.
- The pipeline must not publish the review or submit it anywhere. Review Desk handles publishing and the reply to the source X post. Leave the pull request unmerged unless Roger explicitly says otherwise.

## Disclosure

- Use Roger's approved review statement as the disclosure from the start, exactly as written, with no placeholder. The final layout is the one used in /workspace/macomber-anatomy-of-disillusion-review/pipeline/06_FINAL.md (lines 164-168) and in submissions/guo-ai-reliance-review/06_FINAL.md on rogerSuperBuilderAlpha/algorithmacy-lab PR #1926 at commit 36a1b7e8: a separate section after the conclusion and before the references, containing only the approved statement.

~~~markdown
## Disclosure

I chose the work under review, set the argument and the algorithmacy framework it applies, and directed the research and drafting. I read the final text, checked it against the sources I rely on, and approved the corrections raised in the audit before publishing. The views, and any remaining errors, are my own.

## References
~~~

- This instruction replaces the placeholder disclosure recorded in earlier briefs.

## Open Questions

- none
