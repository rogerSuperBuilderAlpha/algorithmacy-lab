# RW log (run_2026_12v, stage D)

*Agent-drafted search log. Facet RW: R1 "Move the work into the system, not the skill into the person (answers F3, F8)".*

| Time (5 Dec 2026) | Query or URL | Result | Status |
|---|---|---|---|
| 1 | library grep (CARD_INDEX, references.bib, cards/) for: saenger, word separation, scriptio, rayner, johnson2000, gavrilov, parasuraman, onnasch, casner, complacen, deskill, automation bias, offload, fernandes, kaiser, lusardi, brynjolfsson, felt, hutchins, bastani, budzyn, goddard, lyell, berberian, jachimowicz, kellogg2017 | Already carded: saenger1997space (book), garrett1998saenger and odonnell2000saenger (reviews), parkes1992pause, heilmann2020reading, knox1968silent, burnyeat1997postscript, gavrilov1997techniques, rayner1998unspaced, mirault2019reading and other spacing studies; parasuraman2010complacency, onnasch2014human, casner2014retention, grinschgl2021consequences, risko2016cognitive, bainbridge1983ironies, crootof2023humans, mitchell2026agents, langer2024effective, lee2025impact; fernandes2014financial, kaiser2022financial, willis2008against; brynjolfsson2025generative, otis2025uneven. bastani2025generative and budzyn2025endoscopist are in references.bib but have no card. | CARDED (each of the listed keys; not re-carded) |
| 2 | Crossref bibliographic: "Saenger Physiologie de la lecture et separation des mots Annales 1989" | 10.3406/ahess.1989.283633, Annales ESC 44(4) 939-952 | record OK |
| 3 | Crossref: Johnson "Toward a sociology of reading in classical antiquity" | 10.1353/ajp.2000.0053, AJP 121(4) 593-627 | record OK |
| 4 | Crossref: Goddard Roudsari Wyatt automation bias systematic review | 10.1136/amiajnl-2011-000089, JAMIA 19(1) 121-127 | record OK |
| 5 | Crossref: Berberian out-of-the-loop / sense of control | 10.1371/journal.pone.0034075, PLoS ONE 7(3) e34075 (2012) | record OK |
| 6 | Crossref: Hutchins "How a cockpit remembers its speeds" | 10.1207/s15516709cog1903_1, Cognitive Science 19(3) 265-288 | record OK |
| 7 | Crossref: Jachimowicz defaults meta-analysis | 10.1017/bpp.2018.43, Behavioural Public Policy 3(2) 159-186 | record OK |
| 8 | Crossref DOI 10.1073/pnas.2422633122 | Bastani et al. 2025 PNAS 122(26) | record OK |
| 9 | Crossref author Budzyń, colonoscopy deskilling | 10.1016/s2468-1253(25)00133-5, Lancet Gastroenterol Hepatol 10(10) 896-903; plus two letters and authors' reply in 10(12) 1060-1062 | record OK |
| 10 | Crossref: Kellogg root cause analysis failure to improve patient safety | 10.1136/bmjqs-2016-005991, BMJ Qual Saf 26(5) 381-387 | record OK |
| 11 | OpenAlex DOI lookups for OA locations (7 DOIs) | Persée (Saenger 1989, green); PMC3240751 (Goddard); Wiley pdfdirect (Hutchins, bronze); Cambridge PDF (Jachimowicz, hybrid); PMC12232635 (Bastani); BMJ QS PDF (Kellogg, bronze); Johnson 2000 closed | — |
| 12 | OpenAlex search for Budzyń | error response (API refused search) | retried via Crossref (row 9) |
| 13 | https://www.persee.fr/doc/ahess_0395-2649_1989_num_44_4_283633 | HTML with OCR of p. 939 only | — |
| 14 | https://www.persee.fr/docAsPDF/ahess_0395-2649_1989_num_44_4_283633.pdf | 403, "protected by altcha" challenge page | not bypassed; PDF route BLOCKED |
| 15 | Persée document page ?pageId=T1_940 ... T1_952 (links on the document page itself) | 200 each; OCR text per page; assembled into text.txt with [p. N] markers | DONE saenger1989physiologie (full-text, OCR strips punctuation and elisions) |
| 16 | PMC3240751 page | full HTML | DONE goddard2012automation |
| 17 | Wiley pdfdirect 10.1207/s15516709cog1903_1 (Hutchins 1995) | Cloudflare "Just a moment" challenge | attempt 1 |
| 18 | Semantic Scholar DOI lookup for Hutchins 1995 | only open route is the same Wiley pdfdirect URL | attempt 2-3; BLOCKED Hutchins 1995 (Cognitive Science 19(3) 265-288) |
| 19 | Cambridge PDF (Jachimowicz 2019, CC-BY) | 28-page PDF | DONE jachimowicz2019when (pp. 159-170, 175-177 read) |
| 20 | PMC12232635 page (Bastani 2025) | reCAPTCHA "Checking your browser" | not bypassed |
| 21 | Europe PMC REST PMC12232635/fullTextXML | 200, full text XML | DONE bastani2025generative |
| 22 | BMJ QS PDF (Kellogg 2017) | Cloudflare challenge | not bypassed; full text BLOCKED |
| 23 | PubMed efetch 27940638 | abstract | DONE kellogg2017our (abstract) |
| 24 | PLoS ONE printable PDF (Berberian 2012) | 6-page PDF | DONE berberian2012automation |
| 25 | PubMed esearch DOI 10.1016/S2468-1253(25)00133-5 -> 40816301; efetch | abstract; publisher full text not open | DONE budzyn2025endoscopist (abstract); letters 10(12) 1060-1062 and comment 10(11) e12 not read |
| 26 | Semantic Scholar search: Kellogg; Johnson 2000; Hutchins | 429 on one query; Johnson 2000 no open PDF | Johnson 2000 (AJP 121(4) 593-627, Project MUSE) BLOCKED: closed access |
| 27 | Crossref: Radley 2013 CPOE; Koppel 2005 CPOE | 10.1136/amiajnl-2012-001241 JAMIA 20(3) 470-476; 10.1001/jama.293.10.1197 JAMA 293(10) 1197 | record OK |
| 28 | PubMed elink 23425440 -> PMC3628057; Europe PMC fullTextXML | 200 | DONE radley2013reduction |
| 29 | PubMed efetch 15755942 | abstract; JAMA paywalled | DONE koppel2005role (abstract) |
| 30 | library grep: vaccaro2024, "When combinations of humans" | not carded (vaccaro2021contestability is a different work) | — |
| 31 | Crossref: Vaccaro Almaatouq Malone | 10.1038/s41562-024-02024-1, Nat Hum Behav 8(12) 2293-2303 | record OK |
| 32 | Europe PMC search DOI -> PMC11659167; fullTextXML | 200, CC-BY | DONE vaccaro2024when |
| 33 | check: Write reported jachimowicz2019when.md as "updated"; no other facet's local dir or log holds Jachimowicz, and the file on disk is the RW card | no other drafter's card overwritten, as far as the files show | note for lead |
| 34 | precheck functions (tools/precheck.py, imported, no file written) on the ten RW cards | sha256 match 10/10; basis and tags valid 10/10; every source quotation located; Saenger's English renderings moved to single quotes so they are not checked as quotations | — |
| 35 | Cap reached (10 cards). Not pursued: Parasuraman and Riley 1997, Strauch 2018, Lyell and Coiera 2017, Endsley 2017 (time and cap); several are adjacent to cards already in the library (parasuraman2010complacency, onnasch2014human, casner2014retention) | — | SKIPPED cap |
