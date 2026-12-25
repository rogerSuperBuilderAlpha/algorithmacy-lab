# Stage 4 Outline: pyphi-162-164-invariance-review

Mode: paper. Effort: standard. Stage: 4, Research Writer. Written Friday, December 25, 2026 (ET).

Contract: ARCHITECTURE.md section 4.5. The outline lists each planned section, its job, and the upstream claim ids, source ids, and pins it uses. Claim ids C1 to C30 are Stage 1 claims with Stage 2 statuses. S numbers are Stage 2 external sources. GitHub items are pinned by issue or pull request number and comment id.

## Planning decisions

1. Title without a subtitle: "Representation Invariance in PyPhi and IIT 4.0" (00_BRIEF.md, constraints).
2. Scope: a neutral IIT 4.0 and PyPhi methodology and philosophy of science review. Stage 3 section 1.2 proposes that the manuscript not mention algorithmacy, and the dispatch confirms this. The manuscript does not mention algorithmacy, oracy, literacy, or lab paths.
3. Neutrality: no outcome is recommended for issue 162 or issue 164. Each reading is stated with what favors it and what counts against it (02 section 3.6 and 4.7; 03 sections 3.1, 3.2, and 5). Neither behavior is called a bug (02 section 13, item 3).
4. Evidence: only Stage 2 sources with verified content. Dropped: S25 (metadata only), S27 (abstract only). Not used as evidence: the 16,384 system census (C6, not checked), the separate NumPy implementation, and the four absent lab studies. Author reported test counts in PRs 169 and 171 are not repeated as findings.
5. Citation placement: APA 7 parenthetical citations at the end of the sentence (00_BRIEF.md). GitHub items each get their own reference entry, as Stage 2 section 11 asks for S30. PyPhi documentation and source comments are cited through the PyPhi software entry (S29), with file and line pins.
6. Disclosures: Roger Hunt (rogerSuperBuilderAlpha) opened issues 162, 163, and 164 and authored PR 169 (02 section 13, item 5; 03 section 7, item 1). A plain AI drafting disclosure carries the placeholder [Roger to state his own review and changes].
7. Formal notes: the group argument and the constant unit argument appear as clarifications, with the limits Stage 3 verified (03 sections 3.3 and 3.4).

## Planned sections

### Abstract (about 200 words)
Job: state the two open questions, the reproduced behaviors on ce6ca31e, what S1 and Eq. 45 leave open, and that the review settles neither issue.
Ids: C1, C8, C12, C14, C17, C18. S01 p. 24; S02 p. 3.

### 1. Introduction
Job: open with the exchange on the PyPhi repository, state the shared question of which changes of description leave a result unchanged, state the gap Stage 2 found (02 section 8), state the two questions, and give a roadmap beginning "Below, I".
Ids: C1, C12, C20, C23. 02 section 8 contribution gap. 01 section 3.2.

### 2. Materials and Method
Job: name the GitHub items, commits (07793e66, edbc1750, ce6ca31e), and literature surveyed; describe Stage 2's reruns and their limits; list what remains unverified.
Ids: C8, C22. 02 section 2.1. 02 section 12.

### 3. Background: Ties, Identity, and Connectivity in IIT 4.0 and PyPhi
Job: explain the postulate ladder, the S1 phrase and its undefined scope, PyPhi's unit relabeling reading, the connectivity matrix conventions, and what Φ at φ_s = 0 is used for.
Ids: C3, C9, C11, C15. S01 pp. 24, 29, 40; S02 pp. 2 to 3; S04 pp. 4 to 5; S05 p. 6. PyPhi tie-breaking.md L192 to L206; intrinsic-information.md L174 to L176; build-substrate.md L55 to L61.

### 4. Issue 162: Renaming One Unit's States
#### 4.1 The reported behavior
Job: describe the two unit XOR example, the reported and reproduced values, Mayner's noise 1/16 check, and the tied cause states.
Ids: C1, C2, C8. Issue 162 body; comment 8054707035. 02 section 2.1.
#### 4.2 Three kinds of renaming
Job: separate unit permutation, local state relabeling, and global recoding, and explain why S16 does not bear directly on local relabeling.
Ids: C4, C9. 02 section 3.2. S06; S10 p. 17; S16 p. 1; S21 p. 8; S22 p. 4; S01 pp. 36 to 37.
#### 4.3 What the sources say about state names
Job: set S06 and S10 beside the requirement that the structure records specified states, without settling the question.
Ids: C4, C5. S06; S10 p. 17; S01 pp. 5 to 6, 30.
#### 4.4 The diagnostic value across commits
Job: report that pre_specificity_phi matches on 07793e66 and differs at decimal noise levels on later commits, with the bisected commit and the inferred cause marked as inferred.
Ids: C7, C11. 02 section 3.5.
#### 4.5 A clarification about naming independence
Job: present the group argument as a clarification, with its assumptions and Stage 3's limits: distinction records only, relations unchecked, and a naming independent rule need not form a subgroup.
Ids: C2, C9. 02 section 3.4; 03 section 3.3.
#### 4.6 Competing readings
Job: state four readings neutrally, with Mayner's referral to the IIT authors.
Ids: C3, C5, C10, C11. 02 section 3.6; 03 section 3.1. S14 p. 10; S15.

### 5. Issue 164: Connectivity Declarations at φ_s = 0
#### 5.1 The reported behavior and what changed
Job: describe examples 1 and 2, PR 169 and PR 171, and the current state on ce6ca31e; explain the Null label.
Ids: C12, C13, C16, C17, C20, C23, C24, C26, C28, C30. 02 sections 2.1 and 4.5.
#### 5.2 Purview eligibility in the theory and the code
Job: set Eq. 45 beside the 2018 filter justification, the change to disintegrating partitions, and the two disagreeing source comments.
Ids: C14, C15, C18, C29. S01 pp. 23 to 24; S03 p. 5; S04 pp. 5, 17 to 18; S09 p. 6. repertoire_algebra.py L3003 to L3004; _dependence.py L24 to L26; _purview_extensions.py L1 to L20.
#### 5.3 Why the effect appears only at φ_s = 0
Job: present the constant unit argument as plausible and consistent with samples, not a general proof, with open cases.
Ids: C14, C18. 02 section 4.4; 03 section 3.4.
#### 5.4 What Φ means when φ_s = 0
Job: report that primary sources assign the Φ structure to a complex, and that PyPhi keeps the structure available for comparison.
Ids: C19. S01 pp. 29, 37; S12 p. 19; intrinsic-information.md L174 to L176.
#### 5.5 Competing readings
Job: state four readings neutrally, noting that independence from the declaration does not choose between the two invariant readings.
Ids: C14, C18, C19. 02 section 4.7; 03 section 3.2. S08 p. 3.

### 6. Comparing the Readings
Job: present the neutral comparative table adapted from Stage 3 section 5, and note the shared form and differing consequences of the two issues.
Ids: C1, C9, C14, C18. 03 section 5; 02 section 7.

### 7. Limitations and Open Questions
Job: state limits of evidence (samples, unchecked relations, unverified private material, page pins to arXiv versions, search scope) and list open questions without recommending outcomes.
Ids: C6, C7. 02 sections 9 and 12; 03 section 6.

### 8. Conclusion
Job: end on what the review establishes and where its boundary lies.
Ids: C5, C10, C18.

### Disclosures
Job: authorship disclosure and AI drafting disclosure with placeholder.

### References
Job: APA 7 list with 1:1 parity.
