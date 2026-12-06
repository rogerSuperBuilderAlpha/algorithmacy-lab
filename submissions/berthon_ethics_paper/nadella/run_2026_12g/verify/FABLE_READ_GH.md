# FABLE_READ_GH: final read of the eleven GH cards against their sources

*Agent-written (reader R-3, stage R, Claude Opus 5.5, 3 Dec 2026). This is the "Fable read", done on Opus because
Fable is at its usage limit. The author has not reviewed it and none of the text is his. Nothing here is written for
the manuscript. R-3 drafted and verified none of these cards.*

## How each card was read

- I recomputed the sha256 of every `local_path` (all eleven match the card) and read the passage around every cited
  locator: in the PDF text layer by page for born-digital files and typescripts (Bale, Holdsworth, Kenez), and in the
  archive.org or tesseract OCR for scans, with page images where a quotation or a changed claim turned on the
  print. Images are V-2's in `verify/V2img/`, the drafters' leaf files, and one I rendered:
  `~/iit-playground/berthon_ethics_local/run_2026_12g/verify/R3img/arnold-155.png`.
- I then read the verifier's row in `VERIFY_V-2.md`, applied each OVERSTATED narrowing the page supports, and noted
  every change on the card as "Corrected by the read (R-3)".
- Verdicts: `true` (nothing changed), `corrected` (V-2 or I changed the card), `rejected` (none).

## Rows

| citekey | verdict | passages opened | what changed |
|---|---|---|---|
| arnold1889reports | corrected | Per-page text of PDF pp. 128-160 (= pp. 108-140; printed = PDF − 20); images PDF pp. 130, 131, 135, 144, 145, 156, 157 (V-2) and PDF p. 155 (rendered by R-3). | V-2's four fixes stand. **R-3:** the failure-rate note gave two of p. 135's three years and called the series "moving little". The image shows 13 (1866-7), 14.56 (1867-8) and 11.3 per cent (1868-9; OCR "llo"). Arnold reads the gradation as "the degrees of difficulty in teaching by rote" (pp. 135-136). Note rewritten to the page. |
| bale1546first | corrected | Editorial note PDF pp. 2-4 (= pp. ii-iv); PDF pp. 5, 30-33, 47-49 (= eds. pp. 24-27, 41-43), text layer; V-2's renderings of PDF pp. 47-48. | V-2's two fixes stand. **R-3:** (1) the bracket convention the Summary describes is on p. iv, outside `pages_read` (which gave i-iii); corrected to i-iv. (2) The March 1545 quotation is wholly on ed. p. 24 (bracket "[1v]"), not pp. 24-25. (3) The edition prints "Christopher dare"; noted. |
| holdsworth1920press | corrected | Per-page text layer of all 18 pages (printed = PDF + 840); read pp. 841-851, 853, 855-857. | All quotations hold on the pages given. **R-3:** (1) "registration ... became the first form of copyright" narrowed to p. 844 ("an incontestable title"; "tended to give clearness and precision to the idea of literary property or copyright"). The other root is crown patents, the "double origin" (p. 849). p. 844 added to `pages_read`. (2) The 1695 lapse: pp. 855-856 give the Commons' eighteen reasons, "said to have been drawn up by Locke". They cover the Act's absurdities, the oppression it allowed, individual freedom, authors and learning. The card had "complaints by authors and scholars" and "commercial and learned grounds". Summary and counter-evidence narrowed. Holdsworth dates the Commons' refusal 1694; his notes cite Journals of April 1695. |
| hunter1883report | corrected | OCR of para. 143 (lines 13855-13895); V-2's page image of p. 517 (PDF p. 540), whole. | **V-2's OVERSTATED narrowing applied**, confirmed on the image: para. 591 does not make the right conditional on low castes asking. It says the right "must be firmly maintained" where they "seek an entrance into the cess-school" and advises against urging it on the indifferent. Added from p. 517: cess-funded schools "must be regarded as open to all tax-payers"; rural objectors feared education would lead low castes to seek "emancipation from their present servile condition". The card's note that para. 591 was "OCR only" contradicted its Key facts and has been rewritten. |
| kenez1980origins | corrected | Per-page text layer, PDF pp. 1-51 (printed = PDF − 2), with full reading of pp. 19, 24-27, 36-39, 41-42. | V-2's fix stands. **R-3:** the Summary said Lenin's 1918 article "turned" newspapers from debate to production reports. On p. 42 Kenez says "It would be naive to think that the Soviet press developed as it did because editors followed the advice of the founder of the system. But Lenin's article was prophetic". Narrowed. |
| lowe1862revised | corrected | Hashed HTML text, whole debate searched; columns 191-192, 215-216, 226-230, 241, 245-246, 251-252 read with speaker attribution. | V-2's fix stands. **R-3:** (1) the Summary's "wholly on the individual examination" goes past the source. Lowe rejects giving half the grant on the inspector's report (cc. 215-216), and schools still earn "a penny for each attendance" (c. 226). Narrowed. (2) The "stimulated" quotation is now located at c. 215 (V-2's note). (3) Added a dating note from this source: the Code was "laid on the table on the 29th of July" of the previous session (c. 252). |
| phule1873slavery | corrected | Images PDF pp. 15, 28, 31 (= Preface pp. 1, 14, 17), V-2's renderings. | V-2's [sic] fix stands. **R-3:** labels only. The p. 1 epigraph, the p. 15 opening and the p. 17 quotation are exact on the images and are relabelled from OCR-only. The p. 14 revenue paraphrase holds ("contribute little or nothing to the state's exchequer"). |
| pole1815history | corrected | Images PDF pp. 31, 62 (= pp. 25, 56); OCR searched for "poor-rate", "rates", "provident". | **V-2's OVERSTATED narrowing applied**: "poor-rates" is in neither the OCR nor pp. 24-25. p. 25 reads "will not then be so dependent on the more provident members of society ... for the comforts or necessaries of life". Summary now uses V-2's wording. The pp. 24-25 and p. 56 items are relabelled after reading the images. |
| richey1922selections | true | Image of p. 375 (leaf401.jpg), whole; hashed OCR, pp. 374-377 (lines 21401-21600), paras. 34-47. | None. Paras. 39-40 are exact on the image. The OCR of paras. 43-46 supports the Summary on vernacular and indigenous schools. The drafter's "unverified on the image" labels for paras. 39-40 are now outdated; V-2's note on the card already records the image check, so I left the card unchanged. |
| sharp1920selections | true | Image of p. 152 (PDF p. 165), whole; OCR searched for "Europe", "universit", "zillah". | None. Both Auckland quotations are exact on p. 152. The Summary's "citing European systems that built universities first" is on p. 152 ("In the European States ... a complete series of Universities"). |
| washington1899future | corrected | Hashed OCR, pp. 136-149 by printed folios; V-2's image reading of pp. 143-145, 210-212. | **R-3:** the Summary had "property, education and character before political agitation". The open letter (p. 142) reads "property, intelligence, and character, as the necessary bases of good citizenship, rather than to mere political agitation". Replaced with the source's words, labelled OCR-only (p. 142 not imaged). |

Tally: true 2, corrected 9, rejected 0.

## Check run after the edits

For each of the eleven cards: front matter intact, `verified` set, and an even count of double quotation marks.
I did not run `tools/precheck.py`, because it would overwrite `PRECHECK_ALL.tsv`. Every new quotation I added was
read on a page image or in the hashed text, at the locator given.

## The Revised Code: when was it introduced?

**Answer:** in 1861. The Revised Code is the Minute of the Committee of Council on Education dated 29 July 1861,
laid before Parliament that day. Its operation was suspended until after 31 March 1862. On 13 February 1862 Lowe
laid amendments to it. On Lowe's own reckoning, the first examinations under it could not take place until after
29 July 1862, and the Minute would come into operation after 31 March 1863. "Introduced ... in 1862" is wrong for
the Code's introduction. 1862 is right for Lowe's "cheap ... efficient" promise (13 February 1862, c. 229) and for
the amended Code.

Sources and locators:

1. **HC Deb 13 February 1862, vol. 165** (the card's hashed file, `GH/lowe1862revised/lowe1862.html`, sha256
   98334d64…):
   - Lowe, c. 252: "The Code was laid on the table on the 29th of July, seventeen days after I made the speech",
     citing "[3 Hansard, clxiv. 734.]".
   - Lowe, c. 251: "The first examinations under the new Code could not take place until after July 29, 1862".
   - Lowe, c. 226: "when this Minute comes into operation, which will not be till after the 31st of March, 1863".
   - Lowe, cc. 191-192: the papers are "the projected amendments on the Revised Minute".
   - Disraeli, c. 242: "This statement ought to have preceded the introduction of the Revised Code".
   - Disraeli, c. 246: the papers were "laid on the table the very day when the prorogation was announced".
2. **HC Deb 11 July 1861, vol. 164, cc. 719-69**, "Supply—Civil Service Estimates". Fetched by R-3 from
   https://api.parliament.uk/historic-hansard/commons/1861/jul/11/supply-civil-service-estimates and saved to
   `~/iit-playground/berthon_ethics_local/run_2026_12g/verify/R3_revisedcode/` (sha256 0850b84d…). Lowe, cc. 733-734:
   "What we propose to do will be embodied in a Minute which will be laid on the Table as soon as possible";
   "the grants will be subject to reduction upon failure in reading, writing, or arithmetic". This is the speech
   Lowe cites in 1862. The 1862 quotation of it has "and arithmetic" and "laid on the table"; the 1861 text has "or
   arithmetic" and "Table".
3. **Papers relating to the Revised Code of the Committee of Council on Education, Parts I-IV** (House of Commons,
   1862). archive.org `india.history.resource.112431`, OCR saved to `R3_revisedcode/pp/pp_djvu.txt` (sha256
   07a17c82…). Memorials of autumn 1861 name the "Minute of July 29th, 1861" whose operation "is to be suspended
   until after the 31st of March 1862" (OCR line 461, about p. 12). A memorial dated at Edinburgh, 2 October 1861,
   names the "Minute of Committee of Privy Council on Education, dated Whitehall, 29th day of July 1861" (line 1218,
   about p. 20). Another names "the Revised Code (29th July, 1861)" (line 1563, about p. 33). OCR only: page
   numbers are inferred from running heads and the images are not checked (UNVERIFIED on image).
4. **Kay-Shuttleworth, *Letter to Earl Granville, K.G., on the Revised Code of Regulations contained in the Minute
   of the Committee of Council on Education dated July 29th, 1861*** (Smith, Elder, 1861). archive.org
   `lettertoearlgra00shugoog`, title page in the OCR saved to `R3_revisedcode/ks/ks_djvu.txt` (sha256 2c336340…).
   OCR only (UNVERIFIED on image).

UNVERIFIED and not settled here: when the amended Code was finally sanctioned in 1862, and how it was received in
Parliament after 13 February. No source read this session gives the date. All fetches used the generic user agent
`research-fetch/1.0`. I left the draft unedited.
