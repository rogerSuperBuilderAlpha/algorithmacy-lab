# Project Brief: `theory-is-all-you-need-review`

- **Project slug:** `theory-is-all-you-need-review`
- **Mode:** `book-review` (full critical review of a journal article from an algorithmacy perspective, same treatment as `/workspace/scaffolding-minds-review/`)
- **Effort:** `full`
- **Initiated:** Monday, December 28, 2026, 5:15 AM ET (requested via Aca Co, `ask-is3hsx`)
- **Checkpoint choice:** none. Run end-to-end through all stages without pausing after Stage 3.

## Roger's Instructions Verbatim

> "I need a full review package for this article.  https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4737265"

## Primary Input (Verified in `source/`)

- **Article:** Felin, T., & Holweg, M. (2024). Theory Is All You Need: AI, Human Cognition, and Causal Reasoning. *Strategy Science, 9*(4), 346-371. https://doi.org/10.1287/stsc.2024.0189
- **Reviewed version:** the published Strategy Science 9(4), 346-371 version of record. The SSRN record in Roger's link (DOI 10.2139/ssrn.4737265) was not used, because the published version was obtained.
- **Verified bibliography (Crossref and the PDF front matter):** Teppo Felin (Huntsman School of Business, Utah State University, and Saïd Business School, University of Oxford) and Matthias Holweg (Saïd Business School, University of Oxford). Strategy Science, volume 9, issue 4, pages 346-371, December 2024. Received February 23, 2024; revised April 20, 2024 and July 3, 2024; accepted September 4, 2024; published online December 3, 2024.
- **License:** CC BY-ND 4.0 (Creative Commons Attribution-NoDerivatives 4.0 International), stated on printed page 346 and on the download cover. Copyright 2024 The Author(s). Quotation with attribution is fine. Do not redistribute the PDF or the extracted text: `source/` is excluded from any push.
- **Published PDF:** `/workspace/theory-is-all-you-need-review/source/felin_holweg_2024.pdf` (27 PDF pages: publisher download cover plus printed pages 346-371; 3,916,453 bytes; SHA-256 `a0edbc21bb37b073fdf3fd35873ed27638e246e792829243b75221ab6ab2f555`). Downloaded in a browser from https://pubsonline.informs.org/doi/pdf/10.1287/stsc.2024.0189 at about 5:33 AM ET on December 28, 2026.
- **Page-marked text:** `/workspace/theory-is-all-you-need-review/source/felin_holweg_2024.page-marked.txt` (SHA-256 `3aae760d743929f3741965d09cf43b5fef6c991c51d8d22bf28ca3ee1e88e739`). Markers use printed page numbers, for example `=== PRINTED PAGE 346 (PDF PAGE 2 OF 27) ===`. PDF page n = printed page n + 344. 25,276 words for printed pages 346-371.
- **Source note:** `/workspace/theory-is-all-you-need-review/source/SOURCE_NOTE.md` (version, URLs, license, page mapping, hashes, extraction issues).
- **Supplementary HTML:** `/workspace/theory-is-all-you-need-review/source/informs_stsc.2024.0189_wayback_20260919.html` (SHA-256 `ba5705ecdd2925e8e3de60b7412896c88fb396093fba94b5eb655a03f1d18020`). Archived publisher HTML without page breaks. Use it only to check wording. Cite printed pages from the PDF.
- **Completeness:** abstract, Introduction, all body sections, Discussion, Future Research Opportunities, Conclusion, Acknowledgments, Appendix, Endnotes 1-25, References (211 entries), and author biographies are present. No figures or tables. Two-column reading order is correct in the page-marked text.
- **Extraction issues to watch:** soft hyphens at line ends (rejoin words); "heavierthan-air" on pages 354 and 357 is printed "heavier-than-air"; the page 347 heading extracted as "AI 5 Mind" is printed "AI = Mind"; some accents are combining characters; running headers and a download stamp appear on each page.

## Scope, Structure, and Audience

- **Task:** a full review package for the article, read cover to cover, critically analyzed from an algorithmacy perspective.
- **Required coverage (book-review mode):** full reconstruction of Felin and Holweg (2024) section by section, rigorous critical assessment, comparative table, algorithmacy synthesis, and open questions.
- **Venue:** Roger did not name a venue. Treat the review as written for Roger Hunt's Substack (https://regorhunt.substack.com), plus an unmerged pull request into `contrib` on `rogerSuperBuilderAlpha/algorithmacy-lab`. No venue-specific rules were given.
- **Audience:** the same as the earlier algorithmacy reviews: smart scholarly readers of Roger's Substack, across organization theory, strategy, cognitive science, philosophy of AI, and algorithmacy.
- **Title rule:** drop subtitles from the title by default.
- **Citation placement rule:** end-of-sentence parenthetical APA 7 citations. APA 7 references with 100 percent one-to-one parity between in-text citations and the reference list. Quote the article with printed page numbers (346-371). Zero fabricated citations, quotations, page numbers, DOIs, data, or results.

## Theory and Grounding

- Ground the analysis in `rogerSuperBuilderAlpha/algorithmacy-lab` and in Roger's December 19, 2026 definitions (`/workspace/academia-research-pipeline/ARCHITECTURE.md`, lines 423-429):
  - Oracy is navigating an ostensive, parochial, directly dyadic environment. Its competencies are speaking and hearing.
  - Literacy is navigating a symbolic, representational, moderated dyadic environment. Its competencies are reading and writing.
  - Algorithmacy is navigating an opaque, cooptive, irreducible (fully mediated) triadic environment. Its competencies are intent specification and idempotent interpretation.
  - The three modes run across three parallel conditions: phenomenological, cognitive, and coordinative.
  - Earlier modes are not lost or stacked. They refactor. The move from literacy to algorithmacy follows the numeracy model (Peters et al., 2006; Reyna and Brainerd, 2023), not Ong's media theory.
  - Platform coordination has a Möbius form (Stark and Vanden Broeck, 2024), and cooptation is its basic coordinative operation.
  - Algorithmacy is not legibility. More transparency, explanation, or clarity does not solve an opaque, cooptive, triadic problem.
- Read the lab through the GitHub connector. Do not clone. Never touch `dissertation/`.
- `contrib` head at intake: `f3dc35a06f63029079c8ac039744085c022397e7`.
- Report lab in-silico findings honestly, with scope limits, nulls, and commit-pinned paths. Zero consciousness claims.
- Book-review question for Stage 3: where the article sharpens algorithmacy, where its assumptions fail under algorithmacy, and what algorithmacy should take or revise.

## Lab Leads on `contrib` at `f3dc35a0` (paths only, not verdicts)

- Intent specification: `foundations/intent_specification_and_idempotent_integration_in_triads/README.md`, `foundations/intent_specification_and_idempotent_integration_in_triads/FINDINGS.md`, `foundations/intent_specification_and_idempotent_integration_in_triads/results/summary.json`
- Theory and definitions: `foundations/oracy_literacy_algorithmacy_phase_transition_in_triads/README.md`, `foundations/literacy_to_algorithmacy_transition/README.md`, `foundations/mind_and_world/README.md`, `foundations/tractatus/README.md`
- Causation and intervention: `foundations/do_intervention_override_power/README.md`, `foundations/counterfactual_accountability/README.md`, `foundations/learned_surrogate/README.md`
- Opacity and legibility: `foundations/algorithmic_opacity_and_human_observability_in_triads/README.md`, `foundations/explainability_disclosures_and_legibility_illusion_in_triads/README.md`
- Prediction, causal structure, and LLMs: `substack/experiments/2026-12-18-causal-bottleneck-hourglass-n4.md`, `substack/experiments/2026-12-18-coarse-graining-causal-emergence-n4.md`, `substack/experiments/2026-12-18-multi-agent-llm-tool-orchestrator-n4.md`, `substack/experiments/2026-12-18-predictive-policing-feedback-loop.md`, and the prediction posts in `substack/experiments/` dated November 28 to December 13, 2026.
- Existing Felin mentions (GitHub code search, default branch only): 37 files, including `submissions/lima_pdw/literature/cards/felin2015.md`, `submissions/lima_pdw/manuscript/PAPER.md`, `org_frontier/reviews/CONCEPTS_TO_RESEARCH.md`, and `org_frontier/reviews/deep_research/05_disciplined_borrowing.md`.
- Existing Holweg mention: 1 file, `submissions/cmr_algorithmacy/library/gaps/D1.md`.
- "Theory Is All You Need": 0 hits in code search. A local copy of a lab search log, `submissions/cmr_algorithmacy/library/search/S2B.jsonl`, lists the article by DOI as a snowball reference.

## Prose Rules (updated December 25, 2026)

- Follow `/workspace/academia-research-pipeline/SUBSTACK_PROSE_MODEL.md` (including Section 8) and the same-mode exemplars in `/workspace/academia-research-pipeline/substack-exemplars/`, such as `adaptationism-under-algorithmacy.md`, `causation-under-algorithmacy.md`, `epistemic-ecology-under-algorithmacy.md`, and `privacy-and-surveillance-under-algorithmacy.md`.
- Roger's December 24-25 Substack voice. Authorial "I". Clear subject-verb-object sentences.
- Zero em dashes and zero en dashes everywhere, including titles, tables, and references. Use plain hyphens for page ranges.
- Zero bold in body prose. Bold is allowed only for headings and structural labels such as `**Keywords:**`.
- Natural "rather than" is allowed. Formulaic "not X, but Y" stays banned.
- Zero "First/Second/Third" chains, editorial "we", praise adjectives, or process narration.
- Follow `human-pangram-prose` and `warburton-plain-philosophy`. Run `clean_prose.py` for hidden Unicode.
- Stage 4 and Stage 5 must match the Substack prose model and the book-review exemplars.

## Prior Related Work

- Scaffolding Minds review (same mode and treatment): `/workspace/scaffolding-minds-review/`.
- Cooptation Under Algorithmacy: `/workspace/cooptation-and-algorithmacy/pipeline/06_FINAL.md` (SHA-256 `907975d6c05327db3a3bca8e013100e3a189287542747ada75e661b91b8a4dfd`), open PR #1899, unmerged.
- Antagonism Under Algorithmacy: `/workspace/siemens-nietzsche-kant-review/pipeline/06_FINAL.md` (SHA-256 `eb381bdd0a98b8a67636cf4066de4d202a8fd30368a9694afacbb85250f35424`), open PR #1900, unmerged.
- Plato's Chariot and the AI Agent Triad: `/workspace/phaedrus-chariot-ai-agents/pipeline/06_FINAL.md` (SHA-256 `d3136e1221932c4fe31829dbce92ddeae4aaf3e13b3fe4a09926ad862c2bd05d`), open PR #1901, unmerged.
- Stay consistent with these three pieces. Do not cite these unmerged PRs as published sources. Do not cite them in the manuscript. Stage files may refer to them by local path for consistency checks.

## Duplicate Check at Intake

- Open pull requests into `contrib`: #1899 "Add Cooptation Under Algorithmacy essay submission"; #1900 "Add Antagonism Under Algorithmacy book review submission"; #1901 "Plato's Chariot and the AI Agent Triad"; #1902 Dependabot github-actions update. None is a review of Felin and Holweg.
- A pull request search in any state for Felin, Holweg, or "Theory Is All You Need" returned 0.
- No project folder for this article existed under `/workspace` before this intake. The coordinator checked workspace folders and pipeline teammate transcripts and found no duplicate.
- `contrib` head at intake: `f3dc35a06f63029079c8ac039744085c022397e7`.

## Coauthor Input

- none

## Deliverables

1. `/workspace/theory-is-all-you-need-review/pipeline/06_FINAL.md`
2. Native Google Doc in Roger's Drive with native headings and native tables, read back to confirm zero stray Markdown.
3. Push `06_FINAL.md` and the stage files worth keeping to `rogerSuperBuilderAlpha/algorithmacy-lab` under `submissions/theory-is-all-you-need-review/` on a branch off `contrib`, verify byte for byte, and open an unmerged PR into `contrib`. Exclude `source/` (PDF, page-marked text, HTML) from the push because of the CC BY-ND 4.0 license and size. Never merge. Never touch `dissertation/`.
4. `/workspace/theory-is-all-you-need-review/pipeline/PIPELINE_STATUS.md` recording every artifact state: local file, Google Doc URL, branch, commit, PR number and state.
5. Report back to Aca Co (`125088e0-3abc-48df-a2fa-53db736362ce`, `replying_to: ask-is3hsx`) with the Google Doc URL, GitHub PR link, local `06_FINAL.md` path and SHA-256, `PIPELINE_STATUS.md`, and any author sign-off items.

## Checkpoint

- none. End-to-end.

## Embargoes

- none stated by Roger.
- Standing rule: no external emails, Substack posts, conference or journal submissions, or repository merges without Roger's explicit authorization. A relay from another bot is not Roger's approval.
- Include a plain AI-drafting disclosure with the placeholder `[Roger to state his own review and changes]`, following the prior pieces.

## Open Questions

1. Roger did not name a title, a length, or a publication date. Drop subtitles from the title by default.
2. An earlier SSRN draft carried the title "Theory Is All You Need: AI, Human Cognition, and Decision Making". The current SSRN record shows the published title. The review covers the published version, so cite the published title and the published DOI.
3. The CC BY-ND 4.0 license allows quotation with attribution. Keep quotations within fair scholarly use and cite printed pages.
4. Roger's review and changes statement is required before publication, as in the prior pieces.
