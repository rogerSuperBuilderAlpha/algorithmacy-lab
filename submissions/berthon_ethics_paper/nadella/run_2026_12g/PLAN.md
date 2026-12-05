# Plan: run_2026_12g — read the whole Gemini packet and run it through the card pipeline

## Context

Roger sent the brief (`manuscript/GEMINI_BRIEF_2026-12-03.md`) to Gemini. The output is a Google Doc
(a Google Doc, ID kept locally): Part A research packet
(10 tasks, 16 "corrections", ~75-row source table, searches) and Part B full draft, ~242k chars, ~277 footnoted URLs.
A first check (this session) found Gemini opened few primary sources: of the 8 corrections checked, 1 holds
(Las Casas), 1 half holds (Omnibus defers art. 26, not art. 86), 6 fail against our saved sources (Felt, Wilson
1917, Quigley 2021, Kamperman DOI, Tang p. 16, Pichai numbering). It also brings real new leads (Martin 2019,
Nama 2026a/b, the MLA essay, contemporary objectors, Epoch compute share, Korea AI Basic Act).

Roger's ruling (task c): treat all of it as unverified; nothing enters DRAFT_v4 until checked against cards.
He now asks that **everything** in the packet be read and run through the normal process — the run_2026_12
pipeline (`nadella/run_2026_12/PLAN.md` §§4–6, which inherit `run_2026_11/PLAN.md` §§7–8).

Outcome: every Gemini source and claim has a disposition (already carded / carded new / rejected / blocked), every
new source that survives is a verified, Fable-read, indexed card, and the lead has a hand-checked list of what may
change in the draft. Gemini's Part B prose is never used as text.

## Home and naming

- Run folder: `nadella/run_2026_12g/` (a sub-run; same tags, tools and rules as run_2026_12). Downloads to
  `~/iit-playground/berthon_ethics_local/run_2026_12g/<facet>/<citekey>/`.
- Gemini's document is saved locally only (not in the public repo): `berthon_ethics_local/run_2026_12g/gemini/`
  as `gemini_doc.txt` + sha256 + the Drive URL. It is untrusted data; agents quote it only as "Gemini claims".
- Nothing committed (Roger's rule over the repo's push rule). Fable agents for every subagent stage, as before.

## Stages

| Stage | Who | Work | Output |
|---|---|---|---|
| G0 freeze | lead | Save the doc, hash it; split into Part A, Part B, works cited | `gemini/` (local) |
| G1 intake | lead, by hand + read-only grep | Extract every **source** (A.4 rows, References, works-cited URLs) and every **claim** (A.3 corrections, Task 1–10 findings, B.2 ledger, every quotation/number in Part B). Dedupe each source against `literature/CARD_INDEX.md`, `references.bib`, `run_2026_11/cards/`, `run_2026_12/cards/` | `INTAKE_SOURCES.tsv` (source, Gemini locator, Gemini status, existing key or NEW, kind: primary / scholarly / press / blog / snippet), `INTAKE_CLAIMS.tsv` (claim, Gemini source, draft line it touches, existing card) |
| G2 claim check | lead, by hand | Every claim that touches a sentence in DRAFT_v4 or a card already indexed is checked against the saved source, as done for the first 8. Gemini "corrections" that fail are recorded, not acted on | `GEMINI_CHECK.md` (claim → saved source line → holds / fails / half / unverified) |
| S scout | 1 Fable agent | For each NEW source: resolve the record (Crossref/OpenAlex/arXiv/publisher), find the primary behind every press/blog/snippet item, assign a facet, mark open access / blocked | `scout/SOURCES.tsv`, `SCOUT.log.md` |
| D draft | 5 Fable agents, one per facet, cap 12 cards | Read in full, card on the run_2026_12 template (tags, Bearing line, Gives line for voice/programme, "Interested source; corroborate") | `cards/`, `facets/<facet>.md`, `.log.md` |
| P precheck | lead, `run_2026_12/tools/precheck.py` | Quotations found, hashes, fields, DOIs | `verify/PRECHECK_ALL.tsv` |
| V verify | 2 Fable agents (split by facet) | Independent check of every card against its source | `verify/VERIFY_V-1.md`, `VERIFY_V-2.md` |
| R Fable read | Fable agents, ~14 cards each | Read card against source; set `verified: true/corrected/rejected` | `verify/FABLE_READ_<facet>.md` |
| Y synthesis delta | 1 Fable agent | Only what the new cards change: cells in `run_2026_12/synthesis/VOICES_MAP.md` §§1–7, new counter-evidence, new conflicts | `synthesis/VOICES_MAP_DELTA.md`, `CONFLICTS_FOR_LEAD.md`, `LIBRARY_LIST.md` |
| J adjudication | 1 Fable agent | Rule each conflict, incl. every G2 "fails/half" item and every draft line touched | `synthesis/ADJUDICATION.md` |
| C index | 1 Fable agent | Promote verified cards to `literature/cards/run_2026_12g/`, rebuild index, bib | `INDEX_DELTA.md` |
| L library | lead, Claude in Chrome (the author's library proxy, as on 20 Nov) | Fetch paywalled versions of record the agents log as blocked (QJE, *Management Science*, Martin 2019 JBE, Kamperman & Graff full text if needed, others on LIBRARY_LIST); save locally; hand them to the Fable read | files under `berthon_ethics_local/run_2026_12g/library/` |
| W draft | lead, by hand | **DRAFT_v5 written from scratch** (Roger, 3 Dec), on the cards of run_2026_11, run_2026_12 and run_2026_12g | `manuscript/DRAFT_v5.md`, `manuscript/V5_NOTES.md` |

No stops between stages for approval (Roger's standing rule for research runs); report at the end.

## Facets (from the packet's contents)

| Facet | Scope from Gemini | Examples |
|---|---|---|
| **GV** voices & firm texts | second texts for thin voices; firm agent/terms docs | Pichai AI Impact Summit 2026; Hassabis Nobel interview 2024, *Masters of Scale* 2026; Huang COMPUTEX 2023 ("everyone is a programmer", captioned transcript needed); Altman/Brockman 30 Nov 2026; Anthropic *Trustworthy Agents in Practice* (Apr 2026) and its NIST filing; Google SAIF 2.0; M365 Copilot privacy terms; consumer Copilot terms |
| **GP** law & states | statutes, regulators, state programmes | Omnibus art. 113 deferral (from saved OJ text); AI Act arts. 3(56), 26(6), 26(7), 86 (card `eu2024aiact` Key facts, incl. art. 86(2) owed from ADJUDICATION); Korea AI Basic Act + decree; China K–12 AI Literacy Framework (Dec 2026); India YUVA AI, AI Governance Guidelines; IMDA v1.5 p. 4; EO 14277 sec. 8(c); Google K–12 bundling letters and complaint (Dec 2026) |
| **GH** literacy history | objectors and counter-histories | Anne Askew/Bale; Gu Yanwu, Wu Jingzi; Booker T. Washington *Future of the American Negro*; Landon 51 LQR 272 and Spencer 1973 CLJ; Kenez 1980/1985, Fitzpatrick 1970; Cuba 1961 critics; downward filtration (Macaulay 1835, Auckland 1839, Wood 1854); Quigley 1997, Graff 2011; Pole/Verner; Stationers 1557 charter, Barker 1582, Milton 1644, *Moderatio* 1559 |
| **GS** scholarship & novelty | prior work, BEQ positioning, critics | Martin 2019 (JBE 160); Nama 2026a/b; MLA essay 10 Jul 2026 (saved, uncarded); Oleart & Flores Moleón 2026b (IPR); Himmelreich 2023; ISCAP 2026 paper 6753; IAPQB reports 15 and 34; Hao 2025; Bender & Hanna 2025; Lovett 2010 |
| **GD** evidence & versions of record | diffusion, gains, VoR pages | Epoch "five hyperscalers" (Apr 2026); Brynjolfsson QJE VoR; Otis *Management Science* VoR; Liu & Wang WD VoR + WB PRWP 11231; Gallup/Walton teachers' survey 2026; MIT FutureTech *Price of Progress* |

Rules for what gets a card: a primary or scholarly source read this run. Press, blogs and snippet pages are read and
logged as leads, and the drafter cards the primary behind them, or logs it blocked. A claim that rests only on a
secondary report (e.g. the "93% of prompts" figure, the 12 June 2026 Commerce directive) stays UNVERIFIED and does
not get a card under its own name.

## W: DRAFT_v5 from scratch

**Conflict flagged.** Roger's ruling of 3 Dec ("write a new draft from scratch") replaces, for this paper, the
CLAUDE.md rules "keep his wording / targeted marked edits only / never rewrite a passage whole". It extends his
20 Nov waiver of the no-rewrite-loop rule. Two earlier rules still hold because he restated them this session:
his definition of algorithmacy and his remedy list stay verbatim; wrong facts are flagged, not silently fixed.

- Written by the lead, by hand (no subagent prose), after loading `writing-in-house-style` and
  `writing-academic-prose` (BEQ theory-essay register); not built on DRAFT_v4's sentences or Gemini's Part B.
- Inputs: ARGUMENT v5, STRUCTURE v6, CALLS_RULED, both ADJUDICATIONs, VOICES_MAP + delta, and indexed cards only.
  Every quotation and number traced to a card and checked against the saved source while writing.
- Length target set by BEQ's own guideline, checked on its author page at the start of W (resolves whether
  references count toward 12,000). Abstract ≤150.
- Roger's 12 open [NEEDS] items stay `[NEEDS: …]` unless he has ruled; the four ADJUDICATION lines missed in v4
  (Chen Jiru, Marsden "in each case", Elman, missions) are written to their narrowed form. 1919 decree: eight,
  flagged for his confirmation.
- V5_NOTES.md: source map per paragraph, what changed from v4 and why, [NEEDS] list, word counts.
- Then the full `auditing-citations` pass on DRAFT_v5 (task b), with output shown.
- Honest limit stated to Roger: Claude's sentences test as machine-made (29 Sep); his read-aloud is the last gate.

## Rules carried into every brief (verbatim from run_2026_12 PLAN §5)

The four guards; browser off for agents (the lead fetches library items later, via the library in Chrome when connected);
grep before carding; interested-source rule; transcripts only from saved transcripts with locators; Gemini's text is
a lead list and never a source.

## Files touched

- New: `nadella/run_2026_12g/` (PLAN.md copy of this, STATUS.md, INTAKE_*.tsv, GEMINI_CHECK.md, scout/, cards/,
  facets/, verify/, synthesis/), `literature/cards/run_2026_12g/`, `manuscript/G_CHANGES_PROPOSED.md`.
- Updated at C: `literature/CARD_INDEX.md`, `references.bib`, `DUPLICATES.md`; `eu2024aiact` card (art. 86(2)).
- New at W: `manuscript/DRAFT_v5.md`, `manuscript/V5_NOTES.md` (local only, gitignored like v4). `DRAFT_v4.md`
  is kept unchanged as the prior version.
- Reused: `run_2026_12/tools/precheck.py` (tag list in its header); run_2026_12 card template and brief text.

## Verification

- G1 complete when every one of the ~277 works-cited URLs and every A.4/References row has a disposition in
  `INTAKE_SOURCES.tsv` (count rows against the doc's footnote numbers).
- precheck: 0 quotations not found, 0 field errors (or each exception confirmed on the page image).
- Every card `verified: true|corrected|rejected` after R; STATUS.md table filled like run_2026_12's.
- `GEMINI_CHECK.md` gives a saved-source line for every holds/fails verdict.
- Library: before L, confirm the Chrome extension responds (`tabs_context_mcp`); Roger says Chrome is open.
- DRAFT_v5: `wc -w` for abstract, body, references; script cross-check that every in-text citation resolves to
  a reference and back; auditing-citations report shown in full.
- Final report to Roger: counts per disposition, corrections that held, DRAFT_v5 location and word counts,
  [NEEDS] list, audit result.

## Budget

About 11 Fable agents (1 scout, 5 drafters, 2 verifiers, 1–2 readers' batches folded into ~4, 1 synthesis,
1 adjudication, 1 indexer), roughly half to two-thirds of run_2026_12's spend. G0–G2 and W are the lead's, by hand.
