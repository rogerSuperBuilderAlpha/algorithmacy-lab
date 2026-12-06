# run_2026_12 status

*Kept by the lead (Claude). Started 2026-12-02. Nothing committed: Roger's global rule (commit only when asked)
was applied over the repo CLAUDE.md's push-every-step rule, per the plan he approved on 2 Dec.*

| Stage | State |
|---|---|
| Plan, CALLS_RULED, precheck adapted | done 2026-12-02 |
| S scout | done: 150 rows (25 per facet), 143 verified, 3 translations, 3 on-disk EU texts, 1 mirror; 17 panel items assigned |
| D drafting (V1 V2 P1 H1 S1 D1) | done: 62 cards (V1 10, V2 10, P1 10, H1 12, S1 10, D1 10); facet reports and logs in facets/ |
| P precheck | done: 62 cards, 944 quotations, 0 not found, 0 hash or field issues; 30 DOIs resolve (`verify/PRECHECK_ALL.tsv`) |
| V verify (V-1, V-2) | done: V-1 32 cards (18 VERIFIED, 3 FIX, 11 OVERSTATED, 0 REJECT); V-2 30 cards (20 VERIFIED, 2 FIX, 8 OVERSTATED, 0 REJECT) |
| R Fable read | done 2026-12-03 (resumed after Roger reset the Fable limit): 62 of 62 read; 3 true, 59 corrected, 0 rejected; `microsoft2026services` merged. Precheck rerun: 1,075 quotations, 2 not found by the script (bhola1984campaigning q7, unescoundp1976critical q5), both confirmed on page images per FABLE_READ_H1 |
| Y synthesis, J adjudication | done 2026-12-03: VOICES_MAP, EVIDENCE_MAP, COUNTER_EVIDENCE, GAP_REPORT, CONFLICTS_FOR_LEAD (41), LIBRARY_LIST (37); ADJUDICATION 28 upheld, 10 narrowed, 3 overruled |
| C index | done 2026-12-03: index 796 → 858 (62 cards, sha256-identical); bib 809 → 861 (52 appended; 10 keys already present, several stale against their cards); duplicates 47 → 49 (the two superseding pairs, bhola1984campaigning and microsoft2026services, where the script names the superseded card primary); merge_bibs.py and build_provenance.py not run (INDEX_DELTA.md) |
| W ARGUMENT v5, STRUCTURE v6, DRAFT_v4 (lead, by hand) | done 2026-12-03: ARGUMENT v5 and STRUCTURE v6 prepended; `manuscript/DRAFT_v4.md` (abstract 150 words; body 12,547, over BEQ's 12,000) and `manuscript/V4_CHANGES.md` (change table, 12 [NEEDS] items, not-done list); CALLS_RULED marked for rulings 1, 3, 6, 9 |

## Lead's rulings during the run

- 2026-12-02, V1: `microsoft2026services` is re-carded to add §14(s)(ix)(1), which the panel asked for (SYNTHESIS §5). Ruled an upgrade: the new card supersedes `run_2026_11/cards/microsoft2026services.md`, and the indexer keeps one entry under that key.
- 2026-12-02, S1: `schade2023dark` was fetched from the open-access host OpenAlex lists (an accepted manuscript) after the landing page served a challenge. Ruled permitted: a listed open-access copy is a legitimate route, not circumvention. The card stays; the verifiers check that the wording matches the BEQ version of record where they can, and the card already labels it an accepted manuscript without BEQ pages.
- 2026-12-02, revising the V1 ruling after VERIFY_V-1: `microsoft2026services` is **merged**, not replaced. The run_2026_12 card leaves out §15 (binding arbitration, class-action bar) and the local-law limits on §§12–13 that the corrected run_2026_11 card carries. The Fable read for V1 merges the two under one key, keeping every corrected fact from both, with `supersedes: run_2026_11/microsoft2026services.md`.
- 2026-12-02, wrong fact found in DRAFT_v3: L531 gives the 1919 decree's ages as six to fifty; the decree (Bhola 1984, p. 40, checked by V-1) says eight to fifty. To be flagged to Roger and fixed in DRAFT_v4, not silently.

## Lead's notes, 3 Dec 2026

- 2026-12-03, S1 Fable read: **novelty risk**. Kamperman and Graff 2026 already compare print-literacy and technological-literacy campaigns by "conceptual errors" (p. 36, per FABLE_READ_S1). Synthesis must place the paper against it explicitly (what this paper adds: the distribution question, contemporary voices, the per-error test of time-of-objection); DRAFT_v4 must not claim the comparison as new.
- 2026-12-03, writing: the stale resume section (written for a wait until 9 Dec) removed after Roger reset the Fable limit and every stage ran. DRAFT_v3 L531's decree ages are flagged in DRAFT_v4 §5 as `~~six~~ **[C: eight]**` for Roger to confirm.
