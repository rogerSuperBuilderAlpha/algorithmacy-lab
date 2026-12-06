# READ_RL_RC: the final read of the 24 RL and RC cards (run_2026_12r)

*Agent-written by reader R-1 (Claude, Opus 5.5), 4 Dec 2026. The author has not reviewed it and none of the text is
his. R-1 drafted and verified none of these cards and spawned no agents. Nothing here is written for the manuscript.*

## How each card was read

- **File.** R-1 recomputed the sha256 of the file at `local_path` for all 24 cards. All 24 match. R-1 also hashed
  two files the cards quote that sit beside the hashed file: the Garante press release (`press.html`, f98ffa4f9afc18d3…)
  and V-1's Microsoft environments overview (`verify_V-1/microsoft_env/environments-overview.html`, a1b1fb8ff0bc765a…).
- **Text.** For each PDF (BEUC, Ausloos, Dexe, EDPB 2023, EDPB 2025, FPF, WP29, Li, South), R-1 made its own per-page
  extraction with `pdftotext -raw`, one file per PDF page. Where the raw text dropped spaces, R-1 checked the page
  again with `pdftotext` default or `-layout`. For the HTML and XHTML sources (three CJEU judgments, two Garante
  decisions and the press release, eight RC web pages), R-1 stripped the tags itself. It read the Microsoft DPA from
  its own unzip of `document.xml` and the RFC from the saved `.txt`. These are scratch files in `/tmp/r1r/`, outside
  the repo. R-1 read Dexe's PDF p. 12 (Table 2) as an image.
- **Quotations.** A script normalised quote marks, dashes and whitespace and then searched for every quoted string in
  each card body. R-1 then read each passage in context to check its locator (paragraph, page, section or clause).
  Strings that come from DRAFT_v6 were checked against DRAFT_v6 (read only). The run's `precheck.py` functions were
  run in memory, because writing their TSV would fall outside this stage's write scope: 0 field issues, 24/24 sha256
  match, and every Key-facts quotation of 25+ characters was located.
- **Order.** R-1 read each card against its source first, then V-1's row in `VERIFY_V-1.md`.
- **Library.** `LIBRARY_L.md` §1 (Arnesen 2026) and §2 (ECLI:NL:GHAMS:2023:804, the **Ola** appeal, not Uber) are the
  lead's browser readings. R-1 cites them on `beuc2026consumers` and `fpf2022automated`, labelled as the lead's, and
  did not re-read them.
- **Locators.** "Opened" lists only the passages R-1 read itself.
- `verified` values: `true` means nothing changed. `corrected` means R-1 changed the card, applying V-1's items or its
  own, and the card says what under Critical notes, in an "R-1 read" item placed just before Bearing. `rejected`
  means the card was moved to `cards/_rejected/`. No card was rejected.

## Rows

| citekey | facet | verified | passages opened (file, locator) | what changed |
|---|---|---|---|---|
| cjeu2023ff | RL | corrected | `judgment.xhtml`: header and observations ("F.F., by M. Schrems"), paras 9-13, 26, 32, 35, 41-45, 54, ruling 1; DRAFT_v6 L604, L823, L868-869 | V-1's FIX applied. The Bearing's "a copy of her part of the record" (FACETS.md wording) is replaced by the draft's "gives her a copy of the part that concerns her". **V-1's line number is off by one:** the sentence runs L868-869, and L870 is blank. All 15 source quotations are exact at the paragraphs given |
| cjeu2023ft | RL | corrected | `judgment.xhtml`: paras 18-20, 23, 26, 38, 43, 57, 64, 68; ruling 1-3 | Found by R-1 (V-1: VERIFIED). "(paras 23, 43)" credited the Court's holding to para 23, which gives the Bundesgerichtshof's reasoning. It now reads paras 38 and 43, with para 23 noted as the referring court's view. All 5 quotations exact |
| cjeu2026brillen | RL | corrected | `j_en.html`: paras 12-17, 42-46, 53, 55, 57-67; ruling 1-3 | V-1's OVERSTATED (small) applied. Ruling 2 and para 55 name "the right of access provided for in Article 15(1)". Extending them to the art. 15(3) copy is now labelled an inference from cjeu2023ff para 32 (two sentences narrowed). All 10 quotations exact. The facts (13 days, EUR 1,000, the controller's suit) match paras 12-14 |
| edpb2025implementation | RL | true | `report.pdf` pp. 2, 4, 7 (n. 10), 8, 12, 14-16, 28 | Nothing. All 16 quotations exact. Two looked missing only because `-raw` dropped spaces (p. 2 "Throughout 2024…", p. 28 "undertaking enforcement…"); both were confirmed in the default extraction. "Automated" occurs only on p. 7 (the 1995 Directive), and the Croatian fine and the Irish airline reprimand are on p. 28. V-1: VERIFIED |
| edpb2023guidelines | RL | corrected | `guidelines.pdf` pp. 32-33 (paras 95-99), 40 (paras 120-122), 52-53 (paras 167-173); `edpb2025implementation` pp. 2, 4, 14 | V-1's OVERSTATED (small) applied. "calls for the guidelines to be updated" now quotes p. 4: "could also be slightly updated". Para 97 starts on p. 32, and the quoted list item is on p. 33, as the card says. All 12 quotations exact |
| wp292018guidelines | RL | true | `guidelines.pdf` pp. 19-23, 27 | Nothing. All 11 quotations exact: p. 21 (fabricating; token gesture), p. 23 (general prohibition; necessity), p. 27 (floor; "a simple way"; understanding). The Garante's "p. 23" against this PDF's p. 21 stays UNVERIFIED, as the card says. V-1: VERIFIED |
| garante2024foodinho | RL | corrected | `decision.html` §§2-3 (citations of 2021), §4.5.1-4.5.4, §5, §6 (36,545; 60-day terms), dispositive, opposition paragraph; `press.html` whole | V-1's OVERSTATED (small) applied, both points confirmed. (1) "finds the human review in the loop symbolic" now reads "finds no evidence that the claimed manual review was meaningful (§4.5.3)". (2) The press release names "dalla segnalazione di un gruppo di esperti informatici" next to the press reports. This is added to the Summary and to the "own motion" note. All 11 Italian quotations exact. Palermo 17/11/2023 and Turin n. 231 12/3/2024 are cited in the decision; the judgments themselves stay UNVERIFIED |
| garante2021foodinho | RL | corrected | `decision.html` §3.3.6, operative part (EUR 2,600,000; "almeno il diritto…"; 60 days); `garante2024foodinho` decision §§2, 3, 6 | Found by R-1 (V-1: VERIFIED). **Record_check error:** the 2024 decision does not contain "Provv. 10 giugno 2021 n. 234", and its §5 does not cite this decision. §3 reads "provvedimento del 10 giugno 2021 n. 234 (doc. web 9675440)". Corrected. All 7 quotations exact |
| beuc2026consumers | RL | corrected | `paper.pdf` pp. 4, 5, 6 (n. 4), 7 (n. 5, layout text), 8, 9, 10 (n. 14), 11; `LIBRARY_L.md` §1 | V-1's FIX applied: `arnesen2026comparing` is BLOCKED and has no card, so it cannot corroborate. Added in its place, labelled as the lead's reading: Arnesen finds no right to intervention or to contest under art. 86, says art. 85's complaint right has "no direct connection to the right to explanation", and says art. 86 reaches beyond the GDPR only where no personal data is processed or the decision is not "solely" automated. This agrees with BEUC. LIBRARY_L records no statement by Arnesen on art. 86(3) itself (UNVERIFIED). All 11 quotations exact |
| dexe2022explaining | RL | corrected | `article.pdf` pp. 669 (abstract), 677-678 (method by country), 679-680 (Table 2; p. 680 as an image), 683, 686, 693 (conclusions, Acknowledgements) | Found by R-1 (V-1: VERIFIED). (1) **Date error:** the card put all requests in Dec 2020 to May 2021. P. 678 reads "The seven requests from Sweden were made from December 2018 to March 2019". Summary and Critical notes corrected, and the abstract is no longer cited for dates (it gives none). (2) "one volunteer each" is not stated for Poland or Sweden; it now reads "one request each" (5+4+4+6+7 = 26). (3) The Table 2 note is on printed p. 680 (page image), so the card's "check on the page image" flag is closed. All 13 quotations exact |
| ausloos2018shattering | RL | corrected | `article.pdf` pp. 1, 6, 12-13, 15, 22, 25 | V-1's FIX applied: the sample, the dates and "Three students…" are on PDF p. 6, not p. 9 (Key facts, Summary, pages_read). All 13 quotations exact |
| fpf2022automated | RL | corrected | `report.pdf` printed pp. 2-4, 13, 22 (Case 17), 23 (Case 18), 24 (Case 19, Ola), 48-49; whole file searched for "appeal" (no Uber/Ola hit); `LIBRARY_L.md` §2 | V-1's three FIXes applied: Ola moved to p. 24; "that were appealed" corrected (FPF does not say so); the holdings are FPF's summaries. The BLOCKED appeal line is replaced by the lead's reading of ECLI:NL:GHAMS:2023:804, which is the **Ola** appeal: the first-instance refusal was set aside, and access plus art. 15(1)(h) information on the fraud score, earning profile and ride allocation was ordered within two months, under EUR 3,000 a day. Uber's appeal stays UNVERIFIED. pages_read updated. All 11 quotations exact |
| microsoft2026request | RC | corrected | `page.html` whole; V-1's `environments-overview.html` (two definition sentences); DRAFT_v6 L271-272 | V-1's FIX applied. R-1 read the overview: "Each environment is created under a Microsoft Entra tenant, and its resources can only be accessed by users within that tenant". The two RFI statements agree, and "On either reading" is replaced. Summary pointer added. All 24 quotations exact |
| microsoft2026products | RC | corrected | `document.xml` (unzipped): roles, Data Subjects, Data Subject Rights, Auditing Compliance, Appendix A Event Logging, Appendix B, Appendix C ss. 1-6; whole-word search | Found by R-1 (V-1: VERIFIED). pages_read said Appendix C ss. 1-4 while the card quotes s. 5, so it now reads ss. 1-5. The numbering is confirmed by the Addendum's own cross-references. All 23 quotations exact; AI/generative/Copilot/agent(s)/Bing: 0 hits |
| openai2026data | RC | true | `page.html`: ss. 1.1, 2.4, 2.8 (both yearly limits), Schedule 1 items 4 and 8.1 | Nothing. All 9 quotations exact. "At most yearly" holds for the policies and for audits (s. 2.8 (C)). V-1: VERIFIED |
| openai2026services | RC | corrected | `page.html`: preamble, ss. 3.2, 4.3, 5.2, 8.1-8.2, 13.2, 16.10, Definitions ("Security Emergency" whole) | Found by R-1 (V-1: VERIFIED). The note said suspension is "not [triggered] by harm to a third person as such". The definition reads "a security risk, credible risk of harm, infringement of third-party rights, or liability to OpenAI, the Services, or a third party". The note now quotes it and keeps the point that she cannot invoke it. All 15 quotations exact |
| google2026cloud | RC | corrected | `page.html` stripped (3,439 lines): ss. 4.1, 9.1, 9.2.1, previous-versions block; keyword hits mapped by line | Found by R-1 (V-1 noted it but left the card as it was). The card said a search of the whole page found 0 hits for Gemini/generative/agent. The navigation has 26 "Gemini" hits (e.g. l. 71); the addendum's text (l. 1073-3354) has none. Summary and pages_read narrowed to the addendum's text. All 8 quotations exact |
| birkholz2026architecture | RC | corrected | `rfc9943.txt`: header, Status (l. 31), s. 1 (l. 105-160, 610-616), s. 4, s. 8, s. 9.2-9.3, Authors' Addresses (l. 1742-1772) | V-1's three items applied: given names confirmed, "Cédric" with accent; "Proposed Standard" changed to "Standards Track" (with quotation); "said to apply to other supply chains" now quotes s. 1, "potentially allows future usage…". All 10 quotations exact |
| sporny2025verifiable | RC | corrected | `page.html`: Abstract, s. 1.1, s. 1.2 Ecosystem Overview, s. 2 Terminology; DRAFT_v6 L799, L868-869 | V-1's FIX applied, with the line numbers corrected to L868-869 (see cjeu2023ff). All 11 quotations exact; two differ only in HTML spacing |
| south2025authenticated | RC | corrected | `paper.pdf` pp. 1, 7, 9-12, 21 | Found by R-1 (V-1: VERIFIED). The Air Canada liability sentence is in s. 5.5 "Legal grounding for authenticated delegation", not s. 5.4 (robots.txt), both on p. 12. Locator corrected. All 13 quotations exact |
| li2026accountability | RC | true | `paper.pdf` (R1 manuscript) pp. 1, 4-5 (s. 2.2 to 2.3), 15-16 (ss. 8.1-8.3); whole text searched for "customer" (0) | Nothing. All 10 quotations exact at the sections given; "evidence without a court" glossed on p. 5 (s. 2.2). Version of record not read, as the card says. V-1: VERIFIED |
| visa2025introduces | RC | true | `page.html` whole, including link text (Developer Center, GitHub), footnote; receipt/dispute/record search (0) | Nothing. All 12 quotations exact. "Protects the merchant against the agent" stands at DRAFT_v6 L865-866. V-1: VERIFIED |
| visa2026expands | RC | corrected | `page.html` whole; word counts for test/testing/readiness | V-1's FIX applied: "being tested" is not in the release ("test" 5, "testing" 4, "being tested" 0) and is no longer quoted as Visa's word. All 17 quotations exact; speakers confirmed |
| mastercard2025unveils | RC | true | `page.html` whole (all six section heads); SOURCES.tsv row for mastercard2026australia | Nothing. All 15 quotations exact. "First AI-platform partner" is a fair paraphrase of "with other leading AI platforms to follow". V-1: VERIFIED |

## Notes for the lead

- **DRAFT_v6 line for the third duty.** "gives her a copy of the part that concerns her" runs L868-869; L870 is blank.
  V-1's fixes (and its N2) cite L870. The two cards now carry L868-869.
- **Dexe dates.** Any use of `dexe2022explaining` must date the Swedish seven to Dec 2018 to Mar 2019 (p. 678), not to
  2020-21. Neither the RL report (§2) nor V-1 caught this.
- **Amsterdam.** The only appeal read, by the lead in a browser (LIBRARY_L §2), is Ola's (ECLI:NL:GHAMS:2023:804). The
  RL report §§2, 5 and its gap table still call it `amsterdam2023uber`. Whether the Uber cases were appealed, and the
  outcome, stay UNVERIFIED.
- **Facet reports not edited.** This stage edits only cards. The narrowings V-1 lists in N3 still stand in the facet
  reports: RL §2's garante2024 row ("found human review not meaningful") and RC §3's tenant/environment UNVERIFIED.
  So does RC §2/§3's "AP2 … 'non-repudiable'" passage, which R-1 did not check because it rests on cards outside this
  set.
- **Unverified items left on these cards.** Turin and Palermo labour judgments; whether Foodinho appealed or complied
  in 2024; Microsoft and Google product-specific terms for Copilot, Gemini and agents; Li's version of record; the
  Garante's "p. 23" pagination of WP251; Arnesen on art. 86(3); the Uber appeal; Mastercard adoption.
- **Conflict.** The repo's CLAUDE.md asks each session to branch, commit and push. The stage brief and Roger's rule
  say no git. R-1 followed the brief and ran no git command.

## Tally

| verified | Count | Cards |
|---|---|---|
| true | 6 | edpb2025implementation; wp292018guidelines; openai2026data; li2026accountability; visa2025introduces; mastercard2025unveils |
| corrected | 18 | cjeu2023ff; cjeu2023ft; cjeu2026brillen; edpb2023guidelines; garante2024foodinho; garante2021foodinho; beuc2026consumers; dexe2022explaining; ausloos2018shattering; fpf2022automated; microsoft2026request; microsoft2026products; openai2026services; google2026cloud; birkholz2026architecture; sporny2025verifiable; south2025authenticated; visa2026expands |
| rejected | 0 | none |
