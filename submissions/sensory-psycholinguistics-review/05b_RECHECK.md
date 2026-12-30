# Stage 6b Recheck: sensory-psycholinguistics-review

- Mode: book-review | Single recheck pass
- Date: Monday, December 28, 2026 (America/New_York)
- Revision checked: `pipeline/04_MANUSCRIPT_REV1.md`, REV1 hash prefix 9e363550, matches the coordinator's hash.
- Original: `pipeline/04_MANUSCRIPT.md`, hash prefix b1030921, unchanged.
- Compared with `pipeline/HANDOFF_06a.md`, `pipeline/05_AUDIT_AND_REDTEAM.md`, `pipeline/HANDOFF_05.md`, and `source/vanek_2026.page-marked.txt`.
- Line numbers refer to REV1. Both manuscripts have 322 lines, and no line moved.

## Verdict

**PASS**

| Category | Remaining count |
|---|---|
| CRITICAL | 0 |
| MAJOR | 0 |
| MINOR | 0 |
| Hygiene findings | 0 |
| Style findings | 0 |

All 11 Stage 5 findings are resolved. The diff shows 17 edits on 16 lines: L11, L63, L73, L91, L99, L103, L125, L161, L191, L234, L250, L262, L276, L294, L306, and L310. I inspected every changed line. HANDOFF_06a.md numbers three minor findings differently and records both labels; the identifiers below follow the Stage 5 audit.

## 1. Resolution of Stage 5 Findings

| ID | REV1 line | Status | Verification and access |
|---|---|---|---|
| M1 | L91 | RESOLVED | Now "Thai and Mandarin listeners". The abstract, retrieved through Crossref and PubMed, describes ten Thai and 10 Chinese subjects making judgments of pitch and timing in speech and nonspeech. Only the Thai group showed the reported left-lateralized activation. The abstract says "Chinese"; Vanek p. 58 (full text) identifies the same group as Mandarin speakers. Access: abstract, plus Vanek full text. |
| M2 | L125 | RESOLVED | Now "about 68 million words from English online reviews of wine, perfume, and food". The Hörberg et al. abstract, retrieved through OpenAlex, reports consumer and expert reviews of wine, perfume, and food products in English, "about 68 million words in total", and a comparison of their sensory vocabularies. The change corrects the unit and keeps the scope of the claim. Access: abstract. |
| m1 | L63 | RESOLVED | The correction for multiple comparisons is now attached to the follow-up tests. Bylund et al. (2024), Results, found no differences in the picture task "with the exception of garlic-white onion pairs"; follow-up tests with the Bonferroni correction "revealed no robust differences" in the bilinguals' judgments (p = .09 and p = .11). The revised sentence preserves that result. Access: full text. |
| m2 | L99 | RESOLVED | Now "continuous flash suppression". Vanek p. 15 names this technique in Lupyan and Ward (2013), and p. 16 continues the discussion. Access: full text. |
| m3 | L161 | RESOLVED | Now names the XOR mediator and says the three nodes formed "a higher-level integrated group for 35.9 percent of the long-run time". The commit-pinned lab files, at commit prefix 2e6ab157, give `macro_triad_WSC_mass` = 0.358628 for XOR at feedback levels 0.75 and 1.00. The README calls these AND and XOR mediators; "higher-level" distinguishes the macro measure from the micro triad mass of 0.641372 in the same row. Access: commit-pinned lab data and README. |
| m4 | L103 | RESOLVED | Now "Vanek adds immediately afterward". Both limitations are on p. 62, three sentences after the quotation that ends at the top of that page, in the same paragraph. "Immediately afterward" is slightly loose because three sentences intervene, but the limitation is part of the same discussion and the page pin is correct. No revision is needed. Access: full text. |
| m5 | L234, L250, L262, L276, L294, L306, L310 | RESOLVED | Crossref confirms Abdou et al. pp. 109-132; Delvenne, J.-F.; Croijmans et al. DOI 10.1017/s1351324919000500; Hörberg et al., *Food Quality and Preference*, 124, 105357, DOI 10.1016/j.foodqual.2024.105357; Morey et al. volume 29, issue 2; and Stark and Vanden Broeck volume 5, issue 2. Vanek's book title is now in APA sentence case. |
| m6 | L11 | RESOLVED | The Abstract citation now follows only the sentence about whether words have a special role in perception. The Abstract asks that question. The preceding sentence, which describes the review of published studies and preprints as the reviewer's own description, is consistent with the Abstract's survey of experiments and with the preprint discussed on p. 32. Access: full text. |
| m7 | L99 | RESOLVED | Now says the "exploratory analysis suggested" that the advantage occurred during a later response associated with meaning. The de Leeuw et al. abstract says exploratory analyses of the unpredicted N4 effect suggest that the advantage occurred during semantic rather than early visual processing. This matches the source's certainty; the change was made for accuracy, not for restyling. Access: abstract. |
| s1 | L73 | RESOLVED | The comment about how the review reports the claim is gone. The preceding sentence still attributes the claim to Vanek ("Vanek also argues"), and the remaining sentence keeps the limitation that the claim rests on a single study by Okada and Vanek, cited to p. 40. Access: full text. |
| s2 | L191 | RESOLVED | The sentence announcing ten dimensions is deleted. The table at L193-L204 still lists all ten dimensions. |

HANDOFF_06a.md states that every replacement uses wording supplied by the audit. At L161, REV1 says "the three nodes formed", whereas the audit's alternative said "the three-node group formed". The change log gives the actual REV1 wording, and the small difference removes repetition without changing the meaning. This affects only the wording of the handoff.

Apart from m7, where the earlier wording exceeded the source, no claim was weakened or strengthened. The 35.9 percent figure itself is unchanged.

## 2. Paragraph Length at L99

The length of L99 does not warrant a finding. The paragraph grew from 109 to 116 words. Section 4 of `SUBSTACK_PROSE_MODEL.md` recommends one idea per paragraph and paragraphs of "about 75 to 115 words in the reviews". That range is approximate, and L99 exceeds it by one word.

In the four book-review exemplars, prose paragraphs of at least 30 words have a median of 103.5 words, and the middle half runs from about 70 to 136 words. Of those 244 paragraphs, 96 have 116 words or more. The published means reported in Section 2 of the prose model range from 87.9 to 113.5 words for the four reviews. L99 covers one topic, labels and suppressed images, and keeps the contested status of the finding. Its longest sentence has 42 words including the citation. The other 87 prose paragraphs remain within 75 to 115 words; the separate 15-word disclosure at L230 is unchanged. No split or cut is needed.

## 3. Citations, Quotations, and Preservation

- Citation parity: 45 of 45 in both directions. Vanek (2026), the Element, and Vanek et al. (2026) remain distinct. All 45 references are in alphabetical order under APA 7.
- There are 217 parenthetical citation groups. Every one ends its sentence or, in the table, the final statement of its cell.
- A recount gives 234 individual citation items in both the original and REV1, including 133 to Vanek (2026). The Stage 5 report gave 235 items. The two versions contain exactly the same citations, so the difference is in the earlier count and does not indicate a dropped citation.
- All 38 reference entries now carry DOI links, up from 36 because m5 replaced two publisher URLs. The seven remaining references are the unchanged commit-pinned lab files.
- Stark and Vanden Broeck (2024) is still cited only at L15, beside the definitions. Zekrati and Vanek (2026) is absent.
- All 9 direct quotations and all Vanek page locators are identical to the original. After normalizing fi and fl ligatures and rejoining line-break hyphenation, each quotation matches its printed page.

| REV1 line | Cited printed page | Status | Access |
|---|---|---|---|
| L25 | p. 1 | VERIFIED | full text |
| L29 | p. 2 | VERIFIED | full text |
| L35 | p. 16 | VERIFIED | full text |
| L47 | p. 21 | VERIFIED | full text |
| L61 | p. 31 | VERIFIED | full text |
| L95 | p. 14 | VERIFIED | full text |
| L101 | pp. 61-62 | VERIFIED; C21 begins at the end of p. 61 and continues on p. 62 | full text |
| L113 | p. 72 | VERIFIED | full text |
| L117 | p. 19 | VERIFIED | full text |

Totals: 9 VERIFIED, 0 SOFTENED, 0 WRONG, 0 NOT CHECKED. There are no external direct quotations.

No concessions, citations, quotations, page pins, or substantive content were dropped. The only deletions are the two passages of process narration identified in s1 and s2. L63 now adds the limitation from Bylund et al.'s follow-up tests. The coverage of all seven Vanek sections, the five contested claims, and the ten overreached generalizations is unchanged. The definitions at L13, the Möbius form at L15, the numeracy model at L17, and the statements that the models give no basis for attributing perception or experience (L173-L175) are unchanged.

## 4. Prose Hygiene

**0 hygiene findings.**

`python3 /home/box/writing-shared/clean_prose.py pipeline/04_MANUSCRIPT_REV1.md --inspect`:

```json
{
  "length": 69732,
  "counts": {},
  "samples": {},
  "total_flagged": 0
}
```

- Em dashes: 0. En dashes: 0. Page ranges use plain hyphens.
- Bold: only `Keywords:` at L5.
- The title, "Sensory Psycholinguistics Under Algorithmacy", has no subtitle.
- No formulaic "not X, but Y", banned AI vocabulary, or hidden Unicode was found. These checks follow the decisions in Section 8 of the prose model.

## 5. Substack Style

**0 style findings.**

I compared REV1 with `SUBSTACK_PROSE_MODEL.md`, including Section 8, and with the adaptationism, causation, epistemic-ecology, and privacy-and-surveillance exemplars. The review opens on a shopping scene, defines the three modes with people as subjects, retains concessions, and ends by stating what the Element shows and where its account stops. There is no enumeration chain, editorial "we" outside quotations, praise or grading adjective, process narration, negation setup, long front-loaded "Because" sentence, repeated nominal definition, or rhetorical question. This style assessment is separate from the hygiene count.

Optional observation at L161: "XOR" appears only here and is not explained. The audit allowed this technical name, and the sentence still shows that the figure comes from one specified version of the model. The sentence also opens with three stacked phrases. It is accurate, and I do not count it as a finding. If Roger wants to smooth it before publication, he can, but no change is required.

## 6. Remaining Findings

None: 0 CRITICAL, 0 MAJOR, 0 MINOR.

## 7. Unverified Items Carried Forward

- Okada and Vanek (2025), the basis of C12; L73 reports it only as Vanek's claim.
- The claims that particular experiments have not been independently replicated (L47, L53, L63, L101). Absence of replication cannot be established exhaustively.
- Miller et al. (2025): the sample of 16 and the reason for combining datasets, not reopened in full text by the auditor.
- The small effect for sentential negation in Vanek et al. (2024), L109, recorded as Cohen's d = 0.29 in Stage 2.
- Details of Firestone and Scholl (2016) concerning response bias and demand at L87 and L99, beyond the abstract.
- The 17 sources listed by Stage 2 as ABSTRACT ONLY remain abstract-only except Bylund et al. (2024). Stark and Vanden Broeck (2024) remains limited to its metadata and abstract.
- The Hörberg publisher page returned HTTP 403 in Stage 5; Crossref and OpenAlex confirm the metadata and abstract.
- Europe PMC returned HTTP 503 during this recheck; Crossref, PubMed, and OpenAlex supplied the abstracts used instead.
- The discrepancy in the lab between 35.9 percent and 30.8 percent for Wave 92 remains unresolved in the lab files.

## 8. Items for Roger's Sign-Off

1. Replace `[Roger to state his own review and changes]` at L230.
2. Confirm use of 35.9 percent at L161 while the lab's `FINDINGS.md` also records 30.8 percent for M(WSC) mass in the same XOR cell.
3. Decide whether zero integration in the lab models represents an exit from the triad or competence within it (L159).
4. Confirm or leave unconfirmed the mapping of definition adjectives to the three conditions (L15).
5. Accept the recorded tension between transition models and reorganization (L185), and the difference between lab "idempotent integration" (L187) and Roger's "idempotent interpretation" (L13).
6. Accept reliance on 17 abstract-only sources and one metadata-only source (Stark and Vanden Broeck, 2024, L15), and the reporting of C12 only through Vanek (L73).
7. Accept the publication date "December 2026" (L11), given the November 2026 date on the PDF abstract page.
