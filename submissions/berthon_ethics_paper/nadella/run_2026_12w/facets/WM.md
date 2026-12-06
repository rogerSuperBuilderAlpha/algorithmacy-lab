# WM facet report (run_2026_12w, stage D)

Agent-drafted. The author has not reviewed it and none of the text is his.

Facet WM: leads 41-45. F7 (exclusion that moves into price and language), F4b and R3 (measures of real use and
training). Log: `facets/WM.log.md`. Cards: 9 of a cap of 10, all `verified: pending`.

## 1. Counts by read status

| source_basis | n | cards |
|---|---|---|
| full-text | 5 | ahia2023all (main text; appendices not read), perry2026tokenizer, swanson2026anthropic, hashim2026use, statcan2026use |
| partial-text | 4 | petrov2023language, caffoni2026cost, microsoft2026ai, oecd2026digital |
| abstract / secondary | 0 | |

By kind: 1 journal article (caffoni2026cost); 2 peer-reviewed conference papers (petrov2023language NeurIPS,
ahia2023all EMNLP); 1 official statistics release (statcan2026use); 1 central-bank research post (hashim2026use);
1 intergovernmental report (oecd2026digital); 2 firm reports (microsoft2026ai interested; swanson2026anthropic
Anthropic-authored); 1 coalition blog post (perry2026tokenizer, partly interested).

Precheck (copy of tools/precheck.py run with output to the scratchpad, not RUN/verify/): 9 cards, all fields ok,
all sha256 match, 80 of 80 quoted strings located in the saved text, Crossref titles match for the 5 cards with DOIs.

## 2. Entries

| citekey | record verified by | read | tags | bearing |
|---|---|---|---|---|
| petrov2023language | Crossref 10.52202/075280-1608; NeurIPS PDF title | pp. 1-2, 7, 10 | F7; R3; correction | supports F7 (language price); contests in part L848-851; supports R3 by-class reporting; corrects lead 41 |
| ahia2023all | Crossref 10.18653/v1/2023.emnlp-main.614; PDF footer | pp. 9904-9906, 9909-9912 | F7; R3; correction | supports F7 ("double unfairness", HDI r about -0.5); contests in part L848-851; supports R3 |
| caffoni2026cost | Crossref 10.1007/s00146-026-02990-2 (journal, CC BY) | pp. 5531-5532, 5540-5541 | F7 | supports F7 at journal level, secondhand numbers |
| perry2026tokenizer | no DOI; post record in site bundle; two press reports link it | whole post | F7; R3; correction; counter | origin of "17x" (worst model, max/min, not vs English); supports F7; counter in part (top-20 parity, Google 5.1x); Microsoft Phi-4 15.0x |
| swanson2026anthropic | page's own BibTeX; redirect logged | whole page | F4; R3; method | lead 42 found; supports F4b in part; narrows R3 (in-use measure exists, supplier-held) |
| microsoft2026ai | PDF metadata; press release 24 Jun 2026 | PDF pp. 8, 11, 17, 32; release | F4; R3; correction | supports F4b; corrects lead 43's date (June, not Sept) |
| oecd2026digital | Crossref 10.1787/062a7394-en; mirror checked by DOI, ISBN, producer, CC BY | pp. 3, 20-21, 40, 42, 48, 78 | F4; R3; correction; counter | OECD misstates Bastani's tutor arm (p. 78) and drops the arm (p. 3); counter to Table 2's F4b grade for the OECD (L650, L658) |
| hashim2026use | Crossref 10.59576/lse.20260414 | whole post | F4; F7; R3; correction | "16%" = 15.9% whose employer offers any AI training; supports F4b, R3, F7 (class) |
| statcan2026use | Statistics Canada page | whole release | F4; F7; R3; correction | national statistics: 35.9% any use, 31.4% of users daily (about 11% of workers, computed); no training item |

## 3. What each DRAFT_v10 line in scope can rest on

| Line(s) | Claim | Rests on | Verdict |
|---|---|---|---|
| L484-503 (F7) | protection priced by licence class | petrov2023language, ahia2023all (conference, full read of the relevant sections); caffoni2026cost (journal, secondhand); perry2026tokenizer (blog) | supports, and extends F7 from licence tier to language: the same task costs more per unit in less-represented languages |
| L653 (Table 2, F7 row) | Microsoft "tiered pricing" | perry2026tokenizer (Phi-4 graded F, 15.0x; unverified per-model figure, blog) | narrows: a language dimension for the Microsoft cell, if the lead wants it, on weak sourcing |
| L848-851 | "A gate of skill or price on the tool is unlikely" | petrov2023language pp. 2, 7; ahia2023all pp. 9905, 9910 | contests in part: for per-token (API) use, price per task differs by language up to 12x against English (Petrov) and 5x (Ahia); for flat-rate consumer use not shown by any card |
| L400-426 (F4b), esp. L418-426 | voices count trainings and credentials, not what people can do | microsoft2026ai (use and training counts; interested); hashim2026use (training offered 15.9%); statcan2026use (use counts, mostly occasional); swanson2026anthropic (in-use behaviour, firm-held) | supports |
| L650, L658 (Table 2, F4b row, OECD cell; K37 flag) | OECD graded as making F4b | oecd2026digital pp. 40, 48 | contests: the DEO names the conflation of learning and performance and asks for process assessment. Recheck the grade |
| L743-747 (R3 slot), L774 (Table 3) | measure what the person can do with the system in place; report by reader class | oecd2026digital (p. 40, p. 48); perry2026tokenizer (a public per-language measure, non-peer-reviewed); swanson2026anthropic (in-use measure, supplier-held); statcan2026use (an official instrument that could carry it) | supports the need and gives working examples; no card measures what a person acted on can do |
| DECISIONS paragraph, "the tool is open" | | as L848-851 | contests in part, as above |

## 4. Claims in DRAFT_v10, DECISIONS or the leads that the sources contradict

- Lead 41: "17x" is not in the peer-reviewed papers. It is the worst-case model's max/min ratio across FLORES-200 in a
  2026 coalition blog post (perry2026tokenizer), not a ratio against English. Peer-reviewed: up to 15x tokens, more
  than 12x cost against English (Petrov); 5x (Ahia).
- Lead 43: the Microsoft report is dated September 2026 in the lead; it was released 24 June 2026.
- Lead 44: the OECD's chapter 3 says Bastani's tutor arm got no performance boost (p. 78); Bastani reports 127% for
  it. The executive summary's "students performed 17% worse" (p. 3) holds only for the GPT Base arm. "Crutch Effect"
  is the OECD's label.
- Lead 45: "16%" is employers offering training (15.9%), not 16% formally trained; "49% self-taught" and "15% daily
  against 52% any use" not found in peer-reviewed or national-statistics sources.
- DRAFT_v10 L848-851 (no price gate), in part: see §3.
- DRAFT_v10 L650 (Table 2 grades the OECD as making F4b): the DEO 2026 argues the opposite position on measurement.

## 5. Gaps and blocks

- BLOCKED: OECD Digital Education Outlook 2026 at oecd.org (Cloudflare challenge). Read from a third-party mirror of the
  CC BY PDF; recheck at the OECD's own site, DOI 10.1787/062a7394-en.
- BLOCKED: Bick, Blandin and Deming, "The Rapid Adoption of Generative AI", Management Science 72(10), 8440-8456,
  2026, DOI 10.1287/mnsc.2025.02523 (publisher 403). Journal version of the carded bick2024rapid; upgrade candidate.
- BLOCKED: Statistics Canada, Insights on Canadian Society (75-006-X), 2026, article 00007, "Workplace artificial
  intelligence use: A profile of sociodemographic and job characteristics" (challenge page); may hold training data.
- NOT FOUND: a peer-reviewed or national-statistics source for "49% self-taught", and for "15% daily against 52% any
  use" as a pair (queries in the log).
- No independent replication of the Fluency Index's artifact finding.
- No peer-reviewed journal article with original measurement of tokenizer price disparity found; the measurements are
  conference papers. No card shows how per-token cost reaches flat-rate consumer subscribers.
- Not attempted: Pew and Elon University polls (neither peer-reviewed nor national statistics, by the lead's
  standard).

## 6. Reply lines

- 41: CORRECTED. petrov2023language, ahia2023all (both found as named, conference papers), caffoni2026cost (journal);
  "17x" and "CLEAR" are a non-peer-reviewed blog post, perry2026tokenizer, where 17x is the worst model's max/min ratio,
  not a ratio against English.
- 42: FOUND. swanson2026anthropic: directive up, evaluative down in artifact conversations; "polished" is one of three
  untested explanations; Anthropic-authored, no independent corroboration of the artifact finding.
- 43: CORRECTED. microsoft2026ai: 92% and 77% confirmed; released 24 June 2026, not September; interested source.
- 44: CORRECTED. oecd2026digital: OECD uses Bastani's +48%/-17% correctly for GPT Base on pp. 20-21 and 42, drops the
  arm on p. 3, and misstates the tutor arm on p. 78.
- 45: CORRECTED in part / NOT FOUND in part. hashim2026use (16% = 15.9% employer offers training); statcan2026use
  (national statistics: 35.9% any use, 31.4% of users daily); 49% self-taught and 15%/52% NOT FOUND.
