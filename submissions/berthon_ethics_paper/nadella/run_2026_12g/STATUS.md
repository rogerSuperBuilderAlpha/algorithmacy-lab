# run_2026_12g status

*Kept by the lead (Claude). Started 2026-12-03 on Roger's request to read everything in the Gemini packet and run it
through the normal process (plan approved 3 Dec; `PLAN.md`). Nothing committed: Roger's commit-only-when-asked rule
over the repo CLAUDE.md's push rule.*

| Stage | State |
|---|---|
| G0 freeze | done 2026-12-03: Gemini doc saved locally (`berthon_ethics_local/run_2026_12g/gemini/`), split into Part A, Part B, deliverables, works cited; SHA256SUMS and PROVENANCE.txt beside it. Document ID kept out of the repo |
| G1 intake | done 2026-12-03: `INTAKE_SOURCES.tsv`, 285 of 285 works-cited rows with a disposition (51 CARDED, 71 SECONDARY_OF, 70 NEW, 59 LEAD, 9 RESOLVE, 25 DROP); hand dispositions in `scout/DISPOSITIONS_HAND.txt`. Claims intake folded into `GEMINI_CHECK.md` §§1–4 instead of a separate INTAKE_CLAIMS.tsv |
| G2 claim check | done 2026-12-03: `GEMINI_CHECK.md`. A.3: 2 hold (one in part), 1 half, 7 fail, 5 access only, 1 not an error. 35 claims on carded works: 31 hold, 2 fail or misquote (Amodei "unevenly distributed"; Jobin wording), 2 new. Our gaps: Hunter 1883, Arnold 1889, Quigley 2021 cited in DRAFT_v4 without cards; Lowe 1862 untraced |
| S scout | Fable run stopped on the usage limit (resets 9 Dec) after ~70 log lines, no SOURCES.tsv; rerun on Opus 5.5 continuing from its log: done, 119 rows covering all 138 in-scope intake rows; 52 CARD (GV 12, GP 9, GH 12, GS 12, GD 7), 35 RESERVE, 32 DROP |
| D draft (GV GP GH GS GD) | done on Opus 5.5: 50 cards (GV 12, GP 9, GH 11, GS 12, GD 6, incl. one superseding card, brynjolfsson2025generative); facet reports and logs in facets/ |
| P precheck | done: 50 cards, 519 quotation rows, 0 field issues, all sha256 match; 33 quotations NOT FOUND, all GH (OCR'd scans: arnold, bale, holdsworth, hunter, lowe, phule, pole, richey, sharp, washington), left to V and R to settle on page images |
| V verify | V-1 done on Opus 5.5 (GV GP GD, 27 cards): 18 VERIFIED, 3 FIX, 6 OVERSTATED (small), 0 REJECT; GP §4 AI Act wording matches. V-2 done on Opus 5.5 (GH GS, 23 cards): 10 VERIFIED, 8 FIX, 5 OVERSTATED (small), 0 REJECT; all 33 precheck misses settled on page images (31 exact, 2 wording fixed); draft's Hunter, Arnold, Lowe quotations hold (three points for W in VERIFY_V-2) |
| R read (on Opus 5.5 in place of Fable) | done: 50 of 50 read; 11 true, 39 corrected, 0 rejected (GV 0/12, GP+GD 6/9, GH 2/9, GS 3/9). Precheck rerun: 526 rows, all hashes and fields ok; 40 quotations not found by the script, all explained in VERIFY_V-2 and the FABLE_READ files (33 OCR scans confirmed on page images; 7 added or re-read from images, a line-end hyphen, an ellipsis, and the lead's Table A.VI reading) |
| L library | done 2026-12-03 (lead, Chrome, library proxy; read in browser, nothing downloaded): Liu & Wang VoR (regression re-specified; draft cites WP pages), Otis *Management Science* VoR (−0.08 and 0.16 survive; thresholds not exact p), QJE online appendix Table A.VI (0.527 / 0.015 hold, page image). Not licensed: Nama 2026b, Himmelreich 2023, Kenez 1985. Landon 1935 not attempted. `verify/LIBRARY_L.md` |
| Y synthesis delta | done on Opus 5.5: VOICES_MAP_DELTA, EVIDENCE_DELTA, COUNTER_EVIDENCE_DELTA, NOVELTY_DELTA, CONFLICTS_FOR_LEAD (25), LIBRARY_LIST. No new card gives the person acted on an enforceable record or recourse; §7 finding stands; MLA essay narrows novelty to the error-by-error test and the five goods |
| J adjudication | done on Opus 5.5: 25 conflicts (9 UPHELD, 10 NARROWED, 5 OVERRULED, 1 AUTHOR'S CALL); found "poor's-rates" on Pole p. 26 (cards corrected by the lead) and that China's 2026 notice runs against E14; art. 86(2) added to eu2024aiact by the lead; ARGUMENT A8 and STRUCTURE L103 fixed by the lead |
| C index | done on Opus 5.5: 50 cards to literature/cards/run_2026_12g/ (sha256 match 50/50); CARD_INDEX 858→908, DUPLICATES 49→50 clusters, references.bib 861→910 (append only); all three --check exit 0 (rerun by the lead). The indexer's mistaken `--help` runs rewrote the index files before its baseline; NO_CARD.md is identical to git HEAD (checked by the lead). INDEX_DELTA.md |
| W DRAFT_v5 | done by the lead (Opus 5.5), by hand, from scratch: `manuscript/DRAFT_v5.md` and `V5_NOTES.md` (local only). Abstract 150 words; body 10,709 words without tables, comments and [NEEDS]; citations cross-checked both directions; new quotations hand-checked. Two wrong facts flagged (Revised Code 1861; decree ages eight). Full auditing-citations pass not run |

## Lead's rulings during the run

- 2026-12-03, G1: a works-cited row that is a press, blog, encyclopedia or summary page of a work already carded is
  `SECONDARY_OF <key>` and needs no action; Gemini's quotations taken from such pages are checked against our card
  in G2, never against the secondary page.
- 2026-12-03, G2: Hunter 1883 and Arnold 1889 are quoted in DRAFT_v4 and listed in its references but have no
  card; they are carded in GH this run (priority 1), not left to the audit alone.
- 2026-12-03, W preparation: **BEQ length basis settled.** BEQ's author instructions ("Preparing your materials",
  cambridge.org, fetched 3 Dec; saved locally at `berthon_ethics_local/run_2026_12g/beq_guidelines/page.html`):
  an initial submission "may not exceed 12,000 words (including the body of the text and the footnotes, but not
  including the abstract, tables, figures, or references)"; whole manuscript at most 50 pages including references;
  abstract at most 150 words; up to six key words. The brief and Gemini both counted references toward 12,000;
  that was wrong. DRAFT_v5 is held to 12,000 for body plus footnotes, and 50 pages overall.
- 2026-12-03, Roger: "use opus 5.5 if you hit fable limits". Any subagent stage refused for a Fable usage limit is
  rerun on Opus 5.5, with the same brief; the stage's row in the table names the model that ran it.
- 2026-12-03, P: `tools/precheck.py` (copied from run_2026_12) skipped any quotation wrapped across a line, so most
  GH quotations went unchecked on the first run (20 rows for 11 cards). Patched in this run's copy only: a bullet's
  continuation lines are joined before quotations are extracted. Rerun: 519 rows.
- 2026-12-03, R-3: **wrong fact in DRAFT_v4.** The Revised Code was introduced in 1861 (Minute of 29 July 1861, laid
  that day; Lowe, HC Deb 13 Feb 1862 c. 252), not 1862; 1862 is right for Lowe's "cheap … efficient" speech and the
  amended Code. To be flagged to Roger in DRAFT_v5, not silently fixed (FABLE_READ_GH.md).
