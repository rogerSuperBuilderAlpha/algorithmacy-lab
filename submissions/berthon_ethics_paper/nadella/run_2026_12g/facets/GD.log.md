# GD log (evidence and versions of record), run_2026_12g, 3 Dec 2026

Times local. All fetches `curl -sS -L -A "research-fetch/1.0"`; downloads under
`~/iit-playground/berthon_ethics_local/run_2026_12g/GD/<key>/`.

- 19:05 read D_BRIEF_COMMON.md; run_2026_11 PLAN §§7-8; run_2026_12 PLAN §§3-5; RUN/PLAN.md; GEMINI_CHECK.md; SOURCES.tsv GD rows (7 CARD, 3 RESERVE, 1 DROP)
- 19:07 grep CARD_INDEX.md, references.bib, run_2026_11/cards, run_2026_12/cards for epoch2026five / hyperscalers / gallup / "No Formal Guidance" / gundlach / "Price of Progress" / worldbank2026 / "World Development Report 2026" / 2331 / learnlm / "AI tutoring" -> no card for any GD CARD row (hits were other works or passing mentions; emberson2026plunging cites Gundlach et al. without a card). brynjolfsson2025generative and liu2026who carded (literature/cards/run_2026_12/), as the brief says
- 19:14 https://epoch.ai/data-insights/hyperscalers-control-most-compute -> 200 HTML 131,235 B; text extracted (python3 -I, stdlib HTMLParser). Read whole page
- 19:14 COMPUTED python: 24.8+16.8+12.1+11.3+5.6 = 70.6 (2025 Q4 table rows; combined row 70.7); 20.8+18.9+10.5+8.4+3.9 = 62.5 (2024 Q1; combined row 62.5) -> DONE epoch2026five
- 19:14 https://news.gallup.com/poll/710534/teachers-receive-no-formal-guidance.aspx -> 200 HTML; JSON-LD headline "Most Teachers Receive No Formal Guidance on AI Use", datePublished 2026-05-26, dateModified 2026-08-03, authors Malek Ash, Senseman. Read whole article and methods -> DONE gallup2026most
- 19:14 https://arxiv.org/pdf/2511.23455 -> 200 PDF 12 pp (v2, 23 Mar 2026); read pp. 1-9 -> DONE gundlach2025price
- 19:14 https://services.google.com/fh/files/misc/learnlm_oct26.pdf -> 200 PDF 22 pp, dated 2026-10-29; read pp. 1-16, 21 -> DONE learnlm2026measuring
- 19:15 Crossref + OpenAlex 10.1093/qje/qjae044: QJE 140(2) 889-942; licence CC BY-NC 4.0; publisher PDF links academic.oup.com/.../qjae044.pdf
- 19:15 attempt 1 https://academic.oup.com/qje/article-pdf/140/2/889/61701561/qjae044.pdf -> 403 challenge page ("Just a moment..."); deleted
- 19:15 attempt 2 https://academic.oup.com/qje/advance-article-pdf/doi/10.1093/qje/qjae044/61701561/qjae044.pdf -> 403 challenge; Semantic Scholar openAccessPdf = doi.org link only
- 19:15 WebSearch (discovery) "Generative AI at Work" QJE 140 889 pdf -> economics.mit.edu hosts GenerativeAIatWork_qjae044.pdf
- 19:15 attempt 3 https://economics.mit.edu/sites/default/files/2026-11/GenerativeAIatWork_qjae044.pdf -> 200 PDF 54 pp (889-942), Creator OUP, licence statement CC BY-NC on p. 889. OUP-typeset version of record on the author's department site under the article's open licence. The PDF carries a per-page "Downloaded from academic.oup.com ... by MIT Lincoln Laboratory user on 09 November 2026" stamp; removed in qje_clean.txt / qje_pages.txt for searching
- 19:16 https://www.nber.org/papers/w31161 -> 200; abstract: 5,179 agents, 14% average, 34% novice and low-skilled; Issue Date April 2023, Revision Date November 2023 (saved in brynjolfsson2025generative/nber/)
- 19:16-19:20 read VoR pp. 889-893, 899-914, 919-922, 926, 933-936; every quotation of the old card searched; changes recorded on the card -> DONE brynjolfsson2025generative (superseding card)
- 19:16 Crossref + OpenAlex 10.1016/j.worlddev.2025.107260: World Development 199, 107260, issued 2026-03; OpenAlex closed, no repository copy; Crossref links only api.elsevier.com (key needed; not used)
- 19:16 attempt 1 https://doi.org/10.1016/j.worlddev.2025.107260 -> linkinghub redirect page
- 19:16 attempt 2 https://www.sciencedirect.com/science/article/pii/S0305750X25003468 -> 403 challenge
- 19:16 attempt 3 WebSearch (discovery) for the WD article -> only WB working papers (PRWP 10870; PRWP 11231 Liu, Huang, Wang, Oct 2025), RePEc, a blog; no open copy of the VoR -> BLOCKED liu2026who (VoR closed; not re-carded)
- 19:17 Crossref query.bibliographic "The Uneven Impact of Generative AI on Entrepreneurial Performance" -> 10.1287/mnsc.2024.06909, Management Science, "The Uneven Impact of Generative Artificial Intelligence on Entrepreneurial Performance: Evidence from a Field Experiment in Kenya", Otis, Clarke, Delecourt, Holtz, Koning, published online 2026-07-10, no volume/issue/pages in the record. The scout's search missed it (title changed)
- 19:17 Crossref record abstract read (filtered); OpenAlex: closed. https://pubsonline.informs.org/doi/10.1287/mnsc.2024.06909 -> 403 challenge ("Just a moment...") -> otis VoR EXISTS, body BLOCKED; otis2025uneven not re-carded (brief)
- 19:17 Crossref 10.1596/978-1-4648-2331-2 -> WDR 2026, World Bank, book, 2026-08-04; OpenAlex green OA, hdl 10986/45296
- 19:17 https://hdl.handle.net/10986/45296 -> OKR landing; citation_pdf_url https://openknowledge.worldbank.org/bitstreams/d563aa51-5111-4b9a-b664-552eb0c4ba86/download -> 200 PDF 380 pp
- 19:18-19:21 read WDR printed pp. v-vi, 1-4, 11-14, 32, 48-49, 57-59, 193-199 (~25 pp); searched for Epoch, Liu and Wang, Metreau -> DONE worldbank2026world
- 19:19 RESERVE lee2024cheating (replaces blocked liu2026who): grep of indexes and card folders for DOI and title -> not carded. Crossref: Computers and Education: AI 7, 100253, CC BY-NC; OpenAlex gold OA, only location doi/sciencedirect
- 19:19 attempt 1 https://www.sciencedirect.com/science/article/pii/S2666920X24000560/pdfft -> 403 challenge; deleted
- 19:19 attempt 2 Semantic Scholar openAccessPdf -> doi.org link only
- 19:19 attempt 3 WebSearch (discovery) -> Stanford GSE news pages about the study, no copy of the article -> BLOCKED lee2024cheating
- 19:19 RESERVE giga2026ai: scout already BLOCKED (Vercel checkpoint 429) with no record; title unverified -> SKIPPED (no route; author and date unknown)
- 19:20 Gemini doc (local, untrusted) searched for Gallup, Price of Progress, hyperscaler, 5,172/5,179, 71%, tutor, 209 of 218 to fix the claims tested in GD.md §5
- 19:21 arXiv API export.arxiv.org id_list=2511.23455 -> title, four authors, published 2025-11-28 (first call over http returned nothing; https retry OK)
- 19:22 cards written: epoch2026five, gallup2026most, gundlach2025price, learnlm2026measuring, worldbank2026world, brynjolfsson2025generative (supersedes)
- 19:23 quotation check (reusing tools/precheck.py functions from /tmp, no file written to verify/): all quotes of 25+ characters found in the saved text except (a) brynjolfsson: "does not lead to any productivity increase" (deliberately the preprint's wording, in Critical notes); (b) epoch: one quotation from the WDR used as corroboration (found in worldbank2026world's text); (c) learnlm: the lead's headline "AI tutors match expert human tutors" (from intake, not the report). Section tags all valid
