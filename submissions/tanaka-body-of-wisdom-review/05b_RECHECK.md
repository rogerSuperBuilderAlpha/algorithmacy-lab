# Stage 6b Recheck: Tanaka (2026), Body of Wisdom

## Verdict

- **Verdict:** REVISE
- **Counts:** 0 CRITICAL, 0 MAJOR, 1 MINOR
- **Target:** `pipeline/04_MANUSCRIPT_REV1.md` (`d99ec0f8`, confirmed)
- **Other inputs:** `HANDOFF_06A.md` (`df0b2550`), base `04_MANUSCRIPT.md` (`0390506d`), audit `05_AUDIT_AND_REDTEAM.md` (`a3158692`). All confirmed.

The writer applied all four prescribed fixes word for word and changed nothing else. One minor defect remains in wording that I proposed for M1. A single in-place swap at L137 fixes it.

## Status of Earlier Findings

| Finding | Base line | REV1 line | Status | Evidence |
| --- | --- | --- | --- | --- |
| M1 | L141 | L137 | RESOLVED | The repeated phrase "for sixteen secondary references" is gone. The scope note now states the limited use of Limanowski (2022), so it no longer implies that the work was read in full. |
| m1 | L95, L97, L99 | L95 | RESOLVED | The two one-sentence paragraphs were removed and the merged sentence was appended to L95. |
| m2 | L91 | L91 | RESOLVED | Both commas are now inside the closing quotation marks: `"Knowledge of objective designation,"` and `"Knowledge of familiarity,"`. |
| m3 | L45 | L45 | RESOLVED | "eight structural tensions" is now "several structural tensions". |

**m1 judgment.** The merged sentence reads: "When coworkers, clinicians, or writers coordinate through a deployed LLM, the practical governance problem is specifying intent under asymmetric control and interpreting variable outputs idempotently across updates rather than settling whether the software possesses a living body." It is 37 words and reads well at the end of the paragraph. It states the positive claim first and keeps every element of the two original sentences: the same actors, the same LLM setting, the same two governance tasks, and the same contrast with whether the software has a living body. "Rather than" is permitted, and the negation setup is gone. The claim's strength is unchanged, and the sentence attributes no understanding or mind to an AI.

## Remaining Finding

### n1 (MINOR): Mid-sentence narrative citation and awkward wording at L137

- **Line:** `pipeline/04_MANUSCRIPT_REV1.md`, L137 (base L141), final clause of the scope note.
- **Original:**
  > and Limanowski (2022) is cited solely to record Tanaka's page 68 engagement and correct his page 248 reference spelling.
- **Replacement:**
  > and Limanowski's article is cited solely to record that Tanaka cites it on page 68 and to correct the spelling of Limanowski's surname in Tanaka's reference list on page 248 (Limanowski, 2022).
- **Reason:** The project brief requires end-of-sentence parenthetical citations, and the current wording is condensed and awkward. The replacement keeps "cited solely", keeps both purposes and both page numbers, and adds no claim about the content of Limanowski's article. Limanowski (2022) remains cited, so parity is unchanged.
- **Verification:** The original occurs exactly once, at the end of L137. A test applying this swap to a temporary copy gave 6,416 body words, 2.65 authorial "I" per 1,000 words, and 0 `clean_prose.py` flags.

## Ruling on the Writer's Flag

- **Source of the rule:** The writer is right that the citation needs to move. `pipeline/00_BRIEF.md`, L262 and L264, under "Citation Placement Rule", says: "Use end-of-sentence parenthetical APA 7 citations with printed page pins". `ARCHITECTURE.md` L193 and L514 make the brief's citation placement rule binding.
- **Style guides:** Neither `/workspace/review-style-corpus/STYLE_GUIDE.md` nor `/workspace/academia-research-pipeline/SUBSTACK_PROSE_MODEL.md` states an absolute end-of-sentence rule. STYLE_GUIDE L140 prefers APA parenthetical citations. L142 says narrative citations ("Rodd (2026) argues") are rare in the late set, at 0 or 1 per review, and that the author is named in prose and the citation follows in parentheses. The prose model (L220, L224) asks only to keep APA 7 citations and page pins.
- **This manuscript:** Nearly every citation is a parenthesis at the end of its sentence. L5 contains the other narrative form: "I cite the reviewed online edition as Tanaka (2026)." That sentence names the citation itself and also ends with it. L57 cites the same work at the end of the sentence: "I use the corrected form throughout (Limanowski, 2022)." With L137, the manuscript has two narrative citations, and the earlier parenthetical group at L137 is followed by another clause.
- **Exemplars:** Published exemplars do use narrative citations. `privacy-and-surveillance-under-algorithmacy.md` has "Tom Sorell (2026) surveys", and `adaptationism-under-algorithmacy.md` has "Steven Hecht Orzack (2026) reconstructs". Both also use end-of-sentence parenthetical citations. Their mixed practice does not override this project's brief.
- **Ruling:** Fix it with n1.
- **Access narration:** The added clause contains no access narration. It does not mention metadata, abstracts, files, or reading status. It only limits what the Limanowski citation is used for. It sits inside the single scope note that the brief allows (L319).
- **Plainness:** "Tanaka's page 68 engagement" and "correct his page 248 reference spelling" are understandable from context but awkward. The replacement above fixes both together with the citation placement.
- **Source check:** In `source/tanaka_2026_body_of_wisdom.page-marked.txt`, every numbered main-text marker has printed page = PDF page - 14. Printed p. 68 (PDF p. 82) reads: "Contemporary predictive-processing accounts similarly explain phantom limbs primarily in terms of hierarchical prediction and internal generative models implemented by the nervous system, although they generally place greater emphasis on active inference and sensorimotor prediction than earlier representational accounts (Hohwy, 2013; Limanowski, 2022)." Printed p. 248 (PDF p. 262), in Tanaka's reference list, prints "Limanowsky, J. (2022). Enacting proprioceptive predictions in the rubber hand illusion. Frontiers in Human Neuroscience, 16: 839890." Both pages support the replacement.

## Diff

- Base L45 changed (m3), base L91 changed (m2), base L95 changed and base L97 and L99 were deleted with their blank lines (m1), and base L141, now L137, changed (M1).
- No other line changed. Applying the four exact revisions from 05 to the base reproduces REV1 byte for byte.
- Because four lines were removed, every line after base L99 moved up by four.

## Regression

- **Parity:** 33 distinct in-text works and 33 reference entries, matched in both directions. The reference list is byte-identical to the base and contains no "et al.". Tanaka is still cited as (2026).
- **Quotations:** All 53 are intact: 52 from Tanaka and 1 from Stark & Vanden Broeck (2024, p. 16). Each wording and pin is unchanged. The only quotation changes are the two commas added inside closing quotation marks at L91 by m2. All 52 Tanaka quotations were found on their cited printed pages, and the Möbius quotation is on p. 16 of the local Stark & Vanden Broeck text.
- **Theory:** Unchanged. L61 and L63 give the December 19 definitions of oracy, literacy, and algorithmacy. L63 uses the numeracy model (Peters et al., 2006; Reyna & Brainerd, 2023) instead of Ong. L9 and L63 state that algorithmacy is not legibility. L101 still presents cooptation as Roger's proposal. Lab results remain labeled in-silico on small Boolean models, with no wave labels.
- **Möbius form:** `(Stark & Pais, 2020; Stark & Vanden Broeck, 2024, p. 16; Watkins & Stark, 2018)` appears unchanged three times (L63, L77, L101). Stark & Pais and Watkins & Stark have no pins, and all three works have reference entries.
- **LLM attribution:** L9, L39, L55, and the earlier sentences of L95 are unchanged. Tanaka's positions on LLMs remain attributed to him. Neither those lines nor the merged L95 sentence says that an AI understands, knows, or has a mind, and there are no organizational-mind claims.
- **Score:** `score_review.py` gives 6,403 body words (base 6,391; band 6,190 to 7,171) and 2.66 authorial "I" per 1,000 words (band 0.14 to 2.75). Band score is 100.0%. The only hard-rule failure it reports is the previously logged absence of figure captions.
- **Disclosure:** Byte-identical to `/workspace/schwitzgebel-corpus-review/pipeline/06_FINAL.md`: 312 bytes, prefix `619be834`, no AI-assistance prefix.

## Hygiene

- 0 em dashes, 0 en dashes, 0 spaced hyphens used as dashes.
- 0 bold in body prose.
- 0 formulaic "not X, but Y" outside quotations.
- `python3 /home/box/writing-shared/clean_prose.py pipeline/04_MANUSCRIPT_REV1.md --inspect`: 0 flagged.

## Style

- Proofread REV1 L45, L91, L95, and L137. No doubled phrases, no lowercase sentence starts, no praise or grading words, and no broken citations. The remaining style issues are the citation placement and awkward wording in n1.
- L45 now has "several structural tensions" followed immediately by "Several of those seams". This is a mild echo of the wording I proposed. It is not counted as a defect.
- No ordinal chains, editorial "we", or "Below, I" roadmap outside quotations. The clean hygiene count is separate from this style check.

## Sign-Off Items for Roger (Not Defects)

1. Disclosure paragraph.
2. Whether to add original Figures 1-3 before publication. Keep `source/` local under CC BY-NC-ND 4.0.
3. Four-modality cooptation framing.
4. Secondary-source scope note: sixteen references rest on published abstracts, and Limanowski (2022) is cited for bibliographic purposes only.
5. Citing Tanaka as 2026, per the coordinator's ruling.

## Unverified Items

None for this recheck. Lab data and DOI records were verified in the Stage 5 audit; the lab passages and reference list did not change in REV1, so they were not fetched again.

## Addendum from the Manuscript Auditor: refined n1 swap (supersedes the n1 replacement above)

The n1 replacement above still joins two citation clusters in one sentence, so the sixteen-reference parenthetical would stay mid-sentence. The refined swap splits the sentence so that each sentence ends on its own parenthetical. The meaning and strength are unchanged.

L137, original: `Watkins & Stark, 2018), and Limanowski (2022) is cited solely to record Tanaka's page 68 engagement and correct his page 248 reference spelling.`

L137, replacement: `Watkins & Stark, 2018). Limanowski's article is cited solely to record that Tanaka cites it on page 68 and to correct the spelling of the surname in his reference list on page 248 (Limanowski, 2022).`

Verdict is unchanged: REVISE, 0 CRITICAL, 0 MAJOR, 1 MINOR.
