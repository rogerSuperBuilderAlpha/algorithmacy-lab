# SCOUT log: run_2026_12v, stage S, 5 Dec 2026

*Claude (Opus 5.5), scout. This is an inventory, not a review: it records whether a check is on record and does not
judge any claim true or false. No web access. No git command was run, and no file outside `run_2026_12v/scout/` was
edited. The repo's CLAUDE.md asks for branching and pushing; the run brief forbids git, and the brief governs this
stage.*

## What I did

1. I read DRAFT_v9.md in full: L1–993 for the body and L994–1127 for the references, for lookup only. I read the text
   with struck parts removed. The HTML comments were read for check records.
2. I read every prior-check file in full:
   - CITATION_AUDIT_2026-11-20 (A1120)
   - CITATION_AUDIT_2026-12-04 (A1204)
   - reviews/2026-12-r/EVIDENCE_REVIEW (ER) and LEAD_CHECKS (LC; rows K1–K12, Q1–Q15)
   - V6_FACT_FIXES (V6), V7_FACT_FIXES (V7) and V8_STRUCTURE (V8)
   - OUTLINE_v9 and its "Sources, by status" table (OUT9)
3. I read one extra file because v9's comments cite it: run_2026_12g/GEMINI_CHECK.md §2. It records Jobin's 73/84,
   Bick's p. 2, Epoch's 47% and Microsoft's 9.8 → 10.6 as holding.
4. I wrote CITATIONS.tsv by hand, one row per claim-bearing item: a citation, a quotation, or a number, date or count
   stated as fact. Afterwards I used read-only `awk` and `grep` to count rows and check the field counts. One `awk`
   pass filled empty note cells with "-", because the trailing tabs had been lost.
5. I wrote REFS_CHECK.md, matching heads in both directions with grep and then reading the leftovers by hand.

Abbreviations in the prior_check column: CMT Lnn = a v9 HTML comment at that line; ADJ = an ADJUDICATION ruling
cited in a comment (the ADJUDICATION file itself was not read); "V" = verbatim in A1204 §5. Line numbers in A1204 are
v5 lines, and in ER/LC they are v6 lines. I matched them by content.

## Rules I applied

- **CHECKED.** A prior file or a v9 comment confirms this wording or number at this locator. This includes the
  v6–v8 fixes, whose sources were reopened at the time of the edit. Where only part of a row is on record (a date,
  page or gloss), the note says so.
- **OPEN.** An audit flagged the item and the flag is unresolved in v9: overturned or narrowed and not yet applied, a
  page to confirm, an abstract-only or "R/A" source per OUT9, or a missing entry flagged before.
- **UNCHECKED.** No record of a check. This covers dates inside checked quotation rows when no audit names the date;
  quoted strings longer than what OUT9 records (Street, Persson); and the Lovedale/"late 1920s" claim, which lost its
  source when Kallaway was dropped.
- **Internal counts** (thirteen errors, the Table 1 tallies) are listed as UNCHECKED with the scout's tally in the
  note. They are consistency checks, not source checks.
- **Not inventoried.** Argumentative claims with no citation, quotation or number. The exceptions are claims an
  audit flagged (e.g. L658, L932) and three uncited factual sentences that name a document or institution (L438,
  L838, L902).

## Counts

| | Rows | CHECKED | UNCHECKED | OPEN |
|---|---|---|---|---|
| All | 292 | 227 | 28 | 37 |
| Half A (Abstract, Intro, §§1–3; v9 L19–566) | 179 | 150 | 14 | 15 |
| Half B (§4 to Conclusion; v9 L567–992) | 113 | 77 | 14 | 22 |

Reference check: 1 entry is uncited (Bhola 1984). 23 slot anchors have no entry. 5 older citation groups have no
entry: Martin; Chen and Hoffman; China MoE; OECD, India and Hassabis; and the internal table notes.

## Split for the two auditors (UNCHECKED + OPEN only)

**Half A: Intro to end of Section 3 (29 rows).**
- OPEN (15): R002, R003, R022, R023, R024, R032, R033, R034, R039, R057, R071, R083, R086, R103, R134.
- UNCHECKED (14): R001, R015, R016, R041, R042, R048, R065, R075, R087, R096, R099, R118, R146, R165.

**Half B: Section 4 to end (36 rows).**
- OPEN (22): R180, R182, R183, R186, R190, R191, R193, R194, R204, R209, R213, R215, R216, R220, R230, R235, R270,
  R272, R277, R279, R282, R287.
- UNCHECKED (14): R181, R184, R185, R188, R195, R212, R218, R223, R225, R226, R236, R250, R274, R276.

**Balance.** B has seven more rows, but A carries more of the work per row. Four rows are one decision each and can
be closed together:
- the fifteen-voices count: R002, R022 and R086 in A, R180 in B;
- the central-finding scope: R003 and R023 in A, R186 in B.

Seven of B's rows (R209, R213, R215, R216, R218, R220, R212) are slot anchors that need a source read through the
library and may stay open (OUT9 status R or A). If one auditor finishes early, the place to rebalance is the B
Table 1/Table 2 rows (R182, R183, R190, R191). They need the VOICES_MAP and card records, not a new source read.

## Riskiest UNCHECKED items

1. **R099 (L341).** *My Duties* "stocked at the Lovedale Bookshop in the late 1920s" now rests on Murray p. 177 by
   placement. The fact was checked only in Kallaway, which v9 no longer cites.
2. **R188 (L614).** Korea's Act gives "no procedure …, no right to object and no remedy, and its fines do not reach
   the duty". This absence claim bears on the central finding and rests on cards and ADJ G9. The lead re-opened art.
   3(2) only.
3. **R048 (L202).** The Responsible AI Standard of 2022 is "the last version the company has published". Section 2's
   standard depends on it, and there is no record.
4. **R015 (L60).** Jobin: transparency appears "more often than any other principle", glossed as covering disclosure
   and explanation. GEMINI_CHECK records only 73/84.
5. **R236 (L795).** AP2 "lets a merchant verify that an agent is authorized". V6#40 narrowed the protocols' role
   elsewhere, and only Visa's half is on record.

Runners-up:
- R096: "erase" in the school standard, p. 14.
- R274: the residential-school inquiries, uncited.
- R195 and R212: quoted strings longer than OUT9 records.
