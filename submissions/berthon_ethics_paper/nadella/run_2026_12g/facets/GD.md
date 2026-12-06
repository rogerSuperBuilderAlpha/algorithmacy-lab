# GD facet report: evidence and versions of record (run_2026_12g)

Agent-drafted. The author has not reviewed it and none of the text is his.

## 1. Header

Facet GD, drafter Claude (Opus 5.5), 3 Dec 2026. Rows: 7 CARD, 3 RESERVE in `scout/SOURCES.tsv`. Log:
`facets/GD.log.md`. Downloads: `~/iit-playground/berthon_ethics_local/run_2026_12g/GD/`.

## 2. Counts by read status

| Status | n | Keys |
|---|---|---|
| Cards written, full-text | 4 | epoch2026five, gallup2026most, gundlach2025price, learnlm2026measuring |
| Cards written, partial-text | 2 | brynjolfsson2025generative (superseding, VoR), worldbank2026world |
| BLOCKED, not carded | 2 | liu2026who (VoR closed), lee2024cheating (reserve; publisher bot wall) |
| VoR found, body blocked, not re-carded (brief) | 1 | otis2025uneven |
| SKIPPED | 1 | giga2026ai (reserve; scout BLOCKED, no record) |

## 3. Entries

| Citekey | Record check | Read | Bearing (tags) |
|---|---|---|---|
| brynjolfsson2025generative | Crossref 10.1093/qje/qjae044; OUP PDF (CC BY-NC) from economics.mit.edu | VoR pp. 889-893, 899-914, 919-922, 926, 933-936; Online Appendix not opened | contests (counter); narrows F2, E13; diffusion |
| epoch2026five | publisher page, 14 Apr 2026, three authors | whole page | supports F3, E7 |
| gallup2026most | publisher page + JSON-LD, 26 May 2026 | whole article (charts not read) | supports F2, E4, F4 |
| gundlach2025price | arXiv API, v2 23 Mar 2026 | pp. 1-9 | contests (counter) price gate in F1; narrows (frontier cost rising); diffusion |
| learnlm2026measuring | publisher PDF, 29 Oct 2026; interested source | pp. 1-16, 21 | counter in part; supports E13, E14; F2 |
| worldbank2026world | Crossref 10.1596/978-1-4648-2331-2; OKR handle | ~25 of 380 pp (see card) | diffusion; counter; supports F1 (at the bottom), F2, F3 |

## 4. What each section in scope can rest on

| Tag | Cards (read depth) |
|---|---|
| F1 / diffusion / counter | worldbank2026world (partial: half of ChatGPT traffic from middle-income countries within six months, p. 1; five-month lag, p. 49; >half of four chatbots' users in developing countries in 2025, p. 11); gundlach2025price (full: 5-10× a year fall in price of fixed capability, p. 1); against: worldbank2026world "if people cannot read", 89% of 10-year-olds in SSA (p. 11); gundlach2025price frontier cost rising 3-18× and access concentrating (pp. 1, 7) |
| F2 / E4 | gallup2026most (full: 18% formal guidance, P1); brynjolfsson2025generative (partial: three-hour session, no further training, pp. 901-902); worldbank2026world Spotlight 3 (erosion of skills, pp. 193-197; not peer-reviewed China study flagged by the report) |
| F3 / E7 | epoch2026five (full: 71% of tracked compute, Q4 2025); worldbank2026world (p. 1; Figure O.5, p. 12) |
| F4 | gallup2026most (P10: burden on individual educators) |
| E13 / E14 | learnlm2026measuring (full: no advantage on the pre-registered broad test, p. 8, against the firm's summary, p. 15) |
| counter (gains to the least skilled) | brynjolfsson2025generative (VoR p. 911); learnlm2026measuring (narrow measures, pp. 7-8) |

## 5. Claims contradicted or touched, and Gemini checks

Draft and structure lines touched (by grep of DRAFT_v4.md, STRUCTURE.md; not contradictions of substance):

- DRAFT_v4 L798-799 cites Brynjolfsson et al. "(2025, Table A.6)" for 0.527 and 0.015. In the version of record the
  table is Online Appendix Table A.VI (Figure III note, p. 912), not in the article and not opened: the numbers stay
  UNVERIFIED against the VoR. The article's text gives 0.5 (36%) for the lowest quintile and "does not lead to any
  significant change in productivity" for the most skilled (p. 911); the preprint said "any productivity increase".
  L809 ("QJE pagination is not checked") can now take VoR pages for every text quotation (see card).
- DRAFT_v4 L974 ("Cited from arXiv:2304.11771v2"): the VoR was read; locators on the superseding card are the
  journal's.
- DRAFT_v4 L1037 cites Otis et al. as the OSF preprint. A *Management Science* version of record exists:
  10.1287/mnsc.2024.06909, "The Uneven Impact of Generative Artificial Intelligence on Entrepreneurial Performance:
  Evidence from a Field Experiment in Kenya", published online 10 Jul 2026 (Crossref; no volume or pages yet). The
  scout's NOT FOUND is wrong (the title changed). The publisher page is a challenge page; only the Crossref abstract
  was read: "unable to reject the null hypothesis of no average treatment effect"; the low-performer effect "over
  0.20-standard-deviations lower" than for high performers; "low performers did nearly 10% worse ... whereas high
  performers may have benefited by over 15%". Whether the +0.16 s.d., p = 0.07 survives is not known.
- DRAFT_v4 L288, L291 cite Liu and Wang 2026 p. 5 for "209 of 218 economies ... 16 months": the page is the working
  paper's; the VoR is closed and unread. worldbank2026world (p. 1, note 2) cites the WD article for half of traffic
  from middle-income countries within six months, which agrees with the WP; it does not quote 209/218 or 16 months.

GEMINI checks (claims as in GEMINI_CHECK §4 GD and the Gemini doc, located by search; tested on saved sources):

| Gemini claim | Result | Locator |
|---|---|---|
| Epoch: five hyperscalers hold 71% of global AI compute (Apr 2026); Emberson, You, Somala, 14 Apr 2026; "up from 63% in Q1 2024"; "as of Q4 2025" | **holds** (71% as of Q4 2025, published 14 Apr 2026; title's "over two-thirds" is consistent) | epoch page lead paragraph; table 2025 Q4 70.7 |
| Gallup/Walton 2026: only 18% of K-12 teachers had formal guidance from administrators | **holds** (Gemini had it via press; primary confirms) | gallup P1 |
| Price of Progress: wide uncertainty on software-engineering savings; rising bills for frontier reasoning models | **holds** in substance | gundlach pp. 1, 8 |
| QJE VoR: 5,172 agents, +15% | **holds** | VoR p. 889 |
| NBER w31161: 5,179 agents, 14%, 34% novices | **holds** | nber.org/papers/w31161 abstract (saved) |
| QJE "Fortune 500" setting | **holds** | VoR p. 891 |
| QJE Vol. 140 No. 2 "(May 2025)" | **not found in pages read** (PDF: Advance Access 4 Feb 2025; Crossref print 8 Apr 2025) | VoR p. 889; Crossref |
| QJE Table A.6 paywalled / unverifiable in VoR | **holds** in effect: VoR is open, but the table is in the Online Appendix, not opened | VoR p. 912 |
| Otis in *Management Science*, DOI 10.1287/mnsc.2024.06909 | **holds** (Crossref) | Crossref record |
| Otis VoR: −0.08 s.d. (p = 0.01), −9.2% revenue (−$33.34) for low performers | **not found in pages read** (abstract says "nearly 10% worse"; body blocked) | Crossref abstract |
| Liu & Wang: WD 199, article 107260 | **holds** | Crossref; WDR reference list |
| Liu & Wang VoR "<1% low-income traffic", "almost all economies within 16 months" | **not found in pages read** (VoR blocked) | — |
| Lead (intake row 29) "AI tutors match expert human tutors" | **half**: holds for in-platform measures and quiz (learnlm pp. 7-8), fails for the external Star Maths test (p. 8); the briefing (2 Oct 2026) predates the report (29 Oct 2026) and was not opened | learnlm pp. 7-8 |

Tally: holds 8, half 1, fails 0, not found in pages read 3.

## 6. Gaps and blocks

| Item | Status | Where a library user finds it |
|---|---|---|
| liu2026who VoR | BLOCKED: closed (OpenAlex); sciencedirect 403 challenge; no repository copy | *World Development* 199 (March 2026), article 107260, doi 10.1016/j.worlddev.2025.107260. Needed: pp. for "209 of 218", "16 months", "<1% low-income", Table 3 (0.538 / 0.030) |
| otis2025uneven VoR body | BLOCKED: INFORMS 403 challenge; closed | *Management Science*, Articles in Advance, 10 Jul 2026, doi 10.1287/mnsc.2024.06909 (with online appendix and data at the same DOI). Needed: whether +0.16 s.d., p = 0.07 and −0.08 s.d., p = 0.01 survive, and page numbers |
| brynjolfsson2025generative Online Appendix | not opened (OUP challenge) | QJE online supplementary material for 10.1093/qje/qjae044, Online Appendix Table A.VI (quintile and tenure coefficients incl. Q1 0.527) |
| lee2024cheating | BLOCKED: gold OA but sciencedirect bot wall (three attempts) | *Computers and Education: Artificial Intelligence* 7 (2024) 100253, doi 10.1016/j.caeai.2024.100253 (open access; opens in an ordinary browser) |
| giga2026ai | SKIPPED: scout block, no record, author unknown | GIGA Hamburg, GIGA Focus series, "AI in Africa: Diffuse Widely, Build Selectively" (title unverified) |
| Liu, Huang and Wang 2025, PRWP 11231 | lead only (cited in WDR references); not in GD rows, not carded | World Bank Policy Research Working Paper 11231, Oct 2025 (open, World Bank documents site) |
| WDR 2026 Part 3 (chs. 7-9: enablers, users, regulators) | not read (page budget) | same PDF, from printed p. 235 (contents, pp. vi-vii) |
