# QUOTE_CHECK — misses traced by hand (S8, 2026-11-05)

> [Built by Claude, 2026-11-05.] `QUOTE_CHECK.md` is generated and not edited. This file records the
> hand trace of every row it marks `not-found`.

First pass: 134 not-found, nearly all in two-column PDFs whose `-layout` text layer interleaves
columns (the S7 batches flagged this). I added a reading-order extraction (`<key>.readorder.txt`,
`pdftotext` without `-layout`) beside each of the 26 held PDFs in the local store, outside the repo.
Second pass: 17 not-found. Each traced:

| key | rows | cause | quotation stands? |
|---|---|---|---|
| tan2026impact | 10 | text-only copy (no PDF to re-extract); columns interleave and hyphens break words ("laten- cies"). Each start fragment found in the de-hyphenated text; the three longest are split mid-phrase by the other column ("adopted a cue-free interface, omitting progress indicators"; "(such as hesitation, slowed pacing, or staged disclosure of output)") | yes |
| cameron2024social, shi2026siren, stark2024animation, subramonyam2024bridging | 1 each | line/page break inside the quotation; found with whitespace collapsed | yes |
| maier2022no | 1 | sentence runs across the page break and footnote; the card says so | yes |
| maier2022no, stanton2006distributed | 1 each | parser took card prose as a quotation ("…page footers (", "missing; I quote from") | n/a |

Result: 0 quotations unsupported by the held text.

## Run 2 (`dxda-lib-2026-11b`, 2026-11-11)

[Written by Claude (Opus 5.5, lead).] `tools/quote_check.py` run on the 13 run-2 cards that carry loci
(the two abstract cards, `leveson2000intent` and `vaithilingam2025semantic`, have none). It printed
results to the terminal and did not rewrite `QUOTE_CHECK.md`. Totals: 189 found, 2 found-nospace, 3
found-partial, 5 not-found. I traced every one of the ten that were not a plain "found".

| card | n | why | supported? |
|---|---|---|---|
| lasseter1987principles, takayama2011expressing | 1 each | found-nospace: words letter-spaced for emphasis ("w h y", "w h a t") or a line break inside the quotation | yes |
| lewis2026invisible, may2003using, ribeiro2012illusion | 1 each | found-partial: the quotation crosses a page break, a figure caption or the arXiv side stamp; each card or verifier says so | yes |
| ribeiro2012illusion | 2 | not-found: the abstract's two columns interleave in both text layers, and "Disney" carries a trademark sign; the S6 verifier read both sentences on the page image | yes |
| gonzalez1996does | 1 | not-found: the scan's OCR reads "riot" for "not"; the S6 verifier read the sentence on the page image | yes |
| thomas2001applying, hoerl2015seeing | 1 each | parser took a verifier's note or a locator note as a quotation | n/a |

Result: 0 run-2 quotations unsupported by the held text. In addition, the lead re-found by hand every
locus that `../DRAFT_v1.md` quotes (scratchpad check, 2026-11-11), including Stark p. 1667 across the
page footer and Tan §5.5 in the arXiv text.

`tools/check_dois.py` on the 14 run-2 cards with DOIs: 14 ok, title match 1.00 for each. It printed
results and did not rewrite `DOI_CHECK.md`.

### Run 2, second day (2026-11-12)

`tools/quote_check.py` on `szafir2014communication`, `dragan2014analysis` and `zhang2026narrative`: 41
found, 1 found-nospace (`zhang2026narrative`, a line break inside the quotation; supported).
`dragan2013legibility` is an abstract card with no loci. `tools/check_dois.py`: 3/3 ok.

## Run 3 (`dxda-lib-2026-12`), S8, 2026-12-03 (lead, Claude Opus 5.5)

`tools/quote_check.py` over 156 cards: found 1256, found-nospace 22, found-partial 92, no-quotes 47, **not-found 200**.
22 of the 200 are on earlier-run cards and are the rows already traced above (cameron2024social, gonzalez1996does,
hoerl2015seeing, maier2022no, ribeiro2012illusion, shi2026siren, stanton2006distributed, stark2024animation,
subramonyam2024bridging, tan2026impact, thomas2001applying). **178 are on 28 run-3 cards. I traced every one; none is
unsupported.** Method: a normalised re-check (quotation marks, dashes, ligatures, soft hyphens, line-end hyphens,
manuscript margin numbers), then the share of each quotation's 6-word windows present in the text, then by eye in the
source text for anything under 90%. The text layers needed help in three ways, and the added layers sit beside each PDF,
each logged in its `provenance.txt` (PDFs unchanged):

| cause | cards | fix | result |
|---|---|---|---|
| two-column `-layout` text interleaves the columns; no reading-order layer in the folder | 18 batch-1 cards (ma2026zoro, yang2026what, bucinca2020proxy, feng2026cocoa, kazemitabaar2024improving, kim2026discoverllm, lee2024one, lima2023blaming, vallieres2016supporting, batista2026rational, wu2022ai, may2014collocating, cavez2026tellimation, colombatto2025influence, tack2026llms, gamble2016transitions, fernandes2026explaining, schimmelpfennig2025humanlike) | `<key>.readorder.txt` (pdftotext, no `-layout`) | all found; the last 10 by eye, split only by page stamps, running heads and line-end hyphens |
| publisher font encoding shifted 29 code points ("WDQFHV" = "tances"), unreadable to grep | powers2021examining, bowden2021detecting, ma2020take, wang2023watch, perry2020investigating, perry2022impact | `<key>.ocr.txt` (tesseract, 300 dpi) | all found; the last 5 by eye (OCR drops χ², reads β as "f"/"B") |
| weak or old text layers | stanton2002developing, gentner1983structure, mckendree1991film, beaudouinlafon2021generative | `<key>.ocr.txt` | all found; 4 by eye (the card prints nested double quotes as single quotes) |
| manuscript margin line numbers break the matcher | riggs2016development (10) | normalised check strips them | 14/14 found |
| quotation inside a figure image | bartosiak2026toward (4) | S6 verifier V-W5 read them on the page image | found on the image |
| quotation in a second object not on the tool's path | century2022norman (3) | the whole-book PDF, now held in `pdfs/century2022norman/book_ia/` | found |
| parser took Loci-preamble prose for a quotation | kulms2019more, parmar2022designing (1 each) | — | n/a |

`tools/quote_check.py` reads only `<key>.txt`; a later change could let it also read `.readorder.txt` and `.ocr.txt`
where present. Not done in this run (tools unchanged).

## Run 3, owed cards, S8 rerun, 2026-12-03 (lead, Claude Opus 5.5)

`tools/quote_check.py` over 160 cards: found 1566, found-nospace 31, found-partial 21, no-quotes 47, **not-found 58**.
51 of the 58 are on cards whose rows are traced above. The other 7:

| key | rows | cause | quotation stands? |
|---|---|---|---|
| zachary1986cognitively | 5 | 4 are card prose taken for quotations; 1 is locus 2, which runs across the page break pp. 26–27 (read on both page images, verbatim) | yes / n/a |
| novick2011communicative | 1 | locus 14 sits below Figure 3; the reading-order layer splits it; read on the page image of p. 5 (writer, verifier) and found whole in `pdftotext -raw` (verifier) | yes |
| garciagarcia2018seeing | 1 | card prose (the Loci note) taken for a quotation | n/a |
| carro2026human, mizrak2026social | 1 each | card prose (Loci-preamble text) taken for a quotation | n/a |

The partial match on garciagarcia2018seeing (locus 17) runs from p. 40 past the full-page Figure 25 on p. 41 to
p. 42; read on both pages, verbatim. Result: 0 quotations unsupported by the held text.

## Run 4 (`dxda-lib-2026-12b`, Gemini intake), S8, 2026-12-03 (lead, Claude Opus 5.5)

`tools/quote_check.py` over 220 cards: found 3051, found-nospace 91, found-partial 51, no-quotes 47, **not-found 134**.
58 of the 134 are on earlier-run cards and are the rows already traced above (the same keys and counts as the run-3
rerun). **76 are on 29 of the 60 run-4 cards. Each was traced at S7, in that card's `## Hand-check`; none is
unsupported.** The tool now reads every `.txt` in a work's folder, so the reading-order layers (`<key>.ro.txt`) made in
this run are on its path. Causes:

| cause | cards (rows) | quotation stands? |
|---|---|---|
| card prose (Loci note or preamble) taken for a quotation | most run-4 rows: amershi2019guidelines, zarouali2021recommended (3), yang2026realworldshop (3), popowski2026people (4), jakesch2019ai (1), guo2025vogue, cotter2022practical, bates1994role, zhu2025automated, vasconcelos2023explanations (2), trippas2024re, roethlingshoefer2026whats, purcell2025writing (2), lee2018understanding (2), holland2025influence, harteis2013intuitive, wen2026made, schelble2026human, mumaw2001analysis, ma2025effect, liu2023evaluating, liu2022will, kellij2025judging, harrison2011kineticons, devito2021adaptive, colusso2019translational | n/a |
| body font maps ff/fi/fl/ffi to "!", a double quote, "#" and "$" | mao2026how (11, with card prose) | yes: 28 of 30 loci match with the map folded back; loci 12 and 28 (statistical symbols printed as other math-italic letters) read on page images |
| ligatures dropped in the text layer | amershi2019guidelines | yes, by eye |
| split by a running head, footer, footnote or figure caption | jakesch2019ai (loci 6, 28), olszewski2024designing (§4 "debiasing" sentence), yang2026realworldshop (Finding 2 sentence, Figure 5 caption), zarouali2021recommended (loci 17, 22), yan2026anthropomorphic | yes, found in the reading-order layer with the interruption removed |

Found-partial rows on run-4 cards (30) are quotations across a page or column break, matched in halves by the writer,
the S6 verifier and, where named in the hand-check, the lead. Result: 0 quotations unsupported by the held text.

## Run 5 (`dxda-lib-2026-12c`), 2026-12-04

140 not-found overall: 134 from earlier runs (traced above) and 6 on run-5 cards, all traced at S7.
| key | misses | cause |
|---|---|---|
| gomez2024how | 1 | locus 18 split by p. 10's running head; both halves found |
| zindulka2026ai | 1 | locus 16 split by the running head; confirmed on the p. 16 image |
| konopka2026explainability | 4 | three are fragments of the card's Loci note (not quotations); one is the apology stimulus in a Table 2 cell, matched on the p. 9 image |
0 unsupported.

## Run 7 (`dxda-lib-2026-12e`), 2026-12-04

Run-7 cards: 696 quotation rows; 648 found, 6 found-nospace, 6 found-partial, 34 not-found. Every non-found row was read by eye at S7 (`hand_check/part7.md`, batches 1–5):

- inderst2012competition (17): working-paper font encoding (… = fi, ¤ = ff, ¢ = ffi, ‡ = fl); with the map applied, 35 of 35 quotations found; the rest are the card's own notes.
- yildirim2023investigating (9): ligatures rendered as U+FFFD; with ligatures mapped, 27 of 27 found.
- erlei2022for (6), biswas2026belief (3): line-end hyphens the layer drops, quotations split by a page break (each half found on its page), or the card's notes.
- zhu2026just (4): found-nospace or found-partial against the two-column layer; all resolve in the PDF reading-order layer.
- lachman1997animist (2), xiao2025streaming (2), zacks2009segmentation (1), peters2025interacting (1): the card's own notes or section headings in quotation marks.
- hur2026converting (1): split by a footnote marker across a column; verbatim (p. 950).

No unexplained problem row from run 7.

## Run 8 (`dxda-lib-2026-12f`), 2026-12-05

Run-8 cards (47): 954 quotation rows; 925 found, 8 found-nospace, 6 found-partial, 15 not-found. I read every
non-found row at S7; each is recorded under its batch in `hand_check/part8.md` (the "Quote check:" lines).

- Fragments of the cards' own notes and locator lists, caught between quotation marks (13 not-found rows):
  shaw2017stop (2), sarto2026why, torre2021replacing, grant2020objects, flabat2022experience,
  peter2025benefits, livingstone2025virtual, albadry2019possibilities, coghlan2024anthropomorphizing,
  osler2026hallucinating, jaidka2026why, and in wave 3 nasir2022questioning.
- Quotations that run across a page mark, each exact in the text: purves2012stop, gasek2013frame and
  shaw2017stop (found-partial); tillis1996actor and tillis1999art (not-found); sussman1999performing
  (found-partial).
- Text layers that run words together: so2026beyond (4 found-nospace, 1 found-partial), jaidka2026why
  (2 found-nospace), and one found-nospace row each for barker2019intersubjective and
  albadry2019possibilities.
- barker2019intersubjective (found-partial): the quotation is interrupted by the preprint's page footer.

No unexplained problem row from run 8.
