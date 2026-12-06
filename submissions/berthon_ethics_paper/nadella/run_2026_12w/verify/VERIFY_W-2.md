# VERIFY_W-2: independent verification of 26 cards (run_2026_12w)

*Agent-written (verifier W-2, Claude, 5 Dec 2026). The author has not reviewed it and none of the text is his.
Nothing here is written for the manuscript. W-2 drafted none of the 26 cards in `verify/W2_CARDS.txt` and spawned no
agents. FIX cards were corrected in place, with a "Corrected by W-2" line at the end of Critical notes; the OVERSTATED
card was left as it is, with a "Narrowed by W-2" line giving the narrower wording. `verified:` was set to `true`
(VERIFIED) or `corrected` (FIX, OVERSTATED). No git command was run.*

## How each card was checked

- **Record.** Nine DOIs re-resolved at Crossref today with `curl -sS -A "research-fetch/1.0"` into
  `~/iit-playground/berthon_ethics_local/run_2026_12w/verify_W-2/<key>/crossref.json` (ahia, banerjee, caffoni, chen,
  henderson, lobo, oecd, pongiglione, scherer), plus the SSRN DOI 10.2139/ssrn.3311894 for kluttz. JSON read with
  `python3 -I`; nothing in those directories was run. Title, authors, year, venue, volume, issue and pages compared
  with each card. Legal, government, firm and press documents: header, signature block, page metadata (JSON-LD
  `datePublished`, author) or PDF metadata read in the saved file.
- **File.** `shasum -a 256` on every `local_path`: 26 of 26 match the cards. Sibling files that cards rely on were also
  hashed where the card gives a hash (oversight charter.pdf and bylaws.pdf; manyika principles_20241111.html and
  principles_live_20261205.html, prefixes match; missouri slavelaws.html; perry bundle.js.txt; sdtex OCR file).
- **Quotations.** Every double-quoted string in each card body searched in the saved text (pdftotext default and
  `-raw`, split by page; HTML with scripts and tags stripped, entities unescaped), after normalising NFKC, quote marks,
  dashes, soft hyphens and line-end hyphens, with a space-insensitive fallback. Every miss read by hand. Quoted strings
  that are DRAFT_v10 or DECISIONS phrases, lead wording or section headings are not source quotations and are not
  counted as misses (each was confirmed to be one). Image-only sources were re-OCRed independently: Houston pp. 1,
  12, 13, 16, 17, 18, 26 (tesseract, 300 dpi, my own files in `verify_W-2/sdtex2017houston/`); Warr leaves 261-262
  (tesseract, plus a crop of the page image where the OCR showed a comma that the image does not have).
- **Locators.** Printed page numbers read from each page's header or footer (offsets: ahia PDF 1 = p. 9904; banerjee
  and scherer manuscript PDF = page + 1; henderson PDF 1 = p. 151; kluttz PDF 1 = p. 137; oecd printed = PDF - 2;
  pongiglione PDF 1 = p. 82; microsoft, booth, oversight, lokken, Houston PDF = printed). Section, article, paragraph
  and line locators read in the source.
- **Context.** For each quotation I read the surrounding paragraph and judged whether the card uses it as the source
  means it. Cross-card claims (Bastani in oecd; openai2025working in cunningham; mandeville1724fable in pongiglione;
  oecd p. 48 in swanson) were checked in the other saved file.
- **One extra record.** For manyika I queried the Wayback availability API and fetched two public captures of
  ai.google/responsibility/principles/ (2 Feb 2025, sha256 c5ca6acb…; 10 Feb 2025, sha256 565b9303…), saved in
  `verify_W-2/manyika2025responsible/`.

Verdicts: `VERIFIED`, `FIX` (mechanical, corrected on the card), `OVERSTATED` (narrower wording given), `REJECT`.

**Tally: 17 VERIFIED, 8 FIX, 1 OVERSTATED (small), 0 REJECT** (26 cards).

## Cards

### ahia2023all — FIX
Record: Crossref matches (EMNLP 2023 proceedings, pp. 9904-9923, seven authors; Crossref gives "David Mortensen" and
"Noah Smith" without middle initials, the PDF prints "David R. Mortensen", "Noah A. Smith"). File match. Quotations
14/14 exact (pp. 9904, 9905, 9906, 9909, 9910, 9912 = PDF 1, 2, 3, 6, 7, 9). Locator error: the Andhra Pradesh
sentence ("a user in Andhra Pradesh might pay 5× more ...", p. 9909) is the last paragraph of §4.2 "RQ2 (cost)",
immediately before the §4.3 heading, not §4.3. Corrected in pages_read and the key fact. Context: "5 times" is token
count ("some languages requiring 5 times as many tokens than others", p. 9906, §2); "5×" is price, for Telugu
(p. 9909); "close to -0.5" is fragmentation against HDI at language level (p. 9910). Card's reading is fair.

### banerjee2008corporate — VERIFIED
Crossref: Critical Sociology 34(1) 51-79, 2008-01, Subhabrata Bobby Banerjee. File match. 13/13 (manuscript pp. 2,
15, 16, 20, 36 = PDF 3, 16, 17, 21, 37). "go unchallenged" / "unchallenged" are D3 wording, not the source's; the
card says so. p. 20 context read: the "codes of conduct ... none of which are legally enforceable" sentence follows
the governmental-scrutiny sentence, as carded. Note: `source_basis: full-text` with a partial read; left as is.

### booth2026accelerating — FIX
No DOI; cover page names the four authors, "National Institute of Standards and Technology", "DRAFT", "February
2026". File match. Quotations exact at p. 4 (Questions 4 and 5), p. 6 ll. 95-97, p. 7 ll. 150-154, p. 8 ll. 176-179
(footers and margin numbers checked). One misquote in the Summary: the source reads "to support effective delegation
controls and maintain accountability" (p. 6, l. 96); the card's quoted "to maintain accountability" is not in the
text. Corrected ("to" moved outside the quotation marks).

### caffoni2026cost — VERIFIED
Crossref: AI & Society 41(6) 5531-5542, online 2026-04-01, Paolo Caffoni. File match. 6/6 (pp. 5531, 5532, 5540).
Petrov ratios read at p. 5532 ("1 to 15 for Shan ... 1 to 3 for Arabic, and also 2.6 for Bulgarian and 1.6 for
Italian (Petrov et al. 2024)"); reference list gives Petrov 2024, NeurIPS 36:36963-36990, as the card says. Footnotes 1
(consumer free tier and subscriptions) and 2 (pricing list) checked. The Andhra quotation matches ahia2023all.

### chen2026inappropriate — VERIFIED
Crossref: JAMA Health Forum 7(10) e264015, 2026-10-30, six authors as card. File match. 7/7 in the XML; sections
(Results, Discussion, Introduction) right. Medians $15,080 / $33,988 / $47,596 and 66 violations checked in Results and
Table 1. Note: Methods says actions issued 17 Sep 2021-27 Feb 2026, Results says "September 2021 to March 2026"; the
card follows Methods. Ref. 5 title exact. Licence text (no text and data mining or AI training) as the card says.

### cunningham2025teachers — VERIFIED
CBS page JSON-LD: author Mary Cunningham, datePublished 2025-07-08T10:53:00-0400. File match. 6/6 at the stated lines
(ll. 4, 5, 9, 12). Cross-card: "$8 million in direct funding, and $2 million in in-kind resources" (openai2025working
l. 7) and "Priority access" (l. 15) exact. "over the next two years" is labelled UNVERIFIED on the card (correct);
"teachers' union academy (candidate)" is DRAFT_v10 Table 2 (l. 652). The $23.0 million sum is right (10 + 12.5 + 0.5).

### fda2016applying — VERIFIED
No DOI. 2016 title page "Document issued on: February 3, 2016"; 2026 revision (fda_hf.pdf) "Document issued on
August 3, 2026" and "Document originally issued on February 3, 2016". File match. All 2016 quotations exact on printed
pp. 11, 19, 20, 24 (PDF 15, 23, 24, 28; footers checked). The ranked list (1. Inherent safety by design; 2. Protective
measures; 3. Information for safety, incl. "Train users to avoid the use error."), the reason for ranking labeling and
training last (pp. 19-20, across the page break) and the residual-layer sentence ("unless a device design modification
can completely remove ...", p. 20) all stand. The 2026 revision has the same passages on the same printed pages (11,
19, 20, 24) with "risk control options" for "risk management options", as the card says.

### hannan2025introducing — VERIFIED
Firm page: published_time 2025-08-08T16:00:00+00:00; byline in text "By Tim Hannan, Chief Marketing Officer,
Coursera"; schema author Laura Michetti, as the card says. File match. 7/7 at the stated lines. The other quoted strings
are DRAFT_v10 l. 123 and l. 998 ("the tool is cheap and asks little skill"), Table 2 l. 646 ("Withheld competence")
and DECISIONS l. 13 ("course is free"); all present there.

### henderson2001drug — FIX
Crossref: Yale LJ 111, issue 1, p. 151, 2001-10, James A. Henderson and Aaron D. Twerski. Card said issue not
confirmed; corrected venue to 111(1). File match. 5/5; the "logical sequence is necessarily reversed" sentence runs
across pp. 178-179, as the card says (running heads "178 The Yale Law Journal [Vol. 111: 151" and "2001] Drug Designs
Are Different 179"). Card's limits (Reporters' gloss; lead 13 wording UNVERIFIED) are right.

### kluttz2020shaping — VERIFIED
No DOI for the chapter; SSRN DOI re-resolved (Mulligan, Kluttz, Kohli, 2019), as the card says. File match. 12/12 at
pp. 145, 147, 148, 149, 151 (PDF 9, 11, 12, 13, 15; footers checked); "Titles in alphabetical order" on p. 137.
"Mulligan, Kluttz and Kohli" is LEADS.md item 20 wording. "ideally between users and those subject to decisions"
(p. 145) read in context: decision subjects are named as a hoped-for beneficiary, as the card's narrowing says. The
cross-card "about one denial in nine" (biniek2026medicare) is not in my set and was not checked.

### lobo2025new — VERIFIED
Crossref: BEQ, online 2025-10-23, pp. 1-26, no volume. File match. 6/6 key quotations (pp. 1, 7, 10, 20). "virtuous
speakers" on pp. 1 (keywords), 2, 18, 20; Hidden Figures as the case (pp. 1-2, §3); "I set aside questions of moral
culpability" (p. 20). The only "algorithm" in the article is a figure of speech (p. 17), so "Algorithms and AI play no
part in the argument" holds. "AI literacy" is the card's phrase.

### lokken2026estate — VERIFIED
Header "CASE 0:23-cv-03514-JRT-SGE Doc. 162 Filed 03/09/26"; signed "s/Shannon G. Elkins", "Dated: March 9, 2026".
File match. All quotations exact at pp. 5, 8, 14; the p. 5 Senate-report sentence is exact once the line-end break in
"post-acute" is joined (the card flags this). Footnote 1 does print "(Oct. 17, 2022)" with a 2024.10.17 URL. "discovery
into nH Predict, March 2026" is lead 23 wording.

### manyika2025responsible — VERIFIED
Blog JSON-LD datePublished 2025-02-04T17:15:00+00:00; byline meta names Manyika and Hassabis. File match (blog txt);
principles HTML hashes match the card's prefixes. Blog quotations exact at ll. 25, 26, 32; the post nowhere mentions
removal, weapons or surveillance (grep, 0 hits). The 11 Nov 2024 page: heading and items exact at ll. 49-55; "will not"
4 hits there, 0 on the live page; "Implementing appropriate human oversight ..." exact at l. 91 of the live page.
Extra check (my fetch): the Wayback capture of 2 Feb 2025 still carries "AI applications we will not pursue" and the
weapons and surveillance items; the capture of 10 Feb 2025 has none of them and carries "Implementing appropriate human
oversight, due diligence, and feedback mechanisms". The removal therefore falls between 2 and 10 Feb 2025, which fits
the 4 Feb post. The card's caution that no February 2025 capture was opened can now be narrowed to that window.

### microsoft2026ai — FIX
No DOI; PDF metadata Creator InDesign, created 6 Aug 2026, 33 pp.; press release datePublished 2026-06-24. File match.
All quotations exact (report pp. 8, 11, 17, 32; press release). Locator error: the running head on each page prints a
folio equal to the PDF page ("AI in Education Report Section 1 ... 8" on PDF p. 8; 11; 17), so "printed p. 9 / 12 /
18" was one too high. Corrected in pages_read and four key facts. Chart values 53% / 33% / 27% (leaders / educators /
students, daily use) read in the layout text; fieldwork "February 13–March 9" and students "age 13 and up" (p. 32,
p. 8) as the card says.

### missouri1847act — FIX
Secondary basis, labelled as such. File match (unl1838.html; slavelaws.html hash matches the card). s. 1, s. 2, s. 5
and "Approved February 16, 1847." exact in the transcription; the State Archives page quotes s. 1 with "mulattos" and
gives "Laws 1847, pp. 103-104"; "Numerous persons and organizations defied the law" exact there. Error: the venue said
pp. 103-104 was "as given by the two pages read"; the OER transcription's citation gives title and imprint only, no
pages. Corrected to say which page gives what. "anti-literacy statutes of 1829-1847" is LEADS.md item 5.

### nyc2026joint — VERIFIED
Press release: "October 1, 2026", headline exact. PDF undated on its face, as the card says. File match. 6/6 at pp. 1,
2, 3 (the p. 1 Consumer Protection Law quotation is exact once "AI-enabled", broken at the line end, is joined). The
card's "no new legal standard" reading is the statement's own words (p. 2).

### oecd2026digital — VERIFIED
Crossref: book, OECD Publishing, issued 2026-01-19. File match (third-party mirror, flagged by the card). 13/13 at
printed pp. 3, 20, 21, 40, 42, 48, 78 (footers checked; printed = PDF - 2). Cross-card: Bastani's abstract has "48%
improvement in grades for GPT Base and 127% for GPT Tutor" and "17% reduction in grades for GPT Base"; Bastani uses
"crutch" but not "Crutch Effect" (run_2026_12v full.txt). p. 78 context read: the tutor "did not yield the artificial
performance boost seen in the base group", which the card rightly calls inconsistent with the study's 127%.

### oversight2025charter — VERIFIED
Charter and Bylaws PDFs hash as the card says; local_path (charter_paged.txt) matches. All quotations exact, on the
stated PDF pages: Charter pp. 3, 6, 7, 8, 9, 10; Bylaws pp. 20, 21, 27, 28. Section locators checked: Charter Art. 1 §8
(p. 6), Art. 2 §1 (pp. 6-7), Art. 3 §§3, 4, 5, 7 (pp. 8-9), Art. 4 (p. 10); Bylaws Art. 2 §§1.2.1, 1.3.1 (pp. 20-21),
Art. 3 §§1.1, 1.1.1, 1.1.2 (p. 27, continuing to p. 28). "ranking" occurs in neither PDF (0 hits); every "recommend"
in the Charter is the Board's policy recommendations, not recommender systems, so the card's "ranking is not mentioned"
holds. The other quoted strings are lead, DECISIONS or douek2023meta wording.

### perry2026tokenizer — FIX
No DOI; the bundle record gives title, publishedAt 2026-09-29, the four authors and the 17x teaser, as the card says;
contact address at lilt.com and a "VP of Research" at that company in the team data. File match. 10/10 quotations exact
in the stated sections; Table 1 values (17.0, 15.0, 13.8, 9.3, 5.1, 2.7; grades) exact. Omission: the Summary says the
top-20 ratios are "1.5x to 3.1x"; the post says "between 1.5x and 3.1x with only one exception", and Table 1's top-20
column shows Falcon 3 at 4.5x. Corrected.

### pongiglione2016mandeville — VERIFIED
Crossref: EJPE 9(1), first page 82, 2016-03-11, Pongiglione and Tolonen. File match. 13/13 at pp. 83, 85, 86, 89, 93,
94, 98 (PDF 2, 4, 5, 8, 12, 13, 17). Kaye citations as the card says: "very pernicious" (1924b, 288), "surest Wealth"
(1924b, 287), "Knowledge both enlarges" (1924b, 277-278). Cross-card: mandeville1724fable gives all three on p. 328 of
the 1724 edition (that card's own claim; the page image was not re-read by me).

### scherer2016managing — FIX
Crossref: JMS 53(3) 273-298, online 2016-04-06, four authors as card. File match. 13/13 at manuscript pp. 1, 2, 8,
10, 11-12, 17 (PDF = page + 1). Two errors: (1) on p. 11 "have not significantly improved" is cited to Locke (2013) and
Locke et al. (2007, 2009); only "might even reinforce ..." is Lebaron and Lister (2016). The card attributed both to
Lebaron and Lister. (2) "filling governance gaps" was in quotation marks but is not a phrase of the source (it has
"filling the regulatory vacuum" and "filling some of the gaps"). Both corrected.

### sdtex2017houston — VERIFIED
Header "Case 4:14-cv-01189 Document 91 Filed in TXSD on 05/04/17"; "Signed at Houston, Texas on May 4, 2017",
"Stephen Wm. Smith, United States Magistrate Judge" (my OCR of p. 26). File match (PDF; the drafter's OCR file also
matches its stated hash). All 10 quotations found in my own OCR on the stated pages: p. 1, p. 12 (incl. "[the teacher]"
insertion and Levitt/Ferguson cites), p. 13, p. 16, p. 17, p. 18, p. 26. "Nine individual HISD teachers" (p. 2) and
the expert who "was unable to replicate the scores despite being given far greater access" (p. 13) check. No disclosure
order: the remedy passage (p. 17) points to overturning the policy, as the card says.

### sparks2026anthropic — OVERSTATED (small)
Page JSON-LD: author "Sarah D. Sparks", datePublished "November 10, 2026"; page.html hash 9e3a9073… as the card says.
File match. 11/11 quotations exact at the stated lines. Overstated: l. 19 reads in full "The Anthropic and Microsoft
agreements cover existing school district contracts, but districts will need to opt into the agreement for future
licensing agreements." The card quotes only the second clause, and its Bearing says "the enforceable terms run to
districts that opt in". Narrower: `the enforceable terms run to districts that opt in` → `the enforceable terms run to
districts: per the article they cover existing district contracts, and districts must opt in for future licensing
agreements (l. 19); the person is not a party`. Scope check: "the agreement only covers Claude for Teachers" (l. 18)
stands. The article reports that "Anthropic announced Tuesday that it has adopted contractually enforceable ...
standards" (l. 5) and that the UFT president was "heartened" that Anthropic "had agreed to adopt the standards" (l. 20).

### swanson2026anthropic — VERIFIED
No DOI; page "Originally published February 23, 2026"; BibTeX lists the five authors. File match (page.html; page.txt
line numbers match the card). 13/13 at ll. 14, 16, 25-29, 38-39. n = 1,209 / 8,621 (l. 28); 11 of 24 behaviours
(ll. 14-16, 39). No significance tests on the page (the only "significant" is about nuance, l. 40). Cross-card: oecd
p. 48 "polished final products" exact. "measure what the person acted on can do" is DRAFT_v10 l. 774.

### unesco1975persepolis — FIX
PDF title field and creation date (6 Dec 1996) as the card says. File match. 17/17 quoted strings exact on PDF pp. 1-3,
incl. the "pro-" / "programmes" break at the p. 1-2 boundary, "unanimously adopting" and "Greater use should be made of
them" (p. 2, OCR "De"). One paraphrase garbled the source: "external aid not control equipment the community 'could not
fully control'". The source: "The use of complicated equipment which the recipient community could not fully control
should not be encouraged, and such assistance should under no circumstances be allowed to influence national policies"
(PDF p. 3). Replaced with the source's words.

### warr1649corruption — VERIFIED
archive.org reprint; title and "By John Warr" (OCR shows "Wan*") at the stated OCR lines. File match (djvu txt). The
six quotations checked against my own OCR of leaves 261-262 (running heads "246 The Corruption of the Laws of England,
&c." and "The Corruption of the Laws of England, &c." on 247), with long s normalised: all match. The OCR's comma after
"Law" in the first question is a speck on the image, not a comma (crop viewed). p. 242 (not kept as an image) checked
in the djvu OCR: "succeeding Conquerors did still retain those Parts of former Laws, which made for their own
Interest". The 1649 date stays UNVERIFIED, as the card says.

## Bearing on points the lead relies on

- **AFT–Anthropic agreement unsigned by Anthropic, limited to Claude for Teachers.** Scope: confirmed by Sparks l. 18.
  Signature: Sparks does not address the signature block, and it reports Anthropic's own announcement that it "has
  adopted" the standards (l. 5) and that existing district contracts are covered (l. 19). A blank provider block on the
  AFT-posted copy (aft2026anthropic, not in my set) does not by itself show Anthropic has not agreed; word it as
  "the copy the AFT posts carries no provider signature".
- **Oversight Board charter arts. 2-4.** Confirmed word for word, with the section locators above.
- **Google AI principles; Manyika and Hassabis 2025.** Confirmed; the removal is now dated between the captures of 2
  and 10 Feb 2025.
- **Petrov/Ahia price ratios.** Ahia: "5 times as many tokens" (p. 9906) and "5× more" in price for Telugu (p. 9909,
  end of §4.2, not §4.3). Petrov's 1:15 Shan, 1:3 Arabic, 2.6 Bulgarian, 1.6 Italian are checked only as Caffoni
  restates them (p. 5532); petrov2023language is not in my set. CLEAR's 17x is a max/min across FLORES-200 for one
  model, not a ratio to English.
- **FDA 2016 pp. 19-20 risk-control ranking.** Confirmed on printed pp. 19-20 of the 2016 issue, same pages in the 2026
  revision (wording "risk control options").
- **Houston pp. 12, 17.** Confirmed in my own OCR.
- **Not in my set, so not checked by W-2:** NY OSC "3 of 12" complaints; CFPB 90 FR 20084; KFF 4.1 million / 11.5% /
  80.7%; K.W. pp. 13, 18, 20; Mobley p. 10; Awad abstract.
