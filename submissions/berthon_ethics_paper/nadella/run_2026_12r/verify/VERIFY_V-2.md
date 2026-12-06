# VERIFY_V-2: independent verification of facets RV, RS and RH (run_2026_12r)

*Agent-written (verifier V-2, Claude, 4 Dec 2026). The author has not reviewed it and none of the text is his.
Nothing here is written for the manuscript. V-2 drafted none of the 27 cards it checks and did all the work itself;
no subagent was used. V-2 edited no card. Each FIX below gives the exact old and new wording for the lead to apply.
Working files are under `~/iit-playground/berthon_ethics_local/run_2026_12r/verify_V-2/`: `img/` holds renderings
and crops, `dl/` holds fresh downloads (one folder per source), and `tools/qpages.py` maps each quotation to a PDF page.*

## How each card was checked

The method and the verdicts follow run_2026_12g VERIFY_V-2, lines 8-36, with run_2026_12r in place of run_2026_12g.
One difference: cards are not edited in this run.

- **Record.** V-2 resolved each record again with `curl -sS -L -A "research-fetch/1.0"`:
  - Crossref for all 13 DOIs (Gluschenko, Castillo Gómez, Branch, Kallaway, Balán, Knaus, Maas 2022, Domínguez, Lazar,
    Maas 2025, Pi, Shapiro, Ivic). All matched in title, authors and venue.
  - archive.org metadata for Antonio (tomus II), the *Congressional Globe* and Murdoch.
  - The Wikimedia Commons imageinfo API for the 1943 *Sobranie uzakonenii* PDF.
  - The e-Gov Law API for Japan's Act.
  - The eol.cn pages for both Chinese guides and the Historic Hansard page (each HTTP 200, with matching title).
  - The five RV official PDFs (AU, Brazil, Chile, Nigeria, Kenya). Each was fetched again; all five are byte-identical
    to the saved copies.
- **File.** V-2 recomputed the sha256 of every `local_path`. All 27 match the cards. Where the drafter worked from a
  second file (the CSET English for jcwyh2025shiyong, the Cabinet Office outline for japan2025act, the June 1807
  Hansard text), V-2 opened that file too.
- **Quotations.** V-2 extracted every quoted string on each card: Summary, Key facts and Critical notes, Chinese,
  Japanese, Russian and Latin included. Each was searched in the hashed file (for PDFs, page by page with
  `tools/qpages.py`), and the passage around each hit was read. "Exact on image" means the words match the printed page.
- **Images.**
  - The decree: Commons page renderings fetched again at 1920 px, then zoomed on the age range.
  - Antonio: leaves n344 and n345 fetched again from archive.org. n344 is byte-identical to the drafter's; n345 is a
    different rendering of the same page.
  - *Congressional Globe*: leaves n291 and n421 fetched again. Both are byte-identical to the drafter's.
  - Murdoch: leaves n90 (p. 80) and n172 (p. 162), which the drafter had not imaged.
  - Gluschenko p. 250: rendered from the saved PDF.
- **Locators.** Each locator was compared with the printed folio, running head, column anchor or article number.
- **Paraphrases, translations, Summary, Bearing, Draft lines, receiving-end line, interested-source label, tags.**
  Read against the passages and against the DRAFT_v6 lines each card names (DRAFT_v6 read only).

Verdicts: `VERIFIED`; `FIX` (a mechanical error, with old → new wording); `OVERSTATED` ("(small)" where one phrase
goes past the source and the main claims stand); `REJECT`.

## Rows

### RH (10 cards)

| citekey | record | file | quotations exact / checked | verdict | what V-2 opened | problem | old → new |
|---|---|---|---|---|---|---|---|
| snk1919dekret | ok. Commons imageinfo: "Собрание узаконений и распоряжений правительства за 1919 г. … М.: Издательство Управление делами СовНаркКома СССР, 1943", 886 pp., public domain | ok (22c552ec…, PDF p. 846 image) | 7 / 7 Russian quotations (the 5 English strings are the drafter's labelled renderings) | FIX | Commons renderings of PDF pp. 846-847 at 1920 px (fresh); crops `img/snk_p845_para1_1920.png`, `img/snk_8_zoom.png`; Wikisource transcription | (1) **Age range: the image reads "от 8 до 50 лет".** At 4× zoom the first digit has two closed loops, so it is an 8, not a 6 or a 3; see `img/snk_8_zoom.png`. (2) Para. 1's sentence ends "на родном или русском языке, по / желанию." across the page break. "по желанию." is on p. 846, so the quotation spans pp. 845-846. (3) The first page carries no printed folio; "845" is inferred from "— 846 —" on the next page, which is correct. (4) Para. 8 is exact on the image (p. 846); see "Para. 8" below. Every other quotation is exact, the publication line included | Key facts, age range: "(para. 1, p. 845; read on the page image and on a zoomed crop)" → "(para. 1, pp. 845-846, the sentence ending 'по желанию.' on p. 846; read on the page image and on a zoomed crop)" |
| gluschenko2015sovetskiy | ok. Crossref 10.17323/1814-9545-2015-3-246-282: Gluschenko, Voprosy obrazovaniya no. 3, 246-282, 2015-09-24 | ok (2d9aaa88…, the lead's doc.txt) | 5 / 5 | VERIFIED | Rendered p. 250 from doc.pdf (`img/glu-05.png`); p. 248 in the text (footer markers) | None. On the image of p. 250: "в возрасте от 6 до 50 лет" sits outside quotation marks; «обязано обучиться грамоте на родном или русском языке, по желанию»⁷; the "Поскольку … уголовной ответственности." sentence; n. 6 (Vyshinsky 1940, p. 52) and n. 7 (the 1920 Gosizdat pamphlet), all as carded. "до 35 лет … до 50 лет" is on p. 248. Optional: the print italicises *грамотных* and *пропаганды* in the 1918 title, which the card does not show | None needed |
| congress1866globe | ok. archive.org: "The congressional globe", volume "39th Congress, 1st session, pt. 1". The metadata date field reads 1833 (the series start); the headers on the images give 1866 | ok (0ecc575f…; leaves identical when fetched again) | 7 / 7 | VERIFIED | Leaf n291 header "180 THE CONGRESSIONAL GLOBE. January 10,"; col. 1 crop. Leaf n421 header "310 … January 18,"; col. 1 crop. Volume index in the OCR: "District of Columbia, bill (H. R. No. 1) extending the right of suffrage … Mr. Boutwell 308, 309, 310 … Mr. Scofield 178, 179, 180" | None. All seven quotations are exact in col. 1 of each page. The index confirms both speakers and the bill (H.R. No. 1, extending suffrage in the District). V-2 did not identify which motion "this proposed restriction" names; the card's "a proposed qualification on the franchise in the District" is plausible but unverified | None needed |
| branch2015mockery | ok. Crossref 10.21623/1.3.2.4: LiCS 3(2), 44-65, 2015-07-01 | ok (521df405…) | 7 / 8 before fix | FIX | PDF pp. 1-2, 5, 16, 20, 22 with layout text (PDF p. n = p. 43 + n) | (1) **Wrong year.** Key facts: "Cowan in the Senate, 1864". Branch p. 44 says Cowan spoke "on December 13, 1866", and p. 45 says his derision came "24 years before" Mississippi's 1890 test. (2) Branch prints the citation as (USHR, “39th Cong., 1st Sess.” 180), with the quotation marks inside the parentheses; the card's "USHR, 39th Cong., 1st Sess." does not match. (3) Not an error in the card: Branch cites the December 1866 Senate debate as "USS, '39th Cong., 1st Sess.' 84", which is his own citation. The Stevens quotation (p. 48 = Stevens 1988, p. 85), Scofield and Boutwell (p. 59) and n. 3 (p. 63) are exact | (1) "Cowan in the Senate, 1864, on a reading qualification" → "Cowan in the Senate, 13 December 1866 (p. 44), on a reading qualification". (2) `citing "USHR, 39th Cong., 1st Sess." 180` → `citing (USHR, “39th Cong., 1st Sess.” 180)` |
| hansard1807poorlaws | ok. Historic Hansard page title "POOR-LAWS BILL. (Hansard, 19 February 1807)", HTTP 200 | ok (045da1f7…) | 7 / 7 | VERIFIED | HTML column anchors: c. 876 (front of plan), c. 877 (stability; craft), c. 884 (voluntary), c. 881 (Horner's footnote), c. 917 (close; Christianity). June text (`pdfs/C/hansard1807.txt`): "settle self" c. 802; "He denied…" c. 803; Lord Milton's "There must be a lower order" before Wharton (c. 801) | None. The Horner note is headed "Note on the Scotch Poor-Laws, by Mr. Horner; Feb. 17, 1807", as the card says | None needed |
| murdoch1912duties | ok. archive.org in.ernet.dli.2015.503568: "My Duties A Junior Moral Textbook", Murdoch, 1912 | ok (ed2dbcfb…, the OCR) | 7 / 7 | VERIFIED | OCR searched; page images n90 (lesson 33, p. 80, no printed folio) and n172 (printed "162 MY DUTIES"), fetched by V-2 | None. The p. 80 obedience sentences and the p. 162 civic quotations are exact on the images. This DLI scan prints no full stops, so "OCR drops punctuation" is true of the scan itself. The same p. 162 passage opens with "Reverence" and "Defects … should be pointed out in a proper spirit", which the card's "in a proper spirit" reflects. "Thrift" and "Benevolence" are absent as lesson titles (OCR contents) | None needed |
| kallaway2022knowledge | ok. Crossref 10.17159/2223-0386/2022/n28a2: Yesterday and Today 28, 2022-12, pages 44-56 (the card's note that this end page looks wrong stands) | ok (132400a5…) | 4 / 4 | VERIFIED | source.txt pp. 62-63 and n. 60 | None. "Victor Murray mentions …" and "It was in stock at the Lovedale Bookshop …" are on p. 62; the seven-word list is on p. 63; n. 60 reads "Murray (1929), pp. 176–178. J Murdoch, My duties (London; Christian Literature Society, 1926) … revised by ED Bowman in 1926 …" | None needed |
| antonio1672bibliotheca | ok. archive.org BibliothecaHispanaSiveHispanorum2: date 1672, volume 2, Antonio 1617-1684, publisher "Romæ : ex Officina Nicolai Angeli Tinassii". The imprint is now confirmed by metadata, though not on a title page | ok (de418615…; n344 identical when fetched again) | 5 / 5 Latin (the 3 English strings are labelled renderings) | FIX (small) | n344 and n345 at full resolution (4893 px), crops `img/ant_unde.png`, `img/ant_atnec.png`; tomus I OCR | See "Antonio" below. The quotations are exact on the image: p. 337 for Queritur and Unde, p. 338 for At nec. The print has "VERITVR" after a decorated initial Q and "Vnde"; the card's normalisation to "Queritur" and "Unde" goes beyond the long s and ligatures it declares. One gloss in the Summary is loose | Summary: "the Gynaeceum will list women famed for learning whose writings are not otherwise in the Bibliotheca" → "the Gynaeceum will list women whose learning posterity celebrates although no work of theirs is (those who published books already have a place in the Bibliotheca), p. 338". Critical notes, first bullet, add: "V for U (VERITVR, Vnde) is also normalised." |
| castillogomez2024writing | ok. Crossref 10.36253/jems-2279-7149-15269: JEMS 13, 2024-07-31 | ok (e2264a48…) | 8 / 8 | VERIFIED | paper.txt with page markers: p. 23 (burn all records), pp. 25-26 (Antonio, break at "instru- / ments"), p. 27 (documentary elitism; n. 4 Latin), p. 33 (works cited, Mss/7343, "c. 1648"); the translator note (sections 2-6, Vacalebre) | None. n. 4 reads "imperitiæ a sortem" and "foeminae arcuere", as the card says | None needed |
| phule1991slavery | ok. Card's archive.org record; PDF properties confirmed (Creator Word, created 8 Feb 2019, 98 pp.) | ok (189abcab…) | 5 / 5 | VERIFIED | PDF p. 51 (footer "50") holds the passage; p. 50 footer "49"; imprint strings found | None. The page question stays open: the 1991 book was not seen, as the card says | None needed |

### RV (8 cards)

| citekey | record | file | quotations exact / checked | verdict | what V-2 opened | problem | old → new |
|---|---|---|---|---|---|---|---|
| jcwyh2025shiyong | ok. eol.cn page 200, title "《中小学生成式人工智能使用指南(2025年版)》发布！", 2025-05-12 11:38:00, 教育部基础教育教学指导委员会 | ok (46e68624…) | 15 / 15 Chinese, plus 6 / 6 CSET English | VERIFIED | page.txt L87-134, section by section; CSET file (moe2025guide) by page | None. Every line and section locator holds (preamble L89; 一 L91; 二 L93, L95; 三 L99; 三(一) L102; 三(三) L118, L120; 四(一) L124; 四(三) L128; 四(四) L130). The CSET wording is on pp. 2, 3, 3, 7, 10, 10, as the card says. The three rendering notes are reasonable. Provenance of the reprint remains unverified, as labelled | None needed |
| jcwyh2025tongshi | ok. eol.cn page 200, 2025-05-12 11:35:00, same issuing body | ok (3702b6b2…) | 12 / 12 | FIX | page.txt L87-149 | (1) Two line numbers are wrong. The firms quotation "为师生提供免费、普惠的学习资源" is at L148 (五(三)2); L146 is the heading 五(三). The parents quotation "形成正确的技术价值观" is at L142 (五(二)1); L141 is the heading. Section labels are right. (2) "Issued the same day" rests on eol.cn's posting times (11:35 and 11:38 on 2025-05-12); neither text states its own issue date | (1) "section 五(三)2, L146" → "section 五(三)2, L148", and "L146" → "L148" in Gives (tool) and Bearing. "section 五(二)1, L141" → "section 五(二)1, L142", and "L141" → "L142" in Limits and Bearing. (2) Summary: "Issued the same day and by the same body" → "Posted by eol.cn the same day (2025-05-12) under the same body" |
| japan2025act | ok. e-Gov API: 507AC0000000053, 令和七年法律第五十三号, promulgated 2025-06-04, revision in force 2025-09-01 | ok (55ec6759…) | 10 / 10 Japanese, plus 3 / 3 outline English | VERIFIED | law_ja.xml parsed by Article and Paragraph; outline doc_paged.txt | None. Quotations fall in arts. 1, 3(4), 7, 8, 14, 15 and 16, as carded. V-2 reran the search: 罰, 申立, 苦情 and 救済 each have 0 hits, as do 異議 and 不服 | None needed |
| au2024continental | ok. PDF fetched again, byte-identical | ok (c5429f73…) | 12 / 12 | VERIFIED | PDF pp. 5, 36-38, 49-51 with folios (printed = PDF − 3) | None. Printed pp. 33, 34, 35, 46, 47 and 48 hold | None needed |
| mcti2025ai | ok. PDF byte-identical; cataloguing page "66 p.", ISBN 978-65-5775-101-5 | ok (53967572…) | 13 / 13 | VERIFIED | PDF pp. 4, 11, 28, 34, 52, 56, 62 (printed = PDF − 2) | None. V-2 recomputed Table 1: rows sum to 23,028.29 million; 1.15/23.03 = 4.99%; 103.25/23,030 = 0.448%. Not on the card: the same paragraph says "Table 2 details" for what is printed as Table 1 | None needed |
| chile2024aprueba | ok. PDF byte-identical; p. 1 "Núm. 12.- Santiago, 11 de abril de 2024.", gazette 44.060, CVE 2600578 | ok (bcc9a918…) | 13 / 13 | VERIFIED | pp. 1, 5 (Principle 1 a-g, layout), 7, 10, 14; p. 1 names "decreto supremo N° 20, de fecha 20 de septiembre de 2021" | None. On p. 14 a stray column glyph ("▪ •") splits the "Crear y mejorar …" quotation in the text layer; the words are exact. 0 hits for reclamo, impugn, reparaci | None needed |
| kenya2025ai | ok. PDF byte-identical | ok (55e33e3e…) | 14 / 14 | VERIFIED | PDF = printed page ("n / Kenya AI Strategy" footers); Table 3.4 p. 53, 4.3 p. 63, Table 5.7 p. 76, Table 5.8 pp. 81-82 | None | None needed |
| fmcide2025national | ok. PDF byte-identical; p. 2 names "(FMCIDE)" | ok (9682e8bb…) | 15 / 16 | FIX | pp. 26-30, 35-36, 40, 44-45 (PDF = printed); section labels checked | The source says "enabling them to make informed decisions, advocate for their rights" (p. 29, under the "Data Protection" principle). There is no "to" before "advocate", but the card twice quotes "to advocate for their rights". The rest holds, including section labels 1.1.5.1, 1.1.5.2, 1.3.1, 1.4.3.2.1, 1.4.4.3 and 4.1/4.2.2 | Gives line: `skills "to advocate for their rights", p. 29` → `skills to "advocate for their rights", p. 29`. Bearing: `equipped to advocate for her own rights` (unquoted) can stay |

### RS (9 cards)

| citekey | record | file | quotations exact / checked | verdict | what V-2 opened | problem | old → new |
|---|---|---|---|---|---|---|---|
| balan2026skills | ok. Crossref: Frontiers in Education 11, 2026-03-31 | ok (065c4fd9…) | 19 / 19 | VERIFIED | Whole PDF by page; term counts: recourse 0, contest 0, redress 0, audit 0, "literacy campaign" 0, affected 1, customer 1 | None | None needed |
| knaus2025why | ok. Crossref: ZfB 16(2), 473-493, 2025-10-23 | ok (a30a3d38…) | 6 / 6 | VERIFIED | PDF pp. 1, 4, 11 (printed = PDF + 472); header "(2026) 16:473–493"; term counts: corporat 0, recourse 0, contest 0, Microsoft 1 (TAY, p. 476) | None | None needed |
| dominguez2023responsible | ok. Crossref: Big Data & Society 10(2), 2023-07 | ok (94fd0d54…) | 7 / 7 | VERIFIED | pp. 1, 2, 4 (layout file identical to a fresh `pdftotext -layout` of p. 4), 5, 11; Table 1 caption "(Murad, …)" | None. The recourse sentence is exact in the Table 1 cell "Preserving human agency and possibility for recourse" | None needed |
| maas2022machine | ok. Crossref: AI & Society 38(4), 1493-1500 | ok (33af04b4…) | 13 / 13 | VERIFIED | PDF pp. 1, 3, 5-7 (printed = PDF + 1492); the degree passage in full | None. Maas's three factors are alternatives, "how extensive the dominant agent's reach of power is" (illustrated by the stakes of the loan), and accountability (pp. 1497-1498); the card's summary is fair. Optional: Critical notes say "Her degree factors"; the author's pronoun was not established from the source | Optional: "Her degree factors" → "Maas's degree factors" |
| lazar2024automatic | ok. Crossref: Collaborative Intelligence, MIT Press, pp. 37-60, 2024-12-17 | ok (d96e9732…) | 9 / 9 | OVERSTATED (small) | Preprint pp. 1, 12-16; "literacy" 0 hits; "domination" p. 21 only | Critical notes: "for a firm's ordinary commercial decisions the chapter says the standards apply with less force (p. 16)". p. 16 says only that "The 'how' and 'who' standards do not always apply with equal force. They matter most when the stakes are high, and when power is used for the purposes of governance." It does not mention ordinary commercial decisions | → "the chapter says the 'how' and 'who' standards 'do not always apply with equal force' and 'matter most when the stakes are high, and when power is used for the purposes of governance' (p. 16); it does not discuss ordinary commercial decisions as such." |
| maas2025making | ok. Crossref: AIES 7(2), 32-34, 2025-01-22 | ok (0d656161…) | 9 / 9 | VERIFIED | pp. 32-34 (folios on PDF pp. 1-3); "dictator", "antipower (Pettit 1996)", "teeth" on p. 33; the stray "three approaches to epistemic risk" on p. 32 | None | None needed |
| pi2026push | ok. Crossref: FAccT '26, pp. 3590-3625, 2026-06-25; the arXiv file carries the DOI and the FAccT block (PDF p. 2) | ok (90b17125…) | 9 / 10 | FIX | PDF pp. 2, 4-5, 7-10, 13, 15; GDPR on PDF pp. 7, 29, 32; "literacy" and "Article 22" 0 hits | Critical notes put "tool provider" in quotation marks ("the deployer and vendor 'tool provider' defence (p. 8)"). The phrase is not in the paper. p. 8 (§4.2.1, C15) says Workday positioned "itself as a technical vendor" and "only provided software to employers" | `the deployer and vendor "tool provider" defence (p. 8)` → `the vendor's "technical vendor" defence (p. 8, §4.2.1, C15)` |
| shapiro2026metacognitive | ok. Crossref: Learning, Media and Technology, 1-15, 2026-04-13 | ok (e587b10b…) | 0 / 0 (paraphrase card) | VERIFIED | Abstract file in full | None. The four paraphrases match the abstract | None needed |
| ivic2026building | ok. Crossref: Ivic, Ratzan, Parker, Nature Human Behaviour, 2026-09-15 | ok (d823cc24…) | 0 / 0 (paraphrase card) | FIX | PubMed abstract file in full | Critical notes: "Ratzan and Parker are long-standing health-literacy authors (per the PubMed affiliations: CUNY public health; Emory medicine)". The affiliations give institutions only, so "long-standing health-literacy authors" does not come from a source opened this run (guard 1) | → "Ratzan's PubMed affiliation is the CUNY Graduate School of Public Health and Health Policy and Parker's is Emory University School of Medicine; the card makes no claim about their earlier work." |

## Points given extra care

### snk1919dekret: age range and para. 8

- **Age range.** On the Commons rendering at 1920 px, para. 1 reads "1) Все население Республики в возрасте от 8 до
  50 лет, не умеющее чи- / тать или писать, обязано обучаться грамоте на родном или русском языке, по" (p. 845), then
  "желанию." (p. 846). The digit is an 8 (crop `img/snk_8_zoom.png`), and the word is "обучаться", not Gluschenko's
  "обучиться". The Wikisource transcription agrees.
- **Para. 8.** The image of p. 846 reads: "8) Уклоняющиеся от установленных настоящим декретом повинностей и
  препятствующие неграмотным посещать школы привлекаются к уголовной ответственности."
  - Two groups are criminally liable. The first is those who evade "the duties (повинностей) established by this
    decree". The second is third parties who prevent the illiterate from attending school.
  - The decree uses "повинность" in para. 3, for the labour duty (трудовой повинности) of the literate to teach. Para. 1
    puts the learner's obligation as "обязано обучаться", not as a повинность, and para. 7 imposes an "обязанность" on
    supply organs.
  - So the text leaves open whether an illiterate person who refuses to learn falls under para. 8. The literate who
    dodge teaching plainly do, and so do obstructers.
  - Gluschenko's "санкции за попытку уклониться от учения" (p. 250) is her reading. The card states this correctly.
  - DRAFT_v6 L737 attributes "up to criminal liability" to Gluschenko, which holds as her words. As a report of the
    decree it goes past para. 8.

### antonio1672bibliotheca: indirect speech and pp. 337/338

- **Who speaks.** The p. 337 image confirms the structure the card describes.
  - The appendix opens "QVERITVR non obscurè nec infrequenter alter sexus, & accusare solet …", then "Recordantur
    quippe se legisse …".
  - The quoted sentence "Vnde ergo sibi contigisse iniquiorem hanc imperitiæ sortem, & sequestratæ ab iis omnis
    disciplinæ, nisi ab usurpatione virorum, qui, ne minùs imperent, ab instrumentis imperandi foeminas nunquam non
    arcuëre." is an accusative-and-infinitive rhetorical question ("contigisse") governed by the women's complaint.
    "sibi" refers to the women. It is oratio obliqua, not Antonio's assertion.
  - The complaint continues onto p. 338 ("Porro in numerato habent …", "Neque nesciunt …").
  - Antonio's own voice begins at "At nec audebimus nos Hispani … aut sceptrum, artes, doctrinam invidere." (p. 338).
- **Page.** The whole quoted sentence is on p. 337; the header reads "337" on the image.
- **Antonio's punctuation.** The mark after "intercedere" on p. 338 is blotted: it reads as a comma or a semicolon.
  The card's comma is acceptable.
- **The article's version.** Castillo Gómez and Martínez (p. 25) present the sentence as Antonio "denounced" the
  exclusion. Their n. 4 Latin drops "nunquam non" and reads "foeminae arcuere"; their English "have always kept"
  renders the print correctly.
- **Bearing on DRAFT_v6 L301-302.** "named the motive" attributes to Antonio a reported complaint that he then
  concedes. Both cards say so.

### The RS novelty verdict

- **Each named work against its card.** Each work in "The closest works, opened this run" does what the table says,
  on the evidence V-2 read:
  - Balán: one firm and 15 texts; the colonial-clerks analogy is on p. 9. Recourse, contest and redress have 0 hits.
  - Knaus: tool-user reduction on p. 473; the school as the venue for literacy on p. 483.
  - Domínguez Figaredo and Stoyanovich: the recourse principle (from Murad) in p. 4 Table 1.
  - Maas 2022: the bank case on p. 1495; degree factors and exit on p. 1497; external control on p. 1498;
    contestation on p. 1499.
  - Pi et al.: the strategies on pp. 8-10; partial victories on p. 13.
  - Lazar: pp. 14 and 16. Maas 2025: p. 33.
  - Shapiro and Ivic: abstract only, as labelled.
- **Was anything claimed from an unopened hit?** No claim in the verdict rests on a hit nobody opened.
  - The four abstracts in row 2 (Ginsberg and Zhao, Krichevsky, Jeon et al., Knaus) and the three in row 4 (Nichols
    et al., Rapanta et al., Fuller) are logged as read (RS.log.md lines 31 and 33). No claim in the verdict rests on
    them.
  - The unopened leads (the India skilling paper; Figuera 2026; Zhang 2026) are labelled UNVERIFIED and carry no
    weight.
  - Two items rest on cards from earlier runs, not on files opened in this run: the verdict's "cards already held
    (Proctor and Rish; Kamperman and Graff; MLA Task Force; Kalantzis and Cope)", and "Nama (2026a, 2026b) put the
    cost on the people agents act for". The second is said "as carded" in the table, but the C1 and C2 bullets do not
    repeat that. The lead should read both as "per held cards".
  - "Earlier runs (2-3 Dec) covered ERIC and DOAJ" comes from the DRAFT_v6 L99-100 note, not from this run.
- **Search reproducibility.**
  - V-2 reran the arXiv queries. With "history" in all five, the counts are 0, 0, 0, 1, 0. With "history" only in the
    first, they are 0, 2, 0, 10, 0, which is the drafter's result. So the table's query description ("abs:"AI
    literacy" AND abs:history AND abs:campaign / AND abs:corporate / …") is ambiguous; read it as "history" in the
    first query only.
  - The arXiv count for "AI literacy" AND campaign is 1 today (a Sudan deepfakes paper, not relevant).
  - V-2 ran one Consensus query of its own: "AI literacy programmes by technology companies compared with historical
    literacy campaigns: errors, control, accountability and recourse for affected people", 30 results. On titles alone,
    the closest results are works already carded (Domínguez, Kalantzis and Cope, Oleart and Flores Moleón, Lund and
    Teel, Nama). No title suggests an error-by-error or five-goods test. These are titles only and unverified as
    evidence.
- **Verdict on the verdict.** C1 and C2 "survive, narrowed" and C3 "does not hold as novelty" are supported by what was
  opened, within the stated database limits (no ACM DL, Google Scholar, Scopus, Web of Science or PhilPapers; OpenAlex
  and Semantic Scholar search rate-limited).

### The Gädeke contest (DRAFT_v6 L220-224)

The source is the Utrecht repository PDF, sha256 0ee9d676… (identical in `pdfs/N1_republican_domination/` and
`pdfs/nadella/R3/`). Printed = PDF + 197.

- **The quotations.**
  - The draft's L220-221 quotation, "is structurally enabled and thus serves as the basis of a persisting status
    asymmetry", is verbatim on p. 200 (and again in the conclusion, p. 219). In both places it completes "whether and
    whom the mugger dominates depend on whether his power …". The condition is structural enablement, and "persisting"
    qualifies the status asymmetry.
  - The p. 214 quotation is verbatim: "In fact, episodic forms of power are only instances of domination when the
    relevant power is itself structurally enabled."
- **The context on p. 214.** The sentence before is "This, in turn, allows an assessment of episodic cases of power
  without falling back into a purely interactional model of power". The sentence after is "If they are based on a mere
  opportunistic capacity to interfere, they are not cases of domination". So on Gädeke's account an episode can be
  domination when the power behind it is structurally enabled. Duration is not her test.
- **Pettit's own view.** The same page says of Pettit: "For him, any capacity to casually interfere at will counts as
  domination." p. 202 says "Pettit himself explicitly considers the mugger to be an instance of domination" (n. 13).
- **What partly supports the draft.** p. 202 motivates the puzzle by contrasting the "institutionally stabilized"
  relations that "stretch over time" with "the transient, episodic nature" of the mugger encounter. A duration reading
  is a reading of her puzzle, not of her solution.
- **Result.** The RS report's "contests" holds. L221-222 ("a single refund decided by a single agent is an episode.
  The republican standard therefore applies only where the relation lasts") does not follow from the Gädeke text cited.

## The 31 quotations the precheck did not find

The numbering is the precheck's (`quotes_in`, 25 characters or more), mapped to the card text by V-2.

| card # | quotation (opening words) | result | where |
|---|---|---|---|
| antonio #1 | "338 APPENDICES AD BIBLIOTH." | exact on image (running head) | n345 |
| antonio #2 | "sceptrum, artes, doctrinam" | exact on image | p. 338 |
| antonio #3 | "Queritur non obscurè nec infrequenter alter sexus …" | exact on image under the card's normalisation; the print has "[Q]VERITVR" and long s | p. 337 |
| antonio #4 | "The other sex complains …" | not a source quotation: the drafter's labelled English rendering; the Latin is exact | — |
| antonio #5 | "Unde ergo sibi contigisse …" | exact on image ("Vnde" in print) | p. 337 |
| antonio #6 | "Whence then [they ask] …" | not a source quotation: labelled rendering | — |
| antonio #7 | "At nec audebimus nos Hispani …" | exact on image (the mark after "intercedere" is blotted) | p. 338 |
| antonio #8 | "Nor shall we Spaniards …" | not a source quotation: labelled rendering | — |
| branch #5 | "USHR, 39th Cong., 1st Sess." | wording differs: the print has (USHR, “39th Cong., 1st Sess.” 180); fix given above | p. 59 |
| castillogomez #1 | "perpetuate a form of documentary elitism" | exact (the precheck missed it through quote pairing in the Summary) | p. 27 |
| congress #5 | "They debased him by law …" | exact on image | p. 180, col. 1 |
| congress #6 | "So in this District the withholding …" | exact on image | p. 180, col. 1 |
| dominguez #4 | "When a system fails and adversely impacts …" | exact (Table 1 cell, layout text) | p. 4 |
| gluschenko #1 | "on the mobilisation of the literate …" | not a source quotation: labelled rendering; the Russian is exact | — |
| gluschenko #4 | "Ликвидация безграмотности. 1. Декрет. 2. Инструкция. М.: Гос. изд-во, 1920" | exact on image (n. 7) | p. 250 |
| gluschenko #5 | "Поскольку овладение грамотой …" | exact on image (line-break hyphen "ответствен-/ности") | p. 250 |
| japan #6 | "Collecting information, investigating cases …" | exact in the Cabinet Office outline | outline p. 1 |
| japan #7 | "Guidance, advice and announcement …" | exact in the outline | outline p. 1 |
| japan #8 | "Aiming to be the friendliest country …" | exact in the outline | outline p. 1 |
| jcwyh2025shiyong #1 | "cultivating moral people (立德树人)" | exact in the CSET file | CSET p. 2 |
| jcwyh2025shiyong #3 | "correct in direction, healthy in content …" | exact | CSET p. 3 |
| jcwyh2025shiyong #5 | "training as the foundation and technology as a tool" | exact | CSET p. 3 |
| jcwyh2025shiyong #9 | "underprivileged communities" | exact | CSET p. 7 |
| jcwyh2025shiyong #13 | "without first consulting high-quality textbooks …" | exact | CSET p. 10 |
| jcwyh2025shiyong #14 | "AI plagiarism [detection] tools" | exact | CSET p. 10 |
| kallaway #5 | " pp. 62-63, n. 60 citing " | not a quotation: a precheck pairing artefact (text between two quotations) | — |
| snk #2 | "In order to give the whole population …" | not a source quotation: labelled rendering; the Russian preamble is exact on image | p. 845 |
| snk #4 | "The whole population … aged from 8 to 50 …" | not a source quotation: labelled rendering; the Russian is exact on image ("от 8 до 50 лет") | pp. 845-846 |
| snk #6 | "draw the whole literate population …" | not a source quotation: labelled rendering; para. 3 exact on image | p. 846 |
| snk #8 | "the working day is shortened by two hours …" | not a source quotation: labelled rendering; para. 5 exact on image | p. 846 |
| snk #10 | "Those who evade the duties …" | not a source quotation: labelled rendering; para. 8 exact on image | p. 846 |

Tally of the 31:

| result | count | which |
|---|---|---|
| exact on the page image, in the original-language file or in the named companion file | 20 | antonio 5, shiyong 6, gluschenko 2, japan 3, congress 2, castillogomez 1, dominguez 1 |
| wording fixed | 1 | branch #5 |
| not a source quotation: the drafter's English rendering, labelled as such on the card, whose original is exact | 9 | antonio 3, snk 5, gluschenko 1 |
| not a quotation: precheck artefact | 1 | kallaway #5 |
| not found | 0 | |

Beyond the precheck, V-2 found two quoted strings that are not in their sources:
- pi2026push: "tool provider";
- fmcide2025national: "to advocate for their rights" (the source has no "to").

Both are fixed above.

## DRAFT_v6 lines read against these cards (read only; nothing here is for the manuscript)

| draft line | V-2's reading |
|---|---|
| L254-255 (Boutwell) | Words, House, January 1866 (18 Jan) and Globe p. 310 hold. "Asked of a literacy test in the South" narrows: Boutwell objects to "this proposed restriction" in the District and predicts how a test would be administered in South Carolina and Alabama |
| L251 ("quoting Stevens") | Branch p. 48 quotes Edward W. Stevens Jr. (1988, p. 85), per his works cited. This is outside the named lines; the RH report flags it |
| L281-283 (Scofield) | Words and p. 180 hold (10 Jan 1866, col. 1) |
| L296-298 (Phule p. 50) | Words hold in the transcription, with "the Bhats" as subject; the page belongs to the transcription |
| L301-302 (Antonio) | Words, p. 337 and 1672 hold. "Named the motive" narrows: the sentence is a reported complaint. "Around 1648" is unverified (their dating) |
| L337-339 | The 1918 title is on Gluschenko p. 250. My Duties, Lovedale and the seven-word list are on Kallaway pp. 62-63; the list is Kallaway's report of Murray 1929 (blocked) |
| L387 | Castillo Gómez and Martínez pp. 27 and 23 hold |
| L433 | Giddy's "would teach them to despise their lot in life, instead of making them good servants in agriculture" is in the June text, which the card names (not re-carded here) |
| L736-738 | "Eight" holds on the official text (image). Gluschenko's "6" is her text, not the decree's. "Up to criminal liability" is her reading of para. 8 |
| L344-346, L592, L629, L631, L633 | The China cells rest on jcwyh2025shiyong as quoted. jcwyh2025tongshi narrows the competence and error-5 cells (L102, L107 there) |
| L604-608 | No new voice gives an enforceable record or remedy. AU (printed pp. 34-35), Kenya (p. 81) and Chile (p. 5) give them in form only. Japan has no equivalent of Korea's art. 3(2) |
| L220-224 | Contested: see "The Gädeke contest" above |

## Tally

| verdict | RH (10) | RV (8) | RS (9) | total (27) |
|---|---|---|---|---|
| VERIFIED | 7 (castillogomez, congress, gluschenko, hansard, kallaway, murdoch, phule) | 6 (shiyong, japan, au, mcti, chile, kenya) | 6 (balan, knaus, dominguez, maas2022, maas2025, shapiro) | 19 |
| FIX | 3 (snk, branch, antonio (small)) | 2 (tongshi, fmcide) | 2 (pi, ivic) | 7 |
| OVERSTATED (small) | 0 | 0 | 1 (lazar) | 1 |
| REJECT | 0 | 0 | 0 | 0 |

## What stays unverified after this pass

- The provenance of the eol.cn reprints of both Chinese guides against the issued text or the WeChat original.
- No official English translation of Japan's Act was opened; all renderings are the drafter's.
- The 1920 Gosizdat pamphlet (Gluschenko's source for "6"). The 1919 *Izvestiia* printing was not seen; V-2 read the
  1943 reprint only.
- Which motion Boutwell's "this proposed restriction" refers to (Globe p. 310).
- The date of the Gynaeceum manuscript (BNE Mss/7343, "c. 1648").
- Pages of the 1991 Phule edition.
- Murray 1929, pp. 176-178.
- The 1926 Bowman revision of *My Duties*.
- Lazar and Pi are read in preprint, not version of record. Shapiro, Ivic and Nama 2026b are read at abstract level.
- The Consensus result lists behind RS_NOVELTY_SEARCH rows 2-6 were not saved; V-2 reran one query of its own and the
  arXiv queries only.
