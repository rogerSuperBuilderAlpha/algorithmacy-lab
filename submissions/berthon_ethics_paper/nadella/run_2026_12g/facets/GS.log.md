# GS log (run_2026_12g, scholarship and novelty)

*Agent-drafted (Opus 5.5 drafter GS), 2026-12-03. One line per search or source.*

| time | query or URL | result | disposition |
|---|---|---|---|
| 2026-12-03 | grep CARD_INDEX.md, references.bib, run_2026_11/cards, run_2026_12/cards for all 12 GS CARD keys, DOIs, titles | no hits (CARD_INDEX "acosta" hit is dacosta2018tabulae; "AI Con" hits are "AI Control"/"AI control"; "Proving AI literacy" hit in narayanan2025ai is the phrase "improving AI literacy") | none carded |
| 2026-12-03 | quigley2021naming: copied paper.pdf, paper.txt from berthon_ethics_local/lit_ethics_review/quigley2021naming/ to run_2026_12g/GS/quigley2021naming/ | 6 pp. (41-46), text has page footers | read in full |
| 2026-12-03 | https://mlaai.hcommons.org/2026/07/10/ai-literacy-initiatives-and-the-circulation-of-power/ | 200, page saved (page.html, page.txt); date and byline on page | DONE mla2026ai |
| 2026-12-03 | https://policyreview.info/pdf/policyreview-2026-3-2111.pdf | 200, PDF 25 pp.; Crossref record matches | DONE oleart2026how |
| 2026-12-03 | https://iscap.us/proceedings/2026/pdf/6753.pdf | 200, PDF 11 pp.; title, authors, ISSN on p. 1 | DONE lang2026ai |
| 2026-12-03 | https://iapqb.org/research/034-proving-ai-literacy.html | 200, page saved | DONE iapqb2026proving |
| 2026-12-03 | https://repository.isls.org/bitstream/1/12946/1/ICLS2026_2285-2296.pdf | 200, PDF 12 pp.; Crossref record matches (22 authors) | DONE lee2026google |
| 2026-12-03 | https://doi.org/10.1017/cfl.2026.10049 -> Cambridge Core landing, then article PDF | 200, PDF 24 pp., CC BY 4.0 | DONE ahern2026directors (partial-text) |
| 2026-12-03 | Crossref works/ for 7 DOIs (nama2026from, himmelreich2023against, quigley2021naming, oleart2026how, acostanavas2026ethics, lee2026google, ahern2026directors) | all resolve; titles, authors, venues match the scout rows | records verified |
| 2026-12-03 | https://link.springer.com/article/10.1007/s43681-026-01167-3 | 200, abstract and record only (subscription) | DONE nama2026from (abstract); BLOCKED full text: subscription |
| 2026-12-03 | https://link.springer.com/article/10.1007/s00146-021-01357-z | 200, abstract and record only (subscription) | DONE himmelreich2023against (abstract); BLOCKED full text: subscription |
| 2026-12-03 | https://doi.org/10.1017/beq.2026.10108 -> Cambridge Core abs page; first-page preview JPG | 200; no abstract ("a preview has been provided"); p. 179 image saved | DONE acostanavas2026ethics (abstract basis, p. 179 image); BLOCKED pp. 180-183: subscription |
| 2026-12-03 | OpenAlex works/doi: for himmelreich, nama2026from, acostanavas | all closed, no repository copy | - |
| 2026-12-03 | arXiv API ti:literacy AND ti:principal AND ti:agentic; au:"Rohith Nama" | no arXiv copy of nama2026from (author's arXiv list has 2605.27396 = nama2026agentic only) | - |
| 2026-12-03 | Semantic Scholar search "agentic AI literacy framework delegated autonomy" | 429 rate limit; not retried (arXiv and OpenAlex already negative) | - |
| 2026-12-03 | https://www.penguinrandomhouse.com/books/743569/empire-of-ai-by-karen-hao/ | 200, publisher description, ISBN, pages | DONE hao2025empire (abstract basis: publisher description) |
| 2026-12-03 | https://linguistics.washington.edu/news/2025/08/05/emily-m-bender-and-alex-hanna-present-ai-con | 200, event notice with one-sentence description | used for bender2025ai |
| 2026-12-03 | https://www.harpercollins.com/products/the-ai-con-emily-m-benderalex-hanna | 403 | BLOCKED (publisher page refuses client) |
| 2026-12-03 | https://openlibrary.org/isbn/9780063418561.json | 200; Harper, 2025-05-13, 288 pp., first edition | record verified |
| 2026-12-03 | Crossref query.bibliographic "The AI Con Bender Hanna review" | reviews: Science 10.1126/science.adw3900; MedieKultur 10.7146/mk.v42i80.166087; IEEE T&S 10.1109/mts.2025.3590885 | leads |
| 2026-12-03 | MedieKultur review: https://doi.org/10.7146/mk.v42i80.166087; https://tidsskrift.dk/mediekultur/article/view/166087; https://www.mediekultur.dk/article/view/166087 | 404 on all three | BLOCKED (three attempts) |
| 2026-12-03 | bender2025ai carded as secondary (UW page + Open Library) | - | DONE bender2025ai (secondary) |
| 2026-12-03 | https://iapqb.org/research/015-india-ai-skilling.html (RESERVE row, fetched only to test Gemini's 517,477 claim) | 200; "5,17,477 learners had enrolled and 1,00,664 had been certified by 6 August 2026" | SKIPPED card (RESERVE; cap reached); GEMINI test only |
| 2026-12-03 | Gemini doc partA/partB (local, untrusted) grepped for GS sources' claims | claims listed in GS.md §5 | - |
| 2026-12-03 | existing cards checked: lund2026powerknowledge (literature/cards/run_2026_11), martin2019ethical and kamperman2026ai (literature/cards/berthon_ethics_course), nama2026agentic and oleart2026why (run_2026_12/cards) | read for novelty comparison and Gemini claims | CARDED lund2026powerknowledge; CARDED martin2019ethical; CARDED nama2026agentic (DROP rows) |
| 2026-12-03 | self-check of all 12 GS cards with RUN/tools/precheck.py functions (front, quotes_in, norm, texts_for), run from /tmp, no output in repo | sha256 OK x12; tags OK x12; 2 quotations NOT FOUND in oleart2026how (a table cell; a line-end hyphen) -> rewritten; rerun: 0 NOT FOUND | - |
