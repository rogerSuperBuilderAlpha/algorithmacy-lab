# Stage 2 Research Synthesis: PyPhi 2.0 and IIT 4.0 Issues 162 and 164

Project: `pyphi-162-164-invariance-review`. Mode: `paper`. Effort: `standard`. Stage: 2, Research.
Prepared Friday, December 25, 2026 (ET).

Labels. QUOTE is verbatim text with a pin. SOURCE is a paraphrase with a pin. LAB is an `algorithmacy-lab` path. INFERENCE is a Stage 2 reading that later stages must test. PROPOSAL is a suggested next step. UNVERIFIED marks anything that could not be checked. EXECUTED marks a subset of SOURCE: a number produced in this stage by running PyPhi, with the script named. Numbers without EXECUTED are as reported by their authors. In tables, the source column carries the label unless a cell states another one.

Page pins are PDF page numbers of the copies read. For S01, S04, and S12 they match the numbers printed in the article footer.

Neutrality. This file does not recommend an outcome for either issue. Each option is stated with what favors it and what counts against it.

## 1. What was found

1. SOURCE. The S1 supplement excuses a tie in Φ only when the structures are identical from the intrinsic perspective. It does not define the phrase, mention unit permutations, or mention state labels (S02, p. 3). PyPhi's reading, identity up to a relabeling of units, is an interpretation recorded in its documentation and code.
2. SOURCE. The IIT group's grain paper says of a micro unit's two states: QUOTE "One state is simply the complement of the other, whichever state is picked, with no further qualification." (S06, section on micro units). This is the closest primary text found on state names. It is not about ties.
3. SOURCE. IIT 4.0 defines a mechanism's maximal effect over all purviews inside the system and gives no connectivity matrix as an input to that choice (S01, p. 24, Eq. 45). PyPhi's matrix filter was introduced as an optimization justified by reducibility (S04, pp. 17 to 18).
4. SOURCE. The permitted partitions changed after that justification was written. Under IIT 4.0, a purview unit with no link to the mechanism does not make the pair reducible. PyPhi's own source says so in one module and says the opposite in another (section 4.3).
5. SOURCE, EXECUTED. Both open behaviors persist on `ce6ca31e`. Issue 164 example 1 no longer depends on the matrix.
6. SOURCE, EXECUTED. One reported number is specific to the commit it was run on. For issue 162 at `iit4_2023`, noise 0.05, renamed, `pre_specificity_phi` is 0.923441 on `07793e66` and 0.461721 on `edbc1750` and `ce6ca31e` (section 3.5).

## 2. Claim checks, C1 to C30

Status counts: 24 supported, 5 partly supported, 0 contested, 1 not checked. Supported means that the source or run bears out what the claim says. It does not mean that a participant's preferred outcome is correct. Line numbers are at `ce6ca31e` unless stated.

| id | status | source read | result |
|---|---|---|---|
| C1 | supported | Issue 162; EXECUTED on `07793e66`, `edbc1750`, `ce6ca31e` | Positive φ_s becomes a null SIA in all three listed settings, on all three commits. φ_s values 1.0, 0.923441, and 0.148001 reproduce. The deterministic `iit4_2026` case, absent from the issue table, gives φ_s = 0 with no null reason under every naming, so the effect does not appear there. |
| C2 | supported | EXECUTED `runs/group_check.py` on `ce6ca31e` | Under one renamed unit, no unit permutation alone maps one tied structure onto the other. One map does: swap A and B and flip both units' states. |
| C3 | supported | `docs/howto/tie-breaking.md` L192 to L198; `pyphi/automorphism.py` L995 to L1000; `pyphi/formalism/iit4/__init__.py` L2201 | The documentation and code define identity up to a unit relabeling. State names are discrete content in the comparison. |
| C4 | supported | `docs/theory/macro-units.md` L50 to L52; S06 | The quotation is exact and applies to macro mappings. S06 adds a statement about the two states of micro units that neither issue cites (section 3.3). |
| C5 | partly supported | S02, p. 3, read in full | S1 does not define the phrase and does not mention state labels, so its scope is unsettled. That both results cannot hold for one system depends on the premise that renaming is only a change of description. S1 does not state that premise. |
| C6 | not checked | Issue 162 only | UNVERIFIED. The census code and results are not public. INFERENCE: the count is arithmetically consistent, since one three-input unit has 256 tables and three one-input units have 4 tables each, and 256 x 64 = 16,384. |
| C7 | partly supported | Issue 162; EXECUTED sweep | The census part is UNVERIFIED. In the two-unit example without noise the diagnostic matches. On current code it fails to match at several decimal noise levels (section 3.5). |
| C8 | supported | Issue 162 comment 8054707035; EXECUTED on `edbc1750` | 0.186219 and the renamed null result both reproduce at noise 1/16, as does the deterministic 2023 case. |
| C9 | supported | `pyphi/automorphism.py` L995 to L1058 | The search runs over bijections of node indices only. |
| C10 | supported | S01, p. 40; S02, p. 3; `IIT-PARTITION-DECISION.md` L44 to L45 | This is a statement about who should decide. S01 lists tie resolution among choices open to further evaluation, and the repository also refers distinct surviving structures to the IIT authors. |
| C11 | supported | S02, p. 3; `pyphi/formalism/iit4/__init__.py` L2190 to L2243 | S1 disqualifies a system whose Φ ties are not identical structures. Replacing every such null value with the diagnostic would remove that test. No genuine exclusion was constructed here. |
| C12 | supported | Issue 164; EXECUTED on three commits | All listed values reproduce on `07793e66`, including 4.181954 against 3.905262. On `ce6ca31e` example 1 and the third example no longer differ. Example 2 still does. |
| C13 | supported | EXECUTED `runs/extra_checks.py` | Each example 1 value is constant over six unit orders on all three commits. |
| C14 | supported | EXECUTED on three commits; `pyphi/core/repertoire_algebra.py` L2995 to L3035 | 2.330075 and 2.830075 reproduce. With the true matrix, {B, C} is filtered before its φ is computed. |
| C15 | supported | `docs/conventions.md` L199; `pyphi/mcp/content/gotchas.md` L87 and L93 | Both statements are present. Current text adds an exception for Φ at φ_s = 0. |
| C16 | partly supported | `docs/howto/tie-breaking.md` L203 to L208; PR 169 | The presentational wording exists. The sufficiency of a documentation sentence was a conditional opinion. Example 1 was instead changed in code. |
| C17 | supported | Issue 164 comment 8054709396; EXECUTED on `ce6ca31e` | Both starting states give the same cause state with and without `cm`, at 0.276692 and 1.799123, under both presets. |
| C18 | supported | Issue 164 comment 8054709396; EXECUTED on `ce6ca31e` | The change persists with φ_s = 0. That it needs a separate decision is Mayner's judgment, and the issue is open. |
| C19 | supported | Issue 164 comment 8054709396; `docs/howto/build-substrate.md` L57 to L61 | This is guidance, not a finding. The documentation gives matching advice: pass the matrix for all compared systems or for none. |
| C20 | supported | Issue 163; EXECUTED on `edbc1750` | 0.75 against 0.5, 9.5 against 7.0, 1.657225 against 0.390582, and 0.276692 against 0.553383 all reproduce with φ_s = 0. |
| C21 | partly supported | Issue 163; diff of `d45af8cd` | This holds for the null SIA and proper subset paths. Whole systems first used a canonical key, and index order entered only when that key tied. |
| C22 | supported | Issue 163 comment 8054708187; EXECUTED on `edbc1750` and `ce6ca31e` | Before and after values match. Mayner's local test of PR 169 on `edbc1750` was not repeated in that exact configuration. |
| C23 | supported | Issue 163 comment 8056213955; EXECUTED on `ce6ca31e` | 0.75, 7.0, 0.390582, and 0.553383 hold in every order tested. |
| C24 | partly supported | PR 169 body; EXECUTED examples | No φ_s changed between `edbc1750` and `ce6ca31e` in the issue examples. The 12,640 analyses are reported by the author and were not repeated. |
| C25 | supported | `pyphi/automorphism.py` L51 and L722 to L766; `docs/howto/tie-breaking.md` L208 to L217 | The cap and warning are in the code. The fallback was read and was not executed. |
| C26 | supported | PR 169 comment 8054710646; EXECUTED on `94f7a3b4` | For SCW, CWS, and CSW the direct path gives 0.75 and the campaign path gives 0.5. On `ce6ca31e` both give 0.75. |
| C27 | supported | Code paths in sections 3 and 4 | Isomorphism of tied structures and purview filtering are separate functions. Both behaviors persist after PR 171. |
| C28 | supported | PR 171 body; EXECUTED on `ce6ca31e` | This holds for the reported examples, which is all the sentence claims. |
| C29 | supported | `docs/howto/build-substrate.md` L57 to L61; EXECUTED example 2 | The documentation describes the mechanism that the run shows. |
| C30 | supported | Diff and message of `d45af8cd` | The former key canonicalized states with the whole substrate, including its declared matrix. The new function replaces it. |

UNVERIFIED across the table: the 16,384 system census, the separate NumPy implementation, and the four lab studies `pyphi2_four_party_census`, `pyphi2_ties_and_numbering`, `pyphi2_laws_on_2`, and `pyphi2_structure_phi`. Stage 1 found none of the four in the public lab repository. PR 171's test counts and timings, and PR 169's 12,640 analyses, are author reports that were not repeated.

### 2.1 What was executed

SOURCE, EXECUTED. PyPhi was installed from commits `07793e66`, `edbc1750`, and `ce6ca31e` in separate environments with Python 3.13 and NumPy 2.5.5, on x86_64 Linux. The issue scripts were extracted from the GitHub text and run unchanged. Scripts and outputs are in `/workspace/pyphi-162-164-invariance-review/runs/`.

| item | `edbc1750` | `ce6ca31e` |
|---|---|---|
| Issue 162, `iit4_2023`, noise 0, original and renamed φ_s | 1.0 and 0 null | 1.0 and 0 null |
| Issue 162, `iit4_2023`, noise 0.05 | 0.923441 and 0 null | 0.923441 and 0 null |
| Issue 162, `iit4_2026`, noise 0.05 | 0.148001 and 0 null | 0.148001 and 0 null |
| Issue 162, `iit4_2026`, noise 1/16 | 0.186219 and 0 null | 0.186219 and 0 null |
| Issue 164 example 1, state (0,1,0), true and no matrix, Φ | 0.276692 and 0.553383 | 0.276692 and 0.276692 |
| Issue 164 example 1, state (0,1,1), true and no matrix, Φ | 1.799123 and 2.306391 | 1.799123 and 1.799123 |
| Issue 164 example 2, true and no matrix, Φ | 2.330075 and 2.830075 | 2.330075 and 2.830075 |
| Issue 163, WSC system, six orders, Φ | 0.75 or 0.5 | 0.75 |

## 3. Issue 162: representation, permutation, and tied structures

### 3.1 What S1 says

QUOTE (S02, p. 3): "in the rare case that two or more states also tie in Φ, the system does not comply with the information postulate and thus does not qualify as a complex (unless the cause-effect structures are actually identical from the intrinsic perspective, in which case the tie would be extrinsic and not a violation of the information postulate)."

SOURCE. S1 attributes ties to symmetries in the substrate's transition probabilities and expects them to be unlikely in realistic systems (S02, p. 2). The main paper lists tie resolution among algorithmic choices that remain open to further evaluation (S01, p. 40).

SOURCE. S1 gives no test for identity. It contains no statement about permuting units or renaming states.

INFERENCE. The rule can be read in at least three ways: the same structure without any renaming, the same structure up to a renaming of units, or the same structure up to a renaming of units and of each unit's states. PyPhi implements the second. The text of S1 does not select among them.

### 3.2 Three kinds of renaming

The literature uses relabeling for different operations. The paper should keep them apart.

| operation | what changes | what the sources say |
|---|---|---|
| Unit permutation | The order or names of units | SOURCE. PyPhi treats structures that match after it as identical (`tie-breaking.md` L192 to L193). In causal modelling, permuting variable labels is an exact transformation, and the authors say it would be "problematic" otherwise (S22, p. 4). |
| Local state relabeling | The names of one unit's states, with units and wiring kept | SOURCE. S06 says that either state of a micro unit is the complement of the other, whichever is picked. An IIT actual causation paper calls a model "equivalent to an OR-gate, as can be seen by switching the state labels of A" (S10, p. 17). |
| Global state recoding | A one-to-one map on whole-system states, which may mix units | SOURCE. IIT 4.0 does not treat such systems as equal. Its Fig. 8 systems share global dynamics and differ in φ_s and Φ (S01, pp. 36 to 37). |

SOURCE. Hanson and Walker argue that a theory of consciousness "should be invariant under isomorphisms" of the state transition diagram (S16, p. 1). Their isomorphisms include global recodings, and they present IIT's sensitivity to them as a problem. Portillo and Soler-Toscano prove that such recodings preserve the probabilities and the specified cause and effect, and add: QUOTE "They can differ only in the quantities that involve partitions." (S21, p. 8). Partitions are defined on units.

INFERENCE. A local relabeling does not mix units, so every partition keeps its meaning. It is therefore a much weaker demand than the one in S16. A paper that cites S16 in support of issue 162 without this distinction would overstate the match.

INFERENCE. The issue 162 example fits this account. The tied φ_s value is the same under all four namings when the noise is exactly representable. The difference enters at the later identity test, not in the partition measure.

### 3.3 What bears on state names

SOURCE. S06 states that micro units "must have exactly two states" and that a macro unit must likewise have a repertoire of exactly two. The macro mapping count in the same paper includes both a mapping and its complement. The halving of that count is PyPhi's step (`docs/theory/macro-units.md` L48 to L54).

SOURCE. S10 uses state label switching to declare two causal models equivalent. That is a remark about actual causation. It is not a rule of IIT 4.0.

SOURCE. IIT also requires that every property of an experience be accounted for by a property of the Φ-structure (S01, pp. 5 to 6 and 30), and the structure records specified states.

INFERENCE. These passages pull in different directions. The first two suggest that a state's name carries no content. The third makes it possible to ask whether a cause state that matches the unit's current state differs intrinsically from one that does not. Neither settles whether two tied structures are identical.

### 3.4 A small formal clarification

INFERENCE, supported by EXECUTED `runs/group_check.py`. Let the allowed renamings be a group H acting on structures, with state flips applied to the mechanism state and to both purview states together.

1. A verdict based on H is unaffected by a change of state names when H is a normal subgroup of the group of all unit permutations and flips. Unit permutations alone are not normal in that group. This is why the verdict can change with the naming.
2. In the two-unit example, the map between the renamed tied structures is the swap of A and B combined with a flip of both units. This is the operation Mayner describes in his comment. It keeps the current state in place.
3. For binary units, more than one choice of H gives a naming-independent verdict. H could contain only the identity, so that every nontrivial Φ tie disqualifies. It could contain permutations with an even number of flips. It could contain all permutations and all flips.
4. Naming independence therefore does not select the answer. It excludes the present rule as a naming-independent rule and leaves strict and permissive alternatives open.
5. Enlarging H can only excuse more ties, and shrinking it can only excuse fewer. Under the permissive choice some systems now reported as null would qualify. Under the strict choice both namings of the example would be null.
6. Another way to state the permissive choice is to record each specified state as same as, or different from, that unit's current state. For binary units this removes the names. For units with three or more states it leaves the other states unordered.

This argument was derived in this stage. It needs an independent check before the manuscript relies on it.

### 3.5 The diagnostic value on current code

SOURCE, EXECUTED `runs/sweep162.py`. The example was run under all four namings and nine noise levels. The null pattern is the same on the three commits: the original and the naming with both units flipped are positive, and the two namings with one unit flipped are null. The only setting without a null is `iit4_2026` at noise 0, where φ_s is 0 for all four.

SOURCE, EXECUTED. On `07793e66`, `pre_specificity_phi` equals the original φ_s at every level tested. On `edbc1750` and `ce6ca31e` it differs at these levels:

| preset | noise | original φ_s | `pre_specificity_phi`, one unit renamed |
|---|---|---|---|
| `iit4_2023` | 0.01 | 0.985400 | 0.492700 |
| `iit4_2023` | 0.05 | 0.923441 | 0.461721 |
| `iit4_2023` | 0.1 | 0.837655 | 0.418828 |
| `iit4_2023` | 0.2 | 0.638185 | 0.319093 |
| `iit4_2026` | 0.2 | 0.429429 | 0.319093 |

At 1/32, 1/16, 1/8, and 1/4 the values agree under both presets.

SOURCE. A bisection from `07793e66` to `edbc1750` identifies `36aa2b27`, "Distinguish zero from positive IIT 4.0 partition losses", as the first commit with the new value. Its decision note says that close comparisons use the stored probabilities as rational numbers, and that the preference for larger raw loss applies "only after a genuine tie" (`IIT-PARTITION-DECISION.md` L16 to L17).

INFERENCE. Two cuts tie in normalized loss when the noise is exact. Decimal noise and its complement are not exactly complementary in binary floating point, so the stored values break the tie, and the selected cut has half the raw loss. This would also explain why Mayner chose 1/16, a level at which he says both probabilities are exactly representable. The cause was inferred from the documentation and the pattern of noise levels. The selected cut was not traced.

INFERENCE. This bears on C7 only. It does not show that either result in issue 162 is right, and it does not question the numbers reported for `07793e66`.

### 3.6 Interpretations of issue 162

| interpretation | what favors it | what counts against it |
|---|---|---|
| A. Local renamings should count, because names are extrinsic | S06 on complementary states. S10 on switched labels. PyPhi's treatment of macro mappings. | S1 does not say so. The S06 and S10 passages concern other questions. The rule for combining flips with permutations must still be chosen. |
| B. Only unit permutations should count, as now | It is documented and implemented. It limits the exception to matches that keep recorded states, and S1 requires actual identity. | The verdict depends on naming, as C1 shows. No source read explains why unit names are extrinsic and state names are not. |
| C. No renaming should count | S1's wording can be read strictly. Moon argues in an IIT 3.0 setting that when several maxima tie, none can be selected (S14, p. 10). | It would disqualify symmetric systems that now qualify, including the original naming. S15 reports that Moon's rule removes integration from systems that are clearly integrated. |
| D. The case is an artifact of idealized models | S1 expects such ties to be unlikely in realistic systems (S02, p. 2). S09 makes a similar point (p. 5). | Small models are used for testing and teaching. The example persists at every positive noise level tested, so indeterminism alone does not remove it. |
| E. Ties show that the quantity is underdetermined | S13, S15, and S20 argue this for earlier versions. | Those arguments target IIT 3.0 or earlier. S1 was written to address ties in 4.0. |

Mayner's stated position is that the question belongs to the IIT authors, and that unconditional use of the diagnostic would bypass genuine exclusions. The reporter's stated position is a question, not a request for a named fix.

## 4. Issue 164: connectivity and purview eligibility at φ_s = 0

### 4.1 What the theory takes as input

SOURCE. In IIT 4.0 a mechanism's effect purview is the one with maximum integrated information "across all possible purviews" within the system (S01, p. 24, Eq. 45). The definition uses transition probabilities. No separate connectivity matrix appears in it. The PyPhi paper says: QUOTE "Because the TPM completely specifies the system, providing a CM is not necessary" (S04, p. 4).

SOURCE. S1 resolves ties across purviews by choosing the one that maximizes the structure's Φ, which "typically favors larger purviews" (S02, p. 3).

### 4.2 How the filter was justified

SOURCE. In 2018 the filter rested on factorization. If a mechanism and purview can be split into two groups with no edges between them, the repertoire factorizes and φ = 0, so the purview can be skipped without computing it (S04, p. 18). S04 states that assuming full connectivity "guarantees correct results" (p. 5). It describes IIT 3.0.

SOURCE. IIT 4.0 uses disintegrating partitions. If one part contains the whole mechanism, its purview part must be empty (S01, p. 23, Eq. 38). For a mechanism with one unit, the only partition severs every connection to the purview. S03 says that the set was updated so that partitions always disintegrate the mechanism (p. 5). S09 introduced the condition (p. 6, Eq. 4).

INFERENCE. The factorization that separates an unlinked purview unit from the whole mechanism is no longer a permitted partition. The 2018 argument does not carry over to that case. It still holds when each group contains part of the mechanism.

### 4.3 The two statements in the current code

QUOTE, `pyphi/core/repertoire_algebra.py` L3003 to L3004: "Any other unit is isolated from the mechanism, so it cannot belong to an irreducible purview."

QUOTE, `pyphi/formalism/iit4/_dependence.py` L24 to L26: "A purview unit without a link is different. No disintegrating partition keeps the whole mechanism in one part with a proper subset of the purview, so severing that unit also severs links, and φ can be positive."

SOURCE. `_purview_extensions.py` L1 to L20 adds that extending a purview by unlinked units scales its raw loss by p, the unconstrained probability of the added effect state or the uniform probability of the added cause state.

INFERENCE. The first statement is accurate for IIT 3.0 partitions and too strong for IIT 4.0 partitions. The filter would still leave the winner unchanged whenever p is below 1, because the extended purview then loses. When p equals 1 the extended purview ties, and removing it can change the structure. Neither issue cites these passages.

SOURCE, EXECUTED `runs/ex2_reasons.py`. In example 2, evaluating mechanism A over {B, C} directly gives φ = 1.0 under every declared matrix. The purview search returns {B, C} only when A to C is declared or no matrix is given.

### 4.4 Why the effect appears only at φ_s = 0

INFERENCE. An added effect state has p = 1 only if the unit takes that state with certainty whatever the rest of the system does. Such a unit has no effective input from the system. A system of two or more units that contains it is not strongly connected in effect, so φ_s is 0. An added cause state always has p of at most 1/2 for a binary unit. Together these would explain why the documented exception is confined to φ_s = 0.

SOURCE, EXECUTED. Two seeded samples on `ce6ca31e` are consistent with this. Each compares the matrix of effective connections with no matrix.

| sample, per preset | systems with a deterministic constant unit | systems without one | cases with φ_s > 0 |
|---|---|---|---|
| `runs/cm_census.py`, three units | Φ differs in 404 of 1,573 | Φ differs in 0 | 291 under `iit4_2023` and 235 under `iit4_2026`; Φ differs in 0 |
| `runs/cm_strong4.py`, four units | Φ differs in 58 of 116 | Φ differs in 0 | 107 under `iit4_2023` and 85 under `iit4_2026`; Φ differs in 0 |

No φ_s changed in either sample. Systems in which every connection was effective, and states that could not be reached, were excluded. These are samples of small binary systems with chosen generators. They are not a proof or a population estimate. They do not reproduce the unpublished census.

### 4.5 The Null label in example 2

SOURCE, EXECUTED. The script prints the first four letters of the result's class name. "Null" is `NullSystemIrreducibilityAnalysis` with reason `NO_STRONG_CONNECTIVITY`. "Syst" is an ordinary analysis with φ_s = 0. The true matrix is not strongly connected, so the search is skipped. With no matrix, or with an unused edge from B or from A to C, the declared graph is strongly connected and the search runs and finds 0. The label and the change in Φ are separate effects, since the unused edge from B to C changes the label and leaves Φ at 2.330075.

### 4.6 What Φ means when φ_s = 0

SOURCE. IIT 4.0 assigns the Φ-structure to a complex. A complex "does not exist as such" but exists unfolded into its Φ-structure (S01, p. 29). For its one reducible example, S01 reports that the system splits into three smaller complexes and discusses their structures (p. 37). It gives no Φ for the reducible whole. S12 says of a photodiode pair that is not a complex that it "generates no quale" (p. 19).

SOURCE. PyPhi's documentation says that the structure of a system with φ_s = 0 is "not specified by any existing whole; it remains available for analysis and comparison" (`docs/theory/intrinsic-information.md` L174 to L176).

INFERENCE. In the primary sources read, Φ for a reducible candidate has no stated interpretation as a quantity of consciousness. It can be computed from the same equations. The number is well formed as a calculation once the candidate purviews and tie rules are fixed. Mayner's advice to record the connectivity declaration treats it this way.

### 4.7 Interpretations of issue 164

| interpretation | what favors it | what counts against it |
|---|---|---|
| A. Every purview within the system is eligible, whatever matrix is passed | S01 Eq. 45 ranges over all purviews. S1 prefers the purview that gives more Φ. The upstream note says φ can be positive for such a purview. | A unit that nothing in the system affects does not meet the requirement to "take a difference" (S01, p. 4). Counting it as part of an effect credits the mechanism with a unit it does not influence. |
| B. Purview units need an effective connection from the mechanism | S08 requires the measure to be zero when there is no causal connection (p. 3). It matches the purpose of the filter. | S08 states a property of the measure, not a rule for each unit in a purview. Eq. 45 states no such restriction. It would also change results when no matrix is passed. |
| C. The declared matrix is part of the model, as now | It is documented, and users can hold it fixed. | S04 says that the transition probabilities completely specify the system. S06 says that a micro physical system is just its TPM. |
| D. The difference needs no resolution | φ_s and complexes are unaffected in all cases seen. No existing whole specifies the structure. | The library reports the number and the documentation supports comparing it. |
| E. Constant units should not be modelled as units | S01 describes units that take and make a difference. | They occur in published examples and in background conditions. This changes the model, not the purview rule. |

INFERENCE. A and B would both make Φ independent of unused declarations, in opposite directions: 2.830075 under A and 2.330075 under B for this example. Independence from the declaration therefore does not choose between them, just as naming independence does not choose between the options in section 3.4.

## 5. Extensions and later work

1. SOURCE. Non-uniqueness has a history before IIT 4.0. S13 named the problem of quale underdetermination. S14 proposed a difference-making criterion. S15 computed the full set of admissible Φ values under IIT 3.0 and compared four proposed solutions. S1 cites the first two and a preprint of the third.
2. SOURCE. S05 says that if tied states give equal φ_s, the tie need not be resolved to identify complexes (p. 6). S1, published later in 2023, adds that the tie must be resolved to determine the structure and can disqualify the system. This is a change within the IIT 4.0 literature.
3. SOURCE. S21, posted December 16, 2026, uses PyPhi with its 2026 preset and separates what recodings preserve from what partitions detect. It is a preprint.
4. SOURCE. S24 observes that quantities which select one thing and report another, with integrated information as an example, have cliffs. It is a preprint. INFERENCE. Section 3.5 is a small case of this, since the cut is chosen by normalized loss and the raw loss is reported.
5. SOURCE. S26, an April 2026 preprint, argues that Φ is not well defined for real physical systems. S20 made a related case in 2019, including the lack of a canonical metric on states. These are broader than issues 162 and 164.
6. SOURCE. S27, known only by its abstract here, argues that the postulates of IIT 4.0 are jointly unsatisfiable and objects to how the theory resolves a tie when its procedure returns more than one answer. It is not peer reviewed as far as this check could tell.
7. SOURCE. PyPhi's roadmap records that a cause-effect structure does not determine its substrate up to isomorphism, even for complexes, and leaves a general solver for equivalence of structures to work after 2.0 (`ROADMAP.md` L145 and L206).

## 6. Neighbor constructs

| construct | relation to the topic |
|---|---|
| Boolean function classification under negation and permutation | SOURCE. Two functions are NPN equivalent when input negation, input permutation, and output negation turn one into the other (S28). INFERENCE. This treats state names and variable order together, for purposes other than causation. |
| Exact transformation and abstraction of causal models | SOURCE. S22 proves that permuting variable labels is an exact transformation. S23 defines abstraction between models. INFERENCE. They offer vocabulary for a change of description that preserves interventions. |
| Automaton isomorphism | SOURCE. S16 and S17 use it for whole-system states. It is broader than a local relabeling. |
| Structure theory of IIT | SOURCE. S18 and S19 define IIT over abstract systems. The passages found by keyword search do not address local state relabeling or ties. The papers were not read in full. |
| Multi-valued units | SOURCE. S11 shows that replacing multi-valued units with binary ones can alter causal structure. INFERENCE. A rule for state relabeling must also cover units with more than two states, which PyPhi supports. |

## 7. Connections not made in the issues or Stage 1

1. INFERENCE. The eligibility question can be traced to a change in the permitted partitions between IIT 3.0 and 4.0 (section 4.2).
2. INFERENCE. The two issues share a form. In each, a requirement of invariance rules out the present dependence and leaves at least two invariant rules standing. The choice then rests on theory.
3. INFERENCE. They differ in consequence. Issue 162 changes whether a system qualifies as a complex. Issue 164 changes a number for a system that does not qualify.
4. INFERENCE. The sources use at least three senses of sameness: the same transition diagram (S16), the same units and probabilities up to local names (S10, and arguably S06), and the same unfolded structure (S02). Much of the disagreement can be stated as which sense is meant.
5. SOURCE, EXECUTED. `tie-breaking.md` L203 says every deterministic system has φ_s = 0. The deterministic example in issue 162 has φ_s = 1.0 under `iit4_2023`. INFERENCE. The sentence describes the 2026 preset, and the manuscript should not generalize it.

## 8. Synthesis notes and contribution gap

INFERENCE. In Roger's research terms, both issues ask which differences belong to the representation and which belong to the thing represented. This is a methodological question about a formal instrument. It gives no ground for calling PyPhi, or any system analyzed here, algorithmacy.

INFERENCE, contribution gap. The sources reviewed treat ties, global isomorphism, and well-definedness, mostly for IIT 3.0. None found in this search does the following together:

1. Separate unit permutation, local state relabeling, and global recoding within the IIT 4.0 tie rule.
2. Examine whether connectivity-based purview filtering remains lossless under disintegrating partitions.
3. State what Φ at φ_s = 0 may and may not be used for in published comparisons.

The gap is bounded by this search: the papers in the upstream repository, a limited set of web searches, and targeted reading. It is not a systematic review, and it should be worded as "we found no" in the manuscript.

## 9. New questions and avenues

1. What does "identical from the intrinsic perspective" require: equality of values, equality up to units, or equality up to units and local states? Only the IIT authors can say what was intended.
2. Must a relabeling fix the current state and act together on mechanism, cause, and effect?
3. How should the rule extend to units with more than two states?
4. Is an effect purview that includes a constant unit a counterexample to the definition, a harmless extension, or a sign that the unit is not a unit?
5. Can the argument in section 4.4 be proved for all finite systems, including multi-valued and macro units?
6. How often does local relabeling change the verdict in systems without built-in symmetry?
7. PROPOSAL. The census in issue 162 has a described family of 16,384 systems. Once the exact counting rule is public, it could be repeated independently.
8. PROPOSAL. Any claim about `pre_specificity_phi` should name the commit and noise level.

### 9.1 Notes for Stage 3

1. The brief limits algorithmacy to an optional bounded note. The neutral review can stand without it.
2. The most useful theoretical task is to sharpen the three senses of sameness in section 7, item 4.
3. Section 3.4 needs a second check. It should be presented as a clarification, not as an argument for one rule.
4. Neither table of interpretations should be turned into a recommendation.
5. LAB leads from Stage 1, including `org_frontier/tie_aware/README.md` and `org_frontier/studies/pyphi_4_0_invariant_audit/`, concern an older PyPhi line. They were not rechecked here and should not be cited as evidence on 2.0.

## 10. Stage 1 leads addressed

| lead | outcome |
|---|---|
| Read the S1 supplement | Done, all 3 pages. Section 3.1. |
| Survey the literature on invariance and eligibility | Done, 28 scholarly sources. Sections 3 to 6. |
| Rerun issue 162 on `ce6ca31e`, including noise 1/16 | Done. Behavior persists. Section 2.1. |
| Rerun issue 164 examples | Done. Example 1 no longer differs. Example 2 does. Section 2.1. |
| Identify the "Null" label | Done. It marks `NO_STRONG_CONNECTIVITY`. Section 4.5. |
| Private census and absent studies | Remain UNVERIFIED. |
| Record the cap and warning | Confirmed in code. The fallback was not executed. C25. |
| Keep the review neutral | Applied. No outcome is recommended. |
| Deterministic `iit4_2026` case for issue 162 | φ_s is 0 under every naming, with no null reason. C1. |

## 11. Sources, verification status, and APA 7 candidates

Metadata for entries with a journal DOI was checked against Crossref unless noted. En dashes in titles are given as hyphens here to meet the project's prose rule. Stage 4 should restore published punctuation if the venue requires it.

| id | APA 7 candidate | verification status |
|---|---|---|
| S01 | Albantakis, L., Barbosa, L., Findlay, G., Grasso, M., Haun, A. M., Marshall, W., Mayner, W. G. P., Zaeemzadeh, A., Boly, M., Juel, B. E., Sasai, S., Fujii, K., David, I., Hendren, J., Lang, J. P., & Tononi, G. (2023). Integrated information theory (IIT) 4.0: Formulating the properties of phenomenal existence in physical terms. *PLOS Computational Biology*, *19*(10), Article e1011465. https://doi.org/10.1371/journal.pcbi.1011465 | Verified. PDF passages read |
| S02 | S1 Text of S01, "Resolving ties in the IIT algorithm". Cite as S01, S1 Text. It takes no separate reference entry. | Verified. Full text read, 3 pages |
| S03 | S2 Text of S01, comparison with earlier versions. Cite as S01, S2 Text. | Verified. PDF passages read |
| S04 | Mayner, W. G. P., Marshall, W., Albantakis, L., Findlay, G., Marchman, R., & Tononi, G. (2018). PyPhi: A toolbox for integrated information theory. *PLOS Computational Biology*, *14*(7), Article e1006343. https://doi.org/10.1371/journal.pcbi.1006343 | Verified. PDF passages read. Its S3 and S4 proofs were not read |
| S05 | Marshall, W., Grasso, M., Mayner, W. G. P., Zaeemzadeh, A., Barbosa, L. S., Chastain, E., Findlay, G., Sasai, S., Albantakis, L., & Tononi, G. (2023). System integrated information. *Entropy*, *25*(2), Article 334. https://doi.org/10.3390/e25020334 | Verified. PDF passages read |
| S06 | Marshall, W., Findlay, G., Albantakis, L., & Tononi, G. (2026). Intrinsic units: Identifying a system's causal grain. *Neuroscience of Consciousness*, *2026*(1), Article niag013. https://doi.org/10.1093/nc/niag013 | Verified. Passages read in the published text on Europe PMC (PMC13082400), which has no page numbers. The quotation also appears on p. 3 of the preprint, checked by text search |
| S07 | Mayner, W. G. P., Marshall, W., & Tononi, G. (2026). Intrinsic cause-effect power: The tradeoff between differentiation and specification. *Entropy*, *28*(4), Article 410. https://doi.org/10.3390/e28040410 | Verified. PDF passages read. Basis of the 2026 preset |
| S08 | Barbosa, L. S., Marshall, W., Streipert, S., Albantakis, L., & Tononi, G. (2020). A measure for intrinsic information. *Scientific Reports*, *10*(1), Article 18803. https://doi.org/10.1038/s41598-020-75943-4 | Verified. PDF passages read |
| S09 | Barbosa, L. S., Marshall, W., Albantakis, L., & Tononi, G. (2021). Mechanism integrated information. *Entropy*, *23*(3), Article 362. https://doi.org/10.3390/e23030362 | Verified. PDF passages read |
| S10 | Albantakis, L., Marshall, W., Hoel, E., & Tononi, G. (2019). What caused what? A quantitative account of actual causation using dynamical causal networks. *Entropy*, *21*(5), Article 459. https://doi.org/10.3390/e21050459 | Verified. PDF passages read |
| S11 | Gomez, J. D., Mayner, W. G. P., Beheler-Amass, M., Tononi, G., & Albantakis, L. (2021). Computing integrated information (Φ) in discrete dynamical systems with multi-valued elements. *Entropy*, *23*(1), Article 6. https://doi.org/10.3390/e23010006 | Verified. PDF passages read. Crossref gives the online date as December 22, 2020; the volume year is 2021 |
| S12 | Oizumi, M., Albantakis, L., & Tononi, G. (2014). From the phenomenology to the mechanisms of consciousness: Integrated information theory 3.0. *PLOS Computational Biology*, *10*(5), Article e1003588. https://doi.org/10.1371/journal.pcbi.1003588 | Verified. PDF passages read |
| S13 | Krohn, S., & Ostwald, D. (2017). Computing integrated information. *Neuroscience of Consciousness*, *2017*(1), Article nix017. https://doi.org/10.1093/nc/nix017 | Verified. arXiv version 1610.03627, passages read |
| S14 | Moon, K. (2019). Exclusion and underdetermined qualia. *Entropy*, *21*(4), Article 405. https://doi.org/10.3390/e21040405 | Verified. PDF passages read |
| S15 | Hanson, J. R., & Walker, S. I. (2023). On the non-uniqueness problem in integrated information theory. *Neuroscience of Consciousness*, *2023*(1), Article niad014. https://doi.org/10.1093/nc/niad014 | Verified. Passages read in the published text on Europe PMC (PMC10408361) |
| S16 | Hanson, J. R., & Walker, S. I. (2019). Integrated information theory and isomorphic feed-forward philosophical zombies. *Entropy*, *21*(11), Article 1073. https://doi.org/10.3390/e21111073 | Verified. arXiv version 1908.09621, passages read. Page pins are to that version |
| S17 | Hanson, J. R., & Walker, S. I. (2021). Formalizing falsification for theories of consciousness across computational hierarchies. *Neuroscience of Consciousness*, *2021*(2), Article niab014. https://doi.org/10.1093/nc/niab014 | Verified. arXiv version 2006.07390, passages read |
| S18 | Kleiner, J., & Tull, S. (2021). The mathematical structure of integrated information theory. *Frontiers in Applied Mathematics and Statistics*, *6*, Article 602973. https://doi.org/10.3389/fams.2020.602973 | Verified. arXiv version 2002.07655, passages found by keyword search |
| S19 | Tull, S., & Kleiner, J. (2021). Integrated information in process theories: Towards categorical IIT. *Journal of Cognitive Science*, *22*(2), 92-123. https://doi.org/10.17791/jcs.2021.22.2.92 | Verified. Journal record from the KISS index, DOI resolves. arXiv version 2002.07654, passages found by keyword search |
| S20 | Barrett, A. B., & Mediano, P. A. M. (2019). The Phi measure of integrated information is not well-defined for general physical systems. *Journal of Consciousness Studies*, *26*(1-2), 11-20. https://doi.org/10.48550/arXiv.1902.04321 | Verified. Journal record from the publisher listing. The DOI is for the arXiv version, whose passages were read |
| S21 | Portillo, J. R., & Soler-Toscano, F. (2026). *When does an integrated system have a feedforward twin? Noise, size and the location of integration in integrated information theory* (arXiv:2612.26452). arXiv. https://doi.org/10.48550/arXiv.2612.26452 | Verified. Preprint, PDF passages read |
| S22 | Rubenstein, P. K., Weichwald, S., Bongers, S., Mooij, J. M., Janzing, D., Grosse-Wentrup, M., & Schölkopf, B. (2017). Causal consistency of structural equation models. In *Proceedings of the 33rd Conference on Uncertainty in Artificial Intelligence*. https://doi.org/10.48550/arXiv.1707.00819 | Verified. arXiv PDF passages read. The arXiv DOI was not resolved separately |
| S23 | Beckers, S., & Halpern, J. Y. (2019). Abstracting causal models. *Proceedings of the AAAI Conference on Artificial Intelligence*, *33*(1), 2678-2685. https://doi.org/10.1609/aaai.v33i01.33012678 | Verified. arXiv version 1812.03789, passages found by keyword search |
| S24 | He, D., Wu, L., Wang, X., Kong, C., & Peng, H. (2026). *The price of knowing how a network computes* (arXiv:2611.08469). arXiv. https://doi.org/10.48550/arXiv.2611.08469 | Verified. Preprint, PDF passages read |
| S25 | Benini, L., & De Micheli, G. (1997). A survey of Boolean matching techniques for library binding. *ACM Transactions on Design Automation of Electronic Systems*, *2*(3), 193-226. https://doi.org/10.1145/264995.264996 | Metadata only. Content UNVERIFIED. It is not used for any claim here |
| S26 | Barrett, A. B., Milinkovic, B., Mediano, P. A. M., Rosas, F. E., Bor, D., Barnett, L., & Seth, A. K. (2026). *Integrated information theory: The good, the bad and the misunderstood* (arXiv:2604.11482). arXiv. https://doi.org/10.48550/arXiv.2604.11482 | Verified. Preprint, PDF passages read |
| S27 | Stewart, A. (2026). *The internal contradictions in integrated information theory 4.0*. Zenodo. Record at PhilArchive: https://philarchive.org/rec/STETIC-2 | Abstract only. The PDF download did not succeed |
| S28 | Zhang, J., Yang, G., Hung, W. N. N., Wu, J., & Zhu, Y. (2019). A new pairwise NPN Boolean matching algorithm based on structural difference signature. *Symmetry*, *11*(1), Article 27. https://doi.org/10.3390/sym11010027 | Verified metadata. Only the search excerpt with Definition 1 was read. Crossref gives the online date as December 29, 2018 |
| S29 | Mayner, W. G. P., Marshall, W., Albantakis, L., Findlay, G., Marchman, R., & Tononi, G. (2026). *PyPhi* (Version 2.0.0, commit ce6ca31e) [Computer software]. GitHub. https://github.com/wmayner/pyphi | Verified. Code and documentation inspected, code executed |
| S30 | GitHub items in `wmayner/pyphi`: issues 162, 163, and 164, and pull requests 169 and 171. https://github.com/wmayner/pyphi/issues | Verified. Issue bodies and comments for 162 and 164 reread in full; relevant parts of 163, 169, and 171 reread. Stage 4 should give each cited item its own entry |

Totals: 30 external records, of which 28 are verified with relevant content read or inspected (26 scholarly texts, S29, and S30). S28 was read only in an excerpt. The other two are S27, abstract only, and S25, metadata only with content UNVERIFIED. The scholarly texts number 28, including two supplements of S01.

## 12. Unverified items

1. The census of 16,384 systems, its code, and its results.
2. The separate NumPy implementation mentioned in issue 164.
3. The four lab studies named in the issues.
4. The 12,640 analyses in PR 169, and the test counts and timings in PRs 169 and 171.
5. The content of S25 and the full text of S27.
6. The S3 and S4 proofs of S04. Section 4.2 relies on the statement in the main text.
7. The cause proposed in section 3.5 for the changed diagnostic. The commit is identified. The selected cut was not traced.
8. The arguments in sections 3.4 and 4.4, which were derived in this stage and not peer checked.
9. The fallback beyond 5,040 relabelings, which was read and not run.
10. What the IIT authors intended by identity from the intrinsic perspective. No statement was found.

## 13. Cautions for later stages

1. Say that S1 is silent on state labels. Do not say that it permits or forbids relabeling.
2. Do not cite S16 as support for local relabeling without the distinction in section 3.2.
3. Do not call either behavior a bug or an error in the manuscript's voice. Both follow the documented rule.
4. Give a commit with every number. Example 1 in issue 164 and the diagnostic in issue 162 changed between commits.
5. Describe Mayner's and the reporter's positions in their own terms. The reporter is also the manuscript's author, and the paper should disclose that Roger opened the issues and wrote PR 169.
