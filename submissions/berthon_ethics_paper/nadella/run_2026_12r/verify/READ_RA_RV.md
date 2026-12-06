# READ_RA_RV: the final read of the twenty RA and RV cards (run_2026_12r)

*Agent-written by reader R-2 (Claude, Opus 5.5), 4 Dec 2026. The author has not reviewed it and none of the text is his.
R-2 drafted and verified none of these cards, did all the work itself and spawned no agents. Nothing here is written
for the manuscript.*

## How each card was read

- **File.** R-2 recomputed the sha256 of the file at `local_path` for all twenty cards. All twenty match. R-2 also
  hashed the sibling files that cards rely on: `humlum.xml` (f43660bc…, matches record_check), `roodman.txt`
  (2082f140…, matches) and `roodman.html` (dcfd1a68…, not hashed on the card), and the Cabinet Office outline
  `cao2025outline/doc.pdf` (31544306…, matches japan2025act's record_check).
- **humlum.pdf.** In `RA/humlum2025unequal/` this file is 1,817 bytes of HTML titled "Preparing to download ..."
  (sha256 3759219e…), fetched from the PMC PDF link that is the first line of SOURCE_URL.txt. It is not the article.
  The card's sha256 is of `humlum.txt`, text extracted from the Europe PMC XML, and every quotation stands in both the
  .txt and the .xml. So the basis holds and needs no downgrade. The card now says what it rests on, and that no PDF
  page numbers exist for it.
- **Text.** For each of the thirteen PDFs R-2 made its own per-page extraction with `pdftotext -raw`, one file per
  PDF page. Where the raw text dropped spaces or split columns (Nigeria; Chile principle 1), R-2 read `-layout` text
  instead. These are scratch files under `/tmp/r2/`, outside the repo. For the web, XML and HTML sources R-2 read the
  saved text (ms.txt, dsit_report.txt, trial.txt, humlum.xml, roodman.txt, page.txt for both Chinese guides) and
  parsed `law_ja.xml` by Article.
- **Quotations.** A script pulled every double-quoted string from each card body and searched it in the hashed file,
  page by page for PDFs, after normalising quotes, dashes, line-end hyphens and whitespace. A second pass ignored
  spaces. R-2 read every hit's page in context and every miss by hand. The CSET English quotations on
  jcwyh2025shiyong were located page by page in the CSET PDF (`berthon_ethics_local/run_2026_12/P1/moe2025guide/`),
  and the Japan outline quotations in `cao2025outline/doc_paged.txt`.
- **Images.** R-2 rendered Yurrita p. 9 and read its statistics on the image.
- **Precheck.** `tools/precheck.py RA --no-net` and `RV --no-net` were run on a copy of the run in `/tmp/r2/runcopy/`,
  so nothing was written to `verify/`. Result: 0 field issues and 20/20 sha256 match. The only NOT FOUND rows are 9
  quotations from companion files (6 CSET on jcwyh2025shiyong, 3 outline on japan2025act), and all 9 are on the
  pages the cards give. An earlier `--help` call wrote an empty `verify/PRECHECK_--help.tsv` (header only). R-2
  deleted it at once.
- **Order.** R-2 read each card against its source first, then V-1's row (RA) or V-2's row (RV). Each FIX or
  OVERSTATED item was applied only after R-2 confirmed it on the page.
- **DRAFT_v6.** Read only. R-2 read L27, L232-236, L287-292, L334-349, L559-641, L682-709 and L868-882 against
  each card's Bearing and Draft lines. The card tags use run_2026_12 PLAN §4's fourteen-error numbering, which runs
  one ahead of DRAFT_v6's thirteen errors from error 3 onwards (tag E13 = DRAFT_v6 error 12). The cards are
  consistent with that.
- **Library.** LIBRARY_L §4 (Are 2024, abstract and introduction) applies to no card here. are2024dysfunctional was
  BLOCKED and replaced, so it has no card in RA.
- `verified` values: `true` means nothing changed. `corrected` means a verifier or R-2 changed the card, and each card
  ends with a "Reader R-2" paragraph under Critical notes saying what changed and on which pages. No card was
  rejected.

## Rows

| citekey | facet | verified | passages opened (file, locator) | what changed |
|---|---|---|---|---|
| stephany2026ai | RA | corrected | `stephany.pdf` pp. 1-3, 6, 8-10, 19, 39 | V-1's three FIXes applied. (1) Two locators move from p. 2 to p. 3. (2) The treatments are in §2.2 "Experimental Design", p. 6, not §3.1, p. 8. (3) The country question is settled by Table D.1 on p. 39: UK 921, US 729, Germany 58, missing 17. R-2 also added the Oxford University certificate example (p. 6). The title page gives **all three** authors the Oxford Internet Institute affiliation (V-1 said the first two). All 12 quotations are exact |
| microsoft2024ai | RA | corrected | `ms.txt` l. 20-262; `ms.html` searched | The "Business Leaders" definition is at l. 239, not l. 240. Added the report's l. 102 gloss of "AI aptitude" ("the skills to use generative AI tools like ChatGPT and Copilot"). LinkedIn's ownership stays UNVERIFIED, since neither saved file states it. V-1: VERIFIED |
| galeano2025degrees | RA | corrected | `galeano.pdf` pp. 1, 2, 6, 10, 11 | V-1's OVERSTATED (small) applied. (1) The Summary said the skills were "not general AI literacy". P. 11 says 55 skills were added by keyword search, "generative" among the terms, so it is not shown either way. (2) 427.6 million is on p. 10. (3) "prompt" occurs once, as "has prompted". (4) Wilson's "test of opportunity" was misapplied to Stephany's reading, so the sentence is reworded |
| rcrobodebt2023report | RA | corrected | `vol1.pdf` PDF pp. 22, 30-35 (printed xvi, xxiv-xxix, folios read) | **R-2 found:** the Summary's "(2015-2019)" is not in the pages read. P. xxiv says the scheme had pilots in 2015, was rolled out in September 2016 and "continued in various iterations for four years", and the card now follows that sentence. R-2 also added that the court outcomes come from the Commission's account (V-1 N1). All 20 quotations are exact. V-1: VERIFIED |
| tk2020ongekend | RA | corrected | `tk.pdf` pp. 6, 7, 11, 19, 26, 57 | V-1's OVERSTATED (small) applied. The Raad van State holding is now given as the committee's account, with the October 2019 reversal (p. 26). "The press" is dropped as a redress route, and p. 7's "nog niet rechtgezet" is added. R-2 added from p. 26 that 280 of 287 CAF 11 parents were compensated by 24 Dec 2019. All 11 Dutch quotations are exact |
| vaccaro2021contestability | RA | corrected | `vaccaro.pdf` pp. 318:1-2, 5-6, 18-19; `yurrita.pdf` pp. 3, 14, 18 | V-1's FIX applied: Yurrita's [93] is Vaccaro, Sandvig & Karahalios 2020 (doi 10.1145/3415238), and this paper is [94] (p. 14). **R-2 found:** Draft lines tied L289-291 to "record and recourse", but L289-291 concerns a voice faulting the person for not understanding. It now reads "no direct bearing", and the context points to L27 and L604 |
| yurrita2023disentangling | RA | corrected | text pp. 3, 7, 14, 15, 18; p. 9 as a rendered image | The card asked for the statistics to be checked on the page image. R-2 did so on p. 9: F(2, 254) = 20.60, p < 0.001, ηp² = 0.14, BF10 > 1000; BF01 = 7.43; N = 267; 60%; 72%. All match, and the note is closed. No other change. V-1: VERIFIED |
| dsit2026evaluation | RA | corrected | `dsit_report.txt` Exec. summary, §1, §1.1, §2, §3, §7 | V-1's FIX applied. 4,300 is employees and 4,000 is applications (§1.1, §3), so the two targets are not inconsistent. 553/4,000 = 13.8% (computed). All 11 quotations are exact. "Independent" is §1's word; the Executive summary says "appointed Ipsos to undertake a process and impact evaluation" |
| brenoe2026using | RA | corrected | `trial.txt` whole | V-1's OVERSTATED (small) applied. "Independent RCT" becomes "university-run RCT (independence UNVERIFIED)" in the Bearing, and in the Critical notes sentence that said "independent randomized evaluation". **R-2 found:** "a Swiss non-profit" is not in the registry, which calls YES "our project partner", so the wording is changed |
| roodman2026reviewing | RA | corrected | `report.pdf` PDF pp. 1-3, 58-59; `roodman.txt` whole | V-1's FIX applied. The post gives year-2 averages and the Executive summary long-term ones (§6.5.2, printed p. 58), so there is no contradiction. **R-2 found:** the code-availability line is on the unnumbered title page (PDF p. 1), not printed p. 1. Note added: the title page thanks Benjamin Hyman and Anders Humlum, authors of two other RA cards |
| hyman2025how | RA | true | `hyman.pdf` pp. 1-4 | Nothing. All 7 quotations are exact on pp. 2-3. Affiliations (NY Fed, NYU, Harvard Kennedy School, Duke) are on p. 2. V-1: VERIFIED |
| humlum2025unequal | RA | corrected | `humlum.xml` by section label (Abstract, 1.2.1, 2, 4.2, 4.4, 5); `humlum.txt`; `humlum.pdf` inspected | (1) "Inferred" section numbers: the XML prints "4.2. Adoption Frictions.", "4.4. Gender Gaps.", "1.2.1. Sample.", so "inferred" is removed. (2) record_check now states the basis (XML-derived text) and that humlum.pdf is an HTML stub. All 7 quotations are exact. 41%, 18,000 of 100,000 and AEA-RCT-R-0012527 hold. V-1: VERIFIED |
| jcwyh2025shiyong | RV | true | `page.txt` L87-134; CSET PDF pp. 1-4, 7, 9, 10 | Nothing. All 15 Chinese quotations are on the lines given. The CSET wording is on pp. 1, 2, 3, 3, 4, 7, 9, 10 as the card says. V-2: VERIFIED |
| jcwyh2025tongshi | RV | corrected | `page.txt` L87-149 | V-2's FIX applied. The firms quotation is at L148 and the parents quotation at L142, not the headings L146 and L141; every occurrence is corrected. "Issued the same day" becomes "Posted by eol.cn the same day". **R-2 found:** L148 has no "encourage" verb (鼓励 is in L147 and L149), so the firms key fact and the Limits locators are adjusted |
| japan2025act | RV | true | `law_ja.xml` arts. 1, 3, 7, 8, 12-16, 18-22; `cao2025outline/doc_paged.txt` p. 1 | Nothing. Every Japanese quotation is in the article given (arts. 1, 3(4), 7, 8, 14, 15, 16). 罰, 申立, 苦情, 救済, 異議 and 不服 have 0 hits each. The headquarters is headed by the Prime Minister (art. 22). The 3 outline quotations are exact. V-2: VERIFIED |
| au2024continental | RV | true | `doc.pdf` PDF pp. 5, 35-38, 47-51 (printed = PDF − 3, folios read) | Nothing. All quotations are exact. Sections 2.4.1 and 2.4.3.2 begin where the card places its quotations. Adoption is on 18-19 July 2024 in Accra (p. 5). V-2: VERIFIED |
| mcti2025ai | RV | corrected | `doc.pdf` PDF pp. 11, 28, 33, 34, 52, 56, 62 (printed = PDF − 2, folios read on pp. 33-34) | **R-2 found a locator V-2 missed:** the literacy-aim quotation and the start of §3.4.2 are on printed p. 31 (PDF p. 33), not p. 32. Added V-2's unrecorded note that the text calls Table 1 "Table 2". Table 1 recomputed: the rows sum to BRL 23.028 bn; 4.99% and 0.45% |
| chile2024aprueba | RV | true | `doc.pdf` pp. 1, 5 (layout), 7, 10, 13-14 (layout) | Nothing. All quotations are exact. Principle 1 items a, d and g are read in layout text, and §§3.1, 3.6, 3.7 are where the card places them. Gazette Núm. 44.060 is dated 28 January 2025. V-2: VERIFIED |
| kenya2025ai | RV | corrected | `doc.pdf` pp. 1-10, 53, 63, 68, 76, 81-82 | **R-2 closed an UNVERIFIED item:** the card left the ministry's authorship unchecked because the front matter was not read. The Foreword (p. 10) is signed by the Cabinet Secretary, Ministry of Information, Communications and the Digital Economy. All 14 quotations are exact. V-2: VERIFIED |
| fmcide2025national | RV | corrected | `doc.pdf` pp. 26-30, 35-36, 40, 44-45 (raw text space-insensitive; p. 29 layout) | V-2's FIX applied: the source reads "advocate for their rights" with no "to" (p. 29). Only the Gives line had the extra "to", although V-2 said twice. The scout title "NAIS @ 2 Years" is now labelled as the scout's. The keyword search was rerun: 0 hits |

## Notes for the lead

- **Interested-source and independence wording beyond the cards.** RA.md §3 still calls brenoe2026using an
  "independent RCT". The card now says university-run, independence UNVERIFIED. R-2 did not edit the facet report.
- **Stephany and Oxford.** All three authors list the Oxford Internet Institute, and the university-credential
  treatment's example is an Oxford University certificate (p. 6). The funder is the Microsoft AI Economy Institute
  (p. 1). The lead may want both ties stated wherever the 8-15 point figure is used.
- **Roodman's acknowledgements.** They thank Benjamin Hyman and Anders Humlum. hyman2025how is offered on the
  roodman card as independent evidence. That still holds for the data, but the link is now recorded.
- **Court holdings held at second hand.** Robodebt (Masterton, Amato, the class action) and the Raad van State case
  law (Toeslagen) are now labelled on their cards as the inquiry's account; the judgments were not opened.
- **China, Table 1 and Table 2 cells.** jcwyh2025tongshi narrows the L592 competence cell and the L629 error-5 cell.
  DRAFT_v6 L344-345 says only that the 2026 framework narrows error 5. This is the lead's call. R-2 changed no bearing.
- **DRAFT_v6 L602-604.** On the eight RV cards, "No row gives a record or a remedy that a person acted on by someone
  else's system can enforce" holds as worded. AU (printed pp. 34-35), Kenya (p. 81, planned) and Chile (p. 5) give
  record or recourse in form only.
- **DRAFT_v6 L687-688.** Stephany, Microsoft and Galeano narrow "no case of an AI-literacy credential used to screen
  people out". They show AI skills as a stated preference, a stated screen, and a requirement in 1.7% of US postings.
  None shows an AI-literacy credential used as an observed screen.
- **Conflict with the repo CLAUDE.md.** It asks every session to branch, commit and push. The brief and Roger's rule
  say no git. R-2 followed the brief and ran no git command.
- **Still UNVERIFIED after this read.** LinkedIn's ownership (microsoft2024ai). The Robodebt report date of
  7 July 2023, and whether the saved PDF includes the 28 July corrigendum. Implementation of the AU registers, Kenya's
  7.1.4 mechanism and 7.2.2 AI rights. The provenance of the eol.cn reprints. All renderings of Japan's Act (no
  official translation opened). The sponsors of brenoe2026using. Robodebt's scheme end date beyond "four years" from
  September 2016.

## Tally

| verified | Count | Cards |
|---|---|---|
| true | 5 | hyman2025how; jcwyh2025shiyong; japan2025act; au2024continental; chile2024aprueba |
| corrected | 15 | stephany2026ai; microsoft2024ai; galeano2025degrees; rcrobodebt2023report; tk2020ongekend; vaccaro2021contestability; yurrita2023disentangling; dsit2026evaluation; brenoe2026using; roodman2026reviewing; humlum2025unequal; jcwyh2025tongshi; mcti2025ai; kenya2025ai; fmcide2025national |
| rejected | 0 | none |
