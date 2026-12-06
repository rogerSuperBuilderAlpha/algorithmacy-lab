# Plan: run_2026_12r, deep research on the nine open topics, new cards, then a review of DRAFT_v6

## Context

The 4 Dec audit, panel and fact fixes left "Who Holds the Pen?" (DRAFT_v6, BEQ target) with nine topics where the
claims outrun the evidence (listed to Roger on 4 Dec). The one that matters most: the restated main finding (the
affected person has a record or a remedy only where law put it there) rests on the text of GDPR arts. 15(3) and 22(3)
and AI Act art. 86, with no evidence of how they work in practice.

Roger asked for three things: a deep research run on all nine topics, new cards added to the library, and a review of
the paper based on what the run finds. His answers on 4 Dec:
- **Review:** an evidence review plus a fresh simulated panel.
- **Scale:** the full run, about 20 agents.

Outcome: verified, indexed cards for each topic; a hand-written evidence review that says, claim by claim, what the
new cards confirm, narrow or overturn in DRAFT_v6, with proposed marked edits; and an 8-reviewer panel on v6 with my
synthesis.

## Home, models, rules

- **Folders.**
  - Run folder: `nadella/run_2026_12r/`, with PLAN, STATUS, scout/, facets/, cards/, verify/, synthesis/ and tools/.
    The tools are copied from `run_2026_12g/tools/`: `precheck.py`, which has the wrapped-line patch, plus
    `context.py` and `find_in_card.py`.
  - Downloads go to `~/iit-playground/berthon_ethics_local/run_2026_12r/<facet>/<citekey>/`.
- **Model.** Opus 5.5 for every subagent, because Fable is limited until 9 Dec, 2 pm ET. Each stage's row in STATUS
  names the model that ran it.
- **Pipeline.** The same as run_2026_12g (`run_2026_12g/PLAN.md`, `facets/D_BRIEF_COMMON.md`): the run_2026_12 card
  template, tags, the Bearing and Gives lines, and the interested-source rule.
- **The four guards, repeated in every brief:**
  - nothing from model memory;
  - every quotation carries a locator;
  - unverified items are labelled;
  - nothing enters a draft until the lead has checked it by hand against its source.
- **Further rules for agents.**
  - The browser stays off.
  - No library proxy.
  - Grep the card index before carding.
  - Press items are leads only: card the primary behind them.
  - User agent "research-fetch/1.0".
  - No personal data in requests.
- **Downloads.** Approving this plan covers downloading open-access sources and official texts into the local folder
  above. Nothing paywalled is downloaded.
- **Who writes what.** No subagent writes manuscript prose. The evidence review, the synthesis and any proposed edits
  are mine, by hand. The panel reviews are labelled simulated and agent-written, as on 20 Nov and 4 Dec.
- **No stops.** The run does not pause between stages for approval (Roger's standing rule). I report at the end.
- **Git.** Nothing is committed (Roger's rule wins over the repo's push rule). DRAFT_v5 and DRAFT_v6 are not edited.

## Facets (topics → drafter; each drafter caps at about 12 cards)

| Facet | Topics | What to find (primary sources first) |
|---|---|---|
| **RL** law in practice | 1 | CJEU case law on GDPR arts. 15 and 22 after *SCHUFA*; EDPB guidelines on access and automated decisions; national DPA enforcement decisions and fines on arts. 15 and 22; Commission or AI Office guidance on AI Act arts. 85–86; empirical studies of how subject-access and explanation requests are answered; Korea's Act in an official translation and its enforcement decree |
| **RC** contracts and feasibility | 3, 9 | Microsoft Product Terms, Products and Services Data Protection Addendum, and the controller/processor allocation for Copilot and agents; Copilot Studio approvals docs (who the approver can be); the Purview audit-log coverage and the Transparency Report gap; the adoption state of AP2 and Visa TAP; standards for action receipts and signed logs; comparable terms from Google and OpenAI for enterprise deployers |
| **RA** affected persons and present counterparts | 2, 4 | Empirical studies of people subject to automated decisions (contestation, explanation uptake, redress); independent evaluations of AI-skilling programmes; evidence of AI-literacy credentials used in hiring or screening (error 11 and L687); success claims (error 5); public money for AI skilling and who benefits (the taxation error, L705) |
| **RV** voices beyond the US and EU | 5 | China (MoE 2025 guide and 2026 framework in the original Chinese, checked against the translation); India (MeitY guidelines, YUVA AI); OECD AILit; Hassabis's dated texts; at least one African Union or African state text and one Latin American state text on AI skills or literacy, to test the coverage gap |
| **RS** scholarship, novelty and theory | 6, 7 | Nama 2026a/b in full text; Martin 2019; Scherer et al. 2023; Kim and Routledge 2022; BEQ and JBE work on AI and accountability; the contestability literature; Pettit and Gädeke read in full for non-domination; Bartha on analogy. Plus a **documented novelty search** (Consensus, Scholar Gateway, Crossref, OpenAlex; queries and dates logged) |
| **RH** historical primary sources | 8 | The 1919 decree text (Russian original, to settle 6 vs 8); *Congressional Globe*, January 1866 (Boutwell, p. 310); Whitbread in Hansard 1807 as error 9's objector; Murray 1929, *The School in the Bush*; Nicolás Antonio's *Gynaeceum* (c. 1648 / 1672); the page image of Phule 1991 (p. 49 or 50) |

## Stages

| Stage | Who | Work | Output |
|---|---|---|---|
| 0 Freeze and brief | lead | Hash DRAFT_v6 and V6_FACT_FIXES; write `PLAN.md` (this plan), `STATUS.md`, `facets/D_BRIEF_COMMON.md` (adapted from 12g), and one facet brief each, naming the DRAFT_v6 lines each facet bears on | run folder |
| S Scout | 1 agent | Resolve records (Crossref, OpenAlex, publisher, EUR-Lex, CURIA, DPA sites); dedupe against `literature/CARD_INDEX.md`; mark each source open access or blocked; assign facets | `scout/SOURCES.tsv`, `SCOUT.log.md` |
| D Draft | 6 agents, one per facet, in parallel | Read each source in full and card it on the template; RS also writes `facets/RS_NOVELTY_SEARCH.md` (queries, dates, hits, verdict) | `cards/`, `facets/<F>.md`, `<F>.log.md` |
| P Precheck | lead | Run `tools/precheck.py`: quotations found, sha256, fields, DOIs | `verify/PRECHECK_ALL.tsv` |
| V Verify | 2 agents (RL RC RA / RV RS RH) | Independent check of every card against its source | `verify/VERIFY_V-1.md`, `VERIFY_V-2.md` |
| R Read | 3 agents, about 24 cards each | Read each card against its source; set `verified: true / corrected / rejected` | `verify/READ_<facets>.md` |
| L Library | lead, Chrome, library proxy, reading only (as on 20 Nov and 3 Dec) | Items logged as blocked: Nama 2026b, Himmelreich 2023, Martin 2019 if needed, paywalled law reviews | `verify/LIBRARY_L.md` |
| Y Synthesis | 1 agent | What the cards change: VOICES_MAP cells, counter-evidence, conflicts with DRAFT_v6 by line | `synthesis/DELTA.md`, `CONFLICTS_FOR_LEAD.md` |
| J Adjudication | 1 agent | Rule each conflict; the author's calls stay marked as his | `synthesis/ADJUDICATION.md` |
| C Index | 1 agent | Promote verified cards to `literature/cards/run_2026_12r/`; run `build_cards_index.py` and the bib merge, append only; all `--check` runs exit 0 (rerun by the lead) | `INDEX_DELTA.md` |
| E Evidence review | lead, by hand | For each of the nine topics and each affected claim in DRAFT_v6 (by line): what the cards show, with verdict confirmed / narrowed / overturned / still open, and a proposed marked edit (`~~old~~ **[C: new]**`) or a [NEEDS] for Roger. Each quotation is checked against its source before it goes in. Not applied to the draft | `manuscript/reviews/2026-12-r/EVIDENCE_REVIEW.md` |
| X Panel | 8 agents, in parallel | Same lenses as 4 Dec (01–08), on DRAFT_v6; they may read the new cards but not my evidence review. Brief written by hand, listing what the 4 Dec panel already raised | `reviews/2026-12-r/PANEL_BRIEF.md`, `01–08_*.md` |
| Z Synthesis | lead, by hand | Mark each panel finding CONFIRMED / REFUTED / VERIFY against the sources; cross-reference with the evidence review; give a ranked work list | `reviews/2026-12-r/SYNTHESIS.md`, README |

The agents come to about 23: 1 + 6 + 2 + 3 + 1 + 1 + 1 + 8.

## Files

- **New:** `nadella/run_2026_12r/**`, `literature/cards/run_2026_12r/`, `manuscript/reviews/2026-12-r/**` (local,
  gitignored like the 4 Dec package), and downloads under `berthon_ethics_local/run_2026_12r/`.
- **Updated at C:** `literature/CARD_INDEX.md`, `references.bib`, `DUPLICATES.md`, all append only.
- **Reused:** `run_2026_12g/tools/*`, `literature/build_cards_index.py`, `literature/merge_bibs.py`,
  `run_2026_12g/facets/D_BRIEF_COMMON.md`, and the 4 Dec PANEL_BRIEF and SYNTHESIS formats.
- **Memory:** update `project_berthon_ethics_paper.md` and its MEMORY.md line at the end.

## Verification

- Precheck: 0 field errors and 0 hash mismatches. Every quotation the script misses is settled on the page image, in
  V or R.
- Every card is marked `verified: true | corrected | rejected`, and STATUS has a row per stage with counts.
- The index `--check` runs exit 0, and the card count rises by the number of promoted cards.
- `RS_NOVELTY_SEARCH.md` lists the queries, databases, dates and verdict.
- The evidence review cites a card and locator for every verdict. Its proposed edits each name a DRAFT_v6 line.
- Eight review files, each with a verdict; the synthesis cites a source for each CONFIRMED or REFUTED.
- DRAFT_v5 and DRAFT_v6 still match their hashes. `git check-ignore` covers the new manuscript files, and
  `git status` shows no commit.
- The final report to Roger gives counts per facet, what changed for each of the nine topics, the top fixes, the
  paths, and the items still blocked.
