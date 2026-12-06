# VERIFY_V-2: independent verification of facets GH and GS (run_2026_12g)

*Agent-written (verifier V-2, Claude, 3 Dec 2026). The author has not reviewed it and none of the text is his.
Nothing here is written for the manuscript. V-2 drafted none of the cards it checks. The GH cards and the scan work
were checked by V-2 directly. The GS cards were checked by a forked V-2 worker under the same method; its rows are
reproduced below, and its working files are under `~/iit-playground/berthon_ethics_local/run_2026_12g/verify/GS/`.*

## How each card was checked

The method and verdicts follow VERIFY_V-1 (run_2026_12) lines 1-30.

- **Record.** I resolved each work at Crossref (Holdsworth 10.2307/786947; the GS DOIs), from the archive.org
  metadata API (Arnold, Hunter, Phule, Pole, Richey, Sharp, Washington), or from the issuer's own page, with
  `curl -sS -L -A "research-fetch/1.0"`. Where a year was in doubt I read the title page on the image (Hunter
  imprint "INDIA—1883"; Sharp title page).
- **File.** `PRECHECK_ALL.tsv` shows the sha256 matching for all 23 cards, and I recomputed it for every GH
  `local_path`. For scans the hashed file is often the archive.org OCR text, not the PDF (Arnold, Hunter, Pole,
  Richey, Washington). In those cases I searched that text, then confirmed the words on the page images of the
  same item.
- **Quotations.** I extracted every quoted string from each card (Summary, Key facts and Critical notes, any
  length) and searched for it in the hashed text. The search tolerated OCR errors and line splits, then I read
  the passage around each hit. "Exact on image" means the words, case and punctuation match the printed page.
  Footnote markers and line-end hyphens are disregarded.
- **Images.** I rendered page images with `pdftoppm` from the saved PDFs, or fetched them from archive.org's
  page service where the card names one. Every rendering is in
  `~/iit-playground/berthon_ethics_local/run_2026_12g/verify/V2img/<source>/`. I also fetched two outside
  copies into `.../verify/V2dl/`:
  - the printed Hansard volume (archive.org `hansardsparliam24unkngoog`, 3rd ser. vol. 165, 1862), for Lowe;
  - fresh copies of the Richey and Washington page images.
- **Locators.** On each image I compared the card's page with the printed folio or running head.
- **Paraphrases, depth, Summary, bearing, labels.** Read against the passages at the locators.

Verdicts: `VERIFIED`, `FIX` (a mechanical error, corrected in the card and noted there as "Corrected by V-2"),
`OVERSTATED` ("(small)" where one or two phrases go past the source and the main claims stand), `REJECT`. Where
V-2 confirmed on an image an item the card labels unverified, it added a "V-2 note (not a correction)" and left the
drafter's label in place. I never changed `verified`.

## Rows

| citekey | facet | record | file | quotations exact / checked | verdict | what I opened | problem | corrected wording |
|---|---|---|---|---|---|---|---|---|
| arnold1889reports | GH | ok. archive.org metadata: "Reports on elementary schools 1852-1882", Arnold, Matthew, 1822-1888; London: Macmillan; 1889; NOT_IN_COPYRIGHT | ok (hash af03b014… is of the archive.org djvu text) | 14 / 14 after fixes | FIX | Page images PDF pp. 130, 131, 135, 144, 145, 156, 157 = printed pp. 110, 111, 115, 124, 125, 136, 137 (printed = PDF − 20) | (1) "the idea of payment by results … to find favour with it" runs onto p. 125 ("to find / favour with it"). The card gave p. 124. (2) p. 110 prints *payment by results,* in italics with no quotation marks; the card's single quotation marks came from the OCR. (3) "discourage- ment" in the Summary is one word broken at a line end. (4) The reading-book quotations are on p. 136 only, not pp. 136-137. All four fixed in the card | Applied in the card |
| bale1546first | GH | ok. The UvA pages give STC 848 and the British Library/EEBO base copy. The PDF is a born-digital Word 2013 file dated 5 May 2015, not a scan | ok (9c61c384…) | 12 / 12 | FIX | Rendered pages PDF pp. 47-49 = edition pp. 41-43 (fols. 10, 10v, 11); per-page text for PDF pp. 28-36; UvA old-spelling title (`index.txt`: "latelye mar tyred … Ro- myſsh popes vpholders") | (1) "Thirdly he asked me…" is wholly on edition p. 27 (bracket "[3]"); the card gave p. 26-27. (2) The Summary's "learned women … of English history" (Helena, Ursula, Hilda) is on p. 43, outside `pages_read`. Both fixed. The precheck missed two quotations because the side-notes "Women." / "Scripture women." and footnote 157 fall inside them in the text layer | Applied in the card |
| holdsworth1920press | GH | ok. Crossref 10.2307/786947: "Press Control and Copyright in the 16th and 17th Centuries", Holdsworth, W. S., Yale Law Journal 29(8), first page 841, issued 1920-06 | ok (91082a0d…, the PDF) | 11 / 11 | VERIFIED | Page images PDF pp. 3 and 13 (= pp. 843, 853; printed = PDF + 840); every quotation located by page in the PDF text layer (pp. 843, 846, 847, 848, 853, 856, all as the card says); text on the "double origin of copyright" (p. 842 area) and journeymen (p. 848) | None. The two quotations the precheck missed are exact on the images; footnote markers 12 and 67 broke the text-layer match | None needed |
| hunter1883report | GH | ok. archive.org gives 1882 (the year of appointment); the imprint on the title page (PDF p. 2) reads "CALCUTTA PRINTED BY THE SUPERINTENDENT OF GOVERNMENT PRINTING, INDIA—1883", so the card's 1883 holds | ok (1881577d…, the djvu text) | 31 / 31 | OVERSTATED (small); FIX applied | Page images PDF pp. 106, 168-170, 536-540 = pp. 88, 148-150, 513-517 (paras. 143, 202, 587-591), read in crops at 150 dpi; title page and contents | (1) Fix: the "subjection and servility" passage is on p. 514, not pp. 514-515. (2) The Critical notes say para. 591 "makes the right conditional on the low castes asking for it and on caution towards objectors". They omit the italic sentence on p. 517: "If the low-caste community seek an entrance into the cess-school, their right must be firmly maintained, especially in the secondary institutions where there is no alternative of a special school for them to attend." (3) V-2 confirmed on the images the two items the card leaves unverified: the para. 143 result-grant figures (494, 1,065, 1,606) and the "undesirable to urge them…" sentence | Critical notes (card wording, for the lead): "para. 591 says the right 'must be firmly maintained' where low-caste pupils seek entrance, but advises against urging it on the indifferent, applies the principle 'with due caution', and offers objectors 'special' schools with a grant-in-aid (p. 517)." |
| kenez1980origins | GH | ok. Title page of the PDF on the Wilson Center server: "NUMBER 121 / THE ORIGINS OF THE SOVIET PRESS / Peter Kenez / Colloquium Paper presented July 10, 1980". No DOI | ok (04941742…, the PDF; Adobe Paper Capture text layer) | 17 / 17 after fix | FIX | Per-page text of all 51 PDF pages to place each quotation (printed = PDF − 2); page images PDF pp. 26-27 = pp. 24-25; pp. 26-27 and 38 text | "the policy Which the Bolsheviks followed" (p. 25): the typescript has "which"; the capital came from the text layer. Fixed. "monoply" (p. 24) is in the typescript. All other locators hold (pp. 19, 24, 25, 26, 27, 36, 37, 38, 39, 42). The Summary's "first open contest" rests on p. 27 ("This was the first time they could do so"). No quotation from the LOCATE_ONLY copy of kenez1985 appears on any card | Applied in the card |
| lowe1862revised | GH | ok. The Historic Hansard page has column anchors c191 onward. Cross-checked against the printed volume: archive.org `hansardsparliam24unkngoog`, "Hansard's parliamentary debates", 3rd ser. v.165 (1862), Harvard copy | ok (98334d64…, the HTML) | 9 / 9 after fix | FIX | Printed Hansard leaf images n136 (cc. 191-192), n148 (cc. 215-216), n155 (cc. 229-230); the HTML around Disraeli's reply (c. 245) | "is an Increase, not of the quality" (c. 215): the printed volume reads "an increase"; the capital is in the digitisation only. Fixed. Every other quotation is exact in print, and every column holds. "cc. 215-216" for "would not be stimulated in any way by examination" is wider than needed: the words are in c. 215 | Applied in the card |
| phule1873slavery | GH | ok. archive.org (LoC copy): "Slavery, in the civilised British Government under the cloak of Brahmanism", Phule, 1873. Preface signed "JOTEERAO PHOOLEY" on the image of p. 17 | ok (3429fd69…, the PDF) | 18 / 18 after fix | FIX | Page images PDF pp. 15, 28-31 = Preface pp. 1, 14-17 (printed = PDF − 14), and p. 16 at 220 dpi | p. 16 prints "no dfficulty in training up a body of men" (a misprint); the card's quotation silently read "difficulty". Fixed with [sic]. V-2 confirmed on the images the p. 17 quotation (card: OCR only), the epigraph signature "Col. G. J. Haly. / On Fisheeries in India" (sic) and its paraphrase on p. 1, and the p. 15 opening of the "virtual monopoly" sentence | Applied in the card |
| pole1815history | GH | ok. archive.org: Thomas Pole; 1815; "Reprinted, and sold by S. Wood"; NOT_IN_COPYRIGHT | ok (ee09cc12…, the djvu text) | 13 / 13 | OVERSTATED (small); FIX applied | Page images PDF pp. 30, 31, 62, 63, 73 = pp. 24, 25, 56, 57, 67 (printed = PDF − 6); text search of the whole OCR for poor-rates, rates, parish, relief, pauper, burden | (1) Fix: "will greatly contribute … on which society depends for its security" runs across pp. 24-25; the card gave p. 24. (2) The Summary says reading "will lessen crime and poor-rates". Poor-rates do not occur in the OCR, and pp. 24-25 do not say it. The nearest passage, p. 25, says the lower classes will not be "so dependent on the more provident members of society, as they now are, either for the comforts or necessaries of life". (3) V-2 confirmed the p. 24-25 and p. 56 items on the images | Summary (card wording): "it will lessen crime and make the poor less dependent on the better-off for the necessaries of life (pp. 24-25)" |
| richey1922selections | GH | ok. archive.org `in.ernet.dli.2015.534291`: "Selections From Educational Records (1840-59) Pt.2", Richey, J. A., 1922 | ok (7852bacb…, the djvu text) | 9 / 9 | VERIFIED | Page images n400-n402 = pp. 374-376, fetched again by V-2 (sha256 identical to the drafter's leaf files) | None. Every quotation is exact on the images, including the three on p. 375 that the card marks unverified. Paras. 43-46 were not imaged; the Summary's line on vernacular and indigenous schools rests on them as read in the OCR | None needed |
| sharp1920selections | GH | ok. Title page image (PDF p. 3): "Bureau of Education, India … Part I 1781-1839 H. Sharp, C.S.I., C.I.E. … Calcutta". The year is faint and reads as 1920; archive.org has 1919, as the card says | ok (49404841…, the PDF; scan without text layer; the drafter's tesseract OCR searched) | 10 / 10 | VERIFIED | Page images PDF pp. 3, 123, 130, 165, 166 = pp. 109, 116, 152, 153 | None. The pp. 109 and 153 quotations the card marks unverified are exact on the images. The drafter's OCR file mislabels PDF pp. 165 and 166 as pp. 151 and 152, but the card's locators are right | None needed |
| washington1899future | GH | ok. archive.org: "The future of the American Negro", Washington; Boston, Small, Maynard & company; 1899; NOT_IN_COPYRIGHT | ok (a039b742…, the djvu text) | 16 / 16 | VERIFIED | Page images n166-n169 and n233-n236, fetched by V-2 = pp. 143-145 and 210-212 (folios at the foot) | None. Every quotation is exact, including p. 210, which the card marks unverified. archive.org's `page_numbers.json` maps n168 to 144 and n235 to 211, but the printed folios read 145 and 212, as the card says | None needed |
| acostanavas2026ethics | GS | ok. Crossref 10.1017/beq.2026.10108 (HTTP 200): review of Floridi 2023, Acosta-Navas, Business Ethics Quarterly 36(1), 179-183 | ok (bbdedc6f…, first-page preview JPG; its footer has the DOI) | 0 / 0 (abstract-level card, no quotation) | VERIFIED | Preview image (p. 179); Crossref | None. Optional: "engineering approach" stands in quotation marks on the page as the book's term | Optional only |
| ahern2026directors | GS | ok. Crossref 10.1017/cfl.2026.10049: Ahern, Cambridge Forum on AI: Law and Governance 2, e7, 2026, CC BY 4.0 | ok (a778acfa…; printed page = PDF page) | 9 / 9 | FIX | pp. 1-3, 11, 16-18, 21 re-extracted and read; whole file searched | The p. 17 quotation "is unlikely to appreciably assist…" was given as Ahern's claim; in the source it follows "Under this school of thought" and is cited to Rees & Briône (2024). Fixed | Applied in the card |
| bender2025ai | GS | ok. Open Library 9780063418561: Harper, 2025-05-13, 288 pp.; Crossref has three reviews (Science, IEEE T&S, MedieKultur; the MedieKultur DOI returned 404 today) | ok (2453a21d…; live UW page has the same hash) | 0 / 0 (secondary card) | VERIFIED | UW page; Open Library; three Crossref records | None | None needed |
| hao2025empire | GS | ok. Publisher page (HTTP 200): hardcover 20 May 2025, 496 pp. | ok (hash is of the drafter's `landing.txt`; the HTML re-fetched has the saved HTML's hash) | 0 / 0 (abstract card) | VERIFIED | Book description, whole | None | None needed |
| himmelreich2023against | GS | ok. Crossref 10.1007/s00146-021-01357-z: AI & Society 38(4), 1333-1346 | ok (hash of `landing.txt`) | 0 / 0 (abstract card) | OVERSTATED (small) | Abstract, whole | Critical notes: "cost most for those with least time, and could miss harms that experts and administrators would catch". The abstract says only "resource intensive, which leads to injustices" and "morally myopic and thereby creates popular oversights and moral problems of its own" | "Participation would overlap with existing governance structures, is resource-intensive in ways that lead to injustices, and is morally myopic, creating popular oversights of its own (abstract, objections 2-4)." |
| iapqb2026proving | GS | ok. Publisher page (HTTP 200): Report No. 34, 24 Nov 2026, CC BY 4.0 | ok (a65fb8cb…; live page identical) | 13 / 13 | VERIFIED | Whole report; europeancommission2026ai Key facts | None that changes the card | None needed |
| lang2026ai | GS | ok. PDF re-fetched (HTTP 200), same hash; ISCAP 2026, ISSN 2473-4901 | ok (f34bdad7…) | 11 / 11 | VERIFIED | pp. 1-2, 4-7, 9-10 | None | None needed |
| lee2026google | GS | ok. Crossref 10.22318/icls2026.981329: 22 authors, ICLS 2026, pp. 2285-2296 | ok (67910db8…; printed = PDF + 2284) | 11 / 11 | OVERSTATED (small) | pp. 2285-2294 | Critical notes: "framing AI literacy as a workforce skill for low-income students (p. 2293)". p. 2293 says the council trains "low-income job candidates" and that the course is for CUNY college students; it does not call the students low-income | "…framing AI literacy as 'a critical workforce skill' for CUNY college students, in a council whose mission includes training for low-income job candidates (p. 2293)" |
| mla2026ai | GS | ok. Page (HTTP 200), same hash: "July 10, 2026 · by Task Force" | ok (94ce3cde…) | 14 / 14 after fix (12 / 14 before) | FIX | Whole essay, P1-P13 and Q1-Q6 | (1) "sponsors of literacy" is not on the page, which has "literacy sponsors" (P6). (2) "public failure" is the P8 heading "Public Failure". (3) The tool locator P6 names no tool; the tools are in P9. All fixed. The essay gives no year for "February" and "March"; 2026 is inferred from the post date | Applied in the card |
| nama2026from | GS | ok. Crossref 10.1007/s43681-026-01167-3: AI and Ethics 6(3), article 299 | ok (hash of `landing.txt`) | 0 / 0 (abstract card) | VERIFIED | Abstract; affiliations; competing interests; run_2026_12 card nama2026agentic | None. The novelty bearing (narrows) fits the abstract | None needed |
| oleart2026how | GS | ok. Crossref 10.14763/2026.3.2111: Internet Policy Review 15(3), 2026-08-21; PDF re-fetched, same hash | ok (ec6c969e…) | 14 / 14 after fix | OVERSTATED (small); FIX applied | pp. 1-21; Table 1; reference list | (1) Fix: "not yet adopted" is not in the file; p. 19 has "has not yet been adopted". (2) Fix: the search note missed "historically" on p. 6. (3) The Summary calls this "the authors' second 2026 paper". The reference list also has Flores Moleón & Oleart (2026, *European Journal of Risk Regulation*), so it is at least the third, and the order is not shown | "One of the authors' 2026 papers; another, in *Social Sciences*, is carded as `oleart2026why`, and a third, in the *European Journal of Risk Regulation*, is in its reference list." |
| quigley2021naming | GS | ok. Crossref 10.35847/bquigley.3.3.41: Adult Literacy Education 3(3), 41-46, 2021-10-01 | ok (dc1008a6…; PDF p. n = p. 40 + n) | 14 / 14 | FIX | pp. 41-46 in full, with layout text for column breaks | Coolidge (p. 44): "(as cited in Quigley, 1997, p. 92)" is exact, and "[i.e., illiteracy]" sits inside the quotation. Pole (p. 43): both quotations are cited "(p. 19)" to "Pole's History (original 1816, reprinted by Verner, 1967)". The card presents both as second-hand, rightly. Error, fixed: "first acknowledge…" was located at "Quigley 1997, pp. 58-60". As printed, the citation is "(Quigley, p. 58)" with no year; pp. 58-60 is the category span | Applied in the card |

## Notes

- **N1. Hashed file versus PDF.** For Arnold, Hunter, Pole, Richey and Washington the card hashes archive.org's
  OCR text, so a quotation can be exact in the hashed file and still differ from the print. V-2 read every
  quoted passage on the image for these cards. For Lowe the hashed file is the Historic Hansard HTML, which
  differs from the printed volume in one capital (c. 215).
- **N2. Pole and Quigley.** Quigley 2021 (p. 43) cites Pole's History as "original 1816, reprinted by Verner,
  1967". The card pole1815history uses the 1815 New York reprint. The Bristol issue was not seen. The page
  numbers in the two cards therefore refer to different printings and must not be mixed.
- **N3. Phule, draft citation.** DRAFT_v4 L726-728 cites "Phule 1873/1991, p. 22" with "raised," and "anything".
  The 1873 print (p. 14, image) has no comma after "raised" and prints "any thing". The 1991 edition was not
  reached, so the draft's wording and page remain unverified (the card says so).
- **N4. Mixed provenance of images.** The Richey and Washington images the drafters used are byte-identical to the
  copies V-2 fetched from archive.org today.

## The 33 quotations the precheck did not find

Numbering is the precheck's (Key facts, 25 characters or more). "Exact on image" is read on the printed page.
For Bale it is the rendered page of a born-digital edition, not a scan.

| card # | quotation (opening words) | result | page on the image | why the precheck missed it |
|---|---|---|---|---|
| arnold1889reports #1 | "In the game of mechanical contrivances…" | exact on image | p. 124 (PDF 144) | "three- / fourths" split at a line end |
| arnold1889reports #2 | "the idea of payment by results was just the idea…" | exact on image; spans pages | pp. 124-125 (PDF 144-145); locator fixed | running head "GENERAL REPORT…" inside the quotation |
| arnold1889reports #4 | "has reduced the rate of public expenditure…" | wording differs (punctuation only): image reads "commonly called *payment by results,*" in italics, without quotation marks | p. 110 (PDF 130); fixed | OCR "hy" |
| arnold1889reports #8 | "The circle of the children's reading…" | exact on image ("result" italic twice) | p. 137 (PDF 157) | OCR garbles the first "result" |
| bale1546first #3 | "I answered him that I knew Paul's meaning…" | exact on image (footnote 157 after "14") | ed. p. 41, fol. 10 (PDF 47) | side-note "Women." and the footnote number inside the line |
| bale1546first #6 | "Many godly women both in the old law…" | exact on image | ed. p. 42, fol. 10v (PDF 48) | side-note "women." inside the line |
| holdsworth1920press #1 | "To this company the Tudors entrusted…" | exact on image (note 12 after "books.") | p. 843 (PDF 3) | footnote marker |
| holdsworth1920press #8 | "No one, it was said, could discuss matters of state…" | exact on image (note 67 after "sanction;") | p. 853 (PDF 13) | footnote marker |
| hunter1883report #2 | "the light must touch the mountain tops…" | exact on image; the print carries a continuation quotation mark before "touch" | p. 88, para. 143 (PDF 106) | the inner quotation mark |
| hunter1883report #5 | "represented the attention which the State had paid…" | exact on image | p. 88 (PDF 106) | OCR "winch" |
| hunter1883report #9 | "contribute to the local cesses…" | exact on image; spans pages | pp. 513-514, para. 587 (PDF 536-537) | page break and running head inside the quotation |
| hunter1883report #20 | "undesirable to urge them to claim a right…" | exact on image | p. 517, para. 591 (PDF 540) | OCR "thsm" |
| lowe1862revised #3 | "If the schools do not give instruction…" | exact on image (printed Hansard) | cc. 229-230 (leaf n155) | column number "230" inside the HTML text |
| lowe1862revised #7 | "form the result, as far as we are concerned, of six months' controversy" | exact on image | cc. 191-192 (leaf n136) | column number "192" inside the HTML text |
| phule1873slavery #3 | "Perhaps the most glaring tendency…" | exact on image | pp. 15-16 (PDF 29-30) | page break |
| phule1873slavery #4 | "if Government look a little less after higher education…" | wording differs: image reads "no dfficulty" (misprint); card had "difficulty"; fixed with [sic] | p. 16 (PDF 30) | OCR errors ("Jook", "oes") |
| pole1815history #3 | "will greatly contribute to put a period to existing crimes…" | exact on image; spans pages | pp. 24-25 (PDF 30-31); locator fixed | page number "25" inside the quotation; OCR errors |
| pole1815history #6 | "does there not exist a more cheerful submission…" | exact on image | p. 57 (PDF 63) | OCR "pocnr", "h%her" |
| pole1815history #7 | "Being educated, they are capable of reading…" | exact on image | p. 57 (PDF 63) | OCR "capaUe" |
| pole1815history #8 | "the man who reads the Scriptures is taught…" | exact on image (italics as the card says) | p. 67 (PDF 73) | OCR errors |
| richey1922selections #1 | "has led, we think, to too exclusive a direction…" | exact on image | p. 375, para. 39 (n401) | OCR errors |
| richey1922selections #2 | "be expected slowly to pervade the rest…" | exact on image | p. 375, para. 40 (n401) | OCR garbles "expected" |
| richey1922selections #3 | "the higher classes are both able and willing…" | exact on image | p. 375, para. 40 (n401) | OCR garbles "bear" |
| richey1922selections #4 | "Our attention should now be directed…" | exact on image | p. 376, para. 41 (n402) | OCR errors |
| richey1922selections #6 | "whose object should be not to train highly a few youths…" | exact on image | p. 376, para. 42 (n402) | OCR errors |
| richey1922selections #8 | "natives of India of all religious persuasions…" | exact on image ("poss- / ess" at a line end) | p. 374, para. 34 (n400) | OCR errors |
| sharp1920selections #2 | "To that class we may leave it to refine…" | exact on image (the card's "..." stands for "to enrich those dialects with terms of science borrowed from the Western nomenclature,") | p. 116 (PDF 130) | the ellipsis |
| sharp1920selections #3 | "I would at once stop the printing…" | exact on image | p. 116 (PDF 130) | OCR "J" for "I" |
| sharp1920selections #8 | "For the present I would confine our measures…" | exact on image | p. 153 (PDF 166) | OCR "im reference" |
| washington1899future #2 | "The Negro does not object to an educational and property test…" | exact on image | pp. 144-145 (n167-n168) | page break and running head |
| washington1899future #3 | "Such laws as have been made—as an example, in Mississippi—with the" | exact on image (the fragment of #3 + #4 before "understanding") | p. 212 (n235) | the card nests "understanding" in double quotation marks, which split the quotation in two |
| washington1899future #4 | "clause hold out a temptation…" | exact on image (the remainder of the same sentence) | p. 212 (n235) | as #3; OCR "tempta tion", "decid ing" |
| washington1899future #6 | "Laws to keep the poor white man in ignorance and poverty." | exact on image | p. 210 (n233) | OCR "igno rance" |

Tally: 33 settled. Exact on image 31 (four of them span a page break; two locators were fixed for that). Wording
differs 2 (arnold #4, punctuation only; phule #4, "dfficulty"; both fixed in the card). OCR variant only 0. Not
found 0.

## Draft quotations checked against the page images (DRAFT_v4 L460-468, 560-572, 726-746)

Only the Hunter, Arnold and Lowe quotations were in scope. The other quotations in these lines (Statutes 1817,
Hmeljak Sangawa, Hansard 1807, Barakat, Toimbek, SCHUFA, GDPR) were not checked; Phule is in note N3.

| draft line | draft words and locator | source on the image | result | note |
|---|---|---|---|---|
| L462 | "downward filtration" (Hunter 1883, para. 143) | p. 88 (PDF 106): "The theory of 'downward filtration' obtained complete ascendancy" in Madras | words and para. hold | "officials preferred" goes beyond the passage. The Commission reports the theory's ascendancy in Madras, under pressure "From Bengal by its example, and from England by direct instructions" |
| L462-463 | "the light must touch the mountain tops before it could pierce to the levels and depths" (Hunter 1883, para. 143) | p. 88 (PDF 106) | words and para. hold | One speaker, the President of the University Board, in 1841, "gave expression to the popular view"; Mr Thomas "entirely disapproved of these sentiments" (same para.). The draft's "holding that" attributes the remark to officials in general |
| L568 | Arnold: "it is now found possible, by ingenious preparation, … without their really knowing how to read, write, or cipher" (Arnold 1889, p. 124) | p. 124 (PDF 144), General Report for the Year 1867 (running head on p. 125) | words and page hold | "Five years later" (1862 to 1867) holds from the running head. A near-repeat with "and cipher" is on p. 136 (1869) |
| L566-567 | Lowe: "If it is not cheap it shall be efficient; if it is not efficient it shall be cheap" (Hansard 1862, c. 229) | printed Hansard vol. 165, c. 229 (leaf n155) | words and column hold | (1) The sentence before reads "I cannot promise the House that this system will be an economical one, and I cannot promise that it will be an efficient one, but I can promise that it shall be either one or the other". "With the promise that" stands only with that hedge in view. (2) "introduced … in 1862 with the promise": the promise was made on 13 February 1862, in a statement on amendments laid after "six months' controversy" (cc. 191-192). Disraeli's reply says the statement "ought to have preceded the introduction of the Revised Code" (c. 242). The source thus places the Code's introduction before 1862's statement. The lead should check the year against a source before keeping "in 1862" |
| L729-730 | "contribute to the local cesses" … "which support the State primary schools" … "have a claim to some return for their contributions" (Hunter 1883, para. 587) | pp. 513-514 (PDF 536-537) | words and para. hold | The gloss "or local taxes" is the draft's own and sits outside the quotation marks |
| L742-743 | "open to all classes", a low-caste boy refused admission, 1858, Court of Directors (Hunter 1883, para. 589) | p. 515 (PDF 538): Despatch No. 58 of 28 April 1858; "a low caste boy who was denied admission into the Government school"; "The educational institutions of Government are intended by us to be open to all classes" | words, date and para. hold | The draft's "declared that government schools in India were 'open to all classes'" is firmer than the printed "are intended by us to be open to all classes". The order was passed "upon the Government of India's letter, dated May 20th, 1857" |
| L744-745 | "actually receive few or none of the advantages of education" … "admitted in theory" (paras. 202, 588) | p. 149, para. 202 (PDF 169): "even where their right is admitted in theory by local sentiment, low-caste boys actually receive few or none of the advant- ages of education" | words and para. hold | The source limits it to "Provinces where primary education is almost wholly built upon the indigenous system" |
| L745-746 | "a large number of Brahman boys seceded at once" (paras. 202, 588) | p. 514, para. 588 (PDF 537): "…recently sent from the regimental school at Dharwar to the Government high school, when a large number of Brahman boys seceded at once from the high school" | words and para. hold | — |

The GH drafter's report (`facets/GH.md` §5) says the Hunter paras. 143, 587 and 589, Arnold p. 124 and Lowe c. 229
quotations hold. On the images they do. Three items that report does not raise:
- the "were" / "are intended by us to be" difference at para. 589;
- the 1862 date for introducing the Code;
- the limit to indigenous-school provinces at para. 202.

## Tally

| verdict | GH (11) | GS (12) | total (23) |
|---|---|---|---|
| VERIFIED | 4 (holdsworth, richey, sharp, washington) | 6 (acostanavas, bender, hao, iapqb, lang, nama) | 10 |
| FIX | 5 (arnold, bale, kenez, lowe, phule) | 3 (ahern, mla, quigley) | 8 |
| OVERSTATED (small) | 2 (hunter, pole; both with fixes applied) | 3 (himmelreich, lee, oleart; oleart with fixes applied) | 5 |
| REJECT | 0 | 0 | 0 |

The forked worker reported ahern2026directors as "VERIFIED after its fix". Under the V-1 rule a card with an
applied mechanical fix is FIX, so it is counted under FIX here.

## What stays unverified after this pass

- The 1991 Phule edition and the draft's p. 22 (note N3).
- Richey paras. 43-46 (pp. 376-377), read in the OCR only.
- The Bale old-spelling text: the card quotes Basu's modern-spelling edition only, as it says.
- The year on the Sharp title page is faint; 1920 rests on the image reading and the scan's metadata.
- The year in which the Revised Code was introduced. The draft says 1862; the Hansard pages point earlier
  (draft table above). V-2 checked no other source.
