# GH log (literacy history), run_2026_12g, 3 Dec 2026

Agent-drafted. One line per search or source. Times are local (approximate to the minute). All fetches with
`curl -A "research-fetch/1.0"`; downloads under `~/iit-playground/berthon_ethics_local/run_2026_12g/GH/<key>/`.

- 19:10 grep CARD_INDEX.md, references.bib, run_2026_11/cards, run_2026_12/cards for hunter, arnold, lowe1862, landon, askew, bale, washington, phule, kenez, johnston/Gu Yanwu, richey, sharp, macaulay, auckland, "Education Commission" -> none of the 12 GH keys carded (phule1882memorial, washington1901up, macaulay1835minute (bib only, no card) are other works)
- 19:12 archive.org metadata ReportOfTheIndianEducationCommission, reportsonelement00arnouoft, bookeramernegro00washrich -> 200; files listed
- 19:14 fetch arnold1889 djvu.txt + PDF (reportsonelement00arnouoft) -> 200; "ingenious preparation" found p. 124 (1867) and p. 136 (1869); p. 124 and p. 137 page images rendered and read -> DONE arnold1889reports
- 19:14 fetch hunter djvu.txt -> 200; quotations of paras. 143, 202, 587-589, 591 found in OCR
- 19:16 fetch hunter PDF (31 MB, no text layer) -> 200; tesseract on rendered pages to map paras. to PDF pages (106 = p. 88; 169 = p. 149; 536-540 = pp. 513-517); crops read on image -> DONE hunter1883report
- 19:21 fetch Historic Hansard 13 Feb 1862 Revised Code page -> 200; column anchors parsed; "cheap ... efficient" between anchors 229 and 230 -> DONE lowe1862revised
- 19:21 fetch washington djvu.txt -> 200; "perjure" found; page_numbers.json + page images n168, n235 fetched and read (folios 145, 212 at foot) -> DONE washington1899future
- 19:23 fetch UvA STC 848 page -> 200; old-spelling title page and Bale's opening only; no "meanynge"
- 19:23 fetch UvA texts index, xml-test page (empty), "The Examinations of Anne Askew" page -> link to First_Examination_Of_Anne_Askew.pdf (Basu ed.)
- 19:23 fetch Basu modern-spelling PDF -> 200; "I knew Paul's meaning so well as he" edition p. 41, STC 848 fol. 10 -> DONE bale1546first
- 19:23 fetch Round Table India Phule Preface -> 200 (web copy; page marker "[p.xxxix]")
- 19:24 archive.org advancedsearch "slavery" + phule -> slaveryincivilis00phul (LoC copy, 1873, 117, [41] p.)
- 19:24 fetch slaveryincivilis00phul djvu.txt (Devanagari OCR, unusable for English) + PDF -> 200; tesseract eng on PDF pp. 14-38; English Preface pp. 1-17; pp. 14 and 16 read on images -> DONE phule1873slavery (1873 print basis, not web copy)
- 19:26 fetch Kenez 1980 PDF (Wilson Center) -> 200; no "57"; no literacy rate anywhere -> DONE kenez1980origins
- 19:27 archive.org metadata Sharp (SelectionsFromEducationalRecordsPartI1781-1839: no OCR), Richey (in.ernet.dli.2015.552197: Devanagari OCR, unusable; in.ernet.dli.2015.534291: English OCR)
- 19:27 fetch Richey 534291 djvu.txt -> 200; Despatch of 19 July 1854 doc. 126 pp. 364ff.; page images n400 (p. 374), n402 (p. 376) fetched and read -> DONE richey1922selections
- 19:27 fetch Sharp PDF (no text layer) -> 200; tesseract OCR of PDF pp. 1-63 (stopped), 116-139, 159-200; Macaulay p. 116 and Auckland p. 152 and title page read on images -> DONE sharp1920selections
- 19:29 crossref: none needed for Hunter/Arnold/Lowe (no DOIs)
- 19:29 RESERVE pole1815history: archive.org metadata (ahistoryorigina00polegoog, 1815, S. Wood New York reprint) -> fetch djvu.txt + PDF -> "meekness, christian fortitude" p. 25 (image read); pp. 56-57, 67 found by tesseract, pp. 57, 67 read on images -> DONE pole1815history
- 19:30 RESERVE holdsworth1920press: fetch Yale repository PDF -> 200; crossref 10.2307/786947 -> title, author, YLJ 29(8) 841, 1920 match -> DONE holdsworth1920press
- 19:31 kenez1985birth: openalex doi:10.1017/cbo9780511572623 -> oa_status closed; archive.org search -> birthofpropagan00pete (lending, restricted) and a community upload of the in-copyright book (doubtful origin). Downloaded the upload's djvu.txt to kenez1985birth_LOCATE_ONLY/ to locate the Gemini claim only; no quotation taken -> BLOCKED (library)
- 19:31 johnston2016record: openalex doi:10.7312/gu--17048 -> oa_status closed, no repository copy -> BLOCKED (library)
- 19:31 landon1935lestrange: crossref query.bibliographic "Landon L'Estrange Graucob Law Quarterly Review 1935" -> no record for the note (top hits: Law Trove case summaries 2018, 2021) -> BLOCKED (not reachable by open route; not carded from Spencer 1973)
- 19:31 RESERVE goldman2017islands: fetch Arcade page -> 200; opening read; SKIPPED (cap reached on priorities; year still unverified; E11 already carried by israeli2022requerimiento)
- 19:38 read-only precheck run (tools/precheck.py functions imported; no file written): field and hash checks ok for 11 cards; single-line quotations of 25+ characters not found in OCR were fixed or annotated (OCR splits)
- SKIPPED gertz2012recanting (closed, CUP), graff2017literacy (closed), quigley1997rethinking (no book record), ropp1981dissent and wu1973scholars (archive.org lending, restricted), fitzpatrick1970commissariat (closed; Gemini copy doubtful), abendroth2009rebel, carceles1990world, dashwood2020gender, lanoux2021childrens, rex2014religion, walcott1970origins: not attempted (card cap; three CARD rows replaced by pole, holdsworth and the eleventh slot left open)
