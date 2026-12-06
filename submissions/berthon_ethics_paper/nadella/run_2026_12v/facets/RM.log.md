# RM log (run_2026_12v, stage D)

Agent-drafted search and fetch log. Times are 2026-12-05 local, approximate. Tools: Crossref, OpenAlex, ERIC, curl with UA research-fetch/1.0.

| time | query or URL | result | status |
|---|---|---|---|
| 01 | grep CARD_INDEX / references.bib for kirsch, darcovich, sticht, IALS, PIAAC, AI literacy scales | only dogruel2022 (algorithm literacy scale, secondary), peters2006numeracy (bib), puppart2025brief, stephany2026ai already carded; no IALS/PIAAC or AI-literacy-scale card | noted |
| 02 | crossref "Kirsch 2001 IALS" | Kirsch 2001 ETS RR 10.1002/j.2333-8504.2001.tb01867.x (report series); Kirsch 2001 EJPE 10.1007/bf03173187; Blum, Goldstein, Guérin-Pace 2001 Assessment in Education 10.1080/09695940123977 | leads |
| 03 | crossref "Darcovich 2000" | Darcovich 2000 IRE 46(5) 10.1023/a:1004181829590; same issue: Hamilton and Barton 2000 10.1023/a:1004125413660; Druine and Wildemeersch 2000 | leads |
| 04 | crossref "Sticht 2001" | Sticht 2001 CJSAE 15(2) 10.56105/cjsae.v15i2.1915 | lead |
| 05 | openalex "systematic review of AI literacy scales" | Lintner 2024 npj Sci Learn 10.1038/s41539-024-00264-4 (OA); Bewersdorff et al. 2025 CAEAI | leads |
| 06 | openalex "AI literacy test development validation performance-based" | Markus, Carolus, Wienrich 2025 AICOS CAEAI 10.1016/j.caeai.2025.100485; Laupichler 2023; Ng et al. 2023 BJET; Kuhn et al. 2026 OSF preprint; Bećirović et al. 2025 | leads |
| 07 | openalex two further queries | HTTP 429 | retry later |
| 08 | consensus "does self-reported AI literacy predict actual performance with generative AI tasks" (20) | Jin et al. 2025 GLAT; Knoth et al. 2024; Markus et al. 2025; Bećirović et al. 2025; Veri' 2026 (arXiv preprint, not carded) | leads |
| 09 | crossref DOI checks: Kirsch 2001 ETS RR; Sticht 2001; Darcovich 2000; Hamilton and Barton 2000; Lintner 2024; Markus 2025; Knoth 2024 | all resolve; Blum 2001 and GLAT first hit 429, GLAT confirmed later | records ok |
| 10 | https://www.nature.com/articles/s41539-024-00264-4.pdf | 200, 11-page pdf | DONE lintner2024systematic |
| 11 | cjsae-rceea.ca article 1915 landing, view, download/1915/1676/2406 | 200 pdf, pp. 19-36 | DONE sticht2001international |
| 12 | Kirsch 2001 ETS RR: ets.org/Media/Research/pdf/RR-01-25-Kirsch.pdf (404); Wiley pdfdirect (403, bot wall, not pursued); OpenAlex: closed, no repository copy; ERIC: no full text | 3 routes failed | BLOCKED kirsch2001 (ETS Research Report Series 2001(2), doi 10.1002/j.2333-8504.2001.tb01867.x; Wiley Online Library) |
| 13 | Kirsch 2001 EJPE 16(3) doi 10.1007/bf03173187 | OpenAlex closed | BLOCKED (Springer, European Journal of Psychology of Education) |
| 14 | Darcovich 2000: Springer page (abstract visible, article paywalled); ERIC EJ621882 no full text; OpenAlex closed | abstract matches DRAFT_v9 quotation "was designed as a vehicle to directly measure the functional literacy skills of adults" word for word | BLOCKED full text (International Review of Education 46(5) 367-376, Springer); no card (abstract already known to lead) |
| 15 | Hamilton and Barton 2000: Lancaster eprint 26593 ("Full text not available"); Springer page abstract saved | abstract only | DONE hamilton2000international (abstract card) |
| 16 | Blum, Goldstein, Guérin-Pace 2001 Assessment in Education 8(2): handle 20.500.12204 (HTTP 500); OpenAlex closed | no open copy | BLOCKED (Taylor & Francis, Assessment in Education: Principles, Policy & Practice) |
| 17 | researchmgt.monash.edu OA pdf of GLAT | 200 pdf, published version | DONE jin2025glat |
| 18 | opus.bibliothek.uni-wuerzburg.de AICOS pdf | 200 pdf, published version | DONE markus2025objective |
| 19 | consensus "PIAAC adult skills survey critique validity" (15) | Maehler et al. 2025 IRE; Valiente and Lee 2020 Compare; Tunstall 2020 Numeracy; Engelhardt et al. 2021; Paccagnella 2016 (OECD WP); Milana et al. 2014; Grotlüschen et al. 2019; Kirsch et al. 2020 chapter | leads |
| 20 | crossref Smith-Greenaway 2015; Tunstall 2020; Hanushek et al. 2015 EER; Fernandes et al. 2026 CHB | all resolve | records ok |
| 21 | demographic-research.org (first URL 404; landing page gave /volumes/vol33/35/33-35.pdf) | 200 pdf | DONE smithgreenaway2015educational |
| 22 | Tunstall 2020: digitalcommons.usf.edu (403, bot wall, not pursued); SSOAR copy (timeout; 503; 503) | 3 attempts failed | BLOCKED tunstall2020 (Numeracy 13(2), art. 6, doi 10.5038/1936-4660.13.2.1348; diamond OA at the USF Digital Commons) |
| 23 | arXiv 2409.16708 (Fernandes et al.) | 200, v2 preprint pdf | read; journal version below |
| 24 | api.elsevier.com text for PII S0747563225002262 (CHB VoR, CC BY) | HTTP 429 twice | BLOCKED version of record; DONE fernandes2026ai on the arXiv v2 text, labelled; key reused from references.bib (in bib, not carded) |
| 25 | alexandria.unisg.ch Knoth et al. 2024 bitstream | 200 but only 2 pages (abstract and intro) | SKIPPED knoth2024ai (too little text for a partial card; local dir removed) |
| 26 | Hanushek, Schwerdt, Wiederhold, Woessmann 2015 EER (returns to PIAAC skills) | econstor copy is the 2014 conference version, not the article | SKIPPED (cap; would be a conference version) |
| 27 | consensus "does prior AI training, certification or course completion predict performance on tasks using generative AI" (15) | Huang et al. 2026 IJ STEM Ed (RCT); Waltzer et al. 2024 IJEI; Zhou et al. 2025 BMC Med Educ; Chen and Bao 2026 (arXiv, legal, not carded); Marquès Donoso et al. 2026 Youth; Idan and Anand 2026 (arXiv) | leads |
| 28 | crossref Huang 2026; Waltzer 2024; Kirsch and Lennon 2017 | all resolve, CC BY | records ok |
| 29 | stemeducationjournal.springeropen.com pdf | 200 | DONE huang2026from |
| 30 | edintegrity.biomedcentral.com pdf | 200 | DONE waltzer2024can |
| 31 | largescaleassessmentsineducation.springeropen.com pdf | 200 | DONE kirsch2017piaac |
| 32 | grep CARD_INDEX, references.bib, literature/cards, run cards for each DOI and title | no card for any of the ten; fernandes2026ai in references.bib only; puppart2025brief and stephany2026ai already carded (not re-carded) | CARDED none |
| 33 | ran tools/precheck.py RM --no-net (mechanical check) | 10 cards: fields ok, sha256 match, every Key-facts quotation located; the TSV it wrote to verify/ was deleted, since that folder belongs to the lead | check |
| 34 | not carded on purpose: Peters et al. 2006 (lead checked); Stephany et al. 2026 and Puppart and Aru 2025 (carded); Veri' 2026 arXiv meta-analysis of subjective-objective correlations (preprint; its abstract, seen only in a search tool and UNVERIFIED, reports a pooled subjective-objective r of about .05; not read); Chen and Bao 2026 arXiv RCT on legal training (preprint); Zhou et al. 2025 (self-assessed AI understanding; cap) | SKIPPED |
