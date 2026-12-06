# VERIFY_W-1: independent verification of 26 cards (run_2026_12w)

*Agent-written (verifier W-1, Claude, 5 Dec 2026). The author has not reviewed it and none of the text is his.
Nothing here is written for the manuscript. W-1 drafted none of the 26 cards in `verify/W1_CARDS.txt` and spawned no
agents. FIX cards were corrected in place (a "Corrected by W-1" line under Critical notes); OVERSTATED cards were left
as written, with a "Narrowed by W-1" line added under Critical notes. `verified:` set on all 26 (true or corrected).
No git command was run: the lead's rule for this stage overrides the repository CLAUDE.md's branch-and-push rules.
LEADS.md was not used as a source.*

## How each card was checked

- **Record.** The 8 DOIs re-resolved at Crossref today with `User-Agent: research-fetch/1.0` into
  `~/iit-playground/berthon_ethics_local/run_2026_12w/verify_W-1/<key>/crossref.json` (nothing in those directories
  was run; JSON read with `python3 -I`). Title, authors, venue, volume, issue, pages and dates compared with each card.
  The 18 legal, grey and historical sources have no DOI; their headers were read in the hashed files: court caption and
  "Document N Filed" line, Federal Register header and `[[Page]]` markers (CMS markers also checked against the
  XML's `PRTPAGE` tags), the AFT release's `published_time` meta, KFF's `datePublished`, StatCan's "Released" line,
  the IETF header, BHO's citation block, the title pages of Lind and Johnston and of the Schools Inquiry volume.
- **File.** All 26 `local_path` files re-hashed with `shasum -a 256`: 26 match the cards. Side files named on the cards
  were also hashed where the card gives a hash (AFT `agreement.pdf` bd62584b…, Mandeville `leaf343.jpg` 6fdf5c46…,
  NY OSC PDF 17f1b6fd…): all match.
- **Quotations.** Every double-quoted string of 12 or more characters in each card body was searched in the hashed
  file and its sibling text files (pdftotext; HTML tags stripped and entities unescaped; NFKC, quote marks, dashes,
  soft hyphens and line-end hyphens normalised; ellipses split into parts). 281 found, 60 missed. Every miss was read
  by hand: most are the drafter's own phrases, DRAFT_v10 or DECISIONS wording, lead wording, file names, or quotations
  from another card's source (checked there where it bore on the card). The source quotations among the misses were
  OCR or page-image cases (Lind, Mandeville, Schools Inquiry) and one hyphenated compound across a line end (Ninth
  Circuit "app-based"); all were found by hand, the three historical ones on the saved page images.
- **Locators.** Each quotation located by PDF page with a page-split search, then the printed page read from that
  page's header or footer. Offsets: Haack PDF = printed + 813; Milano PDF = printed + 184; Henin HAL deposit PDF =
  printed + 1; NY OSC PDF = printed + 1; Lind PDF 55-57 = printed 51-53; court filings, PSI, Petrov, Awad AAM = own page.
  Text files with page markers (AFT, CFPB, CMS, IETF draft) located by marker.
- **Context.** For each quotation the surrounding paragraph was read and the card's use judged against it. Cross-card
  claims that a card leans on were checked in the other card's saved source where cheap (sparks2026anthropic,
  giesler2014creating, Mobley Doc. 128, aft2026ai Microsoft copy).

Verdicts: `VERIFIED`, `FIX` (mechanical, corrected on the card), `OVERSTATED` (narrower wording added under Critical
notes; "(small)" = one or two phrases, the card's main claims stand), `REJECT`.

**Tally: 17 VERIFIED, 6 FIX, 3 OVERSTATED (small), 0 REJECT** (26 cards).

## Points the lead already relies on

| Point | Card | Result |
|---|---|---|
| AFT-Anthropic agreement unsigned by Anthropic on the posted copy; limited to Claude for Teachers | aft2026anthropic | Holds. p. 19 (rendered page image checked by W-1): Weil signed 10/22/2026, provider block (Elizabeth Kelly) blank. PDF p. 30 certificate: "Status: Sent", "Signatures: 1", Kelly "Sent: 10/22/2026 6:36:50 AM" with no Signed line; envelope originator is "Anthropic Contracts Sign". Addendum C p. 25: "Anthropic's commitments under these Standards currently apply to Claude for Teachers." Release l. 3, l. 11 says "Anthropic Agrees" and "had already committed"; the card states only what the posted copy shows |
| NY OSC "3 of 12" | nyosc2025enforcement | Holds, with a date: "Of the 12 calls, 311 Representatives transferred us to DCWP in only three instances (25%)" (p. 10); calls made August-September 2024. Same page: until May 2025 311 had no electronic complaint record for DCWP. Narrowed (see below) |
| CFPB 90 FR 20084 withdrawal | cfpb2025interpretive | Holds. Header "Volume 90, Number 90 (Monday, May 12, 2025) ... Pages 20084-20087", FR Doc 2025-08286; Circulars 2024-06, 2023-03, 2022-03 are §III items 1, 7, 14 on p. 20086; "applicable as of May 12, 2025" p. 20084; "not necessarily final" p. 20085 |
| Petrov language price ratios | petrov2023language | Holds: "up to 15 times" (tokens, p. 1), "at least 2.5 times more" (p. 2), "about 50% higher" German or Italian and "more than 12 times more" Dzongkha, Odia, Santali, Shan (p. 7), "up to a factor of 13" (multilingual tokenizers, p. 10). No 17x anywhere in the paper (searched). Ahia is not in W-1's set |
| KFF 4.1 million / 11.5% / 80.7% | biniek2026medicare | Holds. 4.1 million (7.7%), 11.5% of denials appealed (2024), 80.7% of appeals partly or fully overturned; datePublished 2026-01-28. The 80.7% is of the 11.5% appealed, as the card says |
| K.W. pp. 13, 18, 20 | didaho2016kw | Holds. p. 13: 62% raised on reconsideration (court citing Christensen Decl. ¶ 5); p. 18: no explanation, no written standards, no help; p. 20: "receive a commitment from someone competent to assist the participant in the appeal". One phrase in the card's Critical notes overstates p. 20 (narrowed below) |
| Mobley p. 10 | ndcal2024mobley | Holds. Both p. 10 sentences ("Nothing in the language ..."; "Drawing an artificial distinction ...") exact on the page headed "Page 10 of 20". Doc. 128 does not quote them (corrected on the card) |
| Awad abstract "blame attributed to the machine is reduced" | awad2020drivers | Holds: AAM p. 2, "when both drivers make errors in cases of human-machine shared-control vehicles, the blame attributed to the machine is reduced". Read from the accepted manuscript, not the version of record |
| Oversight Board charter arts. 2-4; Houston pp. 12, 17; FDA 2016 pp. 19-20 | — | Not in W-1's 26 cards; not checked here |

## Cards

### aft2026anthropic: FIX
Record: no DOI; release header and meta (published_time 2026-11-09T14:41:21-05:00; "For Release: Tuesday, November 10,
2026") and the agreement's DocuSign header and certificate read. File: match. Quotations: all source quotations found;
locators checked by PDF page and "Page N of 29" footer: pp. 2, 7, 8, 11, 17, 18, 25 right. Exclusion (h) ("holds a
direct contractual remedy against the AI Provider") is on p. 26, not p. 25: corrected. The Microsoft-copy sentence
"Where persistent memory is permitted" runs from the foot of p. 7 to p. 8 of aft2026ai.txt: corrected to pp. 7-8; it
is absent from this copy (checked). "30-day notices" is in the Microsoft copy (l. 1430); this copy reads "notices of
feature and data-practice changes under Principle 9" (p. 28). Sparks quotations ("adopted contractually enforceable";
"will need to opt into the agreement for future licensing agreements") found in sparks2026anthropic/page.txt.
Context: the card's reading (rights run to the district, Academy and AFT; no clause names a remedy for the person) fits
pp. 11 and 17.

### awad2020drivers: OVERSTATED (small)
Crossref: title, eight authors, Nature Human Behaviour 4(2) 134-143, online 2019-10-28: matches. File: match.
Quotations: 9/9 exact (AAM pp. 2, 2, 7, 7, 9, 9, 9; figures 75.6/59.5/48.5 p. 7, N = 786 and 382 p. 6, N = 2000 p. 10).
Overstated: Critical notes say onlookers, "juries and press" shift blame. Juries are the authors' expectation ("we
expect that juries will be biased", p. 9); the press reaction is their description of two crashes. The Summary's "call
for top-down federal standards" is hedged in the source ("may be called for", p. 2; "might be needed", p. 10).
Narrowed wording added to the card.

### biniek2026medicare: VERIFIED
No DOI; KFF page: title, four authors, datePublished 2026-01-28. File: match. All seven quotations exact. 52.8 million,
7.5% in 2019, insurer ranges (1.6%/19.9%, 51.0%/95.5%) found.

### ca92026uber: VERIFIED
Caption, "Filed October 29, 2026", panel and "Partial Dissent by Judge Bennett" read. File: match. 9/9 quotations on the
pages given (6, 10, 23, 24, 25, 25, 22, 29); the p. 25 "fair and objective investigation" miss was a hyphen at
"app-/based". Rideshare exclusion p. 8 and "Plaintiffs do not challenge that prohibition" p. 9 confirmed.

### cfpb2025interpretive: VERIFIED
Header as in the table above. File: match. 11/11 quotations on the FR pages given. Signature "Russell T. Vought" p. 20087.

### cms2024medicare: VERIFIED
No DOI; FR text with page markers, cross-checked against the XML's PRTPAGE tags for four quotations (8758, 8798, 8872,
8976: all agree). File: match. All quotations found on the pages given (the timeframe-scope quotation is on 8760 within
the card's 8759-8760). The card's three corrections to the lead (QHP issuers, reason to the provider, 2024 vs 2026)
rest on quoted regulatory text.

### didaho2016kw: OVERSTATED (small)
Header "Case 1:12-cv-00022-BLW Document 270 Filed 03/28/16 Page N of 37" on every page. File: match. 10/10 quotations on
pp. 2, 2, 13, 17, 18, 20, 23, 36, 36; protective order p. 24. Overstated: "it required help for the person to be
supplied by the state". pp. 20-21 and the order (p. 36) require IDHW to *receive a commitment* from a suitable
representative, who may be family, a guardian or a volunteer, and to file a plan; the court leaves the means to the
state. Narrowed wording added.

### haack2012talking: VERIFIED
Crossref: Organization Studies 33(5-6) 815-845, 2012; three authors. File: match. 11/11 quotations on the journal pages
given (PDF = printed + 813, confirmed on pp. 816, 824). The card's limits (no causation p. 833, no bank-level evidence
p. 834, "very much watered down" p. 833) are in the source.

### hashim2026use: FIX
Crossref: 10.59576/lse.20260414, report, three authors, 2026-04-14, FRBNY. File: match. 8/8 quotations exact;
11.4%, median 0, 61%, 24.2%, median 15%, 48.5%, 60% all found. The venue's SF Fed repost (14 July 2026) is not in the
saved file and rests on an unsaved discovery fetch (WM.log.md l. 109): marked UNVERIFIED on the card.

### henin2021beyond: VERIFIED
Crossref: AI & Society 37(4) 1397-1410, online 2021-07-30, print 2022-12. File: match. 12/12 quotations exact; the card's
page numbers are the deposit's printed numbers (PDF p. 1 is a HAL cover; PDF = printed + 1): all right. The
"solely automated" shorthand stands for the GDPR words the authors quote, "based solely on automated processing" (p. 9).

### lind1986adult: VERIFIED
No DOI; title pages read. File: match. OCR misses read by hand: p. 53 (PDF 57) has "can be calcula - / ted at around
12%, on the basis of rounded up figures", "Page 11: Over 120 000", "Page 174: The million - odd illiterates reached by
the programme", "(96 900, p. 174)" and "surprisingly enough not commented at all". "from 1967 to 1972" p. 51; human
capital p. 51. The card's 20% recomputation: 124,800 / 625,100 = 0.1996 (computed; the two inputs come from the
unescoundp1976critical card, not checked here).

### lokken2025estate: VERIFIED
Header "CASE 0:23-cv-03514-JRT-SGE Doc. 91 Filed 02/13/25 Page N of 24". File: match. 8/8 quotations on pp. 2, 4, 4, 12,
12, 12, 2, 24. Order p. 24 lists Counts 3-7 dismissed with prejudice; preemption as the ground is in the introduction
(p. 2) and conclusion.

### mandeville1724fable: VERIFIED
No DOI; archive.org item. File: match (OCR text); `leaf343.jpg` hash matches the card. All four p. 328 quotations read
by W-1 on the page image: exact apart from the long s, as the card says. Presentment and Vindication letter located in
the OCR (l. 23737 ff., 24430 ff.) and correctly marked UNVERIFIED on the image.

### microsoft2026agents: FIX
No DOI; page dated "May 5, 2026". File: match. 8/8 quotations at the line numbers given (22, 24, 44, 80, 113, 115, 123,
144). The report gives two fieldwork end dates: Methodology "February 18, 2026, and April 7, 2026" (l. 199) and the
Section III chart note "February 18-April 20, 2026" (l. 123). The card cited the Methodology for 20 Apr: corrected to
show both. Context: "Values show a statistical association, not a causal effect" is in the chart note, as the card says.

### milano2024algorithmic: VERIFIED
Crossref: Philosophical Studies 182(1) 185-203, online 2024-02-05, print 2025-01. File: match. 9/9 quotations on pp. 185,
185, 197, 197, 199, 200, 200, 200, 201 (PDF = printed + 184).

### ndcal2024mobley: FIX
Header "Case 3:23-cv-00770-RFL Document 80 Filed 07/12/24 Page N of 20". File: match. 8/8 quotations on pp. 8, 8, 9,
9, 10, 10, 11, 20. Two corrections: the employment-agency theory was dismissed "WITHOUT LEAVE TO AMEND" (p. 20), which
the card had called "with prejudice"; and Doc. 128 (GovInfo) quotes Doc. 80 at 9 (Doc. 128 pp. 4, 10) and cites it at
11 (p. 12) but does not quote the p. 10 holding sentences, so the card's "the same holding is quoted in Doc. 128 ...
which corroborates the wording" was too broad. Both corrected on the card. The holding itself is exact in Doc. 80.

### nyosc2025enforcement: OVERSTATED (small)
No DOI; PDF hash 17f1b6fd… matches the card; footer "Report 2024-N-6 N" read on PDF 2, 3, 8, 10, 11 (printed = PDF - 1).
File: match. 12/12 quotations on the printed pages given (1, 1, 1, 2, 9, 9, 10, 10, 7, 8, 8). The 32 vs 22 company
counts are both in the report. Overstated: Bearing's "a complaint route nine of twelve callers could not reach" turns
twelve auditor test calls in August-September 2024 into callers, and omits that p. 10 reports a 311 change in May
2025. Narrowed wording added.

### openai2025working: VERIFIED
No DOI; h1 and "July 8, 2025" (3 times) in page.html. File: match. 7/7 quotations at lines 6, 7, 15, 16, 17, 10. The
400,000 target is stated as what "the Academy will" do (l. 9-10), which the card's summary reports fairly.

### parliament1650act: VERIFIED
BHO citation block (Firth and Rait, HMSO, London, 1911; "digitised by double rekeying"). File: match. 6/6 quotations
found; "[Page 456]" falls before the first "English Tongue onely", consistent with the card's pp. 455-456. The Warr note
("reformed in this our gracious King's Reign") belongs to warr1649corruption and was not checked by W-1 (page image,
not in the OCR).

### petrov2023language: VERIFIED
Crossref: NeurIPS 36, pp. 36963-36990, 2023; authors Petrov, La Malfa, Torr, Bibi. File: match. 8/8 quotations on PDF
pp. 1, 2, 1, 7, 7, 7, 10, 2. The lead's 17x is absent (searched the whole text).

### psi2024refusal: VERIFIED
No DOI; committee PDF, PDF page = printed page. File: match. 13/13 quotations on pp. 21, 21, 4, 5, 5, 28, 28, 29, 29, 29,
11, 11, 11. p. 23 does say UnitedHealthcare's "documents and public statements ... indicate that final denials ... could
come only from human reviewers", followed by media reports to the contrary; the card paraphrases the first half fairly.

### schoolsinquiry1868report: VERIFIED
No DOI; title page per card. File: match (OCR). All seven quotations read by W-1 on the page images leaf34 (p. 15), leaf37
(p. 16) and leaf41 (p. 20): exact. The images carry no hash on the card (the OCR text is the hashed file).

### shamir2008age: VERIFIED
Crossref: Economy and Society 37(1) 1-19, 2008-02; Shamir. File: match. Abstract only; the three paraphrases match the
saved OpenAlex abstract. Cross-card claim checked: giesler.txt l. 91, "Shamir describes corporations as one target of
responsibilization".

### statcan2026use: VERIFIED
No DOI; "Released: 2026-07-30". File: match. 5/5 quotations and all figures (35.9, 31.4, 38.3, 8.0 + 3.6 = 11.6, 63.5,
65.6, 16.3, 5.8, 56.0) found. Computed: 0.359 × 0.314 = 0.113, as the card says. "Training" appears only in the
non-users' barriers sentence, so "the release asks no question on training" stands.

### sweeney2026credential: FIX
No DOI; header "Internet-Draft 30 October 2026", "Expires: 3 May 2027", draft-sweeney-wimse-credential-delegation-02.
File: match. 9/9 quotations on draft pp. 1, 1, 2, 2, 4, 5, 5, 8, 10. §10.8 is on p. 33 (between the "[Page 32]" and
"[Page 33]" footers; table of contents 33), not p. 32: corrected in pages_read and Key facts.

### vanbekkum2021digital: FIX
Crossref: European Journal of Social Security 23(4) 323-340, 2021-08-02; van Bekkum, Zuiderveen Borgesius. File: match
(arXiv author manuscript, as flagged). 7/7 quotations on manuscript pp. 5, 9, 10, 10, 15, 15, 16 (running heads read).
The Dutch-text ECLI ":865" is in no source read this run (the manuscript cites :1878 only; the court site was
blocked): marked UNVERIFIED on the card. Context: the card's correction to the lead (nothing was ordered disclosed) fits
pp. 5, 9-10.

## Not checked

- Cross-card inputs not in W-1's set: unescoundp1976critical (Lind's 625,100 / 124,800), warr1649corruption (the 1744
  note), aft2026ai beyond the two sentences compared, humlum2025unequal, bick2024rapid, perry2026tokenizer, caffoni2026cost.
- Versions of record not read where the card reads a manuscript or deposit (Awad, Henin, van Bekkum): quotations must
  be re-checked against the published text before use, as those cards say.
