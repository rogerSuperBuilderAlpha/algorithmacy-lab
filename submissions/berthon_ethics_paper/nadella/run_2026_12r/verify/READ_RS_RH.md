# READ_RS_RH: final read of the nineteen RS and RH cards (run_2026_12r)

*Agent-written by reader R-3 (Claude, Opus 5.5), 4 Dec 2026. The author has not reviewed it and none of the text is
his. R-3 drafted and verified none of these cards. R-3 did all of the work itself; no subagent was used. Nothing here
is written for the manuscript.*

## How each card was read

- **File.** R-3 recomputed the sha256 of the file at `local_path` for all nineteen cards. All nineteen match.
- **Text.** For each PDF (Balán, Knaus, Domínguez, Maas 2022, Maas 2025, Lazar, Pi, Gluschenko, Phule), R-3 searched
  every quoted string page by page with its own `pdftotext` script. That script and its page renderings are scratch
  files in `/tmp`, outside the repo. For the text files (Branch, Castillo Gómez, Kallaway, Murdoch OCR, Hansard,
  Phule transcription, the two abstracts), R-3 searched with whitespace normalised. It read the passage around each hit
  and mapped it to the printed folio, footer or column anchor.
- **Images.** R-3 read these images itself:
  - the decree, both pages (`su1919_pdfpage846.jpg`, `…847.jpg`), plus V-2's zoom of the age range;
  - Gluschenko p. 250, rendered by R-3 from `doc.pdf`;
  - the *Globe*, col. 1 and the date headers of leaves n291 and n421, cropped by R-3;
  - Antonio, leaves n344 and n345;
  - Murdoch p. 162 (V-2's rendering of n172).
- **Order.** R-3 read each card against its source first, then V-2's row and the precheck NOT FOUND table in
  `VERIFY_V-2.md`, then LIBRARY_L.
- **Library.** `LIBRARY_L.md` §3 (Murray 1929, HathiTrust): the seven-quality list is Murray's own wording at p. 177,
  and his critique is at p. 180. R-3 applied this to `murdoch1912duties` and `kallaway2022knowledge`, cited it as the
  lead's snippet reading, and did not treat it as a page-image check. The other items LIBRARY_L did not attempt (Phule
  page image; Shapiro, Ivic and Nama full texts) remain open.
- **Draft lines.** R-3 read DRAFT_v6 (read only) at L86-108, 194-225, 248-258, 268-274, 278-285, 294-304, 309-347,
  383-389, 428-436, 578-581, 600-610, 708-731, 732-740, 760-774, 794-800 and 818-842, plus the bibliography lines for
  Branch, Kallaway and Phule.
- **Precheck.** R-3 did not run `tools/precheck.py`, because it would rewrite `verify/PRECHECK_*.tsv`, which R-3 may
  not edit. R-3 instead imported its `front`, `BASIS` and `SECTIONS` in a read-only script. All nineteen cards parse,
  carry valid tags, match their hashes, and have Bearing and Draft lines.
- **`verified` values.** `true` means nothing changed. `corrected` means the card changed, and its Critical notes end
  with an R-3 bullet saying what changed. `rejected` would mean the card was moved to `cards/_rejected/`. No card was
  rejected.

## Rows

### RH (10)

| citekey | verified | passages opened (file, locator) | what changed |
|---|---|---|---|
| snk1919dekret | corrected | Both page images, entire (pp. 845-846); `snk_8_zoom.png` | V-2's FIX applied: para. 1 now cited pp. 845-846 ("желанию." is on p. 846). All 7 Russian quotations are exact on the image, and the digit is 8. Added V-2's reading of the decree's wording: повинность in para. 3, обязанность in para. 7, "обязано обучаться" in para. 1. This sharpens the para. 8 question and does not settle it |
| gluschenko2015sovetskiy | true | p. 250 (R-3 rendering) entire; p. 248 text | Nothing. "от 6 до 50 лет" is outside quotation marks, «обязано обучиться …»⁷ is exact, and so are nn. 6-7. The 35/50 sentence is on p. 248 [Соломатина, 2013. С. 155]. Bhola p. 40 is taken from the held run_2026_12 card. V-2: VERIFIED |
| congress1866globe | corrected | n291 col. 1 and header ("180 … January 10,"); n421 col. 1 and header ("January 18,") | All 7 quotations are exact on the images. Branch's citation is now given in his printed form, (USHR, “39th Cong., 1st Sess.” 180). Which motion "this proposed restriction" names is labelled UNVERIFIED |
| branch2015mockery | corrected | paper.txt pp. 44, 45, 48, 59, 63 (footers) | V-2's two FIXes applied: Cowan's speech is dated 13 December 1866 (p. 44), not 1864, and the citation form is corrected. **R-3 found a tension in Branch.** He labels the Cowan debate "39th Cong., 1st Sess." 84/101, but in the 1st-session volume p. 180 is already 10 Jan 1866, and that volume's OCR has neither of Cowan's phrases. The Globe locus for Cowan is UNVERIFIED. The draft has struck Cowan (L254-255) |
| hansard1807poorlaws | corrected | poorlaws.html column anchors cc. 876, 877, 881, 884, 917; June text cc. 801-803 | All quotations are exact at the columns given. The card's "error 6" was the tag number (E6); in DRAFT_v6 docility is error 5 (L335). The wording and Draft lines now read L335-342. Milton's "lower order" and Whitbread's restatement of it both sit in c. 801 |
| murdoch1912duties | corrected | OCR whole (normalised search); p. 162 image (V-2's) | Per LIBRARY_L (lead's snippet reading), the list is Murray's words at p. 177, and his p. 180 critique is added. Murray says *My Duties* has a Khama chapter. "Khama" does not occur in the 1912 OCR (OCR search only), so the Lovedale book was probably a different edition. p. 162 also teaches reverence for authority, which qualifies the counter. All quotations are found in the OCR |
| kallaway2022knowledge | corrected | source.txt pp. 62-63, n. 60 entire | Per LIBRARY_L: "Murray 1929 blocked, words' author unknown" is replaced by Murray p. 177 (lead's snippet reading). Murray has a comma before "and obedience"; Kallaway does not. The Bearing is narrowed to match. The file runs to p. 81, as the draft's bibliography (44-81) has it |
| antonio1672bibliotheca | corrected | n344 (p. 337) and n345 (p. 338) entire; tomus I OCR | V-2's Summary FIX is confirmed on p. 338 and applied: the Gynaeceum lists women whose learning "posteritas celebrat" without a written work. V-2's V/U note is added. The imprint is confirmed by archive.org metadata only. The tomus I quotation is OCR only ("dodis fuum Gynaceum"), and its normalisation is labelled UNVERIFIED |
| castillogomez2024writing | true | paper.txt pp. 23, 25-27, 33; n. 4; translator note | Nothing. All quotations are exact; the n. 4 Latin divergences are as carded. V-2: VERIFIED |
| phule1991slavery | true | slavery_retype.txt; PDF pp. 50-52 footers | Nothing. The passage is on PDF p. 51 (footer "50"). The 1991 page stays UNVERIFIED. V-2: VERIFIED |

### RS (9)

| citekey | verified | passages opened (file, locator) | what changed |
|---|---|---|---|
| balan2026skills | corrected | balan.pdf: every quoted string located by page (pp. 1, 3, 6-10) | The quotations are all exact. Draft lines only: "344-348 (error 5)" was a tag/draft mismatch. E5 is DRAFT_v6's error 4, whose Microsoft paragraph is L321-325, so that line is added. L344-347 is kept and labelled error 5, and Table 1 is located at L578-581. V-2: VERIFIED |
| knaus2025why | true | PDF pp. 1, 4, 11 (pp. 473, 476, 483) | Nothing. V-2: VERIFIED |
| dominguez2023responsible | true | pp. 1, 2, 4 (layout file, Table 1), 5, 6, 11 | Nothing. "decision- making" is the print's own form. V-2: VERIFIED |
| maas2022machine | corrected | PDF pp. 1, 3, 5-7 (pp. 1493-1499) | V-2's optional fix applied: "Her" → "Maas's", since the source gives no pronoun. All 13 quotations are exact |
| lazar2024automatic | corrected | preprint pp. 1, 12-14, 16 | V-2's OVERSTATED item applied. p. 16 says the 'how' and 'who' standards "do not always apply with equal force" and "matter most when the stakes are high …". It does not mention "ordinary commercial decisions". All quotations are exact (preprint, not the version of record) |
| maas2025making | true | PDF pp. 1-2 (pp. 32-33) | Nothing. "no recourse available to them" was read in context (participation). V-2: VERIFIED |
| pi2026push | corrected | PDF pp. 1, 2, 7, 8, 9, 10, 13, 15 | V-2's FIX applied: "tool provider" → "technical vendor" (p. 8, C15). **R-3 found a locator error:** the abstract quotation is on PDF p. 2, not p. 1, because p. 1 is the author list and figure. Corrected |
| shapiro2026metacognitive | true | abstract_openalex.txt entire | Nothing. Abstract only, as labelled. V-2: VERIFIED |
| ivic2026building | corrected | pubmed_abstract.txt entire | V-2's FIX applied: "long-standing health-literacy authors" (guard 1) is replaced by the PubMed affiliations as printed |

## The 31 precheck NOT FOUND rows

R-3 accepts V-2's settlement for the rows on these cards. R-3 itself saw the following on the page or in the file:
- Antonio 1, 2, 3, 5, 7: on the images.
- Congress 5, 6: on the n291 crop.
- Gluschenko 4, 5: on R-3's p. 250 rendering.
- Castillo Gómez 1 and Domínguez 4: in the text and layout files.
- Branch 5: now in Branch's printed form.
- snk: the five English renderings and the Kallaway artefact are not source quotations, as V-2 says. R-3 checked the
  Russian behind each rendering on the decree images.

## Notes for the lead

- **Murray (L339-340).** Both cards now say the seven-quality list is Murray's own wording (p. 177), on the strength
  of LIBRARY_L's snippet reading. LIBRARY_L itself notes OCR marks, so check the wording on the page image (scan
  #209) before the draft quotes it. Kallaway's version drops Murray's comma before "and obedience". Murray's remark
  that *My Duties* has a Khama chapter suggests the Lovedale book was an African edition, unlike the 1912 Indian text
  read here.
- **Tag numbers vs draft numbers.** The run's E-tags are offset from DRAFT_v6's error numbers from E4 onward. For
  example, E6 (docility) is the draft's error 5, and E5 (selective provision) is its error 4. R-3 corrected two cards
  that mixed the two (hansard, balan). Other run reports, including LIBRARY_L's "supports error 6", should be read as
  tag numbers.
- **Cowan's date.** If the Cowan sentence returns to the draft, its Globe locus needs checking. Branch's "13 December
  1866" and his "39th Cong., 1st Sess." do not fit together.
- **Boutwell's "this proposed restriction"** and the **1991 Phule page** stay UNVERIFIED. So do **"c. 1648"** for the
  Gynaeceum, the **1920 Gosizdat pamphlet**, and the version of record for **Lazar** and **Pi**.
- **Para. 8 of the decree.** DRAFT_v6 L737's "up to criminal liability" is Gluschenko's reading. The decree's own
  wording (повинность for the teachers' duty, "обязано обучаться" for the learner) leaves open whether para. 8 reaches
  the learner.

## Tally

| verified | Count | Cards |
|---|---|---|
| true | 7 | gluschenko2015sovetskiy; castillogomez2024writing; phule1991slavery; knaus2025why; dominguez2023responsible; maas2025making; shapiro2026metacognitive |
| corrected | 12 | snk1919dekret; congress1866globe; branch2015mockery; hansard1807poorlaws; murdoch1912duties; kallaway2022knowledge; antonio1672bibliotheca; balan2026skills; maas2022machine; lazar2024automatic; pi2026push; ivic2026building |
| rejected | 0 | none |
