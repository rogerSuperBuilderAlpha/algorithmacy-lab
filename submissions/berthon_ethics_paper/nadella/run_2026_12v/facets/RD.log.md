# RD log (drafter RD, stage D, run_2026_12v), 5 Dec 2026

Agent-drafted. One line per search or source, in order. Times are session order, not clock times.

| # | Query or URL | Result | Status |
|---|---|---|---|
| 1 | grep CARD_INDEX/references.bib/cards for Ben-Shahar, Kasler, Van Hove, plain language, Masson, Arbel, Benoliel, Becher, Bakos, readability, disclosure, unfair | bakos2009does, benshahar2011failure, willis2008against, arbel2022contracts, arbel2025how, laux2024three already carded; no CJEU unfair-terms card; no plain-language card | CARDED (those keys; not re-carded) |
| 2 | OpenAlex "plain language laws consumer contracts" | Blasie 2021 (SSRN), Blasie 2023 (Wis. L. Rev.), Bowen/Steinberg/Duffy 1986 Visible Language, Stoop 2011, de Stadler 2017 | leads |
| 3 | OpenAlex "plain language statutes review" | Alschner 2020 (conference), Butt 2012, Giacomin 2024 | SKIPPED (not on point or low venue) |
| 4 | OpenAlex "readability formulas critique manipulation" | nothing on point | NOT FOUND |
| 5 | OpenAlex "plain language comprehension experiment contract" | van Boom et al. 2016 JCP; Jacquet et al. 2026 ELR; Guitton et al. 2025 (ACM) | leads |
| 6 | OpenAlex titles: Ben-Shahar & Chilton 2016; Bailin & Grafstein; Luguri & Strahilevitz 2021; Seira et al. 2017; Loughran & McDonald 2014 | all resolve (JLS 45(S2); Lang. & Comm. 21(3); JLA 13(1); AEJ:EP 9(1); J Finance) | records verified |
| 7 | Crossref Masson & Waldron 1994 | 10.1002/acp.2350080107, Applied Cognitive Psychology 8(1) 67-85 | verified |
| 8 | Crossref Bailin & Grafstein 2001 | 10.1016/s0271-5309(01)00005-2, Language & Communication 21(3) 285-301 | verified; not fetched (Elsevier, paywalled) |
| 9 | https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:31993L0013 | 200, official text | DONE eu1993unfair |
| 10 | EUR-Lex TXT/HTML CELEX:62013CJ0026 (no &from) | 404 | retry |
| 11 | https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:62013CJ0026&from=EN | 200 | DONE cjeu2014kasler |
| 12 | https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:62014CJ0096&from=EN | 200 | DONE cjeu2015vanhove |
| 13 | EUR-Lex document page CELEX:62014CJ0096 | ECLI:EU:C:2015:262 | record |
| 14 | https://journals.uc.edu/index.php/vl/article/download/5434/4298 | 200 PDF; OJS page metadata; journal "about" page says peer-reviewed | DONE bowen1986analyzing (author order MISMATCH: OJS Steinberg first, print Bowen first) |
| 15 | https://doi.org/10.5553/elr.2026.50 | 200; full text in page's embedded HTML; openAccess true | DONE jacquet2026plain |
| 16 | https://link.springer.com/content/pdf/10.1007/s10603-016-9317-9.pdf | 200 PDF, CC BY | DONE vanboom2016if |
| 17 | https://academic.oup.com/jla/article-pdf/13/1/43/36669915/laaa006.pdf (Luguri & Strahilevitz 2021) | 403 bot wall | BLOCKED (Journal of Legal Analysis 13(1) 43-109, DOI 10.1093/jla/laaa006) |
| 18 | https://www.aeaweb.org/articles/pdf/doi/10.1257/pol.20140404 (Seira et al. 2017) | 403 bot wall | BLOCKED (AEJ: Economic Policy 9(1) 277-307) |
| 19 | Crossref Martinez, Mollica, Gibson | JEP: General 153(5) 1153-1164, DOI 10.1037/xge0001572; preprint 10.31234/osf.io/hpxqu. (A DOI guessed first, xge0001530, resolved to a different paper; discarded.) | verified |
| 20 | https://osf.io/hpxqu/download | 200, preprint PDF 7 pp. | DONE martinez2024so (preprint read; journal version not opened) |
| 21 | SSRN Delivery.cfm?abstractid=2711474 (Ben-Shahar & Chilton) | 403 bot wall | BLOCKED |
| 22 | chicagounbound.uchicago.edu search and viewcontent | 403 bot wall | BLOCKED (stopped trying the site) |
| 23 | Crossref Duffy & Kabance 1982 | J Educ Psych 74(5) 733-748, DOI 10.1037/0022-0663.74.5.733 | verified; not fetched (APA); reported secondarily in bowen1986analyzing |
| 24 | Crossref Seizov, Wulf, Luzak 2019 | JCP 42(1) 149-173, DOI 10.1007/s10603-018-9393-0 | verified |
| 25 | Springer PDF for Seizov et al. 2019 | landing page, "Buy article" | BLOCKED (paywalled; Journal of Consumer Policy) |
| 26 | Crossref Luzak et al. 2023 / Benoliel 2024 SSRN | Luzak et al. JCP 46(3) 307-333 OA; Benoliel 2024 "Have Plain Language Laws Kept Up with the AI Revolution?" SSRN only | lead / SKIPPED (preprint) |
| 27 | https://link.springer.com/content/pdf/10.1007/s10603-023-09543-w.pdf | 200 PDF, open access | DONE luzak2023abc |
| 28 | Semantic Scholar DOI:10.1086/688405 and DOI:10.1002/acp.2350080107 | abstracts elided by publisher | no abstract |
| 29 | Crossref works/10.1002/acp.2350080107 | abstract present in record | DONE masson1994comprehension (abstract only; Wiley full text BLOCKED) |
| 30 | OpenAlex works/doi:10.1086/688405 | abstract (inverted index) | DONE benshahar2016simplification (abstract only) |
| 31 | Precheck run on a scratch copy of the ten cards (tools/precheck.py RD --no-net; output kept in scratchpad, not in verify/) | 10 cards, fields ok, sha256 match, 45 quotations all located, 0 NOT FOUND | check |
| 32 | Card cap reached (10). Not carded: Luguri & Strahilevitz 2021, Seira et al. 2017, Seizov et al. 2019, Bailin & Grafstein 2001, Duffy & Kabance 1982, Loughran & McDonald 2014 (all blocked or paywalled); Blasie 2021/2023 (law reviews, not read) | | SKIPPED (cap / blocked) |
