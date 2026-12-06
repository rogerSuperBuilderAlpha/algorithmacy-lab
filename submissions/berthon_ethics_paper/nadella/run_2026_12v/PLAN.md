# Plan: run_2026_12v — build DRAFT_v9, then verify, test the reasoning and review the flow

## Context

Roger rebuilt the paper from square one on 5 Dec 2026. The new spine is in `nadella/manuscript/OUTLINE_v9.md`:
- eight literacy failures (F1–F8)
- how AI skills are spread now
- which failures recur
- why: the literacy model
- five remedies (R1–R5)

DRAFT_v8 still carries the old given/kept structure. Roger's rulings that govern the run:
- **Sources.** Peer-reviewed journal articles are the standard. None of his own posts or unpublished work. Others' substantial posts are acceptable within reason; Nadella's post stays as an object of study.
- **Enforceability.** "Enforceable" means also on her behalf.
- **Two answers today:** build DRAFT_v9 first, with the lead reordering his text and leaving [NEEDS] skeletons; and a full run of about 20 agents.

The aim is a draft in which every citation, quotation and number is confirmed. The argument should hold step by step, and the prose should read like a professional academic paper for *Business Ethics Quarterly* (BEQ): 12,000 words, a 150-word abstract.

Standing rules apply throughout:
- Manuscript prose is written by hand; subagents do searching, reading and notes only.
- Edits to Roger's text are marked `~~old~~ **[C: new]**`, with a change table.
- A wrong fact is flagged, never fixed silently.
- Nothing is committed; the manuscript stays gitignored.
- There are no approval prompts between stages; I proceed and report (feedback memory).
- Fable is limited until 9 Dec, so all agents run on **Opus 5.5**.

## Stage 0: build DRAFT_v9 (lead, by hand, before the run)

- Copy DRAFT_v8 to `manuscript/DRAFT_v9.md`.
- Reorder it into the sections table of OUTLINE_v9:
  - Intro; §1 Algorithmacy; §2 Method
  - §3 eight failures, F1–F8, regrouped from the thirteen v8 errors
  - §4 now and recurrence
  - §5 Why
  - §6 Remedies, replacing §7 Duties and Table 3
  - §7 Objections and limits; Conclusion
- **Moves and cuts only.** Each moved block keeps Roger's sentences. Labels, headings and cross-references are marked. Table 2 is regrouped by F1–F8.
- **New sections §5 and §6 get skeletons, not prose.** Each paragraph slot carries `[NEEDS: …]` with its claim in one line and its anchors. Anchors are only sources already marked Q in OUTLINE_v9.
- **Records.** `manuscript/V9_BUILD.md` holds the old→new map, the change table, the list of [NEEDS] and the word count. A script checks that no v8 line was lost, as was done for v8.
- **Freeze.** Record the sha256 of DRAFT_v9 in the run's `FREEZE.txt`. v8 and OUTLINE_v9 stay unchanged during the run.

## Run layout (reuse run_2026_12r)

- **Folder.** `nadella/run_2026_12v/`, with `PLAN.md`, `STATUS.md`, `FREEZE.txt`, `FACETS.md`, `facets/`, `cards/`, `verify/` and `synthesis/`.
- **Tools.** Copy `run_2026_12r/tools/`: the precheck, sha256 and quotation-row scripts and the card template.
- **Card pipeline as in 12r:** drafter → precheck → independent verifier → reader → lead hand-check → index into `literature/cards/run_2026_12v`.
- **Merge rule.** Never run `merge_bibs.py` in write mode.
- **Common brief.** `facets/D_BRIEF_COMMON.md` repeats the guards:
  - nothing from model memory
  - every quotation with a locator
  - unverified items labelled
  - peer-reviewed journal articles first; books, law reviews and preprints marked
  - no Roger posts
  - no prose for the manuscript
  - no bot-check bypass

## Stages and agents (about 25 agents, Opus 5.5)

| Stage | Who | Output |
|---|---|---|
| S scout | 1 agent | `scout/CITATIONS.tsv`: every citation, quotation and number in DRAFT_v9, each with its status from earlier audits (`CITATION_AUDIT_2026-12-04.md`, `reviews/2026-12-r/EVIDENCE_REVIEW.md`, `V6`–`V8` fix logs, OUTLINE_v9 sources table). Items never checked are flagged, so earlier work is not redone. A source list follows for each new facet. |
| D draft cards | 6 agents, one per facet | **RW** (R1): work moved into the system; Bainbridge's line, cognitive offloading, automation design; a journal anchor for word separation. **RD** (R2): plain-language and transparency law, the failure of disclosure, regulation of product design; a peer-reviewed count of plain-language laws. **RM** (R3): performance-based literacy and numeracy measurement; instruments for AI literacy and critiques of them. **RP** (R4): sponsors of literacy, scaffolding meta-analyses, platform duties. **RG** (R5): delegation to agents in peer-reviewed law and HCI. **RF** (Step 4): the autonomous model, the literacy myth, critiques of AI literacy, and rival explanations of why the failures recur (political economy, path dependence), so the "why" faces a rival. |
| P precheck | lead (scripts) | Field check, sha256 and quotation matching on the cards |
| V verify | 2 agents | Independent check of every card against its source: VERIFIED, FIX, OVERSTATED or REJECT |
| R read | 3 agents | Each card read whole: true, corrected or rejected |
| A citation audit of DRAFT_v9 | 2 agents (halves) | Only the citations the scout flagged as unchecked. Each is checked against a database record and the text; quotations and numbers are matched word for word. Then the lead hand-checks every FIX. |
| L library | lead, Chrome, reading only | Blocked items: Saenger 1982 *Viator* (interlibrary loan if needed); the Wiley set (Masson and Waldron; Arbel; Wood, Bruner and Ross 1976), if the check clears in Roger's browser; anything V or A blocks. No bot-check bypass. Results go in `verify/LIBRARY_L.md`. |
| G reasoning audit | 2 agents | **G1, argument map.** Each step as premise → inference. F1–F8 are tested against the three tests and Bartha's analogy conditions. The "repeated" rule is applied the same way to every voice. The causal claim in §5 is tested against the rival explanations from RF. Each remedy is checked to answer its failures and to follow from algorithmacy. **G2, objections and novelty.** The strongest counter-case for each remedy, and the novelty risk (Kamperman and Graff 2026; Balán 2026; Knaus 2025). |
| Y synthesis + J adjudication | 2 agents | `synthesis/DELTA.md`, `CONFLICTS_FOR_LEAD.md` and `ADJUDICATION.md`. Rulings are marked upheld, narrowed or author's call. |
| C index | 1 agent | Cards promoted into the library and CARD_INDEX updated; the lead reruns `--check` |
| X panel | 8 agents | Reviewers at BEQ standard, using the `peer-review` skill: 01 history of literacy; 02 ethics and political theory (BEQ); 03 law and regulation; 04 HCI and AI; 05 education and measurement; 06 Reviewer 2; 07 editor (fit, structure, contribution, BEQ format); 08 **flow** (the six sciwrite passes, and the repo's eight mechanisms of cohesion, run on each section and paragraph). Reviewers report; they do not rewrite. |
| E + Z | lead, by hand | `manuscript/reviews/2026-12-v/EVIDENCE_REVIEW.md` and `SYNTHESIS.md`, which gives a ranked work list. Each panel finding is checked against the text before it is listed. |

## After the run (Roger's gate)

- **Facts.** Fact fixes go into DRAFT_v10 as marked edits, with a change table. Because of the "get the facts right" ruling of 4 Dec, these follow the same pattern as V6 and V7.
- **Prose.** Flow and prose findings stay as a report. Where a fix needs new prose, it becomes a [NEEDS] for Roger. His read-aloud is the last gate.

## Files

- **Created:**
  - `manuscript/DRAFT_v9.md`, `manuscript/V9_BUILD.md`
  - `run_2026_12v/*`
  - `manuscript/reviews/2026-12-v/*`
  - new cards in `literature/cards/run_2026_12v/`
- **Updated:** `OUTLINE_v9.md` (the sources table only, with statuses); memory `project_berthon_ethics_paper.md`.
- **Unchanged:** DRAFT_v5–v8 and OUTLINE_v8_FABLE.md; sha256 checked at the end.

## Verification

- **Stage 0:** the v8→v9 line-survival script reports 0 lost lines. Every marker pairs up. Word count and abstract length are reported.
- **P:** every quotation row sha256-matches its saved source. NOT FOUND rows go to V.
- **A and L:** every citation in DRAFT_v9 has a final status (confirmed, fixed or open) in `scout/CITATIONS.tsv`. A grep for `[VERIFY]` and `[NEEDS]` lists only items that are open on purpose.
- **C:** `build_cards_index`, `dedup_report` and `no_card_report` exit 0. `merge_bibs --check` is no worse than before.
- **End:** the sha256 of frozen files is unchanged; all manuscript and review files are gitignored (`git check-ignore`); `git status` shows nothing staged. `STATUS.md` records each stage with counts, as in 12r.
