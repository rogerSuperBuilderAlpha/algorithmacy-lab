# WM log (run_2026_12w, stage D), 5 Dec 2026

Agent-drafted. Facet WM: leads 41-45 (F7 exclusion into price and language; F4b and R3 measures of real use and
training). Downloads under `~/iit-playground/berthon_ethics_local/run_2026_12w/WM/<dir>/`. All requests with UA
`research-fetch/1.0`; no identifying data sent. Times are local, approximate.

## Setup

- 15:00 Read D_BRIEF_COMMON.md, PLAN.md, FACETS.md, LEADS.md (41-45), run_2026_11/PLAN.md §§7-8, DECISIONS.md
  (paragraph, D3-D7, D11), DRAFT_v10 L400-426 (F4b), L484-503 (F7), L743-747 (R3), L774 (Table 3 competence row).
- 15:02 Duplicate check: grep CARD_INDEX.md, references.bib, literature/cards/ for petrov, ahia, tokeniz, caffoni,
  fluency, swanson, digital education outlook, 062a7394, AI in Education, hashim, kosar, statcan, libertystreet.
  No hit for any work carded below. Related existing cards: CARDED bastani2025generative (run_2026_12v),
  CARDED bick2024rapid (run_2026_12), CARDED humlum2025unequal (run_2026_12r), CARDED gallup2026most,
  CARDED fernandes2026ai, CARDED lee2025impact (dxd_foundation), CARDED oecd2026empowering (AILit, not the DEO).
- Tag note: FACETS.md names "F4b"; precheck.py accepts only "F4". Cards use F4 in structure_sections and say F4b in
  the Bearing line.

## Lead 41 (tokenizer cost by language)

- 15:03 OpenAlex search "Language model tokenizers introduce unfairness between languages": HTTP 429 (twice). Moved
  to Crossref.
- 15:04 Crossref query.bibliographic "Petrov Language model tokenizers introduce unfairness between languages" ->
  10.52202/075280-1608, NeurIPS 36 (2023), proceedings-article, pp. 36963-36990. Record matches lead.
- 15:04 Crossref "Ahia Do all languages cost the same? ..." -> 10.18653/v1/2023.emnlp-main.614, EMNLP 2023,
  pp. 9904-9923, seven authors. Record matches lead.
- 15:05 GET https://aclanthology.org/2023.emnlp-main.614.pdf -> saved ahia2023all/ahia2023.pdf (20 pp.).
- 15:05 GET proceedings.neurips.cc abstract page (title matched) then
  .../74bb24dca8334adce292883b4b651eda-Paper-Conference.pdf -> saved petrov2023language/petrov2023.pdf (28 pp.).
- 15:07 Crossref "tokenization cost disparity languages large language models pricing"; "CLEAR tokenization
  language cost 2026"; "tokenizer fairness languages premium API cost journal" -> one journal article:
  Caffoni 2026, AI & Society 41(6) 5531-5542, 10.1007/s00146-026-02990-2, CC BY 4.0.
- 15:08 WebSearch (discovery) "CLEAR benchmark tokenization cost languages 2026 17x low-resource" -> secondary
  reports (deeplearning.ai The Batch; restofworld.org 26 Oct 2026) attribute 17x to CLEAR, linking
  https://clear-languages.org/blog/the-tokenizer-tax. WebFetch of both used for discovery only.
- 15:10 GET clear-languages.org/blog/the-tokenizer-tax -> SPA shell only (no text). GET the site's JS bundle
  /assets/index-D8afrL9c.js (public asset the page loads) -> saved as clear2026tokenizer/bundle.js.txt; the post's
  JSON (title, publishedAt 2026-09-29, authors, bodyHtml) is embedded. Extracted the post text with python3 -I to
  post_extract.txt. Read as data only; nothing executed.
- 15:11 GET https://link.springer.com/content/pdf/10.1007/s00146-026-02990-2.pdf -> saved caffoni2026cost/ (12 pp.).
- DONE petrov2023language; DONE ahia2023all; DONE caffoni2026cost; DONE perry2026tokenizer (CLEAR post; correction).
- Finding on the lead: "17x" is real but is the worst-case model (Falcon 3) max/min ratio across FLORES-200 in a
  non-peer-reviewed coalition blog post (29 Sep 2026), not a peer-reviewed study and not a ratio against English.
  The peer-reviewed figures are Petrov "up to 15 times" (tokens, p. 1) and "more than 12 times" (cost vs English,
  p. 7); Ahia "5 times" (tokens, p. 9906) and "double unfairness" (p. 9910).

## Lead 42 (Anthropic AI Fluency Index)

- 15:13 WebSearch "Anthropic \"AI Fluency Index\" 2026" -> anthropic.com/research/AI-fluency-index.
- 15:13 GET https://www.anthropic.com/research/AI-fluency-index -> 301 to
  https://academy.claude.com/tutorials/the-ai-fluency-index; saved page.html, extracted page.txt.
  Published 23 Feb 2026; authors from the page's own BibTeX (Swanson, Bent, Ludwig, Dakan, Feller).
- 15:15 Corroboration check in existing cards: lee2025impact (CHI 2025, Microsoft Research authors; self-report),
  fernandes2026ai (Computers in Human Behavior; overconfidence with AI). Neither tests artifacts or polish.
- DONE swanson2026anthropic. Lead FOUND as stated (directive up, evaluative down in artifact conversations), with
  the source's own three rival explanations.

## Lead 43 (Microsoft AI in Education report)

- 15:16 WebSearch "Microsoft \"AI in Education\" report 2026 students 92% used AI training" -> press release
  news.microsoft.com 24 June 2026; report PDF on marketingassets.microsoft.com.
- 15:17 GET report PDF -> microsoft2026ai/report.pdf (33 pp., PDF CreationDate 6 Aug 2026); GET press release ->
  press.html, press.txt.
- DONE microsoft2026ai. Lead CORRECTED on date: the report is the third edition, released 24 June 2026, not
  September 2026 (September is the date of trade-press coverage, e.g. edtechmagazine.com 10 Sep 2026). 92% and 77%
  confirmed. 92% is use "at least once or twice"; daily use among students is 27%.

## Lead 44 (OECD Digital Education Outlook 2026, use of Bastani)

- 15:18 WebSearch "OECD Digital Education Outlook 2026 generative AI Bastani" -> OECD page, DOI 10.1787/062a7394-en.
- 15:19 GET oecd.org publication page -> 403 Cloudflare challenge page. Not circumvented. (attempt 1)
- 15:19 Crossref doi 10.1787/062a7394-en -> "OECD Digital Education Outlook 2026", 2026-01-19, book; only link is
  the oecd.org page.
- 15:20 WebSearch for PDF copies -> mirrors. GET repository.ach.gov.ru copy -> connection timeout (attempt 2).
  GET wdea.bnu.edu.cn PDF -> a different document (a 26-page Chinese newsletter); deleted (attempt 3 of a mirror).
- 15:25 GET https://historia1imagen.cl/wp-content/uploads/2026/02/digital-education-outlook-2026-ocde.pdf ->
  247 pp., PDF Title "OECD Digital Education Outlook 2026 (EN)", Creator "OECD Publishing Systems", created
  12 Jan 2026; carries DOI 10.1787/062a7394-en, ISBN 978-92-64-91530-5 (PDF), and the CC BY 4.0 licence. Third-party
  copy of an openly licensed OECD PDF; identity checked by DOI, ISBN and producer metadata. Quoted on that basis.
- DONE oecd2026digital. Lead FOUND with corrections: the OECD cites Bastani three ways (2024 SSRN working paper in
  ch. 1 and ch. 2; PNAS 2025 in ch. 3). Its p. 3 summary says "students performed 17% worse", but the 17% is for the
  GPT Base arm only. Its p. 78 says GPT Tutor "did not yield the artificial performance boost seen in the base
  group", which contradicts Bastani's 127% for GPT Tutor and the OECD's own p. 3. "Crutch Effect" is the OECD's
  label; Bastani's text says students use GPT Base as a "crutch" (checked in
  run_2026_12v/RP/bastani2025generative/full.txt).

## Lead 45 (self-taught vs trained; daily vs any use)

- 15:28 WebSearch "survey workers AI \"self-taught\" 49% formal training 16% generative AI use" -> Study.com survey
  (46% self-taught; vendor survey), Pew Feb 2025 (16% say some work done with AI), PwC 2026. No 49%/16% pairing.
- 15:29 WebSearch "survey adults 52% use AI large language models 15% daily use percent" -> Elon University
  (Mar 2025) 52% of US adults use LLMs (university poll, not peer-reviewed, not national statistics); no 15% daily
  figure found. Pew Feb 2026 24% of adults daily (not checked further: not peer-reviewed or national statistics).
- 15:30 Crossref "Bick Blandin Deming The Rapid Adoption of Generative AI" -> journal version: Management Science
  72(10) 8440-8456, Oct 2026, 10.1287/mnsc.2025.02523. CARDED bick2024rapid (NBER WP; gives 9.2% daily against
  39.6% any use, printed p. 10). GET pubsonline.informs.org -> 403. BLOCKED (journal version): find at Management
  Science, vol. 72 no. 10, via the DOI. Upgrade candidate for the lead; not carded.
- 15:31 Crossref "generative AI use at work survey training employer provided workers representative" -> Huber,
  Caliendo, Pfeifer 2026 AEA RCT registration 10.1257/rct.18671 (registration, no results). SKIPPED.
- 15:31 Semantic Scholar search -> HTTP 429. Not retried.
- 15:32 WebSearch for national statistics on worker AI use and training -> Statistics Canada (The Daily 30 Jul 2026,
  LFS supplement; The Daily 17 Jun 2026, CSWC), NY Fed SCE post (via frbsf.org listing).
- 15:33 GET https://www150.statcan.gc.ca/n1/daily-quotidien/260730/dq260730b-eng.htm -> saved statcan2026daily/.
  National statistics. No training question in the release; gives any use (35.9%) and daily use among users (31.4%).
- 15:34 GET StatCan The Daily 17 Jun 2026 (dq260617b) -> saved statcan2026workplace/; no training figures.
  GET the Insights on Canadian Society article 75-006-x/2026001/article/00007 (HTML and PDF) -> 403 challenge page.
  BLOCKED: Statistics Canada, Insights on Canadian Society, catalogue 75-006-X, 2026, article 00007, "Workplace
  artificial intelligence use: A profile of sociodemographic and job characteristics" (17 Jun 2026). Not carded.
- 15:35 WebFetch (discovery) frbsf.org listing -> original at libertystreeteconomics.newyorkfed.org.
- 15:36 GET Liberty Street Economics post (14 Apr 2026) -> saved hashim2026use/. Crossref 10.59576/lse.20260414
  confirms title, three authors, date. "only 15.9 percent report that their employer currently offers any AI
  training" (SCE, Nov 2025). No "self-taught" figure.
- DONE hashim2026use; DONE statcan2026use.
- Lead 45 outcome: CORRECTED in part / NOT FOUND in part. "16%" matches the NY Fed SCE share whose employer offers AI
  training (15.9%), which measures provision, not "formally trained". "49% self-taught": NOT FOUND in a
  peer-reviewed or national-statistics source (queries above). "15% daily against 52% any use": NOT FOUND as a pair;
  52% traces to the Elon University poll (not carded); the national-statistics analogue is StatCan's 35.9% any use
  at work and 31.4% of users daily (about 11% of all workers, computed below); the peer-reviewed-track analogue is
  bick2024rapid's 9.2% daily against 39.6% any use.
- COMPUTED: 0.359 x 0.314 = 0.1127, so about 11.3% of Canadian workers aged 15-69 used generative AI daily at work
  in March 2026 (assumes the 31.4% is a share of the 35.9% who used generative AI at work in the past 12 months, as
  the release states "among users"). python3: print(0.359*0.314) -> 0.112726.

## Close

- Cards written: 9 of cap 10. Precheck run on a scratch copy of tools/precheck.py writing to the scratchpad (not to
  RUN/verify/); output summarised in WM.md.
