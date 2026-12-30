# Stage 6b Recheck: Protests as World-Making Under Algorithmacy

Verdict: ACCEPT
Project: /workspace/protests-world-making-review/
Mode: book-review (full cover-to-cover algorithmacy review of an open-access journal article)
Manuscript rechecked: pipeline/04_MANUSCRIPT_REV1.md (SHA prefix c5076e5a, 259 lines, 7,997 words total, 7,016 words before References)
Compared against: pipeline/04_MANUSCRIPT.md (SHA prefix 41e88333)
Revision handoff: pipeline/HANDOFF_06a.md (SHA prefix d45a7062)
Prior audit: pipeline/05_AUDIT_AND_REDTEAM.md (SHA prefix e46a7dc1)
Primary source: Lidal Dror and Sukaina Hirji (2026), "Protests as World-Making Projects", *Noûs*, advance online publication, pp. 1-14 (offset 0)
Recheck date: December 30, 2026 (America/New_York)

## 1. Verdict and Finding Counts

All eight Stage 5 findings are resolved cleanly. The line-by-line diff changes only lines 5, 39, 43, 47, 79, 85, 89, 99, 109, 117, 132, 212, and 218. No claim-strength shift and no new error was introduced.

- CRITICAL: 0
- MAJOR: 0
- MINOR (citation, factual, and lab precision): 0
- MINOR (prose hygiene): 0
- MINOR (Substack style): 0

## 2. Status of the Eight Stage 5 Findings

### M1. Missing sixth author in Milli et al. (2025). RESOLVED
- Location: line 212.
- Revised text: Milli, S., Carroll, M., Wang, Y., Pandey, S., Zhao, S., & Dragan, A. D. (2025). Engagement, user satisfaction, and the amplification of divisive content on social media. *PNAS Nexus*, 4(3), pgaf062.
- Evidence: Crossref 10.1093/pnasnexus/pgaf062 lists six authors: Smitha Milli, Micah Carroll, Yike Wang, Sashrika Pandey, Sebastian Zhao, and Anca D. Dragan. The entry now lists all six, in source order, under APA 7 Section 9.8.

### m1. "mediated" count and footnote 5 wording. RESOLVED
- Location: lines 85 and 132.
- Revised text (line 85): The standalone word "mediated" appears zero times, and "unmediated" appears only once, in footnote 5 on page 2, where the authors note that L. A. Kauffman uses direct action to mean any kind of political action that is "unmediated by representatives" (Dror & Hirji, 2026, p. 2, fn. 5).
- Revised text (line 132): social media appears once, the standalone word mediated appears zero times, and unmediated appears once in the phrase "unmediated by representatives"
- Evidence: In the page-marked source, standalone "mediated" occurs 0 times and "unmediated" occurs once. Footnote 5 on page 2 reads: L. A. Kauffman uses direct action to mean any kind of political action that is unmediated by representatives (2017). The layout text confirms the same reading across the column break. The word "elected" does not occur in the article. The added quotation "unmediated by representatives" is verbatim.

### m2. XOR peak in Algorithmacy Lab (2026b). RESOLVED
- Location: line 99.
- Revised text: Under bilateral asymmetric coupling, triadic macro emergence concentrates off the diagonal: AND peaks at a macro triad mass of 0.8529 with feedback weights 0.75 and 1.00, whereas XOR peaks at 1.0000 with feedback weights 0.50 and 1.00 and again with 1.00 and 0.50 (Algorithmacy Lab, 2026b). At feedback weights 0.75 and 1.00, XOR has a macro triad mass of 0.3586 (35.9 percent) (Algorithmacy Lab, 2026b).
- Evidence: foundations/asymmetric_cooption_phase_diagram/results/summary.json at commit 5711f970 (HTTP 200) has 50 rows. AND maximum macro_triad_WSC_mass is 0.852918 at (0.75, 1.00) and at the mirror (1.00, 0.75). XOR maximum is 1.0 at (0.50, 1.00) and (1.00, 0.50). XOR at (0.75, 1.00) is 0.358628. The revision keeps the original 0.3586 figure and no longer calls it a peak. AND's mirror peak is not stated, which does not make the stated AND peak false.

### m3. Over-pinned Tufekci (2017) page locator. RESOLVED
- Location: line 89.
- Revised text: (Tufekci, 2017).
- Evidence: The only page-pin change in the manuscript is the removal of "p. 132" (pin count 88 to 87). The citation itself remains.

### m4. Unverified page range on Mundt et al. (2018). RESOLVED
- Location: line 218.
- Revised text: *Social Media + Society*, 4(4), 2056305118807911.
- Evidence: Crossref 10.1177/2056305118807911 records article number 2056305118807911, volume 4, issue 4, and no page range. Authors remain Mundt, Ross, and Burnett.

### h1. Four watched filler words. RESOLVED
- Line 5: "vital epistemic audience" is now "central epistemic audience".
- Line 39: "Notably," is removed.
- Line 47: "a key footnote" is now "a footnote".
- Line 79: "Crucially," is removed, leaving "Algorithmacy is not legibility."
- No watched filler word from the Stage 5 list remains in the body. Technical uses of "leverage" are unchanged.

### s1. Staged opener and "serve(s) as". RESOLVED
- Line 39: "Strikes serve as the nonviolent baseline" is now "The authors use strikes as the nonviolent baseline". Meaning and citation are unchanged.
- Line 43: "The burning of the Minneapolis Third Precinct on May 28, 2020 serves as the hardest test case" is now "The authors take the burning of the Minneapolis Third Precinct on May 28, 2020 as the hardest test case". Meaning and citations are unchanged.
- Line 117: "A tempting reply is that" is now "A defender of material contestation could reply that". The reply that follows is unchanged.

### s2. Dense Monmouth sentence. RESOLVED
- Location: line 109.
- Revised text splits the sentence after "fully justified" and cites the poll at the end of each sentence. The figures 57, 17, 38, 45, and 21 percent are unchanged. The two new sentences are 47 and 31 words.

## 3. Regression Checks

- APA 7 bidirectional parity: PASS, 48 in-text citation keys and 48 reference entries, with no unmatched key in either direction.
- Reference alphabetical order: PASS, 0 inversions.
- Multi-work parenthetical order (APA 7 Section 8.12): PASS. The only apparent inversion, line 33 "(Dror, 2026; Dror & Hirji, 2026, p. 4; ...)", follows APA 7 precedence of a single-author work before a multi-author work with the same first author. It is unchanged from the audited manuscript.
- End-of-sentence placement: PASS, 0 mid-sentence parenthetical citations and 0 standalone mid-sentence page pins, including Table 1.
- Quotations: PASS. No quotation from the audited manuscript was dropped. The three added quoted spans are "unmediated", "unmediated by representatives", and "unmediated by representatives", all verbatim in footnote 5 on page 2. All previously verified Dror and Hirji quotations remain verbatim at their printed pages, including the page 8 modal claim and footnote 45 on page 9.
- Page locators: PASS. Apart from the intended removal of Tufekci p. 132, every page pin is unchanged.
- Dror and Hirji (2026) reference: PASS. Line 186 still reads "Advance online publication" with DOI 10.1111/nous.70068 and no "00" volume.
- Theory fidelity: PASS. Lines 67-78 are unchanged, including the December 19, 2026 definitions, the working-reading disclaimer on line 75, the numeracy model rather than Ong, and the Möbius attribution on line 79 to Stark and Vanden Broeck (2024, p. 16), with credit to Stark and Pais and to Watkins and Stark. Line 79 changed only by dropping "Crucially,". Algorithmacy remains distinct from legibility.
- Consciousness boundary: PASS. Line 81 is unchanged and still states that neither the review nor the lab attributes consciousness, sentience, or mind to AI systems, ranking algorithms, digital platforms, or organizations.
- Lab commit pins: PASS. Lab references remain pinned to commit 5711f970. The m2 numbers were rechecked against that commit.

## 4. Prose Hygiene and Substack Style (Reported Separately)

### Hygiene
- clean_prose.py --inspect on 04_MANUSCRIPT_REV1.md: 0 flags (length 59,821).
- Em dashes: 0. En dashes: 0. Page ranges use plain hyphens.
- Bold: only the structural label Keywords on line 7.
- Title: "# Protests as World-Making Under Algorithmacy", no subtitle.
- Disclosure: "This review was drafted with AI assistance. [Roger to state his own review and changes]" remains on line 160.
- Formulaic "not X, but Y": 0. Double periods: 0.

### Style
- No "First,/Second,/Third," chain, no editorial "we" outside quotations, no praise or grading adjective, no process narration, and no rhetorical question.
- The line 17 roadmap still begins "Below, I", which SUBSTACK_PROSE_MODEL.md permits.
- Longest sentences remain the unchanged 62-word sentence on line 97, the 63-word sentence on line 121, and the 61-word sentence on line 146. None of the revised sentences reaches 60 words.
- Observation, not a finding: the line 99 paragraph is 139 words, as HANDOFF_06a notes. Its sentences are 11, 39, 46, 19, and 24 words, so the paragraph length is not a sentence-length defect.
- Restyling did not drop a concession, citation, or quotation.

## 5. Unverified Items

- The 18 ABSTRACT ONLY secondary references remain at abstract depth. No revised sentence adds a claim beyond those bounds.
- The causal share of summer 2020 discourse attributable to the Third Precinct burning remains an open question on line 156, unchanged.

## 6. Sign-Off Items for Roger

1. Replace the disclosure placeholder "[Roger to state his own review and changes]" on line 160 before publication.
2. Confirm retaining the working-reading disclaimer on line 75 about mapping each mode's three opening adjectives onto the phenomenological, cognitive, and coordinative conditions.
3. Confirm acceptance of the ABSTRACT ONLY secondary references, notably Peters et al. (2006), Feinberg et al. (2020), Shuman et al. (2021), Gillespie (2010, 2019), and Stephan and Chenoweth (2008).
4. Confirm retaining the open tension between the lab's continuous coupling slider (Algorithmacy Lab, 2026g) and the numeracy-based refactoring model (lines 97 and 156), and treating zero-integration lab regimes as triad exit (line 119).
5. Confirm whether 7,997 words total (7,016 before References) and the four open questions on line 156 fit the target Substack post.
