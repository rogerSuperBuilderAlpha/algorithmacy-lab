# WV log, run_2026_12w (drafter WV, 5 Dec 2026)

Agent-drafted log. One line per search or source: time, query or URL, result, outcome.

## Pre-checks against existing cards (grep of literature/CARD_INDEX.md, references.bib, literature/cards/, nadella/run_*/cards)

- 15:10 lead 30: aft2025aft (run_2026_12, V2) carded; its card labels who supplies the $23m UNVERIFIED. Firms' own July 2025 pages not carded -> search.
- 15:10 lead 31: aft2026ai (run_2026_12, V1) carded: the Microsoft-signed MOA, signed 09/07/2026, seven blank provider slots. Anthropic signature not carded -> search.
- 15:10 lead 32: Oversight Board carded through scholarship (douek2023meta, wong2022meta, klonick2018new, oversight2022q1, dxd_foundation); the Charter itself not carded -> search.
- 15:10 lead 33: no card for Google's AI Principles revision -> search.
- 15:10 lead 34: no card for Coursera audit change -> search.
- 15:10 lead 35: CARDED openai2025ai (the Workforce Blueprint, p. 5: "help 10 million Americans improve their AI skills by 2030"); simo2025expanding saved in run_2026_12/V2.
- 15:10 lead 36: CARDED smith2025microsoft ($4 billion over five years; 20 million credentials "In the next two years").
- 15:10 lead 37: CARDED euomnibus2026 (new art. 4(1) quoted with an ellipsis); re-check exact wording against local text.
- 15:10 lead 38: references.bib has nyosc2025enforcement (report 2024-N-6, read part); no card -> card.
- 15:10 lead 39: references.bib has cfpb2022adverse; no card for the May 2025 withdrawal -> search.
- 15:10 lead 40: CARDED nadella2025looking (29 Dec 2025), nadella2026frontier (14 Jun 2026), nadella2026reverse (12 Jul 2026), all dxd_foundation; DRAFT_v10 cites Nadella 2026a = "Models as Insider Risks" (10 Oct 2026, L1101) and Nadella 2026b (L215, L419).

## Searches and sources
- 15:14 lead 31: GET https://www.aft.org/press-releases -> 404. GET https://www.aft.org/search?keys=Anthropic -> 200; result link /press-release/aft-uft-and-anthropic-sign-binding-ai-safety-and-privacy-agreement-schools.
- 15:15 lead 31: GET the release -> 200; "For Release: Tuesday, November 10, 2026"; links Final_Signed_Anthropic_Agreeemnt_102226.pdf. Saved WV/aft2026anthropic/release.html, release.txt.
- 15:16 lead 31: GET the PDF -> 200, 30 pp., DocuSign. pdftotext; page markers added (agreement_paged.txt). Line diff against run_2026_12/V1/aft2026ai/aft2026ai.txt: same template; differences = Anthropic party, Addendum C Anthropic entry (Claude for Teachers only; IP-only indemnity; research use of Insights telemetry), blank Addenda A/B, minor wording.
- 15:18 lead 31: rendered PDF p. 19 and p. 30 to images (scratchpad). Academy signed 10/22/2026 (Robert Weil); provider block blank; certificate "Status: Sent", "Signatures: 1". Anthropic signature NOT shown on the posted copy.
- 15:19 lead 31: GET https://www.anthropic.com/news -> 200; no AFT/standard item in listing links.
- 15:20 WebSearch "Anthropic AFT AI Safety and Privacy Standard schools Claude for Teachers November 2026" -> EdWeek, K-12 Dive, GovTech, anthropic.com/news/claude-for-teachers and others.
- 15:21 GET K-12 Dive /news/anthropic-enters-student-ai-privacy-agreement-with-teachers-unions/874193/ -> 200, saved WV/k12dive2026anthropic (not carded; corroborates release; says Microsoft agreement in effect 1 Nov 2026).
- 15:21 GET https://www.anthropic.com/news/claude-for-teachers -> 200, saved WV/anthropic2026claude (14 Jul 2026; updated 13 Nov 2026; "working with the American Federation of Teachers to align our terms"; not carded).
- 15:21 GET EdWeek anthropic-agrees-to-protections-for-teachers-who-use-claude/2026/11 -> 200, saved; DONE sparks2026anthropic.
- 15:30 DONE aft2026anthropic (lead 31: CORRECTED).
- 15:31 lead 30: WebSearch "National Academy for AI Instruction Microsoft $12.5 million OpenAI $10 million Anthropic $500,000" -> openai.com/global-affairs/aft, CBS, Chalkbeat, EdWeek, CTV and others.
- 15:32 GET https://openai.com/global-affairs/aft/ -> 200 (8 Jul 2025; $10m over five years, $8m direct + $2m in kind). DONE openai2025working.
- 15:32 GET Chalkbeat 2025/07/08 -> 200, saved (OpenAI $10m only; not carded). GET EdWeek 2025/07 -> 200, saved ($23m total only; not carded).
- 15:34 WebSearch second query for the Microsoft and Anthropic shares -> CBS, CTV, AOL/Fortune (snippet: earlier version misstated Anthropic's amount), Yahoo/NYT (snippet: Microsoft over two years; not opened, UNVERIFIED).
- 15:35 GET CBS /news/ai-training-academy-microsoft-openai-teachers-union/ -> 200; shares attributed to AFT spokesperson. DONE cunningham2025teachers. GET CTV -> 200 but body lacks the article text (saved, not used).
- 15:36 lead 32: WebSearch "Oversight Board charter PDF ..." -> oversightboard.com/governance/.
- 15:37 GET https://www.oversightboard.com/governance/ -> 200; Charter June 2025 and Bylaws June 2025 PDFs; both fetched (200). Exclusions are in Bylaws Art. 2 §1.2.1 (p. 20); ads only "future" (p. 28); ranking not mentioned in pages read. LLC and Trust agreements not opened. DONE oversight2025charter.
- 15:41 lead 33: GET blog.google responsible-ai-2024-report-ongoing-work -> 200 (4 Feb 2025, Manyika and Hassabis). GET ai.google/principles -> 200 (live). Wayback availability API -> closest 2025-05; CDX for ai.google/responsibility/principles/ -> 200 captures Nov 2024; GET capture 20241111202020id_ -> 200 (gzip; decompressed). Pledge "AI applications we will not pursue" present in Nov 2024, absent live ("will not" count 0). DONE manyika2025responsible.
- 15:46 lead 34: WebSearch "Coursera audit option change 2025 ..." -> blog.coursera.org/introducing-courseras-new-course-preview-experience. GET -> 200 (8 Aug 2025, byline Tim Hannan). DONE hannan2025introducing.
- 15:48 lead 38: local copy pdfs/N2_platform_law/us/osc_2024N6.pdf; re-fetched from osc.ny.gov -> 200, identical sha256. Read printed pp. 1-2, 7-11. DONE nyosc2025enforcement (bib key reused; no earlier card).
- 15:52 lead 39: Federal Register API (agency CFPB, term "withdrawal guidance documents", Apr-Jun 2025) -> 2025-08286, 90 FR 20084, 12 May 2025. GET full text -> 200. Circulars 2022-03, 2023-03, 2024-06 withdrawn. Not checked: any later reissue (UNVERIFIED). DONE cfpb2025interpretive.
- 15:55 lead 37: read pdfs/V1/eurlex/32026R1744_eurlex.txt ll. 166-171 (Art. 1 point (5), new Art. 4). DRAFT_v10 L54-57 quotations match. Card euomnibus2026 (CARDED) elides, with "...", the words "taking into account their technical knowledge, experience, education and training and the context the AI systems are to be used in, and considering the persons or groups of persons on whom the AI systems are to be used" (l. 169); no new card; noted for the lead.
- 15:56 leads 35, 36, 40: CARDED (see pre-checks); no fetch.
- 15:58 precheck copy run to scratchpad (tools/precheck.py with HERE pointed at a scratch dir; repo verify/ untouched): 9 cards, fields ok, sha256 match on all, every Key-facts quotation located except aft2026anthropic #27 ("Where persistent memory is permitted", quoted from the Microsoft copy and so marked in the card).
- 15:59 Not done: git (brief forbids; the repo CLAUDE.md's branch-and-push rule was not followed, per the brief).
