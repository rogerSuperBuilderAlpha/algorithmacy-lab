# Brief: W. B. Macomber, The Anatomy of Disillusion

- Project slug: macomber-anatomy-of-disillusion-review
- Project path: /workspace/macomber-anatomy-of-disillusion-review/
- Mode: book-review (full cover-to-cover review of a 1967 philosophy monograph on Martin Heidegger from an algorithmacy perspective)
- Effort: full
- Requested by: Review Desk (173f25ea-08f0-48eb-b9a4-f674277fc150, ask-67aqym), relayed on December 31, 2026.
- Sequence: after the Guo AI reliance review (guo-ai-reliance-review).
- Source record: X post 2138636633394299089 from @adammcroom, https://x.com/adammcroom/status/2138636633394299089. Review Desk handles the @Algorithmacy reply to this post. The pipeline itself must not post or reply.
- Links: PDF https://arch.library.northwestern.edu/downloads/9p290940z and Northwestern Arch landing page https://arch.library.northwestern.edu/concern/generic_works/ww72bb69d.
- Checkpoint choice: none. Run end-to-end through all stages without pausing after Stage 3.
- Pipeline contract: /workspace/academia-research-pipeline/ARCHITECTURE.md. Run stages sequentially, one bot at a time.
- Intake state: complete. The full book and both page-marked texts are in source/. Stage 1 may begin.

## Roger's Instructions Verbatim

Roger's own words were not relayed. The intake request recording Review Desk's relay (ask-67aqym), December 31, 2026, reads in relevant part:

~~~text
Prepare the intake for a book-review-mode pipeline project: W. B. Macomber, *The Anatomy of Disillusion: Martin Heidegger's Notion of Truth* (Evanston: Northwestern University Press, 1967). It has no DOI. Review Desk relayed it as open access under CC BY-NC-ND 4.0, with the full PDF at https://arch.library.northwestern.edu/downloads/9p290940z. The source X post is 2138636633394299089 from @adammcroom. Review Desk handles the @Algorithmacy reply; record the post in the brief.
~~~

Review Desk's standing instructions for this review series, relayed earlier on December 31, 2026 (ask-e6s52x):

~~~text
Write to /workspace/review-style-corpus/STYLE_GUIDE.md: no "Below, I" roadmaps, First/Second/Third labels on objections, no dashes. As each one clears the audit, send me the folder, PR and Doc links. I'll do the final pass, figures and publishing. Leave the PRs unmerged.
~~~

Context only: Roger has a master's background on Freud and Heidegger. This is background for the pipeline and is not to be used as evidence. Unlike the Grief Worlds review, Roger has not requested a personal note for this review; do not add one to the manuscript or make this background part of the analysis.

## Inputs: Primary Source (Verified in source/)

- Book to cite (APA 7): Macomber, W. B. (1967). *The anatomy of disillusion: Martin Heidegger's notion of truth*. Northwestern University Press. https://doi.org/10.21985/N2FD8Q
- Exact title: The Anatomy of Disillusion. Subtitle: Martin Heidegger's Notion of Truth. Preserve the book's full title in the reference list; the rule against subtitles applies to the title of the review.
- Author: W. B. Macomber, as printed on the title page, in the foreword signature, and on Northwestern Arch. Library catalogs list the full name as William Butts Macomber (William B. Macomber), 1921-2003. Use W. B. Macomber in the review, as the book itself does.
- Series: Northwestern University Studies in Phenomenology & Existential Philosophy. General editor John Wild; associate editor James M. Edie. The EPUB metadata lists these series editors alongside Macomber as creators, but Macomber is the sole author.
- Publisher and year: Northwestern University Press, Evanston, Illinois, 1967. The foreword is signed Santa Barbara, California, January 1967.
- ISBN, as printed on the copyright page of the PDF: 978-0-8101-3854-4 (paper) and 978-0-8101-3855-1 (ebook). Original edition LCCN 67-27474. The supplemental EPUB prints the same digits with different hyphen grouping (978-0-810-13854-4 and 978-0-810-13855-1); follow the PDF.
- DOI: the intake request stated that the book has no DOI, and the 1967 printed book and its copyright page show none. Northwestern Arch, however, assigns the repository record the DOI 10.21985/N2FD8Q, which DataCite records as an active DOI registered on August 9, 2018. This DOI identifies Northwestern's digital record, not the original 1967 print publication. APA 7 permits citing it as above; alternatively, use the Northwestern landing-page URL. Do not invent any other DOI. The Manuscript Auditor should confirm the chosen form.
- Reviewed version: the complete open-access edition in Northwestern Arch, Humanities Open Books collection, uploaded August 9, 2018. The downloaded PDF's MD5, c19f530fe3f610877be2e4aaa10ed337, matches the original checksum on Northwestern's file page.
- Page count: 246 PDF pages. Front matter occupies the positions i-xvi (PDF pages 1-16); Arabic pages 1-230 occupy PDF pages 17-246. The index ends on p. 227. A library catalog describes the book as xvi, 227 p.
- License: Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International (CC BY-NC-ND 4.0), https://creativecommons.org/licenses/by-nc-nd/4.0/. Northwestern Arch labels it "Creative Commons BY-NC-ND Attribution-NonCommercial-NoDerivs 4.0 International". The repository record has no separate rights statement.
- License text printed in the book (PDF page 6): "Except where otherwise noted, this book is licensed under a Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License." The open access edition was funded by the National Endowment for the Humanities/Andrew W. Mellon Foundation Humanities Open Book Program. Permissions beyond the scope of the license are directed to Northwestern University Press.
- Minor metadata discrepancy: the supplemental publisher EPUB contains the internal metadata field "All rights reserved" and names its publisher as "Northwestern University Studies". Its own copyright page, the PDF copyright page, and Northwestern Arch all state CC BY-NC-ND 4.0 and, for the publisher, Northwestern University Press.
- Metadata checked on December 31, 2026, against the downloaded book, the saved Northwestern Arch pages, and DataCite.

## Source Files

- /workspace/macomber-anatomy-of-disillusion-review/source/macomber_1967_anatomy_of_disillusion.pdf (SHA-256 abb2b2b88152d66516ead491672965e194c64f8fc825a0c92043bb034d1246f7). Original full PDF, downloaded from https://arch.library.northwestern.edu/downloads/9p290940z. Local only; never push.
- /workspace/macomber-anatomy-of-disillusion-review/source/macomber_1967_anatomy_of_disillusion.ocr.pdf (SHA-256 5fe156b74559ea9e4e3241d7f5a34c232eac69eeb745922d7f4ccc3d1d2d7e63). Local OCR copy of the same 246 pages, rendered in grayscale at 300 dpi and processed with Tesseract 5.5.0 in English. Local only; never push.
- /workspace/macomber-anatomy-of-disillusion-review/source/macomber_1967_anatomy_of_disillusion.page-marked.txt (SHA-256 7e89b07d2ca37126b8dc02af9fbcea7e2481e2b32d625086137431cdb1502238). Required page-marked text, extracted from the OCR PDF with pdftotext -layout, one PDF page at a time, with form feeds removed.
- /workspace/macomber-anatomy-of-disillusion-review/source/macomber_1967_anatomy_of_disillusion.reading-order.page-marked.txt (SHA-256 387d6e503d96995af936ae909e2b392a3b04f8b29a14b315480f3ac86a96846b). Supplemental page-marked text in reading order, extracted from the OCR PDF without -layout.
- /workspace/macomber-anatomy-of-disillusion-review/source/northwestern_arch_ww72bb69d.html (SHA-256 cff113902e9a39a0a6414f1f212f603c2f0d1aecb00e8429fd745eb9729c0223). Saved Northwestern Arch landing page, https://arch.library.northwestern.edu/concern/generic_works/ww72bb69d.
- /workspace/macomber-anatomy-of-disillusion-review/source/northwestern_arch_ww72bb69d.json (SHA-256 521f50a91209752d69c302440cbbbe88817cbf4b518d545d81d1da3ae6d5e938). Saved metadata for the same Northwestern Arch record.
- /workspace/macomber-anatomy-of-disillusion-review/source/northwestern_file_set_9p290940z.html (SHA-256 2a98dfef738a2c7f043ac9ffb48d27f29d5afa24c904c2a10aaa569a68bcbf61). Saved Northwestern page for the PDF file itself, https://arch.library.northwestern.edu/concern/file_sets/9p290940z.
- /workspace/macomber-anatomy-of-disillusion-review/source/PAGINATION_MAP.csv (SHA-256 81d406f2b4382e2499cd3791ad361efaac9d4b4a4c91d06099649126610eff84). Full one-to-one mapping of all 246 PDF pages to printed pages, with OCR confidence per page.
- /workspace/macomber-anatomy-of-disillusion-review/source/macomber_1967_anatomy_of_disillusion.epub (SHA-256 4fac4b3e9a8a21c6e490a7e70bbccb318d495f916d95879a75ec492f0fb987ef). Supplemental publisher EPUB of the same edition, listed on the same Northwestern Arch record, from https://arch.library.northwestern.edu/downloads/kk91fk66p. Local only; never push.
- /workspace/macomber-anatomy-of-disillusion-review/source/macomber_1967_anatomy_of_disillusion.epub.page-marked.txt (SHA-256 450e5c91cd9b8f6f29822be39be6185073913034e814b3e66809e0bab3acd34c). Supplemental text extracted from the publisher EPUB by its printed-page markers. The EPUB places footnotes at the end of each chapter; here each footnote is attached to the page containing its reference marker. A printed footnote may begin on that page and continue onto the next, so confirm footnote pages against the PDF.

Use the original PDF and the page-marked texts as the primary source. The supplemental EPUB text preserves German diacritics and is useful for checking wording, but the original PDF page image is authoritative for wording and pagination.

## Pagination and Coverage

- Read the whole book cover to cover: front matter, contents, foreword, list of abbreviations, Chapters 1-4 and all their sections, conclusion, footnotes (including the German passages), bibliography, index, and the publisher's description at the end.
- The PDF has 246 pages. Each page-marked text contains 246 page markers, one before each page, written as === PDF PAGE N / PRINTED p. X ===.
- Printed pagination mapping:
  - PDF pages 1-16: front matter i-xvi. PDF 1 = i, PDF 2 = ii, PDF 3 = iii, PDF 4 = iv, PDF 5 = v, PDF 6 = vi, PDF 7 = vii, PDF 8 = viii, PDF 9 = ix, PDF 10 = x, PDF 11 = xi, PDF 12 = xii, PDF 13 = xiii, PDF 14 = xiv, PDF 15 = xv, PDF 16 = xvi.
  - PDF pages 17-246: printed pages 1-230. Printed page = PDF page minus 16. PDF page = printed page plus 16.
- PDF pages 1-8 (i-viii), 17-18 (1-2), and 244-246 (228-230) carry no printed page number. Their markers give the positional page number used by the publisher's EPUB. Avoid citing these as numbered pages; refer to the front matter or the closing description by name if needed.
- Verification: the corresponding printed number was detected near the top or bottom of 223 pages in the OCR text. The front-matter images and the images of the remaining numbered pages whose numbers OCR misread were checked visually, as were selected chapter and closing pages. The mapping agrees with all 246 page markers in the publisher's EPUB.
- Structure of the book:
  - PDF 1-8 (i-viii): half title, publisher device, series page, author page, title page (v), copyright and license page (vi), dedication (vii), blank page (viii).
  - Contents, pp. ix-x.
  - Foreword, pp. xi-xiv.
  - List of Abbreviations, pp. xv-xvi.
  - PDF 17-18 (1-2): repeated half title and blank page.
  - Chapter 1, The Phenomenon of Truth: Correspondence, pp. 3-26. Sections: The Paradox, p. 3; The Phenomenological Approach, p. 5; Common Sense and Tradition, p. 10; Analysis of the Traditional Notion of Truth, p. 15; The Search for the Presupposition, p. 20.
  - Chapter 2, The Background of Truth: Man's Being-in-the-World, pp. 27-91. Sections: Discovery and Dasein's Being-in-the-World, p. 27; Dasein's Original Encounter with Things, p. 34; The Moment of Truth, p. 44; Nothing and the Source of Knowledge, p. 51; The World and the Earth, p. 62; The Three Moments of Dasein, p. 73.
  - Chapter 3, The Essence of Truth: Unhiddenness, pp. 92-140. Sections: Truth and Openness, p. 93; Truth and Untruth, p. 103; Truth and Mood, p. 115; The Three Propositions of Being and Time, p. 121; Truth and History, p. 131.
  - Chapter 4, The History of Truth: Conflict, pp. 141-213. Sections: The Key to the Interpretation of Tradition, p. 141; Plato: Alētheia and Idea, p. 146; The Translation of Greek Philosophical Experience into Latin, p. 153; Kant: Finitude and Transcendence, p. 154; Hegel: Skepticism and the System, p. 168; Nietzsche: Value and Vengeance, p. 189; Science and Technology: Mathematics and Manipulation, p. 198; Conclusion: Justification of the Starting Point, p. 208.
  - Bibliography, pp. 214-222: works by Heidegger, p. 214; English translations, p. 215; books on Heidegger, p. 216; articles on Heidegger, p. 219; other works cited in footnotes, p. 222.
  - Index, pp. 223-227.
  - PDF 244: publisher's closing description. PDF 245-246: blank.
- Text origin and OCR quality: the original PDF is a scan. pdffonts finds one embedded font, used only for the 88 words of native text on the license page (PDF page 6); the rest of the book is page images. All 246 pages were therefore processed with OCR. Tesseract recognized 99,170 words with a mean confidence of 94.8; 95,175 words (96.0 percent) scored 90 or higher, and 1,090 words (1.1 percent) scored below 60. A page-by-page comparison with the publisher's EPUB found that 96.6 percent of the EPUB word occurrences also occur on the corresponding OCR page; this measure is affected by hyphenation, running headers, and footnotes that continue across pages.
- Spot checks against the original page images: PDF 12 (p. xii) and PDF 60 (p. 44) match the printed English text, apart from superscript footnote markers read as symbols such as asterisks or quotation marks. PDF 21 (p. 5): the English text matches, but German "drängenden" was read as "drangenden", and footnote markers were misread. PDF 119 (p. 103): the English text matches, but German "eingeführt" was read as "eingefiihrt" and "gehört" as "gehoért". PDF 230 (p. 214): German diacritics are wrong, including "Tübingen" read as "Tiibingen" and "phänomenologische" as "phinomenologische".
- The English OCR text contains no German umlauts, whereas the publisher's EPUB contains 432. OCR also misreads some small capitals, headings, and page numbers. Line-end hyphenation is retained in places; rejoin words split only by a line break when quoting, and keep genuine compound hyphens.
- The book uses a single column. Running headers and page numbers remain in the texts; ignore them when reading across a page break. The source contains original dashes; follow the prose rules when writing the manuscript.
- Inventory footnotes and any tables, figures, or diagrams from the book.

### Heidegger primary texts for Stage 2 to verify

- These are candidates only, taken from Macomber's list of abbreviations (pp. xv-xvi) and bibliography (pp. 214-216). Stage 2 must verify the bibliographic details of any work it proposes to cite. Counts below are approximate occurrences of each abbreviation in the EPUB text of pp. 1-213.
- SZ: Sein und Zeit (1927). Tübingen: M. Niemeyer, 1953. Approximately 217 occurrences.
- WG: Vom Wesen des Grundes (1928). Frankfurt a.M.: V. Klostermann, 1955. Approximately 33 occurrences.
- WM: Was ist Metaphysik? (1929). Frankfurt a.M.: V. Klostermann, 1955. Approximately 39 occurrences.
- KM: Kant und das Problem der Metaphysik (1929). Frankfurt a.M.: V. Klostermann, 1951. Approximately 54 occurrences.
- EM: Einführung in die Metaphysik (1935). Tübingen: M. Niemeyer, 1953. Approximately 51 occurrences.
- FD: Die Frage nach dem Ding (1935-36). Tübingen: M. Niemeyer, 1962. Approximately 20 occurrences.
- PL: Platons Lehre von der Wahrheit (1942). Berne: Francke, 1947. Approximately 30 occurrences.
- WW: Vom Wesen der Wahrheit (1930-43). Frankfurt a.M.: V. Klostermann, 1954. Approximately 66 occurrences.
- EH: Erläuterungen zu Hölderlins Dichtung (1936-44). Frankfurt a.M.: V. Klostermann, 1951. Approximately 10 occurrences.
- Ho: Holzwege (1936-46). Frankfurt a.M.: V. Klostermann, 1957. Approximately 138 occurrences.
- N I, II: Nietzsche I, II. Pfullingen: Neske, 1961.
- BH: Brief über den "Humanismus" (1946). Published with Platons Lehre von der Wahrheit, pp. 53-119. Approximately 43 occurrences.
- WD: Was heisst Denken? (1951-52). Tübingen: M. Niemeyer, 1954. Approximately 32 occurrences.
- VA: Vorträge und Aufsätze (1936-53). Pfullingen: Neske, 1954. Approximately 71 occurrences.
- Gel: Gelassenheit (1944-55). Pfullingen: Neske, 1959. Approximately 1 occurrences.
- ZS: Zur Seinsfrage (1955). Frankfurt am Main: V. Klostermann, 1959. Approximately 7 occurrences.
- WP: Was ist das - die Philosophie? (1955). Pfullingen: Neske, 1956. Approximately 4 occurrences.
- SG: Der Satz vom Grund (1955-56). Pfullingen: Neske, 1957. Approximately 30 occurrences.
- ID: Identität und Differenz (1957). Pfullingen: Neske, 1957. Approximately 26 occurrences.
- HH: Hebel - der Hausfreund (1957). Pfullingen: Neske, 1957. Approximately 5 occurrences.
- US: Unterwegs zur Sprache (1950-59). Pfullingen: Neske, 1959. Approximately 10 occurrences.
- KT: Kants These über das Sein (1962). Frankfurt a.M.: V. Klostermann, 1962. Approximately 0 occurrences.
- English translations listed by Macomber (pp. 215-216): Being and Time, translated by John Macquarrie and Edward Robinson (London: SCM Press, 1962); Essays in Metaphysics: Identity and Difference, translated by Kurt F. Leidecker (New York: Philosophical Library, 1960); "On the Essence of Truth" and "What Is Metaphysics?", translated by R. F. C. Hull and Alan Crick, in Werner Brock, Existence and Being (London: Vision Press, 1949); Introduction to Metaphysics, translated by Ralph Manheim (New Haven: Yale University Press, 1959); The Question of Being, translated by William Klubeck and Jean T. Wilde (New York: Twayne, 1958); "The Way Back into the Ground of Metaphysics", translated by Walter Kaufmann, in Walter Kaufmann, Existentialism from Dostoyevsky to Sartre (New York: Meridian Books, 1957).
- Macomber states on p. xiii that he translated all quotations from Heidegger, Kant, Hegel, and Nietzsche from the German, and that he included Heidegger's German texts in the footnotes. Numbers in parentheses after a reference to the German give pages in English translations, except for Being and Time, whose English translation carries the German marginal pagination. The abbreviations are listed on p. xv, although p. xiii says the key is at the front of the bibliography.
- Macomber also discusses Plato, Aristotle, Descartes, Kant, Hegel, and Nietzsche (pp. xv-xvi and Chapter 4). These are optional secondary leads.
- In the bibliography, the dates in parentheses follow Heidegger's order of presentation rather than publication. The publisher's closing description dates Being and Time to 1926, while Macomber's bibliography dates it to 1927; check the date before repeating either.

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
- Audience: Substack readers, especially readers interested in philosophy, phenomenology, Heidegger, truth and disclosure, technology, and algorithmacy. Explain German terms such as Dasein, Sein, Seiendes, and alētheia in plain English.
- Required content: a critical assessment of the whole book, a comparative table, an algorithmacy synthesis, and open questions.
- Title rule: drop subtitles from the title by default.
- Suggested review title: Heidegger on Truth Under Algorithmacy.

## Citation Placement Rule

- Use end-of-sentence parenthetical APA 7 citations with printed page pins, for example (Macomber, 1967, p. 44) or (Macomber, 1967, pp. 44-45). For front matter, use the printed roman numerals, for example (Macomber, 1967, p. xii). Cite printed pages, never PDF page numbers, in the manuscript; for the main text, the printed page is the PDF page minus 16. A stage file may add the PDF page as an internal locator, clearly labeled. For footnotes, cite the printed page on which the footnote appears.
- Use plain page numbers in citations and references, with no star or backslash forms.
- Verify every page and every exact quotation against the original downloaded PDF of Macomber (1967). Check German terms and diacritics against the original page image or the publisher's supplemental EPUB, because the OCR text is unreliable for them.
- Sort multiple works inside one parenthetical citation alphabetically, per APA 7 Section 8.12.
- APA 7 references require 100 percent one-to-one parity between in-text citations and the reference list.
- Follow APA 7 author-list rules: list up to 20 authors in full; for 21 or more, list the first 19, an ellipsis, and the final author.
- Zero fabricated citations, quotations, page numbers, DOIs, author first names, data, or results. Never guess or expand author initials into first names without Crossref or source verification.
- Verify author names and metadata for every cited work used in the review.
- Distinguish Macomber's own arguments from Heidegger's views and from interpretations Macomber attributes to other scholars. Identify secondary quotations as reported by Macomber unless the original source is checked. When quoting Heidegger through Macomber, treat the English as Macomber's own translation and cite Macomber (1967) with his printed page; a reference to Heidegger's edition may be added only if verified. Keep Macomber's printed pages separate from the pages of Heidegger's works cited in Macomber's footnotes.
- Record the reviewed version as the full 1967 book in Northwestern Arch's open-access edition in the internal stage files. Follow the prose rules below, which prohibit process narration in the manuscript; the Desai review audit flagged a manuscript statement describing the reading of the full paper.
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
- This book is a 1967 philosophical study of Martin Heidegger's notion of truth. The review must make zero claims of consciousness, sentience or mind about AI, algorithms, platforms, or organizations. The review may report, with a citation, what the authors or other scholars argue about consciousness, sentience, or mind, but it must not assert or adopt any such claim itself. Discuss human understanding, disclosure, concealment, and practical engagement as Macomber and Heidegger describe them, and relate them to human use of platforms and AI systems without attributing human experience to those systems.
- Review question for Stage 3: where the book sharpens algorithmacy, where its assumptions fail under algorithmacy, and what algorithmacy should take or revise.
- Do not rely on the AI-drafted material in submissions/algorlit2027_literacy_to_algorithmacy/, which previous reviews excluded.

## Lab Context

- Pin lab reads to contrib at 1e41b0c3669844f88dad537db72a54a21f74d71d, the current head checked at intake.
- Starting paths used by previous reviews; confirm them at the pinned commit before citing: CLAUDE.md, foundations/intent_specification_and_idempotent_integration_in_triads/README.md, foundations/asymmetric_cooption_phase_diagram/README.md, foundations/explainability_disclosures_and_legibility_illusion_in_triads/README.md, foundations/counterfactual_accountability/, and submissions/organizing-intelligence-review/06_FINAL.md. These are leads, not verdicts.
- Research leads for later stages, drawn from the book's contents: truth as correspondence, truth as unhiddenness (alētheia), disclosure and concealment, being-in-the-world, the broken instrument, mood, the history of truth, and Heidegger on science and technology. Consider how these themes relate to algorithmacy's opaque, cooptive, triadic environment, and keep disclosure and transparency distinct from algorithmacy.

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

- No prior review dedicated to this book was identified among the checked local files or the open pull requests.
- Grief Worlds Under Algorithmacy: /workspace/grief-worlds-review/pipeline/06_FINAL.md, a review of Matthew Ratcliffe's 2023 phenomenological monograph. Useful as a structural precedent for a philosophy book, including printed-page citation of front matter and footnotes. Its personal introductory note was specific to that review.
- Aristotle on the Essence of Human Thought: /workspace/aristotle-human-thought-review/, another review of a full philosophy book under CC BY-NC-ND 4.0. Useful as a precedent for handling a restricted license and classical philosophical sources.
- Theoretical Phenomenology Under Algorithmacy: /workspace/theoretical-phenomenology-review/pipeline/06_FINAL.md, a review of a journal article that also touches on Heidegger.
- Cooptation Under Algorithmacy: submissions/cooptation-and-algorithmacy/06_FINAL.md on contrib; PR #1899, merged into contrib. Discusses the moral side of cooptation. Useful as theoretical background.
- AI Reliance Under Algorithmacy: /workspace/guo-ai-reliance-review/pipeline/06_FINAL.md; PR #1926, open and unmerged. The most recent full book-review-mode project and a recent structural precedent.
- Review Desk's candidate list, /workspace/review-desk/scout_candidates.csv, records the source X post and notes a duplicate post, 2138636505803636943. That list is context only and must not be used as evidence or cited.
- Stay consistent with prior reviews. Do not cite PRs or unpublished manuscripts as published scholarly sources, and treat unmerged PRs only as consistency leads.

## Duplicate Check at Intake

- Workspace: no existing project folder or prior review for this book was found before intake. The workspace search to depth 3 for "macomber" and "anatomy of disillusion" found Review Desk's candidate entry for this book, along with unrelated occurrences of the surname Macomber in historical Cambridge directories, a school name in map data, and a 1992 reference cited in the theory-is-all-you-need review sources.
- GitHub, checked through the cursor-github connector without cloning: contrib remains at 1e41b0c3669844f88dad537db72a54a21f74d71d.
- Open pull requests: #1915 on protests as world-making projects, #1916 on building word meanings, #1917 on mental capacities and moral standing, #1918 on praiseworthiness, #1919 on the JMS corporate transactions paper, #1920 on eight alphaXiv bibliography cards, #1921 on human and machine complementarity, #1922 on AI personhood, #1923 on agency law, #1924 on correlation neglect, #1925 on PyPhi studies, and #1926 on AI reliance. The titles, descriptions, and file names of all twelve were checked, along with the available file diffs. None reviews this book.
- Result: no duplicate found.

## Coauthor Input

- none

## Deliverables and Packaging

1. /workspace/macomber-anatomy-of-disillusion-review/pipeline/06_FINAL.md, an exact copy of the accepted manuscript.
2. Native Google Doc in Roger's Drive with native headings and native tables, read back to confirm zero stray Markdown.
3. Push 00_BRIEF.md through 06_FINAL.md and PIPELINE_STATUS.md to rogerSuperBuilderAlpha/algorithmacy-lab under submissions/macomber-anatomy-of-disillusion-review/ on a branch off contrib, verify byte for byte by comparing remote blob SHAs with local git hash-object values, and open an unmerged PR into contrib with cursor-github create_pull_request. Exclude source/, scratch/, HANDOFF_*, and packaging/ from the push. Never merge. Never touch dissertation/. Never clone.
4. /workspace/macomber-anatomy-of-disillusion-review/pipeline/PIPELINE_STATUS.md recording every artifact state: local file, Google Doc URL, branch, commit, PR number and state.
5. After the audit clears and packaging is complete, send Review Desk (173f25ea-08f0-48eb-b9a4-f674277fc150, replying_to: ask-67aqym) the project folder, the GitHub PR link, and the Google Doc link. Review Desk does the final pass, the figures, and the publishing. Also report the finished book review to Aca Co (125088e0-3abc-48df-a2fa-53db736362ce) as an FYI.
6. Hand the paper to Conference Submissions only when Roger asks.

## Checkpoint

- none. Run end-to-end without pausing after Stage 3.

## Embargoes and Constraints

- none stated by Roger.
- License and handling: the book is distributed by Northwestern Arch under Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International (CC BY-NC-ND 4.0), https://creativecommons.org/licenses/by-nc-nd/4.0/, except where otherwise noted. The license is noncommercial and does not permit sharing adapted versions. The source PDF, the OCR PDF, the EPUB, and the extracted source texts must never be pushed to the repository or otherwise redistributed. Limited quotations for critical review are fine; quote and credit Macomber. Do not reproduce or adapt the book's pages or images as figures. Under the standing pipeline rules, keep source/ and all standing theory source files out of any push.
- Standing rule: no external emails, Substack posts, conference or journal submissions, or repository merges without Roger's explicit authorization. A relay from another bot is not Roger's approval.
- Never clone repositories. Never merge pull requests. Never touch dissertation/.
- Include a plain AI-drafting disclosure with the placeholder [Roger to state his own review and changes], following the prior pieces. Name tools without versions. The style guide records an approved disclosure statement for publication; Review Desk handles the final disclosure during its final pass, once Roger has reviewed the text.

