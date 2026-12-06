# RF log (run_2026_12v, drafter RF)

Agent-drafted. One line per search and source.

All times 5 Dec 2026, in order. Client: generic UA research-fetch/1.0, no identifying data in any request.

| # | Query or URL | Result | Status |
|---|---|---|---|
| 1 | OpenAlex search x3 ("critique of AI literacy individual responsibility"; "autonomous model of literacy digital literacy critique"; "AI literacy critical neoliberal") | HTTP 429 on all three (parallel drafters) | SKIPPED (rate limit) |
| 2 | Crossref query.bibliographic x3 (critical AI literacy / autonomous model digital literacy Street ideological / AI literacy frameworks critique) | weak keyword hits; Weninger 2023 ELT Journal "Digital literacy as ideological practice" noted | lead |
| 3 | Consensus: critique of AI literacy as individualizing responsibility (25) | Lund and Teel 2026 (in draft, AIES conference); Oleart and Flores Moleón 2026; Shapiro et al. 2026; Nama 2026; Domínguez Figaredo and Stoyanovich 2023; Rapanta et al. 2025; Paljor et al. 2026 (RESPECT conf.) | leads |
| 4 | Consensus: skills as panacea / political economy of skills (15) | Keep and Mayhew 2010; Wheelahan et al. 2022; Lloyd and Payne 2003; Jackson and Jordan 2000; Marino and Dutta 2025 | leads |
| 5 | Consensus: digital divide access model critique (15) | Selwyn 2004; van Dijk and Hacker 2003; van Deursen and van Dijk 2018; Allmann and Blank 2021 | leads |
| 6 | Consensus: institutional isomorphism AI ethics (12) | Becker et al. 2025; de-Lima-Santos et al. 2024; Huhta et al. 2026; Maclure and Morin-Martel 2025; Kelley 2022 | leads |
| 7 | Consensus: regulatory capture AI governance (12) | Wei et al. 2024 (AIES conf.); Birhane et al. 2026 (FAccT conf.); Tallberg et al. 2024; Lancieri et al. 2025 (law journal); Metcalf 2025; Ulnicane et al. 2020 | leads |
| 8 | Consensus: path dependence digital inclusion policy (10) | Allmann and Blank 2021; Eynon 2020; James 2020 | leads |
| 9 | Consensus: AI literacy shifts burden vs accountability/redress (15) | Pi et al. 2026 (FAccT); Fanni et al. 2022; Oleart; Nama | leads |
| 10 | Consensus: historical institutionalism path dependence national AI strategies (10) | Bareis and Katzenbach 2021; Radu 2021; Xu et al. 2024; Zhu et al. 2025 | leads |
| 11 | Index grep (CARD_INDEX.md, references.bib, cards/) for all shortlisted keys and DOIs | oleart2026why, oleart2026how, nama2026agentic, nama2026from, balan2026skills, shapiro2026metacognitive, pangrazio2019, bulger2018promises, rudin2019, elish2019moral, jobin2019 already carded; shamir2008age and buckingham2006defining in bib only | CARDED oleart2026why; CARDED nama2026agentic; CARDED balan2026skills; CARDED shapiro2026metacognitive; CARDED rudin2019 (capability rival, used in report) |
| 12 | Crossref + OpenAlex records for 10 DOIs | all resolve; titles, authors, venues match leads | records verified |
| 13 | cambridge.org PDF, Tallberg et al. 2024 | PDF 18 pp. | DONE tallberg2024ai |
| 14 | ora.ox.ac.uk manuscript, Becker et al. 2025 | PDF 25 pp. (authors' manuscript) | DONE becker2025policies |
| 15 | onlinelibrary.wiley.com pdfdirect (Eynon); journals.sagepub.com (Bareis); tandfonline.com (Allmann, Wheelahan); academic.oup.com (Radu) | each returned a "Just a moment" bot-check page; files deleted | blocked at publisher |
| 16 | ora.ox.ac.uk (Eynon, publisher PDF) | PDF | DONE eynon2020becoming |
| 17 | publikationen.bibliothek.kit.edu (Bareis, OnlineFirst PDF) | PDF | DONE bareis2021talking |
| 18 | ora.ox.ac.uk (Radu, publisher PDF) | PDF 17 pp. | DONE radu2021steering |
| 19 | vuir.vu.edu.au/49698 (Wheelahan accepted version) | Anubis "Making sure you're not a bot!" page | blocked |
| 20 | hdl.handle.net/11343/322436 (Wheelahan, Melbourne) | script-only page, no file link | blocked; 3 routes tried; abstract record saved from OpenAlex; DONE wheelahan2022challenging (abstract) |
| 21 | Allmann and Blank 2021: only route tandfonline.com | bot check | BLOCKED; not carded (abstract alone added little) |
| 22 | Weninger 2023 ELT Journal: only route doi.org (OUP); NIE repository entry has no file | no open copy | BLOCKED; not carded |
| 23 | Keep and Mayhew 2010: closed at Sage; ORA entry is a link to the publisher | abstract record from OpenAlex | DONE keep2010moving (abstract) |
| 24 | jyx.jyu.fi (Huhta et al. 2026, published version, CC BY) | PDF | DONE huhta2026constituting |
| 25 | arxiv.org/pdf/2605.09793 (Pi et al. 2026, FAccT) | PDF 36 pp. | DONE pi2026push (conference paper) |
| 26 | doi.org/10.18261/issn1891-943x-2006-04-03 (Buckingham 2006, Idunn) | "Just a moment" bot check; only other copy is a course-site upload (e-learn.sdu.dk), doubtful origin, not used | BLOCKED buckingham2006defining |
| 27 | Consensus: history of literacy campaigns as precedent for AI literacy / literacy myth applied to AI (15) | Kalantzis and Cope 2024 (RRQ; GenAI as writing technology, teaching focus); no work found that explains recurring distribution failures by a literacy model | novelty search |
| 28 | Precheck copy run in scratchpad (not in verify/), --no-net, on the 9 cards | all fields ok; sha256 match x9; 49 rows (47 quotation rows plus 2 abstract cards with none); 46 of 47 quotations located; radu2021steering quote 1 NOT FOUND (soft hyphen + keyword column; confirmed by second extraction, noted on card) | checked |
| 29 | Wheelahan venue: volume and pages were first typed before a record was checked (guard 1 slip); then checked against Crossref: 43(3) 475-494, match | corrected on card and stated there | correction logged |
| 30 | Huhta record: Crossref checked after first draft (initially OpenAlex only) | match; no volume yet | record verified |

Cards written: 9 (cap 10). Not carded by choice: Wei et al. 2024 and Birhane et al. 2026 (conference papers on capture; Tallberg carries the interest rival in a journal); Pierson 2000 and DiMaggio and Powell 1983 (classic theory statements, not opened; JSTOR).
| 31 | Report self-check: two details entered from memory were removed from RF.md (an aside on the AI Act's structure; volume numbers for Pierson 2000 and DiMaggio and Powell 1983) | replaced with "not checked" | correction logged |
