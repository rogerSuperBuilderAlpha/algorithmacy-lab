# WE log (run_2026_12w, drafter WE, 2026-12-05)

Agent-drafted. Leads 19–24 (LEADS.md). One line per search and per source: time, query or URL, result, outcome.

## Pre-search duplicate checks (CARD_INDEX.md, references.bib, literature/cards/)

- CARDED alfrink2023contestable (berthon_ethics_course; dxd_foundation) and alfrink2023 (algorithmacy_design_ethics): Alfrink et al., Minds and Machines 33(4) 613–639, online 13 Aug 2022. Lead 20's "Alfrink et al. 2022" is this work. No new card.
- CARDED hirsch2017 (algorithmacy_design_ethics): Hirsch et al. 2017, DIS conference. No new card.
- CARDED lyons2021 (CSCW), vaccaro2021contestability (run_2026_12r), bayamlioglu2021contest (run_2026_11): related contestability works, already carded.
- No hit for Mulligan, Kluttz, Kohli, Almada, FDA human factors, ISO 14971, KFF, Senate PSI, Lokken, WIMSE.
- nist2024artificial, tabassi2023artificial, rose2020zero carded (NIST AI RMF, Gen AI profile, zero trust); none is agent identity/authorization.

## Searches and sources
(Times approximate, 5 Dec 2026, afternoon. All fetches with `curl -A "research-fetch/1.0"`.)

### Lead 19: hierarchy of risk control (FDA HF guidance; ISO 14971)
- fetch https://www.fda.gov/media/80481/download: 200 PDF. Title page: "Document issued on August 3, 2026 / Document originally issued on February 3, 2016". The live URL serves the 2026 revision.
- fetch Internet Archive capture https://web.archive.org/web/2018id_/https://www.fda.gov/downloads/.../UCM259760.pdf -> 20190206222227 capture, 200 PDF, "Document issued on: February 3, 2016". Compared §§5.3, 7, 8.1.4 in both: ranking, reasons and "additional training" sentence unchanged in substance; "risk management options" -> "risk control options".
- DONE fda2016applying (2016 issue as local_path; 2026 revision in parent dir for comparison).
- ISO 14971 (ANSI/AAMI/ISO 14971:2007; ISO 14971:2019): BLOCKED, paywalled standard; sold by ISO and national standards bodies; a library user would find it in a standards database. Not fetched.
- Peer-reviewed article stating the same ranking: not searched to completion (cap reached); logged as a gap.

### Lead 20: contestability by design
- OpenAlex search x3: HTTP 429 (rate-limited, other drafters running). Switched to Crossref.
- Crossref "Shaping our tools contestability ...": SSRN 10.2139/ssrn.3311894 (2019, posted-content); reprint 10.1201/9781003278290-62 (2022, book chapter).
- Crossref "Almada human intervention ...": 10.1145/3322640.3326699, ICAIL '19 proceedings, pp. 2-11.
- Crossref "contestability algorithmic decision systems journal": Henin & Le Métayer 2021 AI & Society 10.1007/s00146-021-01251-8; Karusala et al. 2024 CHI; Vaccaro et al. 2019 CSCW companion; Yurrita et al. 2023 CHI.
- Crossref records for the three DOIs: Henin 37(4) 1397-1410, 2021; Almada ICAIL 2019; SSRN 2019.
- arXiv API ti:contestable AND au:almada: no result.
- HAL API "justifiability contestability": hal-03165232v1 with file. Springer PDF -> cookie gate (HTML), deleted. HAL PDF 200, 23 pp. DONE henin2021beyond.
- SSRN Delivery.cfm?abstractid=3311894: 403. WebSearch (discovery) found Cambridge Core chapter PDF; fetched 200 PDF 16 pp. DONE kluttz2020shaping.
- Almada 2019: ACM DL PDF 403; WebSearch found no open copy. BLOCKED almada2019human: ACM Digital Library, ICAIL '19 proceedings, doi 10.1145/3322640.3326699. Its concept is reported second-hand in the carded alfrink2023contestable.
- CARDED alfrink2023contestable (lead's "Alfrink et al. 2022" = Minds and Machines 33(4), 2023, online 2022). CARDED hirsch2017 (DIS 2017).

### Lead 21: KFF Jan 2026 and peer-reviewed appeal/overturn analyses
- WebSearch (discovery) "KFF Medicare Advantage prior authorization denials 2024 appealed overturned": KFF brief URL.
- fetch KFF page: 200 HTML; text extracted. Published Jan 28, 2026; authors Biniek, Sroczynski, Freed, Neuman. 4.1 million, 7.7%, 11.5%, 80.7% all match. DONE biniek2026medicare.
- Crossref "Medicare Advantage prior authorization denials appeals overturned" and "... appeal rates overturned health affairs JAMA": Vabson, Hicks, Chernew 2025 Health Affairs 10.1377/hlthaff.2024.01485; Neupane et al. 2026 AJR 10.2214/ajr.26.36059; Rahim et al. 2026 JAMA Intern Med 10.1001/jamainternmed.2026.0358; Chen et al. 2026 JAMA Health Forum 10.1001/jamahealthforum.2026.4015; Gondi et al. 2024 JAMA Health Forum.
- Europe PMC lookups: Chen 2026 OA (PMC13723023); Vabson 2025 abstract only, not OA; Rahim 2026 and Neupane 2026 not OA.
- fetch Europe PMC fullTextXML PMC13723023: 200. DONE chen2026inappropriate.
- SKIPPED (cap): vabson2025medicare (Health Affairs; abstract: 17% initial claim denials, 57% of denials overturned, 2019 data, 30% of MA market); Neupane 2026 AJR (independent-review overturns, imaging); Rahim 2026 JAMA IM; OIG reports of 11 June 2026 cited by Chen (ref. 4, 5), incl. "Medicare Advantage organizations overturned nearly all appealed prior authorization denials for skilled nursing facility admission". Leads for the next run.

### Lead 22: Senate PSI report Oct 2024
- WebSearch (discovery): hsgac.senate.gov PDF and a govinfo copy.
- fetch https://www.hsgac.senate.gov/wp-content/uploads/2024.10.17-PSI-Majority-Staff-Report-on-Medicare-Advantage.pdf: 200 PDF. 8.7% (2019) -> 22.7% (2022) found at p. 21. DONE psi2024refusal.

### Lead 23: Estate of Lokken v. UnitedHealth Group (D. Minn.)
- CourtListener API search: 403 "Authentication credentials were not provided"; web page 403. Not retried.
- WebSearch (discovery) x2: Georgetown litigation tracker hosts Doc. 91 (13 Feb 2025) and Doc. 162 (9 Mar 2026).
- fetch Doc. 91: 200 PDF, 24 pp., signed Tunheim J., 13 Feb 2025. DONE lokken2025estate. Lead FOUND, with corrections (exhaustion waived; five of seven counts preempted).
- fetch Doc. 162: 200 PDF, 14 pp., signed Elkins M.J., 9 Mar 2026. DONE lokken2026estate. Lead FOUND, corrected: discovery of nH Predict's data, rules, source code and medical guidelines was denied.
- BLOCKED: the docket itself (PACER, 0:23-cv-03514) to check for objections or later orders.

### Lead 24: NIST agent identity and authorization; IETF WIMSE credential delegation
- WebSearch (discovery) "NIST NCCoE concept paper AI agent identity and authorization 2026": NCCoE concept paper, Feb 2026.
- fetch nccoe.nist.gov concept paper PDF: 200, 11 pp. DONE booth2026accelerating.
- WebSearch (discovery) "IETF WIMSE draft AI agent delegation credentials": draft-sweeney-wimse-credential-delegation-00/-02; draft-ietf-wimse-aims-00; draft-asor-wimse-agent-delegation-chain-03.
- fetch https://www.ietf.org/archive/id/draft-sweeney-wimse-credential-delegation-02.txt: 200 text. Individual submission, Standards Track intended, 30 Oct 2026. DONE sweeney2026credential.
- Not opened (cap): draft-ietf-wimse-aims-00 (WG document); draft-asor-wimse-agent-delegation-chain-03; NCCoE comment summary page; NISTIR 8587.

### Precheck
- `python3 -I tools/precheck.py WE --no-net`: 10 cards, field_issues ok, sha256 match for all. After splitting quotations that contain inner quotation marks, every quotation is located except: booth2026accelerating nos. 4-7 (the PDF prints margin line numbers inside the passages) and lokken2026estate no. 4 (line-end hyphen in "post-acute"). Both explained in the cards; for the verifier to check by hand.

Cap reached: 10 cards. Stopped.
