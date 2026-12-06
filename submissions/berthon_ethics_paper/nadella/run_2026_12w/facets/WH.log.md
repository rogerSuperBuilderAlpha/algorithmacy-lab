# WH log (run_2026_12w, facet WH, leads 1-10)

*Agent-drafted (drafter WH, Opus 5.5), 5 Dec 2026. Times are local, approximate.*

| time | query or URL | result | outcome |
|---|---|---|---|
| 10:00 | read D_BRIEF_COMMON.md, PLAN.md, LEADS.md, FACETS.md, run_2026_11/PLAN.md §§7-8, DECISIONS.md, DRAFT_v10 L254-579 | briefed | - |
| 10:05 | grep literature/CARD_INDEX.md, references.bib, cards/ for More, Mandeville, Giddy, 1543 Act, Negro Act/anti-literacy, UNESCO 1976, Persepolis, Taunton, Warr/1650, Las Casas/Oviedo | carded: roberts1835memoirs, hansard1807parochial, statutesrealm1817vol3, mccord1840statutes, rasmussen2010attended (abstract), georgia1830acts, northcarolina1831acts, virginia1831acts, alabama1832acts, unescoundp1976critical, lascasas1876historia, oviedo1853historia; not carded: Mandeville, Persepolis, Taunton, Warr, 1650 Act | - |
| 10:08 | lead 1: roberts1835memoirs card, p. 72 | "I allow of no writing for the poor" on p. 72, letter dated 1801 (p. 67), Harper NY 1835 vol. II; lead's "1834" is the London first edition, not checked | CARDED roberts1835memoirs |
| 10:10 | lead 3: grep pdfs/C/hansard1807.txt | "prejudicial to their morals and happiness; it would teach them to despise their lot in life, instead of making them good servants in agriculture" at txt l. 70, after column marker 798 (l. 52), before 799 (l. 72) | CARDED hansard1807parochial |
| 10:12 | lead 4: statutesrealm1817vol3 card (verified: true) | list of barred ranks, p. 896 | CARDED statutesrealm1817vol3 |
| 10:14 | lead 5: mccord1840statutes (s. XLV p. 413, writing only), rasmussen2010attended (abstract only, PMLA paywalled), GA 1829/NC 1830-31/VA 1831/AL 1832 cards | primary texts carded; no peer-reviewed full-text survey; 1847 not carded | continue search |
| 10:20 | lead 6: grep run_2026_12/H1/unescoundp1976critical/unesdoc_016574eo_wayback.txt for 120,000, 12%, million | "Over 120,000 men and women were made functionally literate" p. 11 (txt l. 266; footnote: estimate from five countries with data); "the million-odd illiterates reached" p. 174 (l. 7716); table p. 174; no "12%" in the report | CARDED unescoundp1976critical |
| 10:25 | WebSearch "Lind Johnston 1990 Adult literacy in the Third World" | SIDA PDF found at cdn.sida.se; catalogues say 1990, PDF says Oct 1986 | - |
| 10:27 | curl cdn.sida.se/.../-adult-literacy-in-the-third-world---a-review-of-objectives-and-strategies.pdf | 117 pp.; p. 53 computes "around 12%" from Assessment pp. 11 and 174; key lind1986adult already in references.bib, no card | DONE lind1986adult (correction) |
| 10:28 | sidalc.net UNESDOC records pf0000075047, pf0000092113 (WebFetch) | 403 | SKIPPED (1990 date not reconciled) |
| 10:30 | WebSearch "Declaration of Persepolis 1975 not an end in itself" | UNESCO webarchive PDF | - |
| 10:31 | curl webarchive.unesco.org/.../persepolis-declaration-literacy-1975-en.pdf | 4 pp.; both phrases present (PDF p. 2) | DONE unesco1975persepolis |
| 10:35 | archive.org advancedsearch title "fable of the bees" creator mandeville | 3rd ed. 1724 scan bim_eighteenth-century_..._1724 | - |
| 10:37 | curl djvu.txt + page_numbers.json; page image n343 | p. 328: "Knowledge both enlarges and multiplies our Desires", "very pernicious to the Poor", on the image | DONE mandeville1724fable |
| 10:40 | Crossref "Mandeville Essay on Charity and Charity-Schools" | Pongiglione and Tolonen 2016 EJPE 10.23941/ejpe.v9i1.215 (OA) | - |
| 10:41 | curl ejpe.org/journal/article/download/215/200 | read pp. 82-100 | DONE pongiglione2016mandeville |
| 10:42 | Crossref "anti-literacy laws slaves 1830s ..." | Willis 2023 Routledge book only | - |
| 10:43 | Crossref "Schools Inquiry Commission 1868 grades ... Taunton" | nothing usable | - |
| 10:45 | archive.org search "schools inquiry commission" | vol. I 1868, BSB scan 10762516bsb (IUP 1969 reprint not used) | - |
| 10:47 | curl 10762516bsb djvu.txt, page_numbers.json; images n34, n37, n41 | pp. 15, 16, 20 confirmed; three grades "about 14", "about 16", "18 or 19" | DONE schoolsinquiry1868report |
| 10:52 | WebSearch BHO "turning the Books of the Law" 1650 | BHO pp455-456 | - |
| 10:53 | curl british-history.ac.uk/no-series/acts-ordinances-interregnum/pp455-456 | Act of 22 Nov 1650, £20 penalty, English only, no court-hand | DONE parliament1650act |
| 10:55 | WebSearch Warr "Corruption and Deficiency" Harleian | Harleian vol. III; EEBO-TCP links | - |
| 10:56 | onlinebooks.library.upenn.edu who/Warr, John | TCP ids A97203, A56915 | - |
| 10:57 | quod.lib.umich.edu/e/eebo2/A97203, A56915 | 403 "Just a moment..." bot-check | BLOCKED (not circumvented) |
| 10:58 | raw.githubusercontent.com/textcreationpartnership/A97203, A56915 | both are other works (Warr's Priviledges of the People; Quintilian) | SKIPPED, deleted |
| 11:00 | archive.org search "harleian miscellany"; djvu txt harleianmiscella03oldy (1744 v.3) | pamphlet pp. 239-249; "unknown Tongue" p. 246, "strange Tongue" p. 247; images n261, n262 confirmed (page_numbers.json off by 3 leaves; n257 = p. 242) | DONE warr1649corruption |
| 11:05 | Crossref "law French ... 1650", "John Warr ... 1649" | ODNB entry, book chapters; no OA journal article | - |
| 11:07 | OpenAlex doi:10.4324/9781003296188 (Willis 2023), doi:10.2307/274930 (Cornelius 1983 Phylon) | both closed | BLOCKED |
| 11:08 | WebSearch Missouri 1847 act text | UNL OER transcription; Missouri State Archives page | - |
| 11:09 | curl sos.mo.gov/archives/education/aahi/earlyslavelaws/slavelaws; teachinglegalhistory.unl.edu/s/oer/item/1838 | s. 1 quoted by both; approved 16 Feb 1847; Laws 1847 pp. 103-104 | DONE missouri1847act (secondary) |
| 11:10 | cdm16795.contentdm.oclc.org molaws/3556 (two API calls) | 403 Cloudflare challenge | BLOCKED (not circumvented), files deleted |
| 11:12 | lead 10: lascasas1876historia, oviedo1853historia cards; recheck pdfs/V2 OCR (sha256 match both cards) | Las Casas: "cosa es de reir, ó de llorar" p. 162; "á gente que la lengua en que se dice no entiende" p. 163 (sentence begins p. 162); Oviedo: "escuchar la teología deste requirimiento ... ni vos tenes quien se la dé á entender" and "con mucha risa" p. 31; 1516 exchange with Palacios Rubios pp. 31-32 | CARDED lascasas1876historia; CARDED oviedo1853historia |
| 11:15 | DRAFT_v10 L486-489 against statutesrealm1817vol3 | 1543 wording and p. 896 match the card | - |
| 11:20 | precheck (scratch copy, output outside repo) on 8 WH cards | field checks ok, sha256 match all; NOT FOUND only where the card declares OCR long s / side-notes (Mandeville, SIC, Warr) and one OCR break (Lind q2); Persepolis q2 fixed and re-run | - |
