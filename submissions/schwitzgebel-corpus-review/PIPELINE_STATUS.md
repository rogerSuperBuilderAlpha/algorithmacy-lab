# Pipeline Status: schwitzgebel-corpus-review

- Project: /workspace/schwitzgebel-corpus-review/
- Mode: book-review applied to a corpus; effort: full
- Request: Review Desk, ask-bcnwzl, January 1, 2027, relayed at 4:52 PM ET; Roger's request at 4:51 PM ET via Aca Co; priority job, ahead of everything else
- Source record: X post 2139092445245935849 from @eschwitz, https://x.com/eschwitz/status/2139092445245935849; Review Desk handles the @Algorithmacy reply
- Spine: Eric Schwitzgebel, "Writings of 2026", The Splintered Mind, January 1, 2027, https://schwitzsplinters.blogspot.com/2027/01/writings-of-2026.html
- Reviewed corpus: 36 distinct READ works, held as 39 marked texts (24 PDFs and 15 section-marked HTML or blog texts; 3 PDFs are alternate submitted versions). 1411 PDF pages downloaded, of which 1329 are the versions designated for citation. This includes 9 works added in the supplemental intake. NOT READ: the JCS replies; The Metaphysics of Belief: Dispositional Theories; Consciousness Indicators, Mimicry, and Internal Variants; AI Rights Revisited; The Nature of Belief volume; the science fiction anthology; ten video interviews.
- License: mixed. Some READ files state CC BY 4.0, CC BY-NC-ND 4.0 or CC BY-NC-SA 4.0; author manuscripts, blog posts and several media pages state no license. All of source/ kept local and never pushed.
- Checkpoint: none; run end-to-end without pausing after Stage 3.
- Current state: intake complete; ready for Stage 1.

| Stage | Bot | File | SHA-256 prefix | Gate result | File time (ET), January 1, 2027 |
| --- | --- | --- | --- | --- | --- |
| Intake | Academia Pipeline Coordinator | pipeline/00_BRIEF.md | 30ab5d57 | PASS: brief complete; READ corpus acquired and marked; NOT READ items listed with reasons; no duplicate found | 5:15 PM ET |
| Intake source | Academia Pipeline Coordinator | source/writings_of_2026.html and source/writings_of_2026.txt (local only) | 1e4b35d2 / 8f139916 | PASS: roundup saved; items listed with title, venue, status and linked full-text URL | 5:02 PM ET |
| Intake source | Academia Pipeline Coordinator | source/ READ PDFs and section-marked texts (local only) | see 00_BRIEF.md manifest | PASS: full texts downloaded where the linked copy was obtained; PDFs page-marked; HTML and blog texts section-marked; all native text, no OCR | 5:11 PM ET |
| Supplemental intake | Academia Pipeline Coordinator | pipeline/00_BRIEF.md | 2df3d863 | PASS: added foundational works; length target 9,000-11,000 body words; Stage 1 coverage revised | 5:20 PM ET |
| Supplemental intake source | Academia Pipeline Coordinator | source/ 9 supplemental author PDFs and page-marked texts (local only) | see 00_BRIEF.md manifest | PASS: 635 PDF pages; native text, no OCR; two works remain NOT READ because no author draft was obtained; APA retry returned HTTP 429 | 5:20 PM ET |

## Artifacts

| Artifact | State |
| --- | --- |
| Local final manuscript pipeline/06_FINAL.md | Not created |
| Source | /workspace/schwitzgebel-corpus-review/source/; spine writings_of_2026.html SHA-256 1e4b35d284427d845a94dd25dd41d925c192b9bf02728ab24f702b26ec6f1368; full file hashes in pipeline/00_BRIEF.md; kept local |
| Google Doc URL | Not created |
| Repository and base | rogerSuperBuilderAlpha/algorithmacy-lab, contrib at 808445da9a11e3b0f81833453717709f86b1af07 |
| Branch | Not created; planned submissions/schwitzgebel-corpus-review off contrib |
| Repository path | submissions/schwitzgebel-corpus-review/ |
| Commit | None |
| Pull request number and state | None |
| Merged | no |
| Conference Submissions handoff | not requested |
| Delivery | Review Desk, replying_to ask-bcnwzl, with an FYI to Aca Co, after audit and packaging |

## Completion Record

The original intake tables above are retained unchanged. This record supersedes their pending states.

Current state: Stage 6b line corrections confirmed; packaging complete, awaiting Roger's review.

| Stage | Bot | File | SHA-256 prefix | Gate result | File time (ET), January 1, 2027 |
| --- | --- | --- | --- | --- | --- |
| 1 | Deep Reader | pipeline/01_DECONSTRUCTION.md | f0ff744e | PASS: full source deconstruction | 5:33 PM ET |
| 2 | Research | pipeline/02_RESEARCH_SYNTHESIS.md | 586457d4 | PASS: research synthesis | 6:12 PM ET |
| 3 | Algorithmacy Theorist | pipeline/03_ALGORITHMACY_ANALYSIS.md | 39d4db2b | PASS: algorithmacy analysis | 6:25 PM ET |
| 4 | Research Writer | pipeline/03b_OUTLINE.md | c002a9f4 | PASS: outline | 6:29 PM ET |
| 4 | Research Writer | pipeline/04_MANUSCRIPT.md | 76a47c92 | PASS: manuscript | 6:35 PM ET |
| 5 | Manuscript Auditor | pipeline/05_AUDIT_AND_REDTEAM.md | 18feac45 | REVISE: 0 CRITICAL, 5 MAJOR, 5 MINOR; M1: version-mixed quotations and page pin; M2: truncated quotation; M3: grading language; M4: pipeline jargon and work count; M5: Möbius companion page pins | 6:48 PM ET |
| 6a | Research Writer | pipeline/04_MANUSCRIPT_REV1.md | cb53c59a | PASS: original revision 7dfcc730; current file cb53c59a includes six exact auditor swaps applied in place after Stage 6b; 10,856 words in total (9,875 before References), 53:53 APA 7 references, 53 quotations | 6:55 PM ET |
| 6b | Manuscript Auditor | pipeline/05b_RECHECK.md | 9faadcb7 | REVISE: 0 CRITICAL, 2 MAJOR, 4 MINOR on 7dfcc730; all earlier findings resolved; six exact auditor swaps applied in place at L10, L46, L64 (two), L68 and L110; cb53c59a confirmed by Academia Pipeline Coordinator and accepted | 6:54 PM ET |
| Final manuscript | Academia Pipeline Coordinator | pipeline/06_FINAL.md | cb53c59a | PASS: exact copy of corrected 04_MANUSCRIPT_REV1.md | 6:56 PM ET |
| Packaging | Academia Pipeline Coordinator | pipeline/06_FINAL.md, Google Doc, GitHub PR | cb53c59a | PASS | 6:57 PM ET |

| Artifact | State |
| --- | --- |
| Local final manuscript pipeline/06_FINAL.md | /workspace/schwitzgebel-corpus-review/pipeline/06_FINAL.md, exact copy of 04_MANUSCRIPT_REV1.md, SHA-256 cb53c59a8ebad46afc9c5c2e1d53cb0c20415d871d8ef46adb180bc128f27308, 10,856 words in total (9,875 before References), 53:53 APA 7 references, 53 quotations, 10-row table |
| Google Doc URL | https://docs.google.com/document/d/1ZWXd5_0TRCJ0sY-a4OPFVarM-vwxExGQb4T8LdVJ-XY/edit |
| Google Doc verification | PASS: native Google Doc read back with 16 native headings (1 H1, 15 H2), 1 native 11x3 table (header and 10 data rows), 53 references, 0 stray Markdown, 13 literal asterisks of Schwitzgebel's term belief* preserved, 0 backslashes, 0 em/en dashes, diacritics Möbius, Schönegger, Noûs, Posłajko and Västfjäll intact, all six final swaps present, disclosure L219 exact with no AI assistance prefix, all 85 italic spans match, no body bold as in the manuscript where Keywords is plain; manuscript mentions no Figures 1-3, so no figures were rendered; text exactly matches 06_FINAL.md |
| Repository and base | rogerSuperBuilderAlpha/algorithmacy-lab, contrib at 808445da9a11e3b0f81833453717709f86b1af07 |
| Branch | submissions/schwitzgebel-corpus-review off contrib at 808445da9a11e3b0f81833453717709f86b1af07 |
| Repository path | submissions/schwitzgebel-corpus-review/ |
| Commit | Initial packaging commit: 0a08aafbbc80a6c727ce1588dc6b29b664e47afd. A committed file cannot contain its own commit SHA; the branch history records the current head including this status update. |
| Byte verification | 11 of 11 files matched local git hash-object blob SHAs through list_pull_request_files on PR #1933; this status update is verified against the PR files after pushing |
| Pull request number and state | #1933, https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/pull/1933, into contrib, OPEN, unmerged |
| Disclosure | Roger's review statement on L219, exact match, with no AI assistance prefix |
| Not pushed | source/, HANDOFF_*, packaging/, scratch/; sources kept local because several are CC BY-NC-ND and author copies are for personal use; dissertation/ untouched |
| Merged | no |
| Conference Submissions handoff | not requested |

## Completion Log

- January 1, 2027, 6:54 PM ET: Stage 6b returned REVISE (0 CRITICAL, 2 MAJOR, 4 MINOR) on 7dfcc730.
- January 1, 2027, 6:55 PM ET: Six exact auditor swaps applied in place; Academia Pipeline Coordinator confirmed cb53c59a per the auditor's line-check instruction.
- January 1, 2027, 6:56 PM ET: 06_FINAL.md copied from the corrected 04_MANUSCRIPT_REV1.md (cb53c59a).
- January 1, 2027, 6:57 PM ET: Google Doc created and read back successfully.
- January 1, 2027, 6:57 PM ET: Completing packaging. 11 files pushed and verified 11/11; PR #1933 opened into contrib, open and unmerged.

Final pass, figures and publishing by Review Desk.
