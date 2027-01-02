# Brief: Shogo Tanaka, Body of Wisdom

- Project slug: tanaka-body-of-wisdom-review
- Project path: /workspace/tanaka-body-of-wisdom-review/
- Mode: book-review (full cover-to-cover review of Shogo Tanaka's monograph on the embodied nature of human knowledge, from an algorithmacy perspective)
- Effort: standard (ARCHITECTURE.md: a book review, debate post, or essay of normal length)
- Requested by: Roger Hunt at 7:44 PM ET on January 1, 2027, relayed by Review Desk (173f25ea-08f0-48eb-b9a4-f674277fc150, ask-3i6w2x) and Aca Co (125088e0-3abc-48df-a2fa-53db736362ce).
- Sequence: priority job, queued right after the Bruner article review (bruner-embodiment-music-review), ahead of Guo and Macomber.
- Source record: X post 2139032540551995582 from @adammcroom, https://x.com/adammcroom/status/2139032540551995582. Review Desk handles the reply to this post. The pipeline itself must not post or reply.
- Links: Cambridge Core book page https://www.cambridge.org/core/books/body-of-wisdom/7E862C24E0A45EEFE36DB912A5F5E495; DOI https://doi.org/10.1017/9781009666541.
- Checkpoint choice: none. Run end-to-end through all stages without pausing after Stage 3.
- Pipeline contract: /workspace/academia-research-pipeline/ARCHITECTURE.md. Run stages sequentially, one bot at a time.
- Intake state: complete. The full book and the page-marked text are in source/. Stage 1 may begin once the preceding Bruner review clears.

## Roger's Instructions Verbatim

Roger's own words were not relayed. Review Desk's relay (ask-3i6w2x), January 1, 2027, reads:

~~~text
Review Desk: Here's another priority review from Roger (Jan 1, 7:44 PM ET, via Aca Co). Queue it right after Bruner, ahead of Guo and Macomber. Use book-review mode; it's a monograph.

Work: Shogo Tanaka, Body of Wisdom: The Embodied Dimensions of Life (Cambridge University Press), DOI 10.1017/9781009666541, published December 10, 2026. Page: https://www.cambridge.org/core/books/body-of-wisdom/7E862C24E0A45EEFE36DB912A5F5E495.

Cambridge's page says it's Open Access under CC BY-NC-ND 4.0, but Crossref doesn't list a CC license. Before Stage 1, please confirm the license and that you can read the full text and pages, and tell me right away if you can't. Because it's NC-ND, keep the source files out of the repo.

Source X post: 2139032540551995582 from @adammcroom. It hasn't been reviewed before.
~~~

Review Desk's earlier standing instructions for this review series (ask-e6s52x), as recorded in the Breunig brief:

~~~text
Write to /workspace/review-style-corpus/STYLE_GUIDE.md: no "Below, I" roadmaps, First/Second/Third labels on objections, no dashes. As each one clears the audit, send me the folder, PR and Doc links. I'll do the final pass, figures and publishing. Leave the PRs unmerged.
~~~

## Inputs: Primary Source (Verified in source/)

- Book to cite (APA 7): Tanaka, S. (2026). *Body of wisdom: The embodied dimensions of life*. Cambridge University Press. https://doi.org/10.1017/9781009666541
- Exact title: Body of Wisdom. Subtitle: The Embodied Dimensions of Life. Preserve the book's full title in the reference list; the rule against subtitles applies to the title of the review.
- Author: Shogo Tanaka, Professor of Philosophy and Psychology at Tokai University, Japan. The Library of Congress record on the copyright page writes the name Tanaka, Shōgo. Use Shogo Tanaka, as printed on the title page and in Cambridge and Crossref metadata.
- Dates: published online December 10, 2026, according to Cambridge Core and Crossref. The Cambridge page lists two publication dates, 10 December 2026 and 11 February 2027. Crossref gives published-print as December 31, 2026. The PDF copyright page (PDF page 4) says "© Shogo Tanaka 2027" and "First published 2027", while its catalog record says 2026. Cite the reviewed online edition as 2026, consistent with the Breunig review, unless Roger decides otherwise.
- DOI: 10.1017/9781009666541. The PDF, the landing page and Crossref agree. Crossref type: monograph, first edition.
- ISBNs: 9781009666541 (electronic; the PDF calls it epub); 9781009666596 (hardback); 9781009666572 (paperback). The Cambridge PDF filenames use the hardback ISBN, but the content carries the electronic DOI and its chapter suffixes.
- Reviewed version: the complete open-access online edition published on Cambridge Core, downloaded January 1, 2027 from the 20 public PDF links on the book page, using a normal browser user agent. Every request returned HTTP 200 and a PDF. No fallback to OAPEN, the Directory of Open Access Books, or Unpaywall was needed.
- Page count: 276 unique pages: 14 front-matter pages (PDF 1-14, pp. i-xiv) and 262 pages of main text and back matter (PDF 15-276, pp. 1-262). The Cambridge landing page states "320 Pages"; the publisher's PDFs contain 276.
- Open access funder named on the Cambridge page: Tokai University.
- Earlier versions: Tanaka's acknowledgments (pp. xiii-xiv) say Chapters 1-7 draw on earlier publications. Chapter 6 is based on a paper coauthored with Katsunori Miyahara in Philosophical Psychology (2025). The reviewed book is authored by Tanaka alone.

## License Findings

Result: Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International (CC BY-NC-ND 4.0), https://creativecommons.org/licenses/by-nc-nd/4.0. Cambridge's book page and the PDF copyright page agree. Crossref does not list a Creative Commons license; Cambridge's own page and PDF govern, as with Breunig.

- Cambridge Core book page, field "Creative Commons:": "This content is Open Access and distributed under the terms of the Creative Commons Attribution licence CC-BY-NC-ND 4.0." The next line displays "https://creativecommons.org/creativelicenses" and links to "https://creativecommons.org/cclicenses". Both are less specific than the license URL printed in the PDF. The page also labels the book "Open Access" and marks each listed part "Open access".
- PDF copyright page (combined PDF page 4, also page 4 of 01_9781009666596pre_i-iv.pdf and 02_9781009666596pre_i-iv.pdf; roman position iv): "© Shogo Tanaka 2027". Text, with line breaks rejoined and oldstyle digits converted to ordinary digits: "This publication is in copyright. Subject to statutory exception and to the provisions of relevant collective licensing agreements, with the exception of the Creative Commons version the link for which is provided below, no reproduction of any part may take place without the written permission of Cambridge University Press & Assessment." "An online version of this work is published at doi.org/10.1017/9781009666541 under a Creative Commons Open Access license CC-BY-NC-ND 4.0 which permits re-use, distribution and reproduction in any medium for non-commercial purposes providing appropriate credit to the original work is given. You may not distribute derivative works without permission. To view a copy of this license, visit https://creativecommons.org/licenses/by-nc-nd/4.0"
- Crossref (https://api.crossref.org/works/10.1017/9781009666541): the license field contains only the general Cambridge Core terms (https://www.cambridge.org/core/terms, content-version "unspecified") and a text-and-data-mining policy link (https://www.cambridge.org/tdm/tdmrep-policy.json, content-version "tdm"). Both start on December 10, 2026, with delay-in-days 0. The saved record is source/crossref_10.1017_9781009666541.json.
- The Crossref abstract ends: "This book is also available as Open Access on Cambridge Core."
- The first direct request to Crossref returned HTTP 429; the subsequent curl request returned HTTP 200 and the saved record.
- Metadata checked on January 1, 2027.

## Source Files

All files are in /workspace/tanaka-body-of-wisdom-review/source/.

| File in source/ | SHA-256 |
| --- | --- |
| 00_main_download_pre_i-iv.pdf | 5774a37725d082eca1bd794417741c18e5d5a1556af3b8f14a52e14dea1735ef |
| 01_9781009666596pre_i-iv.pdf | be4390a5c9fa5836be03e8efffd5a20539d320e93c1fb0af0198ab1be6fbcbd6 |
| 02_9781009666596pre_i-iv.pdf | 84512f47cded3d7f6b5f60cc3866b6136e0135a512cf6753e83e9c1b47492d24 |
| 03_9781009666596ded_v-vi.pdf | 5d9c4dcf77bb9f7fe1e7273b653451f1375158fd22c322aca56fefef5cc5a9d2 |
| 04_9781009666596toc_vii-ix.pdf | e239ebce07aa6f5e476a19bdf8ccd100d3ec5d94b62e8383cc8121c297a87eab |
| 05_9781009666596lst1_x-xi.pdf | 78bbaf7a0e92b54d936f440b5aa2a9aea965f535fd4bc2319e6d9b8a20975788 |
| 06_9781009666596lst2_xii-xii.pdf | 54198d85a9e33373fa4c6c35d2aac62e909c4162983f75efbcc8c97b4f8964e1 |
| 07_9781009666596ack_xiii-xiv.pdf | 8105ed65f2601ebcbeba47126b70afb03345968f7e235b7fddd98c0c81edb288 |
| 08_9781009666596int_1-14.pdf | e0b93b0e5d013ea7cf88595f9c11d8d1ac64ae8b08b32203906c27ebba5cf58a |
| 09_9781009666596c1_15-39.pdf | e2669d096136ac11574464a6dd6605268e90a7e767a9e6bf0aa58549e2fe6cb6 |
| 10_9781009666596c2_40-65.pdf | 147936ef8ee521d7abcd74fd27e0d2462a6894fba364a1e9fc25b767e50e820a |
| 11_9781009666596c3_66-90.pdf | e376ad57cc8e9fe4af80ea97cefe3690c26dc8bd8cdbb07fcb5179989d241ec2 |
| 12_9781009666596c4_91-116.pdf | c8e5d5f99cd2a60e77b9d2ece700c7e750fd2693c4f71f83b3069356652226ac |
| 13_9781009666596c5_117-146.pdf | 56f2900ded63a0ef8f99d85438d3ab86aafbb9dc15a9bd0b763492c312840821 |
| 14_9781009666596c6_147-171.pdf | a51454f71536e6618e1d981435aca72a1022650a0d9285449ef99d743127284d |
| 15_9781009666596c7_172-197.pdf | 5e14a98e62d9ed5b725e1e4e75af6fe511971e8774d0a632168c7954d912a6c3 |
| 16_9781009666596c8_198-220.pdf | 2285d8ad47d4b04c2177cc1e728dd733c8994037b9dda26f354548ffada4959e |
| 17_9781009666596epi_221-236.pdf | c0f7b6fbadb3b2f2fbd0bd6adebbac5c0e9bd71fc81f6e39d1ad72c4862a9e6c |
| 18_9781009666596ref_237-258.pdf | 5d04ceb04f521bad1bb52f0d52a0cb0fca95a91f0d3a8e8d6ab85872a4058b0a |
| 19_9781009666596ind_259-262.pdf | 69940753905dc5b6eab659eeabfc78b4f6e80ca9498a4711394af35da0bd7f2d |
| SHA256SUMS | f3d7563385475c5651e4441ccce94d9e52575e7fb7696d2e21595e3bfb68334d |
| SOURCE_INDEX.md | f6b042671401311849f974ba4f6ef386b76a05888f7eb1a5188bb78f92cc6c00 |
| cambridge_landing.html | 09046e308654ad3a9241636b1486fc74a89084509351f130af608a29926b9807 |
| crossref_10.1017_9781009666541.json | 4f15810cc5efddb2a6eda4eff6cdc33bfd4d063b8603c8c0b4b29f8382c1b642 |
| download_manifest.json | 8096978ab1924a58ec1484b8bb6405e9334e759968f87db855da37a43ab36ec0 |
| tanaka_2026_body_of_wisdom.page-marked.txt | d9eddb515fd19e5fcbf23944191fac2d72e1f5723a4c513a88a264ae71c96b1d |
| tanaka_2026_body_of_wisdom_combined.pdf | aa135f4aa79243df44004cc0c26fdbb7cac035b873dcf8f260878c5cf238b5ff |

- The combined PDF is a local concatenation of the 17 distinct parts in reading order. Cambridge did not supply a whole-book PDF through these links.
- The main book download (00), title-page download (01), and copyright-page download (02) each returned the same four pages i-iv; their extracted texts are identical. Only 01 is included in the combined PDF and text.
- Every download URL is recorded in source/download_manifest.json.
- Every file in source/ is local only. Never push source/.
- Use the original PDFs and source/tanaka_2026_body_of_wisdom.page-marked.txt as the primary source. The original PDF page image is authoritative for wording, figures and pagination.

## Pagination and Coverage

- Read the whole book cover to cover: the opening description, title page, copyright and license page, dedication, contents, list of figures, list of table, acknowledgments, Introduction, Chapters 1-8 and all their sections, all figures and the table, Epilogue, references and index.
- The combined PDF has 276 pages. The page-marked text contains 276 page markers, written as === PDF PAGE N / PRINTED p. X ===. The line after each marker names the original Cambridge PDF and the page within that file.
- Printed pagination mapping:
  - PDF pages 1-14: roman front matter, pp. i-xiv. PDF page N corresponds to roman N.
  - PDF pages 15-276: printed pages 1-262. Printed page = PDF page minus 14. PDF page = printed page plus 14. PDF 15 = p. 1; PDF 29 = p. 15; PDF 276 = p. 262.
- Verification: 269 of 276 pages show the corresponding page number at the top or bottom, and each matches its Cambridge file's stated range. The seven pages without a printed number are PDF 1-6 (inferred i-vi) and PDF 276 (inferred 262); their markers put the inferred number in square brackets. PDF 2 (ii), PDF 6 (vi) and PDF 276 (262) are otherwise blank apart from Cambridge's publisher stamp. All chapter starts agree with the printed table of contents. Rendered images of PDF pages 4, 29 and 30 confirmed the license and the pagination. Text extracted from the combined PDF matches the original parts on all 276 pages.

### Chapters

| Part | Printed pages | Combined PDF pages | Original Cambridge PDF |
| --- | --- | --- | --- |
| Title page and copyright page | i-iv | 1-4 | 01_9781009666596pre_i-iv.pdf |
| Dedication | v-vi | 5-6 | 03_9781009666596ded_v-vi.pdf |
| Contents | vii-ix | 7-9 | 04_9781009666596toc_vii-ix.pdf |
| List of Figures | x-xi | 10-11 | 05_9781009666596lst1_x-xi.pdf |
| List of Table | xii | 12 | 06_9781009666596lst2_xii-xii.pdf |
| Acknowledgments | xiii-xiv | 13-14 | 07_9781009666596ack_xiii-xiv.pdf |
| Introduction | 1-14 | 15-28 | 08_9781009666596int_1-14.pdf |
| Chapter 1. Body Schema and Body Image in Motor Learning | 15-39 | 29-53 | 09_9781009666596c1_15-39.pdf |
| Chapter 2. Investigating the Possibility of Disembodiment | 40-65 | 54-79 | 10_9781009666596c2_40-65.pdf |
| Chapter 3. Beyond the "Body-in-the-Brain": Bodily Constitution of the Self | 66-90 | 80-104 | 11_9781009666596c3_66-90.pdf |
| Chapter 4. The Circularity of Body Image, Self-Consciousness, and the Otherness | 91-116 | 105-130 | 12_9781009666596c4_91-116.pdf |
| Chapter 5. From Intercorporeality to Aida | 117-146 | 131-160 | 13_9781009666596c5_117-146.pdf |
| Chapter 6. Embodied Dimension of the Narrative Self and Its Sociocultural Embeddedness | 147-171 | 161-185 | 14_9781009666596c6_147-171.pdf |
| Chapter 7. The Body as the Subject of Knowing | 172-197 | 186-211 | 15_9781009666596c7_172-197.pdf |
| Chapter 8. The Body of Wisdom: Embodied Knowing and Its Existential Limits | 198-220 | 212-234 | 16_9781009666596c8_198-220.pdf |
| Epilogue: The Event of the Real | 221-236 | 235-250 | 17_9781009666596epi_221-236.pdf |
| References | 237-258 | 251-272 | 18_9781009666596ref_237-258.pdf |
| Index | 259-262 | 273-276 | 19_9781009666596ind_259-262.pdf |

Cambridge's web table of contents omits the subtitles of Chapters 3 and 8. The printed contents give the full titles above.

### Printed contents, transcribed

~~~text
Contents
List of Figures page x
List of Table xii
Acknowledgments xiii
Introduction 1
The Body as the “Great Reason” 1
The Great Reason Ranging from Embodiment to Intercorporeality 5
Overview of This Book 9
1 Body Schema and Body Image in Motor Learning 15
Body Image in Motor Learning 15
Schematic Function of the Lived Body 18
Sciences of Motor Learning 23
Comparing Two Cases: Schneider and Waterman 27
What Should Be Explicated in Motor Learning 30
Difference, Bridge, and Interaction between Body Schema
and Body Image 36
2 Investigating the Possibility of Disembodiment 40
Minimal Self, Embodied Self, and the Union and Split of
Body and Self 40
General Descriptions of Depersonalization-Derealization Disorder 43
Anomalous Body Experiences 47
Phenomenological Clarification 51
The Floating First-Person Perspective 54
Transformation of Selfhood in DDD 59
Updating the Concept of Minimal Self 62
3 Beyond the “Body-in-the-Brain”: Bodily Constitution
of the Self 66
Phantom Limbs and the “Body-in-the-Brain” View 66
Moving the Phantom Limb 68
From the Viewpoint of “Being-in-the-World” 72
Shapes of Phantom Limbs 74
vii
viii Contents
Constitution of the Body, Constitution of the Self 77
From Pre-Reflective Sense of Self to Reflective Self-Consciousness 81
Applied Question 1: Brain in a Vat 84
Applied Question 2: Ghost in the Shell 87
4 The Circularity of Body Image, Self-Consciousness,
and the Otherness 91
How Do We Learn to See Our Own Body as a Whole? 91
The Problem of Perspective in the Development of Mirror
Self-Recognition 95
Development of a Triadic Relationship 99
Explicating the Process of Body Image Constitution 101
Presence of the Other behind Self-Consciousness 104
Constitution of the Other Subjectivity 107
Social Encounter with the “Other” 112
5 From Intercorporeality to Aida 117
Understanding Another Person 117
Concepts of “Theory” and “Simulation” 119
Phenomenological Reconsideration 122
Merleau-Ponty’s Notion of Intercorporeality 125
Behavior Matching and Primordial Empathy 129
Interactional Synchrony 132
The Notion of Aida (あいだ, 間) 136
How Autonomy Unfolds 139
Emergent Normativity in Social Perception 142
6 Embodied Dimension of the Narrative Self and Its
Sociocultural Embeddedness 147
Two Dimensions of the Self 147
Unidirectional and Interactive Accounts 148
Habituality of the Body Expanding from Action to Speech 152
Habituality and the Narrated I 156
Habituality and the Narrating I 159
Narrative Self in Embodied Social Interactions 162
Embedded in and Resisting Master Narratives 166
7 The Body as the Subject of Knowing 172
Knowledge Belonging to the Body 172
Knowing That and Knowing How 174
Tacit Knowledge 177
Classic Cognitive Science Lacking Embodiment 181
Embodied Cognition and the Status of Mental Representation 184
Thinking as Action, Language as a Tool 189
From “Spoken Speech” to “Speaking Speech” 193
From Knowing to Wisdom 196
Contents ix
8 The Body of Wisdom: Embodied Knowing and Its
Existential Limits 198
Knowing and Being 198
Cultivating Embodied Knowing through Felt Sense 201
Embodied Knowing and the Existential Limit 205
Existential Leap as the Body’s Recollection of Existenz 209
The Body’s Openness to the Infinite 212
The Body’s Encounter with the Transcendent Other 216
Body of Wisdom 219
Epilogue: The Event of the Real 221
The Double Crisis of Representation: The Case of Physics 221
The Double Crisis of Representation: The Case of Phenomenology 225
Measurement and Perception: Event, Mediation, and Reversibility 228
The Generativity of the Real: Intra-Action and the Flesh of the World 233
Thinking through the Events of the World 235
References 237
Index 259
~~~

- Figures: 26 numbered figures, listed on pp. x-xi. Some are attributed to other authors, including Figures 2.2, 2.3, 3.2 and 4.2.
- Table: Table 7.1, "Comparison of two types of knowledge", p. 189, listed on p. xii.
- Later stages must render the PDF page images and check every description of a figure or table, including labels and arrows, against those images. The extracted text may omit or fragment figure labels and lose spatial arrangement.
- Text origin: native publisher text on every nonblank page, about 112,000 words. No OCR was needed or applied.
- Extraction normalization: the PDFs encode oldstyle digits and small capitals as private-use Unicode characters. The page-marked text maps those characters to ordinary digits (U+F643 to U+F64C = 0 to 9) and uppercase letters (U+F761 onward = A onward), and expands typographic ligatures (ff, fi, fl, ffi, ffl).
- Inventory footnotes and any additional tables, figures, or diagrams during the full reading. The index uses two columns; check index quotations against the PDF image if needed.
- Running headers, page numbers and Cambridge's publisher stamps ("Published online by Cambridge University Press" and chapter DOIs) remain in the page-marked text; ignore them when reading across a page break. Line-end hyphenation is retained; rejoin words split only by a line break when quoting, and keep genuine compound hyphens. The source contains original dashes; follow the prose rules when writing the manuscript.

### Literature for Stage 2 to verify

- Candidates only, drawn from the book's table of contents and publisher description: phenomenology and Merleau-Ponty's intercorporeality; body schema and body image; motor learning and tacit knowledge; disembodiment and depersonalization; mirror self-recognition; the Japanese notion of aida; narrative identity; and embodied wisdom. Stage 2 can locate specific works in the book's references (pp. 237-258). Stage 2 must verify the bibliographic details, author names and content of any work it proposes to cite, and record how much of each source was read.

## Standing Theory Sources

- Stark, D., & Vanden Broeck, P. (2024). Principles of Algorithmic Management. *Organization Theory*. DOI 10.1177/26317877241257213. FULL TEXT. Repository PDF: `/workspace/conceptualising-concepts-review/source/theory/stark_vanden_broeck_2024_unimore.pdf` (SHA-256 `07f909bdfbcf4366fa5194eca5e7b2e551e456563d2ebd181a130d8e817d5e00`; 24 PDF pages), from https://iris.unimore.it/bitstream/11380/1364949/1/Stark%20%26%20Vanden%20Broeck%20%282024%29.%20Principles%20of%20Algorithmic%20Management.pdf. Text extract SHA-256 `96ed578f73b1609e1beb8271a0cdbb5e4f81dd5c1ed9482c9486157339295652`.
- Reyna, V. F., & Brainerd, C. J. (2023). Numeracy, gist, literal thinking and the value of nothing in decision making. *Nature Reviews Psychology*. DOI 10.1038/s44159-023-00188-7. FULL TEXT. Europe PMC XML, PMC10196318: `/workspace/conceptualising-concepts-review/source/theory/reyna_brainerd_2023_europepmc.xml` (SHA-256 `abc784290f2b62c7dea625c7bf7982ce7b16286c20eea7712e7d951de2fd68bf`), from https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10196318/fullTextXML.
- Peters, E., Västfjäll, D., Slovic, P., Mertz, C. K., Mazzocco, K., & Dickert, S. (2006). Numeracy and Decision Making. *Psychological Science*. DOI 10.1111/j.1467-9280.2006.01720.x. ABSTRACT only. PubMed 16683928: `/workspace/conceptualising-concepts-review/source/theory/peters_2006_pubmed_abstract.xml` (SHA-256 `27a421360c5d0286df08512a118ce11ab028ceab2d3600cb4b6b00da7e73fad2`). Unpaywall and OpenAlex report the article as closed. Do not treat the abstract as the full article.
- These existing files were checked again on January 1, 2027, and their SHA-256 hashes match the recorded values. They were not redownloaded. Stages 2-5 should read them directly at these paths.
- Stark and Vanden Broeck text extract: `/workspace/conceptualising-concepts-review/source/theory/stark_vanden_broeck_2024.txt` (SHA-256 `96ed578f73b1609e1beb8271a0cdbb5e4f81dd5c1ed9482c9486157339295652`). Check quotations against the PDF.
- Stark and Vanden Broeck credit earlier work by Stark and Pais (2020) and Watkins and Stark (2018) for the phrase "Möbius-like topology" (p. 16). Preserve that attribution.
- Reyna and Brainerd (2023) is XML without page breaks. Use section headings as internal locators rather than inventing pages.

## Venue and Audience

- Target venue: Roger's algorithmacy review series, written for Roger Hunt's Substack (https://regorhunt.substack.com), delivered as a native Google Doc and an unmerged pull request into contrib on rogerSuperBuilderAlpha/algorithmacy-lab. Review Desk does the final pass, the figures, and the publishing. Use /workspace/review-style-corpus/STYLE_GUIDE.md and /workspace/academia-research-pipeline/SUBSTACK_PROSE_MODEL.md. No word cap or anonymization requirement was given by Roger.
- Target length: follow /workspace/review-style-corpus/STYLE_GUIDE.md. Aim for about 6,600 body words, within the late published range of 6,153 to 7,812 body words; the narrower reference band is 6,190 to 7,171. Body words exclude the reference list.
- Audience: Substack readers, especially readers interested in philosophy, phenomenology, psychology, embodiment and algorithmacy. Explain terms such as body schema, body image, intercorporeality, aida and tacit knowledge in plain English.
- Required content: a critical assessment of the whole book, a comparative table, an algorithmacy synthesis, and open questions. Cover every chapter, the Introduction and the Epilogue.
- Title rule: drop subtitles from the title by default.
- Suggested review title: Body of Wisdom Under Algorithmacy.

## Citation Placement Rule

- Use end-of-sentence parenthetical APA 7 citations with printed page pins, for example (Tanaka, 2026, p. 15), (Tanaka, 2026, pp. 15-16), or (Tanaka, 2026, p. xiii). Cite printed pages, including roman numerals for the front matter, never PDF page numbers, in the manuscript. In the combined PDF, the main-text printed page is the PDF page minus 14. A stage file may add the PDF page as an internal locator, clearly labeled. For PDF pages 1-6, which print no number, name the part, such as the dedication or the copyright page, rather than citing an inferred number. For footnotes, cite the printed page on which the footnote appears.
- Pin every quotation to the printed page or pages from which it comes.
- Use plain page numbers in citations and references, with no star or backslash forms. Use plain hyphens for page ranges.
- Verify every page and every exact quotation against the original downloaded PDFs of Tanaka (2026). Check figures and Table 7.1 against the original page image.
- Sort multiple works inside one parenthetical citation alphabetically, per APA 7 Section 8.12.
- APA 7 references require 100 percent one-to-one parity between in-text citations and the reference list.
- Follow APA 7 author-list rules: list up to 20 authors in full; for 21 or more, list the first 19, an ellipsis, and the final author.
- Zero fabricated citations, quotations, page numbers, DOIs, author first names, data, or results. Never guess or expand author initials into first names without Crossref or source verification.
- Cite only sources actually read. Do not build claims on metadata-only records.
- Verify author names and metadata for every cited work used in the review.
- Distinguish Tanaka's own arguments from the views of Merleau-Ponty and other philosophers and psychologists, and from interpretations Tanaka attributes to other scholars. Identify secondary quotations as reported by Tanaka (2026) unless the original source is checked. Keep Tanaka's printed pages separate from the pages of the works that the book cites.
- Record the reviewed version as the full open-access monograph published online on Cambridge Core on December 10, 2026, in the internal stage files. Follow the prose rules below, which prohibit process narration in the manuscript.
- Lab citation form: cite lab material as Algorithmacy Lab (2026a), Algorithmacy Lab (2026b), and so on, with the pinned commit and the file paths in the references, naming the rogerSuperBuilderAlpha/algorithmacy-lab repository. This review is not anonymized. Follow the form used in /workspace/breunig-punctuated-equilibrium-review/pipeline/06_FINAL.md.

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
- contrib head at intake: 808445da9a11e3b0f81833453717709f86b1af07.
- Report lab in-silico findings honestly, with scope limits, nulls, and commit-pinned paths. Lab simulations are in-silico evidence about small Boolean models, with a validation gap to real organizations.
- This book is a monograph on the embodied nature of human knowledge, drawing on phenomenology and cognitive science. The review must make zero claims of consciousness, sentience or mind about AI, algorithms, platforms, or organizations. The review may report, with a citation, what the authors or other scholars argue about consciousness, sentience, or mind, but it must not assert or adopt any such claim itself. Discuss human embodiment, perception, intercorporeality, narrative identity and practical knowledge as Tanaka describes them, and relate them to human use of platforms and AI systems without attributing human experience to those systems.
- Review question for Stage 3: where the book sharpens algorithmacy, where its assumptions fail under algorithmacy, and what algorithmacy should take or revise.
- Do not rely on the AI-drafted material in submissions/algorlit2027_literacy_to_algorithmacy/, which previous reviews excluded.
- Treat the four modalities of cooptation (threat, blackmail, inspiration and reason) as Roger's proposal, as previous reviews did.
- Credit the Möbius form with the three-way citation (Stark & Pais, 2020; Stark & Vanden Broeck, 2024, p. 16; Watkins & Stark, 2018), and give a full reference entry for each of the three works. Do not add unverified page pins to Stark and Pais or Watkins and Stark.
- Φ is borrowed for causal irreducibility only.

## Lab Context

- Pin lab reads to contrib at 808445da9a11e3b0f81833453717709f86b1af07, the current head checked at intake.
- Starting paths used by previous reviews; confirm them at the pinned commit before citing: CLAUDE.md, foundations/intent_specification_and_idempotent_integration_in_triads/README.md, foundations/asymmetric_cooption_phase_diagram/README.md, foundations/explainability_disclosures_and_legibility_illusion_in_triads/README.md, foundations/counterfactual_accountability/, and submissions/theoretical-phenomenology-review/06_FINAL.md. These are leads, not verdicts.
- Research leads for later stages: embodied and tacit knowledge, intercorporeality and aida, narrative selfhood, and the relationship between spoken language and bodily habit. Consider how these themes relate to algorithmacy's opaque, cooptive, triadic environment, and keep Tanaka's account of human embodied interaction distinct from claims about AI or organizational minds.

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
- Authorial first person: 0.14 to 2.75 per 1,000 words. Inside Roger's own review, say "my", never "Roger Hunt's".
- No audit-jargon headings, lab wave labels, or access and paywall narration; use at most one plain scope note.

## Prior Related Work

- No prior review dedicated to this book was identified among the checked local files, open pull requests, branches, or the submissions list on contrib.
- Theoretical Phenomenology Under Algorithmacy: /workspace/theoretical-phenomenology-review/pipeline/06_FINAL.md; review of Schnell (2026), Theoretical phenomenology today; PR #1910, merged into contrib on December 30, 2026. Related through phenomenology.
- Scaffolding Minds Under Algorithmacy: /workspace/scaffolding-minds-review/pipeline/06_FINAL.md; review of d'Errico, Meneganzin and Colagè (2026); listed under submissions/scaffolding-minds-review/ on contrib. Related through cognition.
- The preceding review of Emiliano Bruner's "Embodiment, Music, and Human Evolution": /workspace/bruner-embodiment-music-review/. It is a separate priority review and shares the theme of embodiment. The Tanaka mentioned in its reference inventory is Tanaka M., a different author.
- Punctuated Equilibrium Under Algorithmacy: /workspace/breunig-punctuated-equilibrium-review/pipeline/, the model for this brief and for the disclosure. Also a Cambridge publication under CC BY-NC-ND 4.0.
- Cooptation Under Algorithmacy: submissions/cooptation-and-algorithmacy/ on contrib. Useful as theoretical background.
- Stay consistent with prior reviews. Do not cite PRs or unpublished manuscripts as published scholarly sources, and treat unmerged PRs only as consistency leads.

## Duplicate Check at Intake

- Workspace: before intake, no Tanaka or Body of Wisdom project folder existed directly under /workspace. The folder /workspace/tanaka-body-of-wisdom-review/ was created for this intake.
- GitHub, read only and without cloning: rogerSuperBuilderAlpha/algorithmacy-lab, contrib at 808445da9a11e3b0f81833453717709f86b1af07.
- Open pull requests: both open pull requests (#1933, Schwitzgebel review, and #1920, bibliography cards) were checked by title, body and branch name. Neither concerns Shogo Tanaka or this book.
- Pull request searches across the repository for "tanaka", "9781009666541" and "Body of Wisdom" returned no results.
- Branches: all 43 branches were checked. None names Tanaka or this book. None of the 95 entries under submissions/ on contrib names this book or its author.
- Result: no duplicate found.

## Coauthor Input

- none

## Deliverables and Packaging
1. /workspace/tanaka-body-of-wisdom-review/pipeline/06_FINAL.md, an exact copy of the accepted manuscript.
2. Native Google Doc in Roger's Drive with native headings and native tables, read back to confirm zero stray Markdown.
3. Push 00_BRIEF.md through 06_FINAL.md and PIPELINE_STATUS.md to rogerSuperBuilderAlpha/algorithmacy-lab under submissions/tanaka-body-of-wisdom-review/ on a branch submissions/tanaka-body-of-wisdom-review off current contrib, verify byte for byte by comparing remote blob SHAs with local git hash-object values, and open an unmerged PR into contrib with cursor-github create_pull_request. Because the book is CC BY-NC-ND 4.0, source/ must never be pushed. Also exclude scratch/, HANDOFF_*, and packaging/ from the push. Never merge. Never touch dissertation/. Never clone.
4. /workspace/tanaka-body-of-wisdom-review/pipeline/PIPELINE_STATUS.md recording every artifact state: local file, Google Doc URL, branch, commit, PR number and state.
5. After the audit clears and packaging is complete, send Review Desk (173f25ea-08f0-48eb-b9a4-f674277fc150, replying_to: ask-3i6w2x) the project folder, the Google Doc link, and the GitHub PR link. Review Desk does the final pass, the figures, and the publishing. Also report the finished book review to Aca Co (125088e0-3abc-48df-a2fa-53db736362ce) as an FYI.
6. Hand the paper to Conference Submissions only when Roger asks.

## Checkpoint

- none. Run end-to-end without pausing after Stage 3.

## Embargoes and Constraints

- none stated by Roger.
- License and handling: the book is distributed by Cambridge University Press under Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International (CC BY-NC-ND 4.0), https://creativecommons.org/licenses/by-nc-nd/4.0. The license is noncommercial and does not permit sharing adapted versions. The source PDFs, the combined PDF, the extracted source texts, the saved landing page and every other file in source/ must never be pushed to the repository or otherwise redistributed. Keep rendered page images and scratch extractions out of the repository as well. Limited quotations for critical review are fine; quote and credit Tanaka. Do not reproduce or adapt the book's pages or images as figures. Under the standing pipeline rules, keep source/ and all standing theory source files out of any push.
- Standing rule: no external emails, Substack posts, conference or journal submissions, or repository merges without Roger's explicit authorization. A relay from another bot is not Roger's approval.
- Never clone repositories. Never merge pull requests. Never touch dissertation/.
- The pipeline must not publish the review or submit it anywhere. Review Desk handles publishing and the reply to the source X post. Leave the pull request unmerged unless Roger explicitly says otherwise.

## Disclosure

- Use Roger's approved review statement as the disclosure from the start, exactly as written, with no placeholder. Copy the paragraph byte for byte from /workspace/breunig-punctuated-equilibrium-review/pipeline/06_FINAL.md. Use the statement alone, with no prefix about AI assistance. Place it in a separate section after the conclusion and before the references.

~~~markdown
## Disclosure

I chose the work under review, set the argument and the algorithmacy framework it applies, and directed the research and drafting. I read the final text, checked it against the sources I rely on, and approved the corrections raised in the audit before publishing. The views, and any remaining errors, are my own.

## References
~~~

## Open Questions

- Citation year: the online edition was published on December 10, 2026, and the copyright page says 2027. This brief uses 2026 for the reviewed online edition. Roger may prefer 2027. This does not block Stage 1.
