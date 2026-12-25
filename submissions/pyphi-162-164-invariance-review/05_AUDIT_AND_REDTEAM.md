# Stage 5 Audit and Red Team: Representation Invariance in PyPhi and IIT 4.0

Project: `pyphi-162-164-invariance-review`. Mode: `paper`. Effort: `standard`. Auditor: Manuscript Auditor. Friday, December 25, 2026 (ET).
File audited: `pipeline/04_MANUSCRIPT.md`, SHA-256 `c0fdc2f0ff7904531a3928292cac006c39941cbec3808c3c32ec529b7ba8d327`, identical before and after the audit.

## 1. Verdict

REVISE. 0 CRITICAL, 17 MAJOR, 19 MINOR.

The record is accurate in most respects. References match, quotations are verbatim, and the main numbers reproduce. The paper recommends no outcome for either issue. It needs revision for four reasons: it does not say that it cites documentation the author wrote, it leaves out evidence that favors making no change, several formal statements are stronger or different from what holds, and one sample count is wrong.

| area | findings |
|---|---|
| Neutrality and disclosure | M1 to M5 |
| Formal claims | M6, M7, M8, M10 |
| Numbers and method | M9, M11 |
| Citations, pins, and source coverage | M12 to M15 |
| Hygiene | none MAJOR |
| Style | M16, M17 |

## 2. Findings with fixes

Proposed wording corrects claims against evidence. Where a fix narrows a claim (M6, M7, M10), the reason is given.

### 2.1 Neutrality, disclosure, formal claims, numbers, and sources

#### M1 [MAJOR] The documentation cited as evidence was written in the author's own pull request

- Location: Section 3, line 33; section 5.1, line 93; section 5.5, line 129; Table 1, line 148
- Original: "The current documentation adds one exception" (line 33); "The third reading treats the declared matrix as part of the model, as the documentation now describes. It is documented, and users can hold it fixed" (line 129); "Documented, with an exception noted for Φ at φ_s = 0" (line 148)
- Problem: The exception sentence in `docs/howto/build-substrate.md` lines 57 to 60 entered through commit `d45af8cd` in PR 169, by the author of this manuscript. The PR body says so. The 5,040 bound cited at line 93 entered through `b3c288dc`, also in PR 169. The maintainer merged both through PR 171, so they are now project documentation. The reader is still not told that the evidence for one reading came from the person who opened the issue. This is a neutrality and disclosure gap.
- Fix: Line 33, replace "The current documentation adds one exception:" with "The current documentation adds one exception, a passage added by pull request 169, which I authored, and merged on December 24, 2026:". Line 93, after the 5,040 sentence add "That bound was also documented through pull request 169." Line 129, replace "It is documented, and users can hold it fixed" with "It is documented, in a passage added by pull request 169, and users can hold it fixed". Add the same fact to Disclosures. (Merge time was 11:43 PM ET on December 24.)

#### M2 [MAJOR] The author is called "the reporter" and is identified only at the end

- Location: Section 2, line 21; also lines 41, 45, 65, 85, 91, 95
- Original: "The primary record is the exchange on the PyPhi repository between the reporter, who opened the three issues and wrote pull request 169, and the repository owner, Will Mayner"
- Problem: The Disclosures (line 166) name Roger Hunt as author of issues 162, 163, 164, and PR 169, which is correct. In the body the reporter reads as a third party whose claims an independent reviewer is weighing. A reader needs this fact where the evidence is introduced.
- Fix: Line 21, add after the first sentence: "I am the reporter: I opened the three issues and wrote pull request 169, and I describe my own statements in the third person below so that both participants are treated alike." The later uses of "the reporter" can then stand.

#### M3 [MAJOR] The cited page contains a statement on φ_s = 0 that the review omits

- Location: Section 5.4, line 121; section 5.5, line 129
- Original: "In the primary sources read, Φ for a reducible candidate has no stated interpretation as a quantity of consciousness."
- Problem: Page 37 of Albantakis et al. (2023), the page cited in the same paragraph, says that a purely feed forward system necessarily has φ_s = 0 and that it therefore cannot support a cause-effect structure and cannot be conscious. That is the closest IIT 4.0 statement to the question in this section. It favors the fourth reading (no resolution needed), and its absence weakens that reading. Bound: the passage is about feed forward systems, while example 2 has a loop between A and B.
- Fix: After the first sentence of line 121 add: "The same page says that a purely feed forward system necessarily has φ_s = 0 and therefore cannot support a cause-effect structure (Albantakis et al., 2023, p. 37). Example 2 is not purely feed forward, since A and B affect each other, so the passage bears on it only through the shared value φ_s = 0." In line 129, add to the support for the fourth reading: "The IIT 4.0 paper also denies a cause-effect structure to purely feed forward systems on the ground that φ_s = 0 (Albantakis et al., 2023, p. 37)."

#### M4 [MAJOR] Table 1 leaves out both readings under which no change is needed

- Location: Section 4.6, line 79; section 5.5, line 125; section 6, lines 135 to 148
- Original: "Four readings of issue 162 appear in the sources and the survey, and Table 1 compares three of them." and "Four readings of example 2 appear in the survey, and Table 1 compares three of them."
- Problem: The omitted reading in each issue is the one that treats it as needing no resolution (an artifact of idealized models; no resolution needed). No reason is given. Because the author opened both issues, the omission looks like a thumb on the scale.
- Fix: Say "Table 1 compares them" in both places and add two rows. Row 1: 162 | Artifact of idealized models | S1 expects such ties to be unlikely in realistic systems (Albantakis et al., 2023, S1 Text, p. 2) | The null result persists at every positive noise level tested | Leaves the dependence on naming in place. Row 2: 164 | No resolution needed | The IIT 4.0 paper assigns a cause-effect structure to a complex (Albantakis et al., 2023, p. 29) | φ_s was unchanged in all cases seen, and the documentation keeps the structure available for comparison | Leaves the dependence on the declaration in place.

#### M5 [MAJOR] The case for the present rule omits evidence the paper itself reports

- Location: Section 4.6, line 79, against section 4.3, line 57
- Original: "It is documented and implemented, it limits the exception to matches that keep recorded states, and S1 requires actual identity"
- Problem: Section 4.3 reports theoretical support for treating states as content: IIT asks that every property of an experience be accounted for by the structure, and the structure records specified states. Section 4.6 gives the second reading all of its passages from 4.3 and gives the first reading none of its own.
- Fix: Add after that sentence: "It also fits the requirement that every property of an experience be accounted for by a property of the structure, since the structure records specified states (Albantakis et al., 2023, pp. 5-6, 30)." The pages were checked and support this.

#### M6 [MAJOR] The changed value is not confined to the diagnostic

- Location: Section 4.4, line 63; section 4.5, line 75
- Original: "This explanation was inferred from the documentation and the pattern of noise levels, and the selected cut was not traced. The difference bears on the diagnostic only."
- Problem: I traced the cut (section 5.3 below). The proposed cause is confirmed. The second sentence is too strong. On `ce6ca31e`, under `iit4_2023` with noise 0.05, each tied reading of the renamed system is assigned φ_s = 0.461721 before the identity test, against 0.923441 in the original. When the identity test was forced to accept the structures, the renamed system returned φ_s = 0.461721. So under the permissive rule of section 4.5 the example would qualify, but with a different φ_s at this noise level. At 1/16 both namings return 0.902878.
- Fix: Save the trace script in `runs/`, then replace the two sentences with: "A trace on `ce6ca31e` under `iit4_2023` with noise 0.05 confirmed this cause. The search selects the cut of both connections in the original naming and the cut of one connection in the renamed system, and the two normalized losses agree to within floating point error. The φ_s assigned to each tied reading before the identity test therefore also changes with the naming on this commit." Keep "One proposed explanation is" only as "The cause is". In line 75, after "Under the permissive choice, the renamed example would qualify" add: ", although on `ce6ca31e` its φ_s under `iit4_2023` with noise 0.05 would be 0.461721, while at noise 1/16 both namings give 0.902878". Note for `iit4_2026`: the half applies to the raw loss. The reported values at noise 0.2 are 0.429429 and 0.319093.

#### M7 [MAJOR] The group condition is stated as exact without the hypotheses that make it exact

- Location: Section 4.5, lines 69 and 71
- Original: "A test that asks whether some allowed map relates the two structures therefore gives the same verdict under every change of description exactly when conjugating H by every element of G returns H."
- Problem: Stage 3 stated this "for every pair of structures". The manuscript dropped that quantifier. Even with it, the "only if" half fails when every structure has symmetries of its own. Example: the rotations of a square (C4 inside S4) are not a normal subgroup, yet every conjugate also relates any vertex to any other, so the verdict never changes. The half that says a normal set is sufficient holds as written. The application to the present rule survives, because the example has exactly one relating map.
- Fix: Replace with: "A test that asks whether some allowed map relates the two structures therefore gives the same verdict for every pair of structures under every change of description whenever conjugating H by every element of G returns H. The converse also holds if at least one structure in the class has no symmetry of its own, meaning that only the identity map in G leaves it unchanged." Proof of the converse: take such an S and any h in H, and set T = hS. The verdict for S and T is yes, so some h' in H takes gS to gT. Then g inverse h' g and h agree on S, so they are equal, and ghg inverse is in H. In line 71 change "three assumptions" to "four assumptions" and add this one.

#### M8 [MAJOR] The same or different rule is misdescribed

- Location: Section 4.5, line 73
- Original: "A naming independent rule need not form a subgroup at all, since the test could instead record each specified state as the same as, or different from, the unit's current state. For binary units this removes the state names, while for units with three or more states the other states remain distinct from each other."
- Problem: For binary units and a fixed current state, this rule allows exactly the maps that carry the current state to itself. Those maps do form a subgroup (enumerated for two units: for state (1, 1) the plain swap, for state (0, 1) the swap with both flips). What the rule breaks is the second assumption in line 71, because the allowed set changes with the naming. The last clause is reversed: a record of only same or different merges all non-current states. Stage 2 said it leaves them unordered, and the manuscript changed that.
- Fix: Replace with: "A naming independent rule need not use one fixed set of maps. The test could instead record each specified state as the same as, or different from, the unit's current state. For binary units this removes the state names and amounts to allowing only the maps that carry the current state to itself, a set that changes with the naming and so falls outside the second assumption. For units with three or more states, such a record would no longer separate the non-current states from one another."

#### M9 [MAJOR] Wrong denominator and wrong label in the four unit sample

- Location: Section 5.3, line 115
- Original: "In the four unit sample, Φ differed in 58 of 116 cases flagged as having a deterministic constant unit, a count that includes 13 noisy cases in which Φ stayed the same. No system without a constant unit showed a difference"
- Problem: `runs/cm_strong4.py` flags any unit with no effective input as constant. It does not test whether the unit is deterministic. I reran it with that test added. All 13 noisy cases have a constant unit whose probability is strictly between 0 and 1, and all 103 deterministic cases have a deterministic constant unit. The correct count is 58 of 103. The 13 cases are ones where the argument predicts no tie, and none occurred. The three unit figure, 404 of 1,573, is correct. HANDOFF_04 item 4 noticed the 13 cases but kept the label. The conclusion is unchanged, so I rate this MAJOR.
- Fix: Replace with: "In the four unit sample, Φ differed in 58 of 103 cases with a deterministic constant unit. Thirteen noisy cases had a constant unit that took each state with probability below 1, and Φ was the same in all of them. No system without a deterministic constant unit showed a difference, and no φ_s changed in either sample." The three unit sample adds 1,500 such cases per preset (`constprob`), also with no difference.

#### M10 [MAJOR] The constant unit argument is announced as an explanation of a universal fact

- Location: Section 5.3, heading at line 111, and line 113
- Original: "### 5.3 Why the Effect Appears Only at φ_s = 0" and "explains why the documented exception is confined to φ_s = 0"
- Problem: Lines 117 and 156 say the argument is not a general proof and covers only ties made by adding unlinked units. The heading and opening assert more than that.
- Fix: Heading: "5.3 An Argument About φ_s = 0". Opening: "A second argument, also derived during the survey, offers a reason why ties created by adding unlinked units would arise only at φ_s = 0." This brings the wording down to the limits the paper already states.

#### M11 [MAJOR] The method section omits most of the paper's own computation

- Location: Section 2, line 23; affects lines 45, 61, 63, 69, 109, 115
- Original: "The issue scripts were rerun unchanged on the three commits, with Python 3.13 and NumPy 2.5.5."
- Problem: The paper also reports a four naming, nine level noise sweep, a map search, a bisection, and two seeded random samples. All used new scripts, and most ran on `ce6ca31e` alone. The samples also dropped draws: `StateUnreachableForwardsError` removed 2,484 of 7,500 three unit draws and 228 of 800 four unit draws per preset, and 74 three unit draws per preset had a full matrix. The counts in line 115 are what remained. "Checked once afterward" (line 69) does not say by whom.
- Fix: Add to line 23: "New scripts added a sweep of nine noise levels under four namings, a search for maps between the tied structures, a bisection, and two seeded samples of random systems. For each preset, 2,484 of 7,500 three unit draws and 228 of 800 four unit draws were excluded because the chosen state could not be reached, and 74 three unit draws were excluded because every connection was in use." State in line 69 or in Disclosures that the derivations, scripts, and checks were produced with AI assistance, if Roger confirms that wording.

#### M12 [MAJOR] Wrong page pin for Moon

- Location: Section 4.6, line 83
- Original: "Moon argued, in an IIT 3.0 setting, that none of several tied maxima can be the genuine one (Moon, 2019, p. 10)."
- Problem: The statement is on p. 9 of 12 in the published PDF ("none of them can be the genuine MICE"). Page 10 continues with the next candidate.
- Fix: Change the pin to p. 9.

#### M13 [MAJOR] Pull request 171 has no reference, and a statement by Mayner is credited to the reporter

- Location: Section 1, line 13; section 2, line 21; section 5.1, line 93
- Original: "pull request 171 incorporated it (rogerSuperBuilderAlpha, 2026a, 2026c)"
- Problem: PR 171 is part of the primary record and is discussed in three sections with no entry. The statement that 171 incorporated 169 comes from Mayner, in PR 171 and in his comment 8056213955 on issue 163. Neither is cited. Parity is 22 to 22 only because this source is missing.
- Fix: Add: "Mayner, W. [wmayner]. (2026c). *Stabilize diagnostic Φ across unit orders and architectures and speed up exact comparisons* (Pull Request No. 171) [Pull request]. GitHub. https://github.com/wmayner/pyphi/pull/171" (title, author, and URL checked). Cite it at lines 13, 21, and 93, for example "pull request 171 incorporated it (Mayner, 2026c)".

#### M14 [MAJOR] The two presets are never explained, and the source of the 2026 preset is not cited

- Location: Section 4.1, line 41, first use; also lines 43, 45, 61, 115
- Original: "0.923441 under `iit4_2023` with noise 0.05, and 0.148001 under `iit4_2026` with noise 0.05"
- Problem: Readers cannot tell why one system has two φ_s values. Stage 2 lists the source (S07), and it was dropped.
- Fix: Add to section 3: "PyPhi offers two presets for IIT 4.0. The `iit4_2023` preset follows the 2023 paper, and the `iit4_2026` preset adds a requirement under which intrinsic information can limit φ_s after the partition is chosen (Mayner, Marshall, & Tononi, 2026)." Add: "Mayner, W. G. P., Marshall, W., & Tononi, G. (2026). Intrinsic cause-effect power: The tradeoff between differentiation and specification. *Entropy*, *28*(4), Article 410. https://doi.org/10.3390/e28040410" (checked on Crossref). APA then needs the software entry cited in text as (Mayner, Marshall, Albantakis, et al., 2026).

#### M15 [MAJOR] A primary statement that units have exactly two states is omitted

- Location: Section 4.5, line 73; section 6, line 152; section 7, line 158
- Original: "so any rule for state relabeling would also need to cover units with more than two states (Gomez et al., 2021)"
- Problem: Marshall et al. (2026) say that micro units must have exactly two states and that macro units must have a repertoire of exactly two. The sentence just before the passage quoted at line 55 says so, and Stage 2 section 3.3 recorded it. PyPhi supports multi valued units, but the need to cover them comes from the software and earlier work, not from this account of units.
- Fix: Add at line 152: "The IIT group's paper on intrinsic units holds that micro units and macro units have exactly two states, so this need arises for PyPhi, which supports multi valued units, rather than for that account of units (Marshall et al., 2026)." Add to the third question in line 158: "if such units are admitted at all".

### 2.2 MINOR, content and references

- m1, line 13, "closed after pull requests 169 and 171 were merged". GitHub times are 171 merged 04:43:18Z, issue 163 closed 04:43:19Z, 169 marked merged 04:43:20Z. Change to "closed when pull request 171, which included pull request 169, was merged".
- m2, line 51, Hanson and Walker (2019, p. 1). Page 1 supports invariance under isomorphisms. The state transition diagram wording is on p. 12 of the published PDF. Use "pp. 1, 12".
- m3, line 156, "Page pins for several critical sources refer to arXiv versions". I checked both cases against the published PDFs. Rubenstein et al. p. 4 matches the UAI PDF, and Hanson and Walker p. 1 matches the Entropy PDF. Krohn and Ostwald has no pin in the manuscript, and Portillo and Soler-Toscano is a preprint. Delete the clause and keep the one on Marshall et al. (2026).
- m4, line 55, the Marshall et al. (2026) quotation has no locator. Add the section name: "Cause-effect power at the micro grain" section.
- m5, line 178, the Barrett and Mediano entry gives journal details with an arXiv DOI. No journal DOI was found. Add "Preprint: " before the link, or cite the arXiv version.
- m6, lines 190 to 210, suffixes follow date order for Mayner (162, then 164) and title order for rogerSuperBuilderAlpha. APA orders by full date when dates are given. Pick one rule and add month and day.
- m7, line 196, "Version 2.0.0". `CITATION.cff` says 2.0.0, but the newest tag is v2.0.0rc4 and the runs print 2.0.0rc5.dev332+gce6ca31e. Use "Version 2.0.0rc5.dev332, commit ce6ca31e".
- m8, line 101, "the S1 supplement selects the purview that maximizes the structure's Φ". S1 says such ties "may be resolved" this way. Change to "the S1 supplement says that the tie may be resolved by selecting". S1 also says this typically favors larger purviews, which bears on the wider rule in 5.5.
- m9, line 109, "When p is below 1, the extended purview loses". Add "for a fixed specified state and a positive loss". The source module states the fixed state condition separately, and ties are judged within a numerical tolerance.
- m10, line 43, last sentence, a paraphrase of Mayner with no citation. Add (Mayner, 2026a).
- m11, line 107, both source comments in their current wording entered in one commit, `afa23b10` (December 24, 2026). The link of the first to IIT 3.0 partitions is an inference. Add "in my reading". Also note that `docs/conventions.md` lines 197 to 199 still say omitting the matrix is always correct, with no exception.
- m12, lines 101, 129, 148, TPM and CM are used without expansion. Define "transition probability matrix (TPM)" and "connectivity matrix (CM)" in section 3. Expand SIA once.
- m13, line 83, Moon's tied maxima belong to mechanisms (maximally irreducible cause-effect repertoires), and he then selects the next best unique one. The issue concerns system states. Add "for mechanisms".
- m14, line 45, `docs/howto/tie-breaking.md` line 203 says every deterministic system has φ_s = 0, while the deterministic `iit4_2023` case here has φ_s = 1.0. Stage 2 noted this and the manuscript dropped it. Add one clause at line 45.
- m15, line 212, the Rubenstein et al. entry lacks a publisher. Add "AUAI Press" if the writer confirms it, and link the proceedings PDF.

## 3. Citation audit

Extraction by script: 22 distinct works cited, 22 reference entries, none missing in either direction, no author or year mismatch, 78 parenthetical groups. Of these, 73 end a sentence and 5 end a table cell. There are no narrative citations. PR 171 is discussed without an entry (M13).

All 15 DOIs resolve: 12 on Crossref and 3 arXiv DOIs through doi.org. Titles, authors, volumes, and article numbers match. The five distinct GitHub URLs return 200.

| reference | status | support | access |
|---|---|---|---|
| Albantakis et al. (2023) | VERIFIED AS CITED | SUPPORTS at pp. 4, 5-6, 23, 24, 29, 30, 36-37, 40, S1 pp. 2-3, S2 p. 5; see M3 and m8 | published PDF text, cited pages |
| Albantakis et al. (2019) | VERIFIED AS CITED | SUPPORTS, p. 17 | PDF text |
| Barbosa et al. (2021) | VERIFIED AS CITED | SUPPORTS, p. 6 | PDF text |
| Barbosa et al. (2020) | VERIFIED AS CITED | SUPPORTS, p. 3 | PDF text |
| Barrett & Mediano (2019) | REAL WORK, DOI OF ANOTHER VERSION (m5) | SUPPORTS | arXiv text; journal contents page confirms start page 11 and next article at 21 |
| Gomez et al. (2021) | VERIFIED AS CITED | SUPPORTS (closing discussion of binarization); see M15 | PDF text |
| Hanson & Walker (2019) | VERIFIED AS CITED | SUPPORTS; see m2 | arXiv and published PDF |
| Hanson & Walker (2023) | VERIFIED AS CITED | SUPPORTS | published text, no pages |
| Krohn & Ostwald (2017) | VERIFIED AS CITED | SUPPORTS as an earlier work on ties, confirmed through S1 and Hanson & Walker (2023) | own text not read in full; Crossref metadata |
| Marshall et al. (2026) | VERIFIED AS CITED | SUPPORTS; see M15, m4 | published text, no pages |
| Mayner (2026a), issue 162 comment | VERIFIED AS CITED | SUPPORTS | live GitHub API |
| Mayner (2026b), issue 164 comment | VERIFIED AS CITED | SUPPORTS | live GitHub API |
| Mayner et al. (2018) | VERIFIED AS CITED | SUPPORTS, pp. 4, 5, 18 | PDF text |
| Mayner et al. (2026), PyPhi | REAL WORK, VERSION STRING DIFFERS (m7) | SUPPORTS at every file and line cited | source at ce6ca31e |
| Moon (2019) | VERIFIED AS CITED | SUPPORTS, wrong page (M12) | published PDF |
| Oizumi et al. (2014) | VERIFIED AS CITED | SUPPORTS, p. 19 | PDF text |
| Portillo & Soler-Toscano (2026) | VERIFIED AS CITED | SUPPORTS, p. 8 | preprint PDF |
| rogerSuperBuilderAlpha (2026a), issue 163 | VERIFIED AS CITED | WEAK for statements about PR 171 (M13) | live GitHub API |
| rogerSuperBuilderAlpha (2026b), issue 164 | VERIFIED AS CITED | SUPPORTS | live GitHub API |
| rogerSuperBuilderAlpha (2026c), PR 169 | VERIFIED AS CITED | SUPPORTS for PR 169; WEAK for PR 171 (M13) | live GitHub API |
| rogerSuperBuilderAlpha (2026d), issue 162 | VERIFIED AS CITED | SUPPORTS | live GitHub API |
| Rubenstein et al. (2017) | VERIFIED AS CITED | SUPPORTS, p. 4 (Lemma 4) | arXiv and UAI PDF |

arXiv and published pins flagged in HANDOFF_04: see m2 and m3. Both pins hold in the published PDFs. Marshall et al. (2026) has no page numbers in the text read (m4).

Uncited factual claims: line 43, last sentence (m10); preset definitions (M14).

## 4. Quotations, numbers, equations, and commits

| item | status | access |
|---|---|---|
| All quoted spans in the body | VERIFIED word for word, allowing for math markup, line breaks, and typographic dashes in the sources | source text, live GitHub, source at `ce6ca31e` |
| File and line locators for PyPhi | VERIFIED | `ce6ca31e` |
| Page pins | VERIFIED, except Moon (WRONG, M12) and Hanson & Walker 2019 (incomplete, m2) | PDFs |
| Eq. 38, Eq. 45 | VERIFIED, pp. 23 and 24 | PDF |
| Issue 162 values 1.0, 0.923441, 0.148001, 0.186219, 0.461721 | VERIFIED | saved runs, issue, and my rerun of the nonzero noise cases |
| Agreement at 1/32, 1/16, 1/8, 1/4 | VERIFIED for both presets; 1/16 also by rerun | saved sweep, rerun |
| Issue 164 example 2, 2.330075 and 2.830075, labels "Null" and "Syst", `NO_STRONG_CONNECTIVITY` | VERIFIED | saved runs, issue |
| Mechanism A over {B, C} gives φ = 1.0 under every matrix | VERIFIED | `runs/ce6ca31e/ex2_reasons.txt` |
| Issue 164 example 1 and third example | VERIFIED | issue, Mayner's comment, saved runs |
| One map between renamed tied structures | VERIFIED | `runs/ce6ca31e/group_check.txt` |
| 404 of 1,573 | VERIFIED by adding the saved table (125 + 191 + 88 over 538 + 736 + 299); sample not rerun | saved runs |
| 58 of 116 | WRONG, should be 58 of 103 (M9) | rerun |
| Commits `07793e66`, `edbc1750`, `36aa2b27`, `ce6ca31e` | VERIFIED; `ce6ca31e` is still the head of `main` | git, GitHub |
| Bisection result | NOT CHECKED by a new bisection; consistent with the commit's subject and decision note | git |

## 5. Formal claims

### 5.1 Group argument, section 4.5

Verdict: sound in one direction, incomplete in the other (M7), with one limit misdescribed (M8). The conjugation step is correct. The present rule is not normal for two or more units: a swap conjugated by one flip becomes a swap with both flips. "At least three subgroups" is safe: for two units I counted six normal subgroups. All three named in the text are among them. The text says relations were not checked, and I did not check them either.

### 5.2 Constant unit argument, section 5.3

Verdict: sound for its stated scope, overstated in its framing (M10). An unconstrained probability of 1 under positive weights does force the unit to take that state from every previous state. A system of two or more units with such a unit can be cut into that unit at no loss, so φ_s = 0. This step does not depend on PyPhi's strong connectivity shortcut. Unstated conditions: the specified state is fixed, the loss is positive, and comparisons are exact (m9). The sample evidence is stronger once M9 is fixed, because units with constant but uncertain output are the control cases.

### 5.3 `pre_specificity_phi`, section 4.4

Verdict: the inferred cause is confirmed and the stated consequence is too narrow (M6). I wrapped `_resolve_pair_sias` in `pyphi/formalism/iit4/__init__.py` and printed each tied reading before the identity test. Both tied readings gave the same values in every case.

| commit, preset, noise | naming | selected cut | φ_s of each reading | normalized |
|---|---|---|---|---|
| `ce6ca31e`, 2023, 0.05 | original | both connections | 0.923441 | 0.461721 |
| `ce6ca31e`, 2023, 0.05 | A renamed | B to A only | 0.461721 | 0.461721 |
| `ce6ca31e`, 2023, 1/16 | both namings | both connections | 0.902878 | 0.451439 |
| `ce6ca31e`, 2026, 0.05 | original | both connections | 0.148001 | 0.074001 |
| `ce6ca31e`, 2026, 0.05 | A renamed | B to A only | 0.148001 | 0.148001 |
| `ce6ca31e`, 2026, 0.2 | original | both connections | 0.429429 | 0.214715 |
| `ce6ca31e`, 2026, 0.2 | A renamed | A to B only | 0.319093 | 0.319093 |
| `07793e66`, 2023, 0.05 | both namings | both connections | 0.923441 | 0.461721 |

The renamed input holds 0.050000000000000044 where the original holds 0.05. The partition margin is about 1.5e-17 at noise 0.05. Under the 2026 preset at 0.05 the cut also changes, but the reported value does not, because the intrinsic information requirement limits both.

Second test: with `pyphi.automorphism.are_structures_isomorphic` replaced by a function that always returns True, the renamed system returned 0.461721 (2023, 0.05), 0.902878 (2023, 1/16), 0.148001 (2026, 0.05), and 0.319093 (2026, 0.2).

## 6. Neutrality, scope, and coverage

- Advocacy: none found. The manuscript does not ask for a change in either issue, and it states that each invariance criterion leaves more than one option open.
- Balance: M3, M4, and M5 all leave out support for keeping things as they are. The direction is consistent, so fix them together.
- Disclosure: the Disclosures name Roger Hunt as author of issues 162, 163, 164, and PR 169, and disclose AI drafting. The bracketed statement is intentional and must be filled by Roger. M1 and M2 remain.
- Stage 3 scope: respected. There is no mention of algorithmacy, oracy, literacy, or legibility. Lab grounding and theory fidelity checks do not apply, because Stage 3 placed that material outside the manuscript. No lab path is used as evidence.
- Consciousness claims: none made in the author's voice.
- Brief coverage: issues 162, 163, 164 and PRs 169 and 171 are all covered, but 171 is not cited (M13). The three literature topics are covered.
- Upstream fidelity: dropped items are S07 (M14), the two state requirement (M15), the "for every pair" condition (M7), and the note on deterministic systems (m14). Changed items are the three state clause (M8) and the count label (M9).

## 7. Adversarial read, ranked by damage

1. "This is the reporter reviewing his own issues, citing his own documentation, without saying so in the text." It damages trust in every balance judgment. Answer: M1, M2.
2. "IIT 4.0 already says that φ_s = 0 systems support no cause-effect structure, so issue 164 concerns a number without meaning in the theory. You cite that page and skip the sentence." Answer: M3 and the added table row in M4.
3. "Renaming also changes φ_s before the identity test on current code. Your clean separation between identity and partition measure fails at decimal noise." Answer: M6. State that exact binary inputs remove this difference and leave the null result.
4. "Your normality theorem is false as stated, and your counterexample to subgroups is a subgroup." Answer: M7, M8.
5. "Counts and exclusions cannot be trusted." Answer: M9, M11, and public scripts with seeds.
6. "In IIT 4.0 units are binary, so the case of three or more states is not a constraint on the theory." Answer: M15.
7. "Calling Mayner's exact comparison rule and the preset by name only hides the formal difference between the 2023 and 2026 measures." Answer: M14.
8. "A gap claim from a non-systematic search is weak, and recent critiques of IIT 4.0 are missing." The limit is stated at lines 15 and 156. Stage 2 located Stewart (2026), on how IIT 4.0 resolves ties, but read only the abstract. Answer: read it and cite it, or name it as located and not read.
9. "Two toy systems show existence, not importance." The paper says this at line 156. No further change is needed.

## 8. Hygiene findings

- `clean_prose.py --inspect`: 0 flagged characters.
- Em dashes, en dashes, spaced hyphens, and double hyphens in prose: 0. Page ranges use plain hyphens.
- Body bold: 0. Keywords label only.
- "Not X, but Y": 0. "Rather than": 2, both natural.
- Watched AI vocabulary searched (indeed, crucial, robust, landscape, underscore, highlight): 0.
- Title: no subtitle.
- Length: 5,329 words of body prose, abstract 232 words (HANDOFF_04 count). No cap is set in the brief.
- Anonymization: not required, since no venue is named. The byline and Disclosures would need removal for blind review.
- No CRITICAL or MAJOR hygiene finding.

## 9. Style match findings

Compared with `SUBSTACK_PROSE_MODEL.md` and the closest exemplar, `a-workflow-for-conceptual-scholarship.md`. The clean counts in section 8 are not a style pass.

What matches: a dated, concrete opening; first person for the author's own moves; mean sentence length of 20.3 words, at the low end of the model's range; no editorial "we"; no praise adjectives; no rhetorical questions; and an ending on the boundary of the evidence. A comparison with `runs/stage4/04_draft1.md` shows that no concession, quotation, or source was lost in the final edits.

#### M16 [MAJOR] Numbered readings and questions as a chain

- Location: Section 4.6, lines 79 to 85; section 5.5, lines 125 to 131; section 7, line 158; also section 1, line 17
- Original: "The first keeps the present rule"; "The second reading counts"; "The third reading counts"; "The fourth reading treats"; "The second reading holds"; "The third reading treats"; "The fourth reading holds"; "The first asks what ... A second asks ... A third asks ... A fourth asks ... A fifth asks ... A sixth asks"
- Problem: The literal search for "First," "Second," "Third," returns 0. The same device appears as ordinals in four places. The prose model asks for a count once, and then for each item to open with its own subject.
- Fix: Section 4.6: "One option keeps the present rule, under which only unit permutations count."; "A wider rule counts local state alphabet symmetries as well."; "A stricter rule counts no renaming at all."; "The case can also be treated as an artifact of idealized models, since S1 expects such ties to be unlikely in realistic systems". Section 5.5: "One option holds that every purview within the system is eligible, whatever matrix is passed."; "A narrower rule holds that a purview unit needs an effective connection from the mechanism."; "The declared matrix can also be treated as part of the model, as the documentation now describes."; "Finally, the difference may need no resolution, since". Line 131: "The wider and narrower rules would both make Φ independent of unused declarations, in opposite directions: 2.830075 under the wider rule and 2.330075 under the narrower one for example 2." Line 158: begin each question with its subject, for example "It is unclear what ... requires", "Whether an allowed map must fix the current state ... is also open".

#### M17 [MAJOR] Repeated disclaimers that deny claims nobody made

- Location: Lines 23, 63, 75, 117, 135 (26 uses of "does not" and 4 of "do not" in the body)
- Original: "They do not decide which reading of either issue is intended." (23); "It does not bear on which result in issue 162 is intended, and it does not question the values reported for `07793e66`." (63); "It does not show which rule IIT 4.0 intends." (75); "The argument says nothing about which eligibility rule is intended." (117); "It does not rank them." (135)
- Problem: Neutrality is stated in the Abstract, at line 17, and at line 162. Repeating it after each result reads as defensive. The clause that the change "does not question the values reported" defends the author's own report against a charge nobody made.
- Fix: Keep the statements at lines 7, 17, and 162. Delete the five sentences quoted here. No concession is lost, because lines 131 and 150 state the same limits in positive form. The dated values in line 61 already show that the reported numbers hold for `07793e66`.

### MINOR, style

- m16, line 17, "Two questions organize the review. The first asks ... The second asks" announces the plan before the "Below, I" roadmap repeats it. Cut to the two questions and one roadmap sentence.
- m17, sections 4.6 and 5.5, "Against it," opens the counterpoint 8 times. Vary the join in about half, for example "Yet" or "The difficulty is".
- m18, throughout, "reading" means both a specified cause and effect state pair (lines 27, 65) and an interpretation of an issue. Use "option" or "account" for the second.
- m19, lines 7, 15, 17, 41, 43, 73, 81, 91, 95, 115, 117, 152, compound modifiers lost their hyphens ("connectivity based", "multi valued", "naming independent", "two unit"). House rules ban dashes, not hyphens in compounds. Use "connectivity-based", "multi-valued", and so on.

## 10. Unverified items

1. The census of 16,384 systems, the separate NumPy implementation, and the lab studies named in the issues. Not public, and not used as evidence.
2. The bisection to `36aa2b27`, not repeated.
3. The three unit sample, recomputed from the saved table but not rerun.
4. Relations under the maps in section 4.5.
5. The constant unit argument for multi-valued units, macro units, and all finite systems.
6. The fallback beyond 5,040 relabelings, read in the documentation and not run.
7. Full text of Krohn and Ostwald (2017). Metadata and secondary descriptions were checked.
8. A journal DOI for Barrett and Mediano (2019). None found. OpenAlex returned a rate limit error.
9. The end page (20) for Barrett and Mediano (2019), inferred from the next article starting at p. 21.
10. The publisher name for the UAI 2017 proceedings (m15).
11. Stewart (2026), full text not read.
12. The meaning IIT's authors intended for "actually identical from the intrinsic perspective".

## 11. Needed from Roger

1. Text for the bracketed statement of his own review and changes (line 166).
2. Agreement to the first person disclosure in M1 and M2.
3. How to describe AI assistance in the scripts and derivations, and in PR 169, whose body says it was generated with Claude Code.
