# READ_RP_RW: the final read of the nineteen RP and RW cards (run_2026_12v)

*Agent-written by reader R-3 (Claude, Opus 5.5), 5 Dec 2026. The author has not reviewed it and none of the text is his.
R-3 drafted and verified none of these cards, did all the work itself and spawned no agents. Nothing here is written
for the manuscript. No git command was run; no fetch was made.*

## How each card was read

- **File.** R-3 recomputed the sha256 of the file at `local_path` for all nineteen cards: 19/19 match. RW's copy of
  Bastani (`LOCAL/RW/bastani2025generative/fulltext.txt`) hashes to eff3e253…, as RP's card said; it is a different
  extraction of the same Europe PMC XML, with the same words.
- **Text.** R-3 made its own text: per-page `pdftotext -raw` for the two PDFs (berberian, jachimowicz), tags stripped
  for the HTML and XML sources (goddard, radley, vaccaro, the PubMed and Crossref records), and the saved .txt files
  as they are. Scratch only, outside the repo.
- **Quotations.** A script pulled every double-quoted string from each card and searched it in R-3's text after
  normalising quotes, dashes, soft hyphens, line-end hyphens and whitespace, then letters-and-digits only, then per
  segment across "...". Every miss and every hit used for a claim was read by hand in its paragraph. "checked / exact"
  counts source quotations only; DRAFT_v9 phrases, facet-report strings and section titles are left out of the count.
- **Order.** Each card was read against its source first, then against V-2's row. V-2's FIX wordings were already on
  the cards; each OVERSTATED wording was applied only after R-3 confirmed it in the source.
- **Library.** LIBRARY_L L2 (the lead's Persée page-image read of Saenger 1989 pp. 949-950) applied to saenger1989physiologie.
- `verified`: `true` = nothing changed by R-3 or V-2; `corrected` = a verifier or R-3 changed the card; each card
  ends with a "Read by R-3" paragraph under Critical notes.

## Rows

| key | file | quotations checked / exact | changes | verified |
|---|---|---|---|---|
| bastani2025generative (RP; RW merged) | full.txt, sha ok; read whole | 16 / 16 | **Merge (a):** RW's reading added as a second Bearing line (R1; counter): GPT Base lowered later unaided exam scores 17%; a design guardrail, not training, "largely mitigated" it, and both AI arms saw the same instructional video (Experimental Design), so only the prompt design differed. R1 was already in `structure_sections`. COLLISION note replaced by "Merged by R-3". **R-3 found:** "removed the 17% learning loss" overstates the source's "largely mitigated" / "essentially eradicated", and the guardrail was hints plus teacher-supplied solutions, not hints alone; the Summary's "design choices decide whether generative AI helps or harms" replaced by the Abstract's own sentence. V-2's footnote ‡ note applied | corrected |
| belland2017synthesizing | monograph-library .txt, sha ok; sections in pages_read | 11 / 11 | **R-3 found:** "The outcomes are measured as unassisted performance on cognitive tests" is not in the sections read (Results: "do better on cognitive tests"); reworded as not shown. Fading finding restated as the source's comparison (fading vs the rest). "Schools and colleges" → "primary through adult education" (Abstract). V-2: VERIFIED | corrected |
| berberian2012automation | paper.pdf, sha ok; pp. 1-6 | 4 / 4 | V-2's OVERSTATED applied after R-3 checked p. 2 (only per-trial "resolved"/"not resolved" feedback; no success comparison across levels): "even when the outcome is the same" → "(p. 4); whether task success differed across levels is not reported" | corrected |
| budzyn2025endoscopist | pubmed.xml, sha ok; abstract and record | 0 / 0 (paraphrase; all 11 figures stand in the abstract) | **Instruction (d):** a correction notice (10(11) e12, doi 10.1016/S2468-1253(25)00294-8, in the record) exists and was not read; a warning now heads the Summary and the R-3 line says no figure is to be used until it is read. V-2's FIX (correction, not comment; third letter; Ahmad commentary) already on the card | corrected |
| duusotterstrom2017benefiting | article.txt, sha ok; pp. 1067-1069, 1079-1080 | 6 / 6 | V-2's two notes applied after checking: Parr rejects the "Connection Account", not BPP (n. 6; p. 1073 "broadly right"); the weight is left open, not "little" (p. 1079). **R-3 found:** Bearing's "best-known version" is not in the source → "the formulation the article adopts (Butt 2014, quoted p. 1067)" | corrected |
| goddard2012automation | page.html, sha ok; sections read in context | 7 / 7 | V-2's OVERSTATED applied after checking the Overall conclusion: both halves now given ("to imply that it is a consistent effect"; "postulated frequently but lacks clear empirical evidence"). Singh et al.'s "made no difference" (location) added beside Berner's prominence finding (Design of DSS). "Design is the lever with the clearer evidence" labelled the drafter's reading | corrected |
| jerasa2025keep | crossref_record.txt, sha ok; abstract | 0 / 0 (paraphrase; all in the abstract) | V-2's notes applied: "Small" (no sample in the abstract) and "UKLA" (not in the record) removed; "Karis M." → "Karis" as recorded; venue notes online 2025, print 2026 per V-2 | corrected |
| helberger2022choice | article.txt, sha ok; pp. 175-176, 195-196 | 10 / 10 | **R-3 found:** the dependency-duty passage is hedged in the source ("More generally, one could argue that ...", p. 196); Critical notes and Bearing stated it as a finding, now "may arise ... 'one could argue'". "Article 5(3) ... the wrong frame" → "too narrow a frame" (pp. 175-176, n. 2). V-2: VERIFIED | corrected |
| jachimowicz2019when (RW; RG merged) | paper.pdf, sha ok (RG's copy identical); pp. 159-172, 175-177 | 5 / 5 (+1 added: p. 172 endorsement sentence, exact) | **Merge (b):** RG's reading added as a second Bearing line (R5; counter): d = 0.68 p. 159; consumer domains p. 159 and Table 1 p. 171 (Consumer 0.73, p = 0.003; robust-SE p = 0.03); endorsement p. 172. RG's "whoever sets the agent's starting limits sets most people's limits" labelled as RG's inference. `R5; counter` added to structure_sections; pp. 171-172 to pages_read | corrected |
| kerssens2024micro | article.txt, sha ok; pp. 58-59, 68-71 | 14 / 14 | No change by R-3. V-2's FIX (the "Does the profiting party owe" attribution to FACETS.md) already on the card and confirmed against the DRAFT_v9 wording at L729 | corrected |
| kellogg2017our | pubmed.xml, sha ok; abstract | 0 / 0 (paraphrase; all figures in the abstract) | V-2's OVERSTATED applied (Critical notes and Bearing: training narrowly the commonest, 20% vs 19.6%; recurrence not tied to training). "US" → the abstract's "major academic medical institution". **R-3 found:** a sentence on the patient-safety hierarchy of actions (forcing functions above training) that the card admits is not in the source; removed as untraceable (guard 1) | corrected |
| livingstone2025can | article.txt, sha ok; pp. 1-2, 12-14 | 8 / 8 | No change. Context of the p. 13 remedy confirmed. Note: a Norwegian participant code ("F, NO, #4", p. 10); the card does not claim a UK-only sample | true |
| koppel2005role | pubmed.xml, sha ok; abstract | 1 / 1 (added by R-3: "prevent a coherent view of patients' medications") | **R-3 found:** "the person can no longer see what the paper record showed" is not in the abstract; replaced by the abstract's fragmented-display example. "US" removed (the abstract does not say). Responses updated from the record: an editorial (293(10) 1261-1263) and six letters (294(2) 178-182) (V-2's note) | corrected |
| luchs2023learning | crossref_record.txt, sha ok; abstract | 0 / 0 (paraphrase; all in the abstract) | V-2's note applied: "the courses teach developers, not the general public" labelled the drafter's inference (the abstract does not say whom they address) | corrected |
| nichols2024speculative | crossref_record.txt, sha ok; abstract | 1 / 1 | No change | true |
| radley2013reduction | fulltext.xml, sha ok; read whole | 3 / 3 | V-2's OVERSTATED applied after checking Introduction ("may reduce errors from poor handwriting or incorrect transcription") and Discussion ("could not systematically capture and quantify"): the mechanism sentence now says CPOE halves per-order error chance and that which functions do it was not measured | corrected |
| saenger1989physiologie | text.txt (Persée OCR), sha ok; pp. 944, 946, 948-950 in context | 6 / 6 (OCR); 4 of them now also page-image checked (L2) | **Instruction (c):** pp. 949-950 quotations marked "page image checked by the lead (LIBRARY_L L2)"; quotation 1's ellipsis replaced by L2's full sentence (the OCR quotation had elided "cognitives"); quotations 2-3 given L2's printed punctuation and "l'". p. 948 and p. 946 stay OCR-only. "Viator 13 1983" (OCR, p. 950) against 1982 (DRAFT_v9 L713, card) recorded as OPEN in Critical notes and the Summary | corrected |
| vaccaro2024when | fulltext.xml, sha ok; main text | 5 / 5 (+2 added, exact) | **R-3 found:** "the studies are mostly lab tasks" is not stated in the main text; replaced by the authors' limitation ("outside the laboratory") and "typically crowdworkers" (Discussion). V-2: VERIFIED | corrected |
| vandepol2010scaffolding | article.txt, sha ok; pp. 271-276 | 12 / 12 (+3 added, exact) | **R-3 found:** Stone (1998) is not a breadth critic: p. 272 reports him saying the metaphor became a "teacher-initiated, directive instructional strategy" and arguing to salvage it; the Summary now separates him from Pea and Puntambekar and Hübscher. Primary/secondary scope moved to its locator, p. 273 inclusion criteria (V-2's note). Pointer to LIBRARY_L L4 (Wood et al. 1976 now read by the lead) added | corrected |

## Checks run

- **sha256:** 19/19 match (recomputed by R-3).
- **Precheck:** `tools/precheck.py RP --no-net` and `RW --no-net`, run on a copy of the run in the scratchpad so nothing
  was written to `verify/`: 0 field issues on all 19 cards, 19/19 sha256 match. NOT FOUND rows: kerssens q1 and
  livingstone q1, q7 (soft hyphen and interleaved column, settled by V-2 and confirmed by R-3); saenger q1-q3, which
  now carry the printed wording from the page images (LIBRARY_L L2) with commas and "l'" that the OCR file lacks.
  That is expected, not a miss.

## Notes for the lead

- **budzyn2025endoscopist:** the correction notice (10(11) e12, doi 10.1016/S2468-1253(25)00294-8) is still unread.
  No figure from the card may be used until it is.
- **saenger1989physiologie:** OPEN: "Viator 13 1983" in the OCR of the note (p. 950) against 1982 in DRAFT_v9 L713.
  Neither the note's page image nor the *Viator* volume was seen. The p. 948 (slaves) and p. 946 words are still OCR
  only.
- **Untraceable sentences removed or relabelled:** kellogg2017our (a patient-safety hierarchy of actions, which the card
  admitted was not in the source: model memory, guard 1); koppel2005role ("the paper record"); belland2017synthesizing
  ("unassisted performance"); vaccaro2024when ("mostly lab tasks"); duusotterstrom2017benefiting ("best-known version");
  luchs2023learning (the developer audience, now labelled the drafter's inference).
- **RW.md and RG.md** still describe the merged readings as they were drafted (for example, Bastani's guardrail
  "removed the harm"; the source says "largely mitigated"). R-3 did not edit the facet reports.
- **No fetch was made.** No `LOCAL/read_R-3/` directory was needed.

## Tally

| verified | Count | Cards |
|---|---|---|
| true | 2 | livingstone2025can; nichols2024speculative |
| corrected | 17 | bastani2025generative; belland2017synthesizing; berberian2012automation; budzyn2025endoscopist; duusotterstrom2017benefiting; goddard2012automation; helberger2022choice; jachimowicz2019when; jerasa2025keep; kellogg2017our; kerssens2024micro; koppel2005role; luchs2023learning; radley2013reduction; saenger1989physiologie; vaccaro2024when; vandepol2010scaffolding |
| rejected | 0 | none |

Of the 17, six are corrected only for V-2's work (V-2's FIX already on the card, or V-2's OVERSTATED wording or notes
applied by R-3 after checking): berberian, budzyn (plus the instruction-(d) warning), kerssens, radley, jerasa, luchs.
The other eleven carry at least one change R-3 found, a merge, or the LIBRARY_L update (saenger).

## Bearing changes

No card's Bearing changed direction.
- bastani2025generative: second Bearing line added (RW's reading, R1; counter: a system doing the work cost the skill;
  a design guardrail, not training, largely mitigated it). The original line is unchanged.
- jachimowicz2019when: second Bearing line added (RG's reading, R5; counter: defaults decide, partly through the
  architect's endorsement). RW's line is unchanged.
- helberger2022choice: still "supports R4 in part", but the duty from dependency is now "may arise ('one could
  argue')", a suggestion rather than a finding.
- kellogg2017our: still "supports R1", narrowed: training was only narrowly the commonest proposed solution, and
  recurrence is not tied to training.
- duusotterstrom2017benefiting: still "narrows R4; counter"; "weight contested" → "weight left open"; "critics
  reject the principle" → "or its source sensitivity".
