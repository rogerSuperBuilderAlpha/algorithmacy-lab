# FABLE_READ_GS: the final read of the twelve GS cards (run_2026_12g)

*Agent-written by reader R-4 (Claude, Opus 5.5), 3 Dec 2026. The read was done on Opus in place of Fable, because
the Fable model is at its usage limit. The author has not reviewed it and none of the text is his. R-4 drafted and
verified none of these cards. Nothing here is written for the manuscript.*

## How each card was read

- **File.** R-4 recomputed the sha256 of the file at `local_path` for all twelve cards. All twelve match.
- **Text.** For each PDF (Ahern, Lang, Lee, Oleart, Quigley), R-4 made its own per-page extraction with `pdftotext`,
  one file per PDF page with whitespace normalised. These are scratch files outside the repo. For the saved web
  pages, R-4 read the drafter's tag-stripped `.txt` and searched the `.html` where the text was not enough (the
  Hao formats block). R-4 read the Acosta-Navas preview as an image.
- **Order.** R-4 read each card against its source first, then V-2's row in `VERIFY_V-2.md`.
- **Library.** `LIBRARY_L.md` rows 71-72: there was no subscription access to Nama 2026b (`nama2026from`) or to
  Himmelreich, so both stay abstract-only. Neither card carries a quotation from the work's body.
- **Locators.** "Opened" lists only the pages and passages R-4 read itself.
- `verified` values: `true` means nothing changed. `corrected` means V-2 or R-4 changed the card, and the card
  says what under Critical notes. `rejected` means the card was moved to `cards/_rejected/`. No card was rejected.

## Rows

| citekey | verified | passages opened (file, locator) | what changed |
|---|---|---|---|
| acostanavas2026ethics | corrected | `firstPage.jpg`, p. 179 entire (image); `landing.txt` (online date 10 March 2026; "An abstract is not available…") | Summary called the "engineering approach" the reviewer's own term. On p. 179 it is the book's term, set in quotation marks and tied to chapters 1-3 (V-2 had raised this as optional). Reworded as paraphrase, and the card still carries no quotation. Every other paraphrase matches the image. V-2: VERIFIED |
| ahern2026directors | corrected | `ahern_cfl.pdf` pp. 1, 2, 3, 11 (to the foot), 12 (head), 16, 17, 18, 20, 21 (conclusion, declarations) | No change by R-4. V-2's FIX stands: the p. 17 sentence follows "Under this school of thought" and is cited to Rees & Briône (2024). All 8 Key-fact quotations are exact on the pages given. The four models and "common law world" are on p. 3, and the "AI washing" sentence is on p. 11. The closing sentence on p. 21 is exact |
| bender2025ai | corrected | `uw.txt` entire (event notice, l. 117-121); `SOURCE_URL.txt` (403 and 404 logged); `oleart2026how` p. 19 | Summary and one Key fact said the UW page describes the book. Its sentence has "Bender and Hanna" as subject, inside a notice of their 21 Oct 2025 lecture. Reworded. The Oleart p. 19 mention is confirmed. Open Library record not saved, so R-4 did not re-open it (V-2 did). V-2: VERIFIED |
| hao2025empire | corrected | `landing.txt` l. 300-380 (formats, description, Product Details); `landing.html` (format list with ISBNs); `oleart2026how` pp. 6, 19 | **Record error.** The card gave ISBN 9780593657522 as the hardcover's. On the page that ISBN is the paperback's (Penguin Books, 19 May 2026). The hardcover is 9780593657508 (Penguin Press, 20 May 2025). Venue, record_check and Key fact are corrected. The description paraphrases match. The searches for "300" interviews and "Venezuel" stay not found. V-2: VERIFIED |
| himmelreich2023against | corrected | `landing.txt` l. 33-36 (abstract entire); declarations area searched | Applied V-2's OVERSTATED narrowing: "cost most for those with least time" and "miss harms that experts and administrators would catch" are not in the abstract. The note now paraphrases objections 2-4 as the abstract states them, with no quotation. The saved page also carries some footnotes, which the card does not use. Abstract-only per LIBRARY_L |
| iapqb2026proving | true | `page.txt` entire: In one minute; §§1-6; refs [1]-[20]; About this report; footer (fees, registration) | Nothing. All 9 quotations are exact under the sections given (§2 l. 29-34; §3.1 l. 44-45; §3.2 l. 54; §3.4 l. 66-68; §6 l. 102; About l. 172-173). The corroborating card `europeancommission2026ai` carries the same two Q&A sentences (its Key facts). V-2: VERIFIED |
| lang2026ai | true | `6753.pdf` pp. 1, 2, 4, 5, 6, 7, 9, 10 entire; whole file searched for "fund", "grant", "acknowledg" (0 in the body) | Nothing. All quotations are exact (pp. 2, 6, 7, 9, 10). The counts 469/210/259/193/662 are on p. 4. Google "does not cover" D8 (p. 6), and D9 is "Not covered" in Table 1 (p. 7). "Complementary" is a fair paraphrase of "Each view remains incomplete without the other" (p. 9) and "combine" (p. 10). V-2: VERIFIED |
| lee2026google | corrected | `ICLS2026_2285-2296.pdf` pp. 2285 (affiliations), 2286, 2287, 2288, 2289, 2290, 2291, 2292, 2293, 2294 (head) | (1) **V-2's OVERSTATED ground is wrong.** P. 2293 does say "Many of the students who participate are (1) low-income, (2) first-generation college students". The card's "for low-income students" was still too broad. It now says "many", quotes the course's aim, and keeps V-2's point about the council's mission. (2) "unplugged lessons for places without electricity or internet" now reads "'unplugged' activities where access … varies" (p. 2289). All 11 quotations are exact. Six of the 22 authors are at Google, as the card says |
| mla2026ai | corrected | `page.txt` l. 27-67 entire (P1-P13, Q1-Q6); searched "affected", "record", "recourse", "contest", "automat" (0 each), "decision" (1) | V-2's three fixes stand. R-4 made three more changes. (1) The Summary's "February 2026"/"March 2026" are now marked as inferred: the essay gives months only, and V-2 had noted this without changing the card. (2) "twentieth-century" was wrong for Obama 2016 and Laura Bush, so it now reads 1955 to 2016. (3) The remedy note adds the calls on policy makers (P1) and decision-makers (P12). Its conclusion stands. All quotations are exact |
| nama2026from | true | `landing.txt` l. 18-19 (date, article 299), l. 30-31 (abstract entire), l. 169 (reference to "Agentic Literacy Debt", "forthcoming"), l. 234-246 (affiliation, competing interests); searched "citizen", "patient", "consumer" | Nothing. Every paraphrase matches the abstract, and there is no quotation. The "second paper" order is supported by the reference list ("forthcoming") and by the online dates (6 May vs 12 May 2026, the latter from `nama2026agentic`'s venue line). The novelty bearing matches the abstract's "system design must compensate rather than push the burden further onto them" without going past it. Abstract-only per LIBRARY_L. V-2: VERIFIED |
| oleart2026how | corrected | `policyreview-2026-3-2111.pdf` pp. 1 (dates), 3, 6, 8, 9, 11, 12, 14, 16 (Table 1), 18, 19, 20, 21 (note); reference list pp. 22-25 for the Oleart/Flores Moleón entries; whole body searched for "literacy" (pp. 14, 16 only) | V-2's two FIXes stand. R-4 made four more changes. (1) Applied V-2's narrowing of "second 2026 paper", confirmed in the reference list (*Social Sciences* 15(7) 430; *EJRR* doi 10.1017/err.2026.10123). (2) "technosolutionism on steroids" is attributed to the EJRR paper, as on p. 20. (3) "AI literacy appears once" now also counts the Table 1 cell (p. 16). (4) The date "8 July 2026" for the amending regulation came from outside this article. It is now attributed to `iapqb2026proving` ref. [2] and labelled UNVERIFIED. All other quotations are exact |
| quigley2021naming | corrected | `paper.pdf` pp. 41 (head), 42, 43, 44, 45 entire; reference list p. 46 searched | V-2's FIX (p. 58, not pp. 58-60) stands. **R-4 found a quotation error:** the Beder Key fact put "It is still" inside quotation marks, but neither Quigley nor Beder wrote those words. It now quotes Beder's sentence as printed on p. 42. The Pole (p. 43), Coolidge (p. 44) and proposal (p. 45) quotations are exact. "Curricula on social structures and rights" is on p. 45, in the last bullet |

## Notes for the lead

- **Lee.** Do not apply V-2's corrected wording for lee2026google as written. Its stated ground ("does not call
  the students low-income") is contradicted by p. 2293. The card now carries the narrower, sourced version.
- **Hao.** Any reference-list entry for the 2025 hardcover needs ISBN 9780593657508, not 9780593657522.
- **Oleart, MLA.** Two items stay UNVERIFIED on these cards: the Omnibus regulation's date (Oleart) and the year of
  the February and March federal items (MLA). Check both against the primary record before use.
- **Abstract and secondary cards.** Acosta-Navas, Bender, Hao, Himmelreich and Nama carry no quotation from the
  work's body. Read on the page, the quotation marks on those cards hold only the cards' own former wording,
  catalogue data, or other cards' sources.

## Tally

| verified | Count | Cards |
|---|---|---|
| true | 3 | iapqb2026proving; lang2026ai; nama2026from |
| corrected | 9 | acostanavas2026ethics; ahern2026directors (V-2 only); bender2025ai; hao2025empire; himmelreich2023against; lee2026google; mla2026ai; oleart2026how; quigley2021naming |
| rejected | 0 | none |
