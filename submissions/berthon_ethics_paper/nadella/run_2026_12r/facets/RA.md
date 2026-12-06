# Facet RA: affected persons and present counterparts (stage D report)

Agent-drafted. The author has not reviewed it and none of the text is his.

Drafter: Opus 5.5, 4 Dec 2026. Log: `RA.log.md`. Cards: `../cards/` (12, all `verified: pending`).

## 1. Counts by read status

| Status | n | Cards |
|---|---|---|
| full-text | 4 | microsoft2024ai, galeano2025degrees, humlum2025unequal, brenoe2026using |
| partial-text | 8 | stephany2026ai, rcrobodebt2023report, tk2020ongekend, dsit2026evaluation, roodman2026reviewing, hyman2025how, yurrita2023disentangling, vaccaro2021contestability |
| abstract / secondary | 0 | |
| BLOCKED | 1 | are2024dysfunctional (replaced by RESERVE brenoe2026using) |

Precheck (`tools/precheck.py RA`, run on a /tmp copy so nothing was written to `verify/`): 0 field issues, 0 sha256 mismatches, 0 quotations NOT FOUND, 7 DOIs resolve to matching titles.

## 2. Entries

| Citekey | Record verified by | Read | Tags | Bearing |
|---|---|---|---|---|
| stephany2026ai | Crossref SSRN DOI; arXiv API v2 | partial (pdf pp. 1-4, 8-11, 18-19) | F1; E1; counter | narrows L684-690 |
| microsoft2024ai | publisher page | full | voice; F1; E1; E13; counter | narrows L684-690 (interested source) |
| galeano2025degrees | Crossref; DOI resolves to Atlanta Fed | full | F1; E1; diffusion; counter | narrows L684-690 |
| rcrobodebt2023report | Commission page via Internet Archive capture; title page, ISBN | partial (vol. 1 pp. iv-v, xvi, xxiii-xxix) | E8; E11; E12; F3; F4; correction; law | supports record/recourse finding; nothing for L289-291 second half |
| tk2020ongekend | officielebekendmakingen.nl | partial (pp. 1, 6-7, 11, 19, 25-26, 56-57) | E8; E11; E12; F3; F4; law | supports record/recourse finding; narrows law-in-practice |
| vaccaro2021contestability | Crossref; ACM ref. block in author copy | partial (318:1-6, 18-19) | E9; E11; F3; correction | supports recourse with deployer |
| yurrita2023disentangling | Crossref; OpenAlex; Zenodo record | partial (pp. 1-3, 6-9, 15) | E11; F3; correction; counter | supports value of contest; counter (contest legitimates adverse outcomes) |
| dsit2026evaluation | GOV.UK record | partial (Exec. summary, §§1-2, 3, 7) | programme; F4; F5; E14; counter | narrows L234; narrows L700-708 (interested source) |
| brenoe2026using | Crossref; AEA registry | full (registry entry) | programme; E14; F5; method | narrows L234 |
| roodman2026reviewing | publisher page; PDF title page | partial (post; report pp. 1-2) | programme; voice; E13; F5; counter | context for L234; counter to uniform success claims (Anthropic-authored) |
| hyman2025how | Crossref | partial (pdf pp. 1-4) | programme; F2; E13; counter | context for L234; counter to broad skilling scepticism |
| humlum2025unequal | Crossref; OpenAlex; PMC XML | full (main text) | F1; F2; E4; diffusion; counter | no bearing on L344-348 (scout lead closed) |

## 3. What each DRAFT_v6 line in scope can rest on

| Line | Claim | Verdict | Cards (read depth) |
|---|---|---|---|
| L234 | "I found no independent evaluation of any of the programmes" | **narrows** (stands for the fifteen voices' programmes; false if read as AI-skilling programmes in general) | dsit2026evaluation (partial): Ipsos-run process evaluation of a UK state AI-skilling fund, commissioned by the funder, no impact result yet; brenoe2026using (full): independent RCT of an AI-skill workshop registered Jan 2026, ends Dec 2028. Neither is a voice's programme. roodman2026reviewing, hyman2025how evaluate general job training, not AI skilling. Scout search found no independent evaluation of Microsoft Elevate, Google AI Essentials or OpenAI Academy (SCOUT.log, search-limited) |
| L289-291 | second half of the loop (faulting the person for not understanding) "not shown in the present" | **nothing found** (not searched beyond these cards) | rcrobodebt2023report and tk2020ongekend show deployers acting on persons' failure to answer or prove, not citing their lack of understanding as the reason to keep the system (pages read) |
| L344-348 | error 5 (docility), "the evidence is thin" | **nothing found** | humlum2025unequal bears on who gets competence, not on docility (scout lead closed); yurrita2023disentangling shows a contest route makes people accept adverse outcomes (p. 15), an analogy only |
| L684-690 | "no case of an AI-literacy credential used to screen people out" | **narrows** (stands in the strict sense: credential, observed screen) | stephany2026ai (partial): experiment, recruiters favour CVs with AI skills by about 8-15 points; certificates add little over self-report; stated choices on synthetic CVs; Microsoft-funded. microsoft2024ai (full, interested): 66% of leaders say they would not hire someone without AI skills (stated intent). galeano2025degrees (full): 1.7% of US postings in 2024 require a technical AI skill, concentrated where a degree is also required |
| L700-708 | taxation for one's own exclusion: "no present counterpart the sources establish"; "who pays, and who benefits" | **narrows** (the question has a present datum; the error itself still has no counterpart) | dsit2026evaluation (partial): UK public AI-skilling money reached mainly firms already committed and training; micro-firms deterred by match funding; applications concentrated in London and the South East. Not evidence that the excluded paid for it |
| L27, L604 and Table 1 record/recourse columns (context) | the affected person has a record or remedy only where law put it there | **supports, and narrows the law half** | rcrobodebt2023report and tk2020ongekend: no explanation or record given (Robodebt p. xxvii; Toeslagen p. 57); review existed in law but was hard to reach or failed (pp. xxviii; 19, 26); redress came by court, class action, Ombudsman, parliament, press. vaccaro2021contestability: systemic change via the press (p. 318:1) |

## 4. Claims in DRAFT_v6 these sources contradict or qualify

- L684-690, "It is not one yet": stephany2026ai and microsoft2024ai show AI skills (not credentials) already acting as a stated hiring preference with a measured penalty for their absence; galeano2025degrees shows observed posting requirements (technical skills, 1.7%). The sentence holds only for "credential" and "observed screen". Note the valence: stephany2026ai's authors read AI credentials as opening opportunity to older and non-degree candidates (pdf pp. 1-2), while galeano2025degrees finds AI-skill demand concentrated where degrees are also required (p. 6).
- L234: true of the voices' programmes as far as searched; an outside evaluation of a state AI-skilling programme (UK) and an independent RCT (Switzerland) exist.
- Law sentence (L27, L604, via RL's topic): both official inquiries show formal legal routes (objection, appeal, tribunal review) failing in practice until courts, class actions or parliament intervened; "law put it there" does not mean the person got it.

## 5. Interested sources and corroboration

- microsoft2024ai: 66% / 71% figures not corroborated; direction corroborated by stephany2026ai (Microsoft-funded) and, weakly, galeano2025degrees.
- dsit2026evaluation: government on its own fund; figures not corroborated.
- roodman2026reviewing: Anthropic-authored; averages not corroborated; post and report give different averages (UNVERIFIED which specification the post uses).

## 6. Gaps and blocks

- **BLOCKED:** are2024dysfunctional, Information, Communication & Society 28(11):1997-2014, DOI 10.1080/1369118X.2024.2396621 (publisher site; Northumbria research portal file 204660087). Both returned 403 to the fetch client.
- **Robodebt live site** timed out three times; volume 1 read from a public Internet Archive capture of the Commission's own PDF. Volumes 2-3, the corrigendum (28 July 2023) and the government response were not read.
- **Not searched (cap reached):** a present voice that faults people for not understanding its system (L289-291); public AI-skilling budgets and their beneficiaries beyond the UK fund (L700-708); Dutch parents' file-access requests in the Toeslagen affair.
- **RESERVE not used:** alekseeva2021demand, stephany2024price, lightcast2025beyond, openai2026new.
- **To check on page images:** yurrita2023disentangling statistics (symbol fonts did not extract); humlum2025unequal section locators (XML has no page numbers); tk2020ongekend p. 11 "risico-classificatiemodel" breaks at a line end.
