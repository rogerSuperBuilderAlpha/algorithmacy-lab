# FABLE_READ_GP_GD: the final read (stage R, reader R-2) of facets GP and GD, run_2026_12g

*Agent-written (reader R-2, Claude, 3 Dec 2026), read on Opus 5.5 in place of Fable, which is at its usage limit.
None of it is the author's; the author has not reviewed it. Nothing here is written for the manuscript, and no
sentence in it is offered for the paper. R-2 drafted and verified none of these cards.*

## How each card was read

- **Inputs.** `run_2026_11/PLAN.md` §7 item 3; `facets/D_BRIEF_COMMON.md`; `verify/VERIFY_V-1.md` (the GP and GD
  rows, the brynjolfsson supersession note, the AI Act section); `verify/LIBRARY_L.md`; the format of
  `run_2026_12/verify/FABLE_READ_V2.md`.
- **Files.** The sha256 of every `local_path` file was recomputed: 15 of 15 match. Text was extracted by R-2 from
  the hashed file (pdftotext raw and layout, page by page; HTML with tags stripped; the MOE .docx unzipped), not
  taken from the drafters' `.txt`.
- **Quotations.** Every quoted string on each card (Summary, Key facts, Critical notes) was searched in R-2's own
  text, whitespace and line-end hyphens normalised. For PDFs, each quotation was mapped to the PDF page(s) holding
  it and compared with the card's locator (printed = PDF + 888 for the QJE article; printed = PDF - 34 for the WDR;
  printed = PDF - 2 for the MeitY guidelines; ECF page = PDF page for the complaint). After the edits, the functions
  of `tools/precheck.py` were imported and run on the 15 cards without writing any file: fields ok, sha256 match,
  209 of 212 Key-fact quotations found. The three misses are explained: "event-study" broken at a line end in the
  QJE PDF (the hyphen is real; the sentence stands at p. 906); the Table A.VI title, which is the lead's reading of
  the online appendix (not saved locally); and the Korean proviso quoted with an ellipsis, whose two parts stand in
  act.html. Every other miss in the whole-card search is a word the card marks as not the source's (the superseded
  card's wording, Gemini's words, search terms, another card's quotation).
- **Requests.** None. No network request, no git command, no browser. The repo CLAUDE.md asks every session to
  branch and push; this stage's brief forbids git, and the brief was followed (as V-1 did, its note N3).
- `verified` values: `true` (nothing changed), `corrected` (V-1 or this read changed the card; the card says what
  under Critical notes), `rejected` (none).

Tally: 6 true, 9 corrected, 0 rejected.

## Rows

| citekey | verdict | passages opened (file and locator) | what changed and why |
|---|---|---|---|
| brynjolfsson2025generative | corrected | `qjae044.pdf` printed pp. 889, 891, 893, 900-902, 904, 906, 907 (Table II), 909 (Table III), 910, 911, 914, 920, 921, 934, 935, 936, 941 (reference entry for Otis et al. 2023), every quotation mapped to its page (all match); the superseded card `literature/cards/run_2026_12/brynjolfsson2025generative.md` whole; `literature/cards/run_2026_12/otis2025uneven.md` header; LIBRARY_L.md, Table A.VI rows | The five items V-1 found missing were restored. (1) Table A.VI column (1), Q1-Q5, and four tenure rows of column (2), entered as Key facts labelled as the lead's page-image reading (online appendix, Table A.VI, PDF p. 16, LIBRARY_L.md). The over-12-months row (0.028) and the agent-month counts are not in LIBRARY_L.md, so they stay UNVERIFIED against the version of record. (2) COMPUTED 95% intervals recomputed (overall, resolution rate from Tables II-III; Q1, Q5, under 1 month from the lead's reading). The over-12-months interval was dropped. (3) The managers' belief in higher performance pay (p. 935) restored as a Key fact and in the pay note, in V-1's wording. (4) Robustness restored: p. 906 ("robust to alternative weightings and clustering"; the alternative estimators), p. 910. (5) The Otis link restored, with the reference entry on p. 941 (HBS WP 24-042, 2023). `pages_read` and Critical note (3) were updated. Summary and Bearing are unchanged; both hold against the pages. |
| casar2026letter | corrected | `letter.pdf` pp. 1-4 (layout text): p. 1 paras 1-3 and fns. 1-6; p. 2 paras 3-5; p. 3 paras 1-4 and fns. 13-14; the questions 1-6 and the 15 December date | V-1's two narrowings applied. "Thirty-nine House Democrats" became "Members of Congress": the letter states no party. "A think-tank survey" and "Century Foundation survey" were corrected. Fn. 2 is a Century Foundation report on public concern, and the 27,000-student survey is fn. 4 (The Economist). V-1's control-locator fix stands. |
| epoch2026five | corrected | `page.html`/`page.txt`: lead, chart data table rows 2024 Q1 to 2026 Q1, the dependence note, "Learn more about this graph", Data, Assumptions and limitations, citation block; searched for "independent", "staff", "nonprofit" | V-1's narrowing was applied: "three staff authors" became "three authors". This read also removed "an independent research group" from the interested-source note, because the saved page does not describe Epoch AI. Its status is now marked UNVERIFIED. |
| gallup2026most | corrected | `page.html` (tags stripped): P1-P11, Survey Methods, and the chart data tables that follow the text | V-1's optional `pages_read` point was confirmed and applied: the charts' data tables are in the saved HTML. The matching critical note now says so. No claim rests on a chart. The "probability-based" sample, 69%/58%, 69%/51% and the burnout link check. |
| gundlach2025price | true | `arxiv_2511.23455.pdf` pp. 1 (abstract; the 10-1,000× and Cottier comparison), 2 (data, "lowest input and output token prices", "model the lower bound"), 4, 5, 7, 8; every quotation mapped to its page | Nothing. The "lower bound" note rests on p. 2's own words. |
| korea2025framework | corrected | `act.html` (tags stripped): arts. 2(4), 2(8)-(9), 3(2), 3(4), 3(5) with "<Add on Jan. 20, 2026>", 31(1), 34(1)-(2), 35(1), 40(1), 43(1); Addenda to Act No. 20676 and the Addendum to Act No. 21311 with its proviso; the disclaimer in `klri_lawView.html` | V-1's optional point was applied. The Dates fact stopped before the proviso to the Addendum of Act No. 21311. The art. 3(5) fact (participation of AI-vulnerable groups) now says the provision took effect "6 months after the date of their promulgation", not on 22 January 2026. |
| korea2026enforcement | corrected | `decree.html` (tags stripped): header (Presidential Decree No. 36053, Jan. 21, 2026), arts. 23, 24(1), 25(1)-(4), 27(1)-(3), 28, 32, Addenda art. 1; `msit2026ai` item 7 | (1) This read found that art. 27(1) requires posting "at its office or place of business or on its website". The Summary and Bearing had said "on their website", and both now carry the source's alternatives. (2) The Summary's list of posted matters now follows art. 27(1)1-4: main contents of the risk-management and explanation measures, the user protection measures, and the name and contact of the overseer. V-1 had noted the understatement. (3) V-1's threshold wording applied: the "6" in 10^26 rests on the decree page and the ministry release together. |
| learnlm2026measuring | true | `learnlm_oct26.pdf` pp. 1, 2, 4 (approval rule; "by themselves, without any concurrent assistance"), 5 (pre-registration, AEARCTR-0018079), 7-16, 21; every quotation mapped to its page | Nothing. "Pre-registered" is supported by the report's own registry number (p. 5). The card's critique of "independent" (p. 5 against p. 15) stands. |
| markey2026letter | true | `letter.pdf` pp. 1-3: the November 3 announcement, Phillips, "more choice, not less", the Common Sense Media ratings and the Bloomberg Law lawsuit report (fns.), questions 1-4 and the 30 November date | Nothing. |
| meity2025india | true | `guidelines.pdf` printed pp. 1, 2, 5, 6, 10, 12, 17 (training incl. police and prosecutors), 26-27 (incidents database), 30, 32 (liability, "tolerant"), 33, 38-39, 42 ("shared confidentially"), 48 (committee, July 2025) | Nothing. Every quotation and paraphrase stands at its printed page. |
| moe2026notice | true | `notice.html` (tags stripped): requirements 一 to 四, signature and date; `framework.txt` indicators 1, 2, 4, 6, 7, 11 (批判性思维) | Nothing. The tool line (requirement 四, "分学段配置适宜的人工智能学习工具与实践平台") stands. Translations remain the drafter's and are labelled unverified; R-2 did not judge them. |
| msit2026ai | corrected | `page.html` (tags stripped): summary bullets, body paras 2, 6, 7, 9 (Cabinet, 20 Jan), Key Features items 6-8 and the item 8 footnote and guidelines sentence, Grace Period section; the decree header in `korea2026enforcement/decree.txt` | (1) V-1's narrowing applied: the release addresses users through operator duties (item 6) and never addresses the impacted person. (2) This read corrected the corroboration note. It said the decree and the Act corroborate the Cabinet approval of 20 Jan 2026, but they corroborate only the entry into force on 22 Jan. The decree's header dates it 21 Jan 2026, so the Cabinet date now stands as the ministry's alone. |
| pib2026yuva | true | `yuva.pdf` pp. 1-2, every paragraph (launch, course length, syllabus, Vaishnaw quotation, 11 languages, platforms, certificate, closing paragraph) | Nothing. |
| sophia2026complaint | corrected | `complaint.pdf` ECF pp. 1, 5, 51, 54, 73, 84, 144 at the card's locators; count headings ECF pp. 92, 99, 103, 112, 115, 118, 123, 131, 136, 141 | V-1's optional `pages_read` point was applied. The Summary's list of the ten counts rests on headings outside the pages listed. The headings were read, they match the Summary, and they are now in `pages_read`. |
| worldbank2026world | corrected | `wdr2026.pdf` printed pp. 1 (incl. the soft-hyphenated "middle-income" sentence), 2, 4, 11, 13, 14, 49, 57, 58, 193, 194, 197, 198 (note 3, Kosmyna n = 18); every quotation mapped to its page | V-1's fixes (heading capitalisation; "half within six months" replaced by the source's words; notes 26 and 42 outside `pages_read`) checked against the PDF and kept. This read changed nothing further. |

## Notes for the lead

- **brynjolfsson2025generative.** The over-12-months tenure coefficient (0.028 (0.059)) and the agent-month
  counts (12,295; 8,148) in Table A.VI are on the superseded arXiv card only. LIBRARY_L.md records the other nine
  cells but not these. One more look at the appendix page image would settle them. LIBRARY_L.md says to cite
  Table A.VI "not a page". This brief asked for "PDF p. 16", so the card gives both, as the lead's reading.
- **msit2026ai.** The Cabinet approval date of 20 January 2026 now rests on the ministry alone.
- **korea2026enforcement.** "Website" is one of three posting places in art. 27(1). Any argument that the public
  can read the explanation measures online needs that qualification.
