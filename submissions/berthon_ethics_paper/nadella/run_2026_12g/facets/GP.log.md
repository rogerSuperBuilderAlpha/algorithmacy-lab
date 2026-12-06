# GP log — law and states (run_2026_12g, stage D)

*Drafter GP (Claude, Opus 5.5), 3 Dec 2026. One line per search and per source. Times local.*

- 19:10 grep CARD_INDEX.md, references.bib, run_2026_11/cards, run_2026_12/cards for the nine keys and titles (Framework Act / Basic Act / Enforcement Decree / YUVA / Governance Guidelines / Markey / Casar / Sophia / 人工智能素养框架) -> none carded. Related cards already indexed: koreatimes2025national (Korea textbook reversal), moe2025guide, pib2025soar, oecd2026empowering, eu2024aiact, euomnibus2026
- 19:14:25 fetch https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=73499&lang=ENG -> 200 HTML 169539b [korea2025framework]
- 19:14:29 fetch https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=73696 -> 200 HTML 132834b [korea2026enforcement]
- 19:14:31 fetch https://www.msit.go.kr/eng/bbs/view.do?sCode=eng&mId=4&bbsSeqNo=42&nttSeqNo=1214 -> 200 HTML 371030b [msit2026ai]
- 19:14:33 fetch http://www.moe.gov.cn/srcsite/A06/jcys_jyzb/202611/t20261126_1459657.html -> 200 HTML 18273b [moe2026notice]
- 19:14:33 fetch https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc2025115685601.pdf -> 200 PDF 68 pp. [meity2025india]
- 19:14:35 fetch https://negd.gov.in/wp-content/uploads/2026/01/yuva.pdf -> 200 PDF 2 pp. [pib2026yuva]
- 19:14:36 fetch https://www.markey.senate.gov/imo/media/doc/letter_to_google_on_ai_and_schools.pdf -> 200 PDF 3 pp. [markey2026letter]
- 19:14:37 fetch https://casar.house.gov/.../congressional-letter-in-response-to-googles-plan-to-disable-search-in-k-12-schools-who-ban-ai.pdf -> 200 PDF [casar2026letter]
- 19:14:38 fetch https://www.mckoolsmith.com/assets/htmldocuments/noindex/Google%20LLC%20Class%20Action%20%E2%80%94%20Complaint.pdf -> 200 PDF 146 pp. [sophia2026complaint]
- 19:15 text extracted: HTML with a stdlib parser (python3 -I, script outside the download dirs), PDFs with pdftotext -layout; .txt beside each file
- 19:17 read korea2025framework act.txt in full (arts. 1-43, Addenda); grep explanation / impacted / fine / complaint / objection / remedy / grace / defer / suspend
- 19:19 fetch https://elaw.klri.re.kr/eng_service/lawView.do?hseq=73499&lang=ENG -> 200 18494b (frame page; disclaimer "Translations provided here are for reference only, and are neither official nor legally effective.") ; fetch https://elaw.klri.re.kr/eng_service/main.do -> 200 166738b
- 19:21 read korea2026enforcement decree.txt (arts. 1-33, Addenda); Appendices 1-2 not on the content page
- 19:22 fetch https://elaw.klri.re.kr/eng_service/lawView.do?hseq=73696&lang=ENG -> 200 18575b; no appendix link found -> decree Appendix 2 (fine schedule) BLOCKED (not on KLRI English page)
- 19:24 read msit2026ai page.txt in full; JSON-LD datePublished 2026-02-25; attached Korean PDF and English .docx not opened
- 19:26 read moe2026notice notice.txt; framework body is an attachment W020261126574476899364.docx
- 19:27 fetch http://www.moe.gov.cn/srcsite/A06/jcys_jyzb/202611/W020261126574476899364.docx -> 200 36750b; text extracted (stdlib zip/xml, python3 -I); read whole framework (4 dimensions, 12 indicators, 3 stages); grep 思想 政治 申诉 质疑 拒绝 -> 0
- 19:30 read meity2025india printed pp. 1-10, 12, 17-18, 27, 32-33, 38, 42 (PDF pp. 1-12, 14, 19-20, 29, 34-35, 40, 44); no publication date found in pages read
- 19:33 read pib2026yuva pp. 1-2 in full; "10 Lakh learners" target; no enrolment figure
- 19:34 read markey2026letter pp. 1-3 in full
- 19:35 read casar2026letter pp. 1-7 in full; 39 signatures counted
- 19:37 read sophia2026complaint ECF pp. 1-7, 50-54, 73-74, 84-86, 91-92, 143-146 (about 24 of 146)
- 19:38 CourtListener API v4 search for docket 2:26-cv-01076 (txed) -> no usable response; docket not confirmed independently
- 19:40 websearch (discovery only) "YUVA AI for All enrolment lakh PIB 2026" -> official 10 lakh target; aimindia.in (third party) gives 85.27 lakh as of 8 Jul 2026 citing an unnamed government backgrounder; static.pib.gov.in Feb 2026 PDF listed
- 19:41 fetch https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/feb/doc2026219796301.pdf -> 200 PDF 7 pp. [pib2026yuva_check] dated 19 Feb 2026; YUVA AI for All "targeting 1 crore citizens" (PDF p. 3); no enrolment count
- 19:42 websearch (discovery only) "\"85.27 lakh\" YUVA AI for All" -> only aimindia.in; no government source. Gemini 8.53M: NOT FOUND in any government text (3 attempts; stop)
- 19:44 EU task: fetch https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:02024R1689-20260727 -> 200 160927b, title "Consolidated TEXT: 32024R1689 — EN — 27.07.2026", amended by M1 = Reg. (EU) 2026/1744 (OJ L 1744, 24.7.2026); text extracted to consol.txt
- 19:45 fetch https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX:32024R1689 (to see whether a later consolidation exists) -> HTTP 202, 0 bytes (bot wall); not retried. Later consolidated versions NOT CHECKED
- 19:46 read consolidated arts. 3(56), 4, 26(6)-(7), 85, 86, 113 and chapter/section headings; read saved Omnibus 32026R1744.txt (sha256 139b2b57...7c7) recital (40), Art. 1 points (5), (39), (40), Art. 4; original 32024R1689.txt art. 4 and art. 113 for comparison
- 19:50 grep DRAFT_v4.md, STRUCTURE.md, ARGUMENT_AND_OUTLINE.md for Korea / India / art. 86 / 26(6)-(7) / 3(56) / Markey / Casar
- 19:52 DONE korea2025framework; DONE korea2026enforcement; DONE msit2026ai; DONE moe2026notice; DONE meity2025india; DONE pib2026yuva; DONE markey2026letter; DONE casar2026letter; DONE sophia2026complaint
- 20:05 own mechanical check (scratch script importing tools/precheck.py functions; prints to terminal, writes nothing): 9 cards, sha256 all match, all tags allowed, 110 quoted strings of 25+ chars, 0 not found after fixes (5 initial misses: 2 ligature, 1 page-break, 2 non-source strings in quotes; each reworded). Chinese quotations under 25 chars (10) checked by grep: all found
