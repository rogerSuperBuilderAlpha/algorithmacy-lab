# Project Brief: `siemens-nietzsche-kant-review`

- **Project slug:** `siemens-nietzsche-kant-review`
- **Mode:** `book-review` (full scholarly book review from an algorithmacy perspective)
- **Effort:** `full`
- **Initiated:** Saturday, December 26, 2026, 6:57 PM ET (requested via Aca Co, `ask-ponrlq`)
- **Intake written:** Saturday, December 26, 2026, 7:12 PM ET
- **Checkpoint choice:** Run end-to-end without pausing after Stage 3. Roger did not ask for a checkpoint.
- **Stage 0 gate:** Intake files written. Source is usable for the argumentative text, but it is not the complete 296-page PDF. Do not treat Stage 0 as a full-source PASS until the missing PDF and index are resolved or Roger accepts the HTML fallback. See Source coverage.

## Roger's Instructions Verbatim

> "Can you access this entire text and do a full review of it: https://www.bloomsburycollections.com/monograph?docid=b-9781350347182"

## Bibliographic Metadata (Verified)

- **Author:** Herman Siemens
- **Year:** 2024 (Bloomsbury Collections: published online 24 June 2024)
- **Title:** *Nietzsche and Kant as Thinkers of Antagonism: Towards a Philosophy of Conflict*
- **Publisher:** Bloomsbury Academic, London
- **Extent:** 296 pages (Google Books bibliographic line: 296 pages)
- **DOI:** `10.5040/9781350347182`
- **ISBNs:** 978-1-3503-4715-1 (hardback), 978-1-3503-4716-8 (ePDF), 978-1-3503-4717-5 (ePub), 978-1-3503-4718-2 (online)
- **License:** Open Access CC BY-NC-ND 4.0, funded by the Dutch Research Council (NWO)
- **Bloomsbury Collections:** https://www.bloomsburycollections.com/monograph?docid=b-9781350347182
- **OAPEN record:** https://library.oapen.org/handle/20.500.12657/92549
- **OAPEN PDF URL (not downloaded):** https://library.oapen.org/bitstream/handle/20.500.12657/92549/9781350347168.pdf?sequence=1&isAllowed=y

### Table of Contents (Bloomsbury Collections)

| Section | Printed pages |
|---|---|
| Dedication | v-vi |
| Epigraph | vii-viii |
| Acknowledgements | xii |
| Abbreviations and references for Kant's and Nietzsche's writings | xiii-xiv |
| Manner of citation | xv |
| Translations | xvi |
| Introduction | 1-16 |
| 1. The problem of contradiction and real opposition in Kant and Nietzsche | 17-80 |
| 2. Waging war against war: Nietzsche contra Kant on conflict and the question of a living peace | 81-124 |
| 3. Health, sex and sovereignty: Nietzsche contra Kant on productive resistance | 125-150 |
| 4. Towards a new agonism?: Nietzsche's 'fine, well-planned, thoughtful egoism' contra Kant's 'unsociable sociability' | 151-194 |
| 5. Nietzsche's philosophy of hatred: Against and with Kant | 195-238 |
| Epilogue | 239-250 |
| Bibliography | 251-257 |

**Chapter 5 title, verified from the Bloomsbury table of contents and the chapter HTML:** "Nietzsche's philosophy of hatred: Against and with Kant" (pp. 195-238).

**Index:** Not listed in the Bloomsbury table of contents. CiNii (NCID BD06347141) notes: "Includes bibliographical references (p. [251]-257) and indexes". The index is therefore expected after the bibliography, in the remainder of the 296-page book, but it was not retrieved.

## Source Files and Coverage

The folder `/workspace/siemens-nietzsche-kant-review/` existed before intake (created 6:57 PM ET) and contained only an empty `source/` directory. No prior pipeline files were present.

### What is in `source/`

- `/workspace/siemens-nietzsche-kant-review/source/siemens_2024_full_pagemarked.txt`
  - 881,454 bytes
  - 140,017 whitespace-separated words, including section headers and page markers
  - SHA-256 `b3312b077eece311e49dc13374eeae1fc7fbf421acc82d75e028b4253ccc26fe`
  - Built from Bloomsbury Collections open-access chapter HTML, not from the OAPEN PDF
  - Markers use printed book pages: `=== [Book p. Y] ===`. There is no PDF page number, because the PDF was not obtained.
- `/workspace/siemens-nietzsche-kant-review/source/bloomsbury-html/` raw HTML for each retrieved section:
  - `dedication.html`, `epigraph.html`, `ack.html`, `abbrev.html`, `citation.html`, `translations.html`
  - `intro.html`, `ch1.html`, `ch2.html`, `ch3.html`, `ch4.html`, `ch5.html`, `epi.html`, `biblio.html`

### What is not in `source/`

- `siemens_2024_full.pdf` is absent.
- OAPEN handle page: HTTP 403, Anubis bot check.
- OAPEN PDF bitstream, tried with curl and headless Chrome: HTTP 500, `ConnectionPoolTimeoutException: Timeout waiting for connection from pool`.
- OAPEN EPUB bitstream: HTTP 500, same server error.
- Bloomsbury chapter PDF download endpoint returned a 2-page generated PDF stating "Subscription Required", not the chapter text.
- Internet Archive has no copy of the PDF. Wayback has only a cover thumbnail.
- DOAB handle returned HTTP 403.

### Coverage status

Retrieved and present in the page-marked text:

- Front matter listed online: Dedication, Epigraph, Acknowledgements, Abbreviations, Manner of citation, Translations
- Introduction, pp. 1-16, markers 1-16 complete
- Chapter 1, pp. 17-80, markers complete
- Chapter 2, pp. 81-124, markers complete
- Chapter 3, pp. 125-150, markers complete
- Chapter 4, pp. 151-194, markers complete
- Chapter 5, pp. 195-238, markers complete
- Epilogue, pp. 239-250, text present; marker for p. 241 is absent, and the text between the p. 240 and p. 242 markers is continuous
- Bibliography, pp. 251-257, text present through Zinkin (2012); only p. 251 is marked, so pp. 252-257 are not separately marked

Not retrieved:

- Index, expected after p. 257
- Title page, copyright page, and contents pages that are not in the online table of contents
- The publisher PDF, so PDF-page to printed-page mapping could not be verified

Section word counts in the page-marked file, including local headers:

| Section | Words |
|---|---|
| Dedication | 27 |
| Epigraph | 177 |
| Acknowledgements | 381 |
| Abbreviations | 572 |
| Manner of citation | 180 |
| Translations | 304 |
| Introduction | 7,868 |
| Chapter 1 | 33,719 |
| Chapter 2 | 24,474 |
| Chapter 3 | 13,964 |
| Chapter 4 | 25,076 |
| Chapter 5 | 23,806 |
| Epilogue | 6,140 |
| Bibliography | 2,967 |

Extraction note: superscript edition numbers are flattened into the preceding digits (for example "199610" for 1996 with superscript 10). Footnote markers remain as bracketed numbers, and chapter notes are included under each chapter's Notes heading. The source text contains en dashes from the book itself. Those are source characters, not review prose.

**Stage 1 instruction:** Deep Reader must report this coverage explicitly. Do not invent index content, PDF page numbers, or quotations from unread pages. If the full PDF is later placed in `source/`, rebuild the page-marked text from that PDF and verify printed-page mapping before quoting pages that the HTML does not mark.

**Browser download:** A browser download of the OAPEN PDF is still the remaining route for the 296-page file and the index. Headless Chrome hit the same HTTP 500 on the bitstream, so a browser may fail too while OAPEN's bitstream service is erroring. No browser download was completed in this intake.

Exclude `source/` from the pull request. Do not republish the book text.

## Venue, Audience, and Citation Rule

- **Venue:** Roger Hunt's Substack, https://regorhunt.substack.com, plus an unmerged pull request into `contrib` on `rogerSuperBuilderAlpha/algorithmacy-lab` under `submissions/siemens-nietzsche-kant-review/`.
- **Audience:** Smart scholarly readers of Roger's Substack, including readers in philosophy, democratic theory, and algorithmacy.
- **Citation placement rule:** APA 7 end-of-sentence parenthetical citations, with 100 percent one-to-one parity between in-text citations and the reference list. Zero fabricated citations, quotations, page numbers, DOIs, data, or results.
- **Title rule:** Drop subtitles from the review title by default.
- **Quotations:** Quote only from the retrieved text, with printed page numbers that the page markers support. Where a page boundary is unmarked (Epilogue p. 241; Bibliography pp. 252-257), do not assign a page unless the PDF later confirms it.

## Prose Model

- `/workspace/academia-research-pipeline/SUBSTACK_PROSE_MODEL.md`, especially Section 8
- `/workspace/academia-research-pipeline/substack-exemplars/`, using same-mode book-review exemplars: `causation-under-algorithmacy.md`, `epistemic-ecology-under-algorithmacy.md`, `adaptationism-under-algorithmacy.md`, `privacy-and-surveillance-under-algorithmacy.md`
- `human-pangram-prose` and `warburton-plain-philosophy`
- `clean_prose.py` for hidden Unicode
- Authorial "I"
- Clear subject-verb-object sentences
- Zero em or en dashes anywhere in the review; plain hyphens for page ranges
- Zero bold in body prose; bold only on headings and structural labels such as `**Keywords:**`
- Natural "rather than" allowed; formulaic "not X, but Y" banned
- Zero "First/Second/Third" chains, editorial "we", praise adjectives, or process narration

## Theory Anchor

Roger's December 19, 2026 definitions govern:

- Oracy is navigating an ostensive, parochial, directly dyadic environment (speaking/hearing).
- Literacy is navigating a symbolic, representational, moderated dyadic environment (reading/writing).
- Algorithmacy is navigating an opaque, cooptive, irreducible (fully mediated) triadic environment (intent specification/idempotent interpretation).
- Three parallel conditions: phenomenological, cognitive, and coordinative.
- Platform coordination has a Mobius form (Stark and Vanden Broeck, 2024).
- The move from literacy to algorithmacy follows the numeracy model (Peters et al., 2006; Reyna and Brainerd, 2023), not Ong.
- Algorithmacy is not legibility.
- Zero consciousness claims.

The review should connect Siemens's account of Kant and Nietzsche as philosophers of conflict, real opposition (`Realrepugnanz`), productive resistance, agonism versus deliberative democracy, and unsociable sociability to opaque, cooptive, irreducible triadic environments. Do not collapse algorithmacy into legibility, and do not treat cooptation as a synonym for ordinary conflict.

## Lab Holdings Inventory

Repository: `rogerSuperBuilderAlpha/algorithmacy-lab`. Read through the GitHub API. No clone. `dissertation/` is absent from the `contrib` tree and was not touched.

- **`contrib` head SHA:** `f3dc35a06f63029079c8ac039744085c022397e7`
- **Open pull requests:** only #1899, "Add Cooptation Under Algorithmacy essay submission", open, base `contrib`.
- **Duplicate check:** pull-request search for Siemens, Nietzsche, and siemens-nietzsche returned no matches. No Siemens or Nietzsche-Kant review PR exists.
- **Prior related work:**
  - `submissions/hegel-and-marx-review/` is on `contrib` (PR #1897, closed).
  - PR #1899, cooptation essay, is open and unmerged, so `submissions/cooptation-and-algorithmacy/` is not on `contrib`. Local files are in `/workspace/cooptation-and-algorithmacy/pipeline/`.
  - Earlier book reviews on `contrib`: `submissions/papineau_causation_algorithmacy/`, `submissions/epistemic_ecology_algorithmacy/`, `submissions/privacy_and_surveillance_algorithmacy/`, `submissions/adaptationism_algorithmacy/`, `submissions/scaffolding-minds-review/`.

Relevant paths on `contrib` at `f3dc35a0`, excluding `dissertation/`:

- No path contains "nietzsche" or "siemens".
- Kant cards: `submissions/hegel_coordination/library/cards/kant2000judgment.md`; `submissions/hospitality_phygital/library/cards/kant1795perpetual.md`
- Antagonism card: `submissions/coordinative_sovereignty/literature/library/cards/wood2021antagonism.md`
- Conflict: `org_frontier/threads/conflict/` (`THREAD.md`, `conflict.py`, `run.txt`); `org_frontier/studies/dual_principal_conflict/` (`FINDINGS.md`, `README.md`, `hypotheses.md`, `results/panel.csv`); `submissions/slacker_thirds/library/cards/simmel1955conflict.md`
- Cooptation: `foundations/asymmetric_cooption_phase_diagram/` (`FINDINGS.md`, `README.md`, `results/summary.json`, `study.py`); `submissions/ilpc2027_cooptation_control/`; `submissions/sase2027_platform_cooptation/`
- Mobius card: `submissions/slacker_thirds/library/cards/watkins2018mobius.md`

## Run Mode

End-to-end through Stages 1-5, plus one revision and one recheck if the audit requires it, without pausing after Stage 3. Stage 1 should not start until the source gap is accepted or the PDF is added, because Roger asked for the entire text.

## Deliverables

1. `/workspace/siemens-nietzsche-kant-review/pipeline/06_FINAL.md`
2. Native Google Doc in Roger's Drive with native headings and native tables, read back to confirm no stray Markdown
3. Open unmerged pull request into `contrib` on `rogerSuperBuilderAlpha/algorithmacy-lab`, files under `submissions/siemens-nietzsche-kant-review/`, excluding `source/`. Verify pushed files byte for byte. Never merge. Never touch `dissertation/`.
4. `/workspace/siemens-nietzsche-kant-review/pipeline/PIPELINE_STATUS.md` recording artifact states

## Embargoes, Coauthor Input, and Open Questions

- No external emails, posts, Substack publication, conference or journal submissions, or repository merges without Roger's explicit authorization.
- No coauthor input was supplied.
- Open questions:
  1. Whether to pause Stage 1 until the OAPEN 296-page PDF, including the index, is in `source/`.
  2. Whether Roger accepts the Bloomsbury HTML text, which covers the online table of contents through the bibliography but not the index, as sufficient for a full review.
  3. Title approval, with subtitle dropped by default.
  4. The AI-use statement placeholder, if the manuscript includes one, remains for Roger.
