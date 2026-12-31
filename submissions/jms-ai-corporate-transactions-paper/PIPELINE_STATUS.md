# Pipeline Status: jms-corporate-transactions-redo

- New Google Doc: https://docs.google.com/document/d/12x4YEQZGwPxtyryrZ_jJPIRMrYM_uCel9czkEEy-i5Y/edit
- Old Google Doc (first version): https://docs.google.com/document/d/14lHU0FuOys_V7cCk6NqpW9E6a78PuiDHge6arH_2-UM/edit
- Current packaging state: Stage 6b ACCEPT; Google Doc and Markdown files packaged and verified. The four JPG files remain local pending a binary upload to GitHub.
- Previous version: commit 383b3b913fa7f583588dcae8090a331181c51fc5 on submissions/jms-ai-corporate-transactions-paper.

The intake record below is retained as written. The Completion Record supersedes its pending states and earlier open items.

Updated: December 31, 2026, about 9:30 AM ET
Mode: paper. Effort: full. Checkpoints: none.
Request: top-to-bottom redo of "Algorithmacy in Corporate Transactions" for the JMS special issue "Corporate Transactions in the Age of AI" (deadline June 1, 2027). Relayed by Aca Co (ask-pgjvza). Roger's verdict, December 31, 2026, 8:17 AM ET, is recorded verbatim in pipeline/00_BRIEF.md.

## Current state

Intake complete. No stage bot has been started. Stage 1 (Deep Reader) is next.

## Intake artifacts

| Artifact | Local file | SHA-256 | State |
|---|---|---|---|
| Corpus index | /workspace/jms-corporate-transactions-redo/style_corpus/CORPUS_INDEX.md | 029f18e41cd91b63e10bed5129543b967e1c891f5859f0c11b6b33d620bb97ce | Written. 17 full texts, all read in full (15 core, 2 supplementary). Copy in source/. |
| Style guide | /workspace/jms-corporate-transactions-redo/JMS_STYLE_GUIDE.md | 96eefaa587f048de996bc0cf456e9dc7ae9c5089987aeb14e4f99a8d97a7fe88 | Written. |
| Diagnosis | /workspace/jms-corporate-transactions-redo/DIAGNOSIS.md | e775df50ad70e5c2745d1020670cc65747aec130622a2bfc8fcdc13a02635992 | Written. Includes the initial Crossref check of all 43 rewrite references. |
| Brief | /workspace/jms-corporate-transactions-redo/pipeline/00_BRIEF.md | a370811ea086901d27e20dd1a25f109f8e56634148e443d6bd757f32445c4ecb | Written. |
| Status | /workspace/jms-corporate-transactions-redo/pipeline/PIPELINE_STATUS.md | this file | Written. |
| Source folder | /workspace/jms-corporate-transactions-redo/source/ | hashes listed below | Roger's rewrite and four images, the old CFP and JMS guideline files, and the corpus index. |

## Citation check at intake

- 43 references in Roger's rewrite, identical to the reference list in the current 06_FINAL.md. In-text parity 43:43.
- No fabricated reference found. No reference left UNCHECKED.
- Stark and Pais (2020): resolves at the publisher, but the publisher gives Sociologica 14(3), pages 47-72, while both drafts give 57-80. Stages 1 and 2 should confirm and correct.
- Hübers et al. (2026) resolves on arXiv. Watkins and Stark (2018) returned Crossref 404 but resolves at the publisher with matching pages. Wiley (2026) is a web page, HTTP 200. Author (2026) is the anonymized lab source and cannot be checked externally.
- Crossref bibliographic searches returned HTTP 429 often. DOI lookups were run one at a time with curl -m 15 and a polite mailto.

## Stage progress

| Stage | Bot | Output | State |
|---|---|---|---|
| 1 | Deep Reader | pipeline/01_DECONSTRUCTION.md | Not started |
| 2 | Research | pipeline/02_RESEARCH_SYNTHESIS.md | Not started |
| 3 | Algorithmacy Theorist | pipeline/03_ALGORITHMACY_ANALYSIS.md | Not started |
| 4 | Research Writer | pipeline/03b_OUTLINE.md, pipeline/04_MANUSCRIPT.md | Not started |
| 5 | Manuscript Auditor | pipeline/05_AUDIT_AND_REDTEAM.md | Not started |
| Revision, if needed | Research Writer | pipeline/04_MANUSCRIPT_REV1.md | Not started |
| Recheck, if needed | Manuscript Auditor | pipeline/05b_RECHECK.md | Not started |

## Packaging

- Final manuscript (06_FINAL.md): not created.
- Google Doc: not created. Old Doc to link: https://docs.google.com/document/d/14lHU0FuOys_V7cCk6NqpW9E6a78PuiDHge6arH_2-UM/edit
- Repository: rogerSuperBuilderAlpha/algorithmacy-lab. Branch to update: submissions/jms-ai-corporate-transactions-paper. PR #1919 into contrib, open and unmerged at the last recorded status of the old project. No push made for the redo.
- Commit: none for the redo.
- Submission: none. Do not submit without Roger's explicit approval. Never merge. Never touch dissertation/.

## Open items for Roger

- First person: the corpus shows JMS contributors use "we", so the brief sets "we" for the redo.
- AI disclosure wording and tool list remain for Roger to confirm.
- Whether to keep the earlier version alongside the redo in PR #1919. Default: keep it in branch history and place redo files so both can be found.

## SHA-256 of source files

- source/CORPUS_INDEX.md: 029f18e41cd91b63e10bed5129543b967e1c891f5859f0c11b6b33d620bb97ce
- source/JMS-Call-for-Papers-SI-CTDI-FINAL.pdf: 159ca18435f38b48ebccbc86ba17331b48ffbffd5d24a5712cf536f0a7fef73b
- source/JMS-Call-for-Papers-SI-CTDI-FINAL_paged.txt: 8cdb1cea6dba964ff08bcdeab656bcc16b7b21bc00579221d53d26be767705c7
- source/cfp_webpage.html: 375994794d54942827b031015234f03f5269473e812058be1ac0ad0196494f44
- source/fig1_dyadic_literacy_to_triadic_algorithmacy.jpg: 1920edc78e9fd18d80e6e342e5028d32999926fa2c2878f75f2aecc25056850d
- source/fig2_four_cooptation_modalities.jpg: 81b7d632a8f9c9137e7dab7c398aa70041dcd2b3b4e11ff526cf78d87d6a0289
- source/fig3_boundary_topologies.jpg: 3368779d6aaab95d32428524761a4592e297e6f17557bd0c46321e59771f7147
- source/jms_manuscript_preparation_guidelines.html: 835263512a8115640e6dabe5aada5ee225ad8c80d97c038f51fac6146600418f
- source/jms_review_process.html: fe6c05be0e609acc9892ab4ee5e6312518f15526625b465c420e9fe2cbf9735c
- source/jms_submit_journal_articles.html: fa16e7f53defdbbf3403720c2105fd052bf1cd74ecc90e9597df2081ded7bb1b
- source/roger_rewrite.txt: 108b58029163c958f008bde53640009b098c39628f7ffa92e68e434455c361ed
- source/tableI_rivals_and_neighbors.jpg: e35979658999a4be6c3dfcf602fe551b1d058b7031529fe2d023796eb9852174

PDF and text hashes for the 17 corpus articles are recorded in style_corpus/CORPUS_INDEX.md and match the saved files.

## Completion Record

Current state: Stage 6b ACCEPT; Google Doc and Markdown files packaged and verified. The four JPG files remain local pending a binary upload to GitHub.

| Stage | Bot | File | SHA-256 prefix | Gate result | File time (ET), December 31, 2026 |
| --- | --- | --- | --- | --- | --- |
| 1 | Deep Reader | pipeline/01_DECONSTRUCTION.md | 43ecb248 | PASS: deconstruction complete | 9:35 AM ET |
| 2 | Research | pipeline/02_RESEARCH_SYNTHESIS.md | fe95e5dd | PASS: research synthesis; 24 verified works added | 9:43 AM ET |
| 3 | Algorithmacy Theorist | pipeline/03_ALGORITHMACY_ANALYSIS.md | 7a16d886 | PASS: theory analysis; 8 propositions | 9:50 AM ET |
| 4 | Research Writer | pipeline/03b_OUTLINE.md | 86e1c281 | PASS: outline | 10:00 AM ET |
| 4 | Research Writer | pipeline/04_MANUSCRIPT.md | 8cfb0b9d | PASS: manuscript, 12,159 words including references, 64:64 references, 12 quotations | 10:19 AM ET |
| 5 | Manuscript Auditor | pipeline/05_AUDIT_AND_REDTEAM.md | 8a073ffc | REVISE: 0 CRITICAL, 1 MAJOR, 7 MINOR; nine-section architecture retained | 10:42 AM ET |
| 6a | Research Writer | pipeline/04_MANUSCRIPT_REV1.md | 8adc6955 | PASS: all 8 Stage 5 findings addressed | 10:47 AM ET |
| 6b | Manuscript Auditor | pipeline/05b_RECHECK.md | e2b28a47 | ACCEPT: 0 CRITICAL, 0 MAJOR, 0 MINOR; all 8 Stage 5 findings resolved | 10:52 AM ET |
| Final manuscript | Academia Pipeline Coordinator | pipeline/06_FINAL.md | 8adc6955 | PASS: exact copy of 04_MANUSCRIPT_REV1.md; 12,196 words including references, 64:64 references, 192-word abstract | 10:53 AM ET |
| Packaging | Academia Pipeline Coordinator | pipeline/06_FINAL.md, Google Doc, GitHub PR | 8adc6955 | PARTIAL: image upload to GitHub pending | 10:56 AM ET |

## Local artifacts

| Local file | SHA-256 | Git blob SHA | Path under repository folder | State |
| --- | --- | --- | --- | --- |
| /workspace/jms-corporate-transactions-redo/pipeline/00_BRIEF.md | a370811ea086901d27e20dd1a25f109f8e56634148e443d6bd757f32445c4ecb | 7786a4ee972d3f262a8623a6cde6fb3ffb4e1ad6 | 00_BRIEF.md | Pushed and verified |
| /workspace/jms-corporate-transactions-redo/pipeline/01_DECONSTRUCTION.md | 43ecb24846dbf98f39c8ea0cb6b3418a32e398a47248d5322da052d6f9d53536 | aa654a7d5d3548d6d855f98f52b9384e53b476a9 | 01_DECONSTRUCTION.md | Pushed and verified |
| /workspace/jms-corporate-transactions-redo/pipeline/02_RESEARCH_SYNTHESIS.md | fe95e5dd9e32f5eb6386bc24776896e4471a77be2f821f495e3813fa7cf197aa | d772ba23f5faf6eb4b3e89a678c93077c2513469 | 02_RESEARCH_SYNTHESIS.md | Pushed and verified |
| /workspace/jms-corporate-transactions-redo/pipeline/03_ALGORITHMACY_ANALYSIS.md | 7a16d886837ac890cf98ee9effd4f713b3271db82807eca4ac9d998ce77d033e | 4fa23b0cf83e32c5ef3ca13aefc68e20fca5a776 | 03_ALGORITHMACY_ANALYSIS.md | Pushed and verified |
| /workspace/jms-corporate-transactions-redo/pipeline/03b_OUTLINE.md | 86e1c281c489fe63f5eafa194b03b48b492e873c873fee24c6aabdb815005c2d | 72d09a2a1cf25254fe9571f7e10878e1a36c8260 | 03b_OUTLINE.md | Pushed and verified |
| /workspace/jms-corporate-transactions-redo/pipeline/04_MANUSCRIPT.md | 8cfb0b9d975f865ae0774458da860e166ee1d3670ab0698d464a66e68388d08f | 283166e6c699f79ce46423d98868182e9a9b0c8c | 04_MANUSCRIPT.md | Pushed and verified |
| /workspace/jms-corporate-transactions-redo/pipeline/04_MANUSCRIPT_REV1.md | 8adc6955820b4741381a6031552626e549a67b7f49c8d0b8fb4275296881d4c3 | 6a16e5e8d65fadde73ae50fee529fa7cbf9f75ef | 04_MANUSCRIPT_REV1.md | Pushed and verified |
| /workspace/jms-corporate-transactions-redo/pipeline/05_AUDIT_AND_REDTEAM.md | 8a073ffcc79623e8d7858423e1676d14875a420633d3a27ba8a5e6cb42ac6c2e | a2ea30be73bc9e20a6148852df0f12fd16e0f8b0 | 05_AUDIT_AND_REDTEAM.md | Pushed and verified |
| /workspace/jms-corporate-transactions-redo/pipeline/05b_RECHECK.md | e2b28a47f1c5bca779f5e0e479d133c2791e6f1a8651f721df62719dda184134 | 483f2cf3fa621d8f9d79236cce7d2f162b1dbe14 | 05b_RECHECK.md | Pushed and verified |
| /workspace/jms-corporate-transactions-redo/pipeline/06_FINAL.md | 8adc6955820b4741381a6031552626e549a67b7f49c8d0b8fb4275296881d4c3 | 6a16e5e8d65fadde73ae50fee529fa7cbf9f75ef | 06_FINAL.md | Pushed and verified |
| /workspace/jms-corporate-transactions-redo/pipeline/PIPELINE_STATUS.md | this file | this file | PIPELINE_STATUS.md | Current status file |
| /workspace/jms-corporate-transactions-redo/JMS_STYLE_GUIDE.md | 96eefaa587f048de996bc0cf456e9dc7ae9c5089987aeb14e4f99a8d97a7fe88 | 4a8e8455f44d2bee56fbf29452f6721b86f31373 | JMS_STYLE_GUIDE.md | Pushed and verified |
| /workspace/jms-corporate-transactions-redo/DIAGNOSIS.md | e775df50ad70e5c2745d1020670cc65747aec130622a2bfc8fcdc13a02635992 | 2156dccf69d9a13dfd26da8e3a4ad7c08dde3406 | DIAGNOSIS.md | Pushed and verified |
| /workspace/jms-corporate-transactions-redo/roger_inputs/fig1_dyadic_literacy_to_triadic_algorithmacy.jpg | 1920edc78e9fd18d80e6e342e5028d32999926fa2c2878f75f2aecc25056850d | 16f5d9a390f0f0c59f8c93244678e366cec687ce | figures/fig1_dyadic_literacy_to_triadic_algorithmacy.jpg | Not pushed to GitHub; embedded in new Google Doc |
| /workspace/jms-corporate-transactions-redo/roger_inputs/fig2_four_cooptation_modalities.jpg | 81b7d632a8f9c9137e7dab7c398aa70041dcd2b3b4e11ff526cf78d87d6a0289 | 9d2af094b565cfe0afc1ac9e691411b3f35fc97d | figures/fig2_four_cooptation_modalities.jpg | Not pushed to GitHub; embedded in new Google Doc |
| /workspace/jms-corporate-transactions-redo/roger_inputs/fig3_boundary_topologies.jpg | 3368779d6aaab95d32428524761a4592e297e6f17557bd0c46321e59771f7147 | 5de36777ac53f98ac9e4499a7e9febf0e7efac43 | figures/fig3_boundary_topologies.jpg | Not pushed to GitHub; embedded in new Google Doc |
| /workspace/jms-corporate-transactions-redo/roger_inputs/tableI_rivals_and_neighbors.jpg | e35979658999a4be6c3dfcf602fe551b1d058b7031529fe2d023796eb9852174 | ff17c113e92b3e97bd445ebb492d1f108fb61fe7 | figures/tableI_rivals_and_neighbors.jpg | Not pushed to GitHub; embedded in new Google Doc |

## Artifacts

| Artifact | State |
| --- | --- |
| Local final manuscript pipeline/06_FINAL.md | /workspace/jms-corporate-transactions-redo/pipeline/06_FINAL.md; SHA-256 8adc6955820b4741381a6031552626e549a67b7f49c8d0b8fb4275296881d4c3; exact copy of pipeline/04_MANUSCRIPT_REV1.md |
| New Google Doc URL | https://docs.google.com/document/d/12x4YEQZGwPxtyryrZ_jJPIRMrYM_uCel9czkEEy-i5Y/edit |
| Google Doc verification | PASS: native Google Doc read back with 19 native headings (1 H1, 12 H2, 6 H3), 3 embedded figures plus Table I embedded as an image because the manuscript carries no table text, 64 references, 0 stray Markdown, 0 em/en dashes, diacritics Möbius and Hübers intact, Note 3 disclosure placeholder L285 present, bold only on Keywords outside headings; text exactly matches 06_FINAL.md (208 of 208 text blocks) |
| Old Google Doc URL | https://docs.google.com/document/d/14lHU0FuOys_V7cCk6NqpW9E6a78PuiDHge6arH_2-UM/edit |
| Repository and base | rogerSuperBuilderAlpha/algorithmacy-lab, contrib |
| Branch | submissions/jms-ai-corporate-transactions-paper, existing branch updated from 383b3b913fa7f583588dcae8090a331181c51fc5 |
| Repository path | submissions/jms-ai-corporate-transactions-paper/ |
| Commit | Initial redo packaging commit: 5e226e21495d252adb18636dd7902341de466c62. A committed file cannot contain its own commit SHA; the branch history records the current head including this status update. |
| Byte verification | 13 of 13 Markdown files matched local git hash-object blob SHAs at the initial redo packaging commit. The follow-up status commit is checked separately against the local git hash-object blob SHA after pushing. Four JPG files were not pushed and could not be verified on GitHub. |
| Pull request number and state | #1919, https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/pull/1919, into contrib, OPEN, unmerged |
| Leftover old files | None; all 11 first-version files have redo counterparts at the same paths |
| Disclosure | Placeholder [AI-use disclosure placeholder for author sign-off] in Note 3, L285, to be completed by Roger |
| Not pushed | style_corpus/, source/, roger_inputs/roger_rewrite.txt, intake_work/, HANDOFF_*, packaging/, scratch/, pipeline/0; dissertation/ untouched; four original JPG files also remain local pending GitHub binary upload |
| Merged | no |
| Submitted | no |
| Conference Submissions handoff | not requested |

## Sign-off items for Roger after the redo

- Note 3 disclosure wording and tool list, including the conflict between JMS and Wiley version-date rules.
- Author (2026) is fully removed from the final manuscript.
- Sparing authorial "I" retained for this single-authored paper; all 17 corpus articles use "we".
- Figure 3 labels both P6a and P6b as "(P6)"; the text explains this.
- The four cooptation modalities are framed as Roger's proposal.
- Move captions to the end pages when preparing the submission.

## Completion Log

- December 31, 2026, 10:53 AM ET: 06_FINAL.md copied after Stage 6b ACCEPT (0 CRITICAL, 0 MAJOR, 0 MINOR).
- December 31, 2026, 10:54 AM ET: New native Google Doc created and read back successfully.
- December 31, 2026, 10:55 AM ET: 13 Markdown files pushed to the existing branch; 13 of 13 matched local git blob SHAs. The four JPG files could not be pushed because the GitHub MCP commit tools accept text only.
- December 31, 2026, 10:56 AM ET: PR #1919 description updated with the redo note, old commit and new Google Doc.
- December 31, 2026, 10:56 AM ET: Final status update prepared for the existing branch. PR #1919 remains open and unmerged; paper not submitted.
