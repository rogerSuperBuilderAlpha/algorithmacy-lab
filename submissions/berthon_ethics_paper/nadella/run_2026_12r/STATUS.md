# run_2026_12r status

*Kept by the lead (Claude, Opus 5.5). Started 2026-12-04 on Roger's request: "plan a deep research to explore all of
these and add more cards to the library and based on the findings a review of the papers" (plan approved 4 Dec;
`PLAN.md`). His answers: evidence review + panel; full run (~20 agents). Subagents on Opus 5.5 (Fable limited to
9 Dec). Nothing committed: Roger's commit-only-when-asked rule over the repo CLAUDE.md's push rule.*

| Stage | State |
|---|---|
| 0 freeze and brief | done 2026-12-04: FREEZE.txt (DRAFT_v6 7fc23dbc…, V6_FACT_FIXES 3f10cf05…, DRAFT_v5 26dd9da9…); FACETS.md; facets/D_BRIEF_COMMON.md; tools copied from run_2026_12g |
| S scout | done on Opus 5.5: 112 rows (CARD RL 12, RC 12, RA 12, RV 9, RS 10, RH 8; 20 UNVERIFIED); scout/SOURCES.tsv, SCOUT.log.md. Flags: decree transcription reads 8 to 50; Branch, Castillo, Gluschenko, Kallaway uncarded; no art. 86 guidance; no independent evaluation of firm skilling programmes; closest prior work balan2026skills |
| D draft (RL RC RA RV RS RH) | done on Opus 5.5: 63 cards (RL 12, RC 12, RA 12, RV 8, RS 9, RH 10); reports and logs in facets/; RS_NOVELTY_SEARCH.md |
| P precheck | done by the lead: 63 cards, 491 quotation rows, 0 field issues, 491/491 sha256 match; 31 NOT FOUND (antonio 8, jcwyh shiyong 6, snk1919 5, gluschenko 3, japan 3, congress 2, branch, castillo, dominguez, kallaway 1 each), all OCR scans, page images or non-English, left to V |
| V verify | done on Opus 5.5: V-1 36 cards (18 VERIFIED, 11 FIX, 7 OVERSTATED small, 0 REJECT); V-2 27 cards (19 VERIFIED, 7 FIX, 1 OVERSTATED small, 0 REJECT) |
| R read | done on Opus 5.5: 63 of 63 read; 18 true, 45 corrected, 0 rejected (R-1 RL RC 6/18/0; R-2 RA RV 5/15/0; R-3 RS RH 7/12/0); READ_RL_RC.md, READ_RA_RV.md, READ_RS_RH.md |
| L library | done by the lead in Chrome, reading only: Arnesen 2026 (art. 86 has no safeguards; GDPR route stronger), GHAMS:2023:804 (it is the Ola case: access ordered under a €3,000/day penalty), Murray 1929 p. 177 (the seven-quality list is Murray's words; p. 180 critique), Are 2024 (abstract). verify/LIBRARY_L.md |
| Y synthesis | done on Opus 5.5: synthesis/DELTA.md, CONFLICTS_FOR_LEAD.md (C1–C63: 25 supports, 25 narrows, 5 contests, 8 new), LIBRARY_LIST.md |
| J adjudication | done on Opus 5.5: synthesis/ADJUDICATION.md; 63 rulings: 5 upheld, 16 upheld in part, 36 dismissed, 6 author's calls |
| C index | done on Opus 5.5: 63 cards promoted to literature/cards/run_2026_12r (sha256 match); CARD_INDEX 908→971; bib 910→970 (append-only, prefix sha256 unchanged; 2 already present, maas2022machine resolves as maas2023machine); lead reran --check: build_cards_index 0, dedup_report 0, no_card_report 0, merge_bibs 1 (stale, same as before the run; a write-mode merge would drop 161 hand-appended entries: do not run it) |
| E evidence review | done by the lead, by hand: manuscript/reviews/2026-12-r/EVIDENCE_REVIEW.md (32 entries: 9 confirmed, 15 narrowed, 5 overturned, 3 open); checks in LEAD_CHECKS.md (K1–K12, Q1–Q15) |
| X panel | done on Opus 5.5: 8 reviews in manuscript/reviews/2026-12-r/ (01 major, 02 major, 03 major, 04 major, 05 major, 06 major, 07 return before review, 08 minor mechanics); lead hand checks K1–K12 in LEAD_CHECKS.md |
| Z synthesis | done by the lead, by hand: manuscript/reviews/2026-12-r/SYNTHESIS.md (42 findings checked; ranked work list), README.md. Final checks: DRAFT_v5 26dd9da9…, DRAFT_v6 7fc23dbc… unchanged; all 13 review files git-ignored; nothing committed |

## Lead's rulings during the run

- 2026-12-04, S: the scout queried L282 (Scofield vs Boutwell). Branch 2015 p. 59 quotes Scofield at *Congressional Globe* 180 and Boutwell at 310 (lead checked branch2015mockery/paper.txt); both attributions in DRAFT_v6 stand. RH checks both against a Globe scan.
- 2026-12-04, D/RC: done, 12 cards (all quotations found by the drafter's precheck). Drafter briefly wrote a helper at ~/rc_tools/ outside its allowed folders, moved it into LOCAL and removed the folder (logged in RC.log.md); no effect on outputs.
- 2026-12-04, D/RV: done, 8 cards; miao2024ai blocked (UNESDOC 403). Drafter ran precheck RV and deleted its verify/PRECHECK_RV.tsv (outside its write set); lead reruns precheck at P.
- 2026-12-04, D/RA: done, 12 cards; are2024dysfunctional blocked (T&F 403); Robodebt vol. 1 read from an Internet Archive capture. Four internal discrepancies flagged for V (stephany countries; roodman figures; dsit target; yurrita stats on page images).
- 2026-12-04, D/RL: done, 12 cards; amsterdam2023uber and arnesen2026comparing blocked (bot walls; Arnesen is OA in a browser). New: CJEU C-526/24 (19 Mar 2026). Drafter deleted its verify/PRECHECK_RL.tsv; lead reruns at P.
- 2026-12-04, D/RH: done, 10 cards. Decree page image (1943 reprint pp. 845-846) reads 8 to 50: settles L736 as eight. Boutwell's remark was about a DC reading qualification (narrow L254-255). Whitbread objects on docility grounds. Murray 1929 blocked (HathiTrust challenge); Phule 1991 page image not found; BNE Mss/7343 403.
- 2026-12-04, D/RS: done, 9 cards + RS_NOVELTY_SEARCH.md; novelty NARROWS (Knaus 2025, Balán 2026, Domínguez Figaredo & Stoyanovich 2023, Maas 2022); Gädeke reading at L220-224 contested. OpenAlex/Semantic Scholar rate-limited; ACM/Scopus/WoS not searched.
- 2026-12-04, V-1 done: 36 cards, 18 VERIFIED, 11 FIX, 7 OVERSTATED (small), 0 REJECT; all five drafter discrepancies settled; humlum.pdf is 1.8 KB HTML, not the article (reader R to check what humlum2025unequal was hashed against).
- 2026-12-04, V-2 done: 27 cards, 19 VERIFIED, 7 FIX, 1 OVERSTATED (small), 0 REJECT; 31 NOT FOUND settled (20 exact, 1 wording fixed, 9 labelled renderings with exact originals, 1 precheck artefact). Decree image reads 8 at 4x zoom; para. 8 liability for learners left open; Gädeke test is structural enablement.
- 2026-12-04, R-3 done: 19 cards, 7 true, 12 corrected, 0 rejected. Note: run E-tags (run_2026_12 §4 numbering) diverge from DRAFT_v6 error numbers from E4 on; evidence review uses DRAFT_v6 numbers. Murray p. 177 to be checked on the page image by the lead before any draft use.
- 2026-12-04, R-2 done: 20 cards, 5 true, 15 corrected, 0 rejected; humlum card rests on Europe PMC XML (the PDF is a stub, nothing relies on it). facets/RA.md §3 still says 'independent RCT' for brenoe2026using; the card is authoritative ('university-run RCT, independence UNVERIFIED'). Roodman thanks Hyman and Humlum: not independent corroboration of each other.
- 2026-12-04, X: 04 (industry) and 01 (history) in, both major revision. 01's VERIFY on Murray p. 177 is closed by the lead's page-image check (LIBRARY_L addendum); p. 180 still snippet-only.
- 2026-12-04, X: 02 (theory) and 06 (Reviewer 2) in, both major. Lead's note for Z: 06's F1 attacks L79 'only European Union law gives'; that sentence is scoped 'Of the fifteen voices and programmes', and Moffatt (Canadian tort) and Robodebt are not voices, so F1 is partly refuted as stated; what stands is that the abstract's 'only law' (L27) is broader than L79 and the two must agree. To settle in SYNTHESIS against the text.
