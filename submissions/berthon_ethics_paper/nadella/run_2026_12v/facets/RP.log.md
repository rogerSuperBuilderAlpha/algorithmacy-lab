# RP log (drafter RP, stage D, run_2026_12v)

Agent-drafted. One line per search and per source: time, query or URL, result, outcome.

| time | query or URL | result | outcome |
|---|---|---|---|
| 05 Dec | grep CARD_INDEX / references.bib / cards for belland, brandt, helberger, scaffold, sponsor | brandt1998sponsors, belland2017instructional, helberger2018governing, girdharry2026literacy, lund2026explainable carded; belland2017synthesizing in bib, no card | CARDED brandt1998sponsors; CARDED belland2017instructional; CARDED helberger2018governing; CARDED girdharry2026literacy (leads, not re-carded) |
| 05 Dec | local ~/iit-playground/monograph_library_local/pdfs/belland2017synthesizing/ | PMC text + XML (publisher version, CC BY-NC 3.0); the "_sage.pdf" there is a Cloudflare challenge page, not a PDF | used PMC text |
| 05 Dec | crossref works/10.3102/0034654316670999 | RER 87(2) 309-344, Belland et al. | record OK; DONE belland2017synthesizing |
| 05 Dec | OpenAlex search "sponsors of literacy digital" | 429 | retried; SKIPPED (rate limit, other drafters running) |
| 05 Dec | Crossref query.bibliographic "sponsors of literacy digital platforms corporations"; "literacy sponsorship generative AI writing" | 429 then off-topic book chapters | nothing usable |
| 05 Dec | Semantic Scholar search "sponsors of literacy Brandt digital" | 429 x3 | SKIPPED (rate limit) |
| 05 Dec | Consensus search "Brandt sponsors of literacy applied to digital media corporations platforms" (20) | Jerasa & Jones 2025 Literacy; Oleart & Flores Moleón (CARDED oleart2026why); Young 2013 LiCS; Black et al. 2017 TCR; Smith, West & McCarthey 2019 Literacy; Nichols et al. 2024 RRQ; Buckingham 2020; Livingstone et al. 2025 ICS | candidates |
| 05 Dec | Consensus search "online platforms moral responsibility to enable users conditions of use duty of care" (20) | Helberger et al. 2018 (CARDED); Howard 2024 J Practical Ethics; Taddeo & Floridi 2016; Price 2021, Woods 2019 J Media Law; Recker et al. 2025 JAIS editorial | candidates; moderation/harm duties, not duties to enable; not carded |
| 05 Dec | Consensus search "vendor-provided training certification lock-in big tech education platforms capture" (20) | Luchs et al. 2023 BD&S; Kerssens 2024 CSE; Kerssens et al. 2023 LMT; Komljenovic 2021; Papa 2024 Journalism Practice; Cowley et al. 2020 J Marketing Ed | counter-case candidates |
| 05 Dec | Crossref DOI checks: 10.1177/20539517231153806; 10.1080/17508487.2024.2428808; 10.1002/rrq.535; 10.1007/s10648-010-9127-6; 10.1073/pnas.2422633122; 10.1111/j.1469-7610.1976.tb00381.x; 10.1111/lit.12199 | all records match leads (Wood, Bruner & Ross 1976, JCPP 17(2) 89-100, no licence) | record OK |
| 05 Dec | Europe PMC search by DOI (5 DOIs) | only Bastani in PMC (PMC12232635) | — |
| 05 Dec | Europe PMC PMC12232635/fullTextXML | 200 | DONE bastani2025generative (see COLLISION below) |
| 05 Dec | journals.sagepub.com pdf Luchs 2023 | 403 challenge | attempt 1 |
| 05 Dec | tandfonline pdf Kerssens 2024 | 403 challenge | attempt 1 |
| 05 Dec | ila.onlinelibrary.wiley.com pdf Nichols 2024 | 403 challenge | attempt 1 |
| 05 Dec | link.springer.com pdf van de Pol 2010 | 200 PDF, 26 pp., open access | DONE vandepol2010scaffolding |
| 05 Dec | OpenAlex DOI lookups (Luchs, Kerssens, Nichols) | repository locations: research.rug.nl, fis.leuphana.de, dspace.library.uu.nl, Wiley pdfdirect | — |
| 05 Dec | research.rug.nl file 573444524 (Luchs) | 403 | attempt 2 |
| 05 Dec | dspace.library.uu.nl bitstream (Kerssens) | 200 PDF, publisher version CC BY | DONE kerssens2024micro |
| 05 Dec | onlinelibrary.wiley.com pdfdirect rrq.535 (Nichols) | 403 | attempt 2; BLOCKED full text; abstract card from Crossref |
| 05 Dec | fis.leuphana.de page (Luchs) | 200, no file link | attempt 3; BLOCKED full text; abstract card from Crossref |
| 05 Dec | Consensus "digital vulnerability choice architecture consumer law burden shift to traders" (10) | Helberger, Sax, Strycharz & Micklitz 2022 JCP; Riefa 2022 EBLR; Dāvida 2024 EJRR; Rott 2025 JCP; Namysłowska 2025 JCP | candidate Helberger 2022 |
| 05 Dec | Consensus "beneficiary pays principle duties of those who benefit from injustice" (10) | Butt 2014 JAP; Duus-Otterström 2017 ETMP (OA); Huseby 2016; Haydar & Øverland 2014; Page & Duus-Otterström 2023 | candidate Duus-Otterström 2017 |
| 05 Dec | Crossref DOI 10.1007/s10603-021-09500-5; 10.1007/s10677-017-9845-7; 10.1111/japp.12073 | records match | record OK |
| 05 Dec | Europe PMC PMC8693844/fullTextXML (Helberger 2022) | 200 | saved full.xml |
| 05 Dec | pure.uva.nl Helberger2022 PDF | 200, final published version (Taverne) | DONE helberger2022choice |
| 05 Dec | link.springer.com pdf Duus-Otterström 2017 | 200, CC BY | DONE duusotterstrom2017benefiting |
| 05 Dec | Butt 2014 (Wiley) | not attempted (Wiley walls this run); definition read only as quoted by Duus-Otterström p. 1067 | BLOCKED (not attempted; Wiley) |
| 05 Dec | Consensus "Brandt literacy sponsorship generative AI ChatGPT technology companies as sponsors of writing" (15) | general AI-and-writing papers (Kalantzis & Cope 2024 RRQ; Kumar et al. 2024 RRQ; de Roock 2024 RRQ); none applies Brandt's sponsorship to AI firms | NOT FOUND (beyond girdharry2026literacy, already carded) |
| 05 Dec | Crossref works (abstract deposits) for rrq.535, lit.70017, 20539517231153806, 1369118x.2025.2518254 | abstracts saved to crossref_record.txt for the first three; Livingstone has none | DONE nichols2024speculative (abstract); DONE jerasa2025keep (abstract); DONE luchs2023learning (abstract) |
| 05 Dec | OpenAlex DOI Livingstone 2025 → researchonline.lse.ac.uk PDF | 200, published version CC BY | DONE livingstone2025can |
| 05 Dec | Europe PMC search 10.1073/pnas.2518204122 + PMC12403119 fullTextXML | Bastani correction: affiliation of O. Bastani only | read; no effect on findings |
| 05 Dec | Wood, Bruner & Ross 1976, JCPP 17(2) 89-100 (Wiley) | no OA location; Wiley only | BLOCKED (not fetched; library: Journal of Child Psychology and Psychiatry, doi 10.1111/j.1469-7610.1976.tb00381.x) |
| 05 Dec | Smith, West & McCarthey 2019 Literacy 54(2); Black et al. 2017 TCR; Young 2013 LiCS | records seen; not fetched (cap) | SKIPPED (card cap; Jerasa & Jones and Girdharry cover the uptake) |
| 05 Dec | COLLISION | RW had written cards/bastani2025generative.md earlier in this run; RP's Write replaced it at 13:04 (RP's precheck of the cards dir happened before RW's file existed). RW's text is lost; RW's local copy is intact. Card now carries a COLLISION note | flagged for lead |
| 05 Dec | tools/precheck.py RP --no-net | run twice; outputs moved to scratchpad, not left in verify/. A stray verify/PRECHECK_--help.tsv (0 rows) created by a mistaken --help call was deleted | 3 NOT FOUND remain, all line-break artefacts (noted on cards); Bastani quote marks fixed |
